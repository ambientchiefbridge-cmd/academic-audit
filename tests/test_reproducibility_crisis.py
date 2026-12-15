#!/usr/bin/env python3
"""Unit tests for reproducibility-crisis evidential fragility verifier and Gate A/B/C integration."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from forensics.reproducibility_crisis import (  # noqa: E402
    extract_evidential_fragility_leads,
    verify_evidential_fragility,
)
from forensics.source_anchor import sha256_bytes  # noqa: E402
from render_audit import render_audit  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256, sha256_file  # noqa: E402
from verify_audit import verify_audit  # noqa: E402


class TestReproducibilityCrisisForensics(unittest.TestCase):
    def test_pcurve_left_skew_inadequate_power_vs_clean_right_skew(self) -> None:
        # 4 studies all hovering just below p = 0.05 (p ~ 0.044, 0.041, 0.046, 0.043) -> left-skewed & <33% power
        fragile_tests = [
            {"label": "Study 1", "stat_type": "t", "stat_value": 2.04, "df1": 90, "two_sided": True},
            {"label": "Study 2", "stat_type": "t", "stat_value": 2.07, "df1": 84, "two_sided": True},
            {"label": "Study 3", "stat_type": "f", "stat_value": 4.10, "df1": 1, "df2": 95, "two_sided": True},
            {"label": "Study 4", "stat_type": "t", "stat_value": 2.05, "df1": 88, "two_sided": True},
        ]
        res_frag = verify_evidential_fragility(mode="p_curve", focal_tests=fragile_tests)
        self.assertEqual(res_frag["verdict_code"], "EVIDENTIAL_FRAGILITY_ANOMALY")
        self.assertLess(res_frag["p_left_skew"], 0.05)
        self.assertLess(res_frag["p_inadequate_33"], 0.05)
        self.assertEqual(res_frag["count_p_in_upper_half_alpha"], 4)

        # 4 genuinely well-powered studies (p < 0.002 each) -> strong right-skew -> REPRODUCED_CLEAN
        clean_tests = [
            {"label": "Study 1", "stat_type": "t", "stat_value": 3.85, "df1": 90, "two_sided": True},
            {"label": "Study 2", "stat_type": "t", "stat_value": 4.12, "df1": 84, "two_sided": True},
            {"label": "Study 3", "stat_type": "f", "stat_value": 16.4, "df1": 1, "df2": 95, "two_sided": True},
            {"label": "Study 4", "stat_type": "chi2", "stat_value": 14.2, "df1": 1, "two_sided": True},
        ]
        res_clean = verify_evidential_fragility(mode="p_curve", focal_tests=clean_tests)
        self.assertEqual(res_clean["verdict_code"], "REPRODUCED_CLEAN")
        self.assertLess(res_clean["p_right_skew"], 0.005)

    def test_fragility_index_attrition_exceeds_fi_vs_robust_rct(self) -> None:
        # 12/100 vs 4/100 -> Fisher exact p = 0.064 (only chi2 < 0.05 -> FI = 0!)
        res_zero = verify_evidential_fragility(mode="fragility_index", table_2x2=[[12, 88], [4, 96]], lost_to_follow_up=5)
        self.assertEqual(res_zero["fragility_index"], 0)
        self.assertEqual(res_zero["verdict_code"], "EVIDENTIAL_FRAGILITY_ANOMALY")

        # 15/100 vs 5/100 -> Fisher exact p = 0.032, flipping 1 event (14/100 vs 5/100 -> p = 0.052) -> FI = 1 < LTFU=6
        res_fi1 = verify_evidential_fragility(mode="fragility_index", table_2x2=[[15, 85], [5, 95]], lost_to_follow_up=6)
        self.assertEqual(res_fi1["fragility_index"], 1)
        self.assertTrue(res_fi1["attrition_exceeds_fragility"])
        self.assertEqual(res_fi1["verdict_code"], "EVIDENTIAL_FRAGILITY_ANOMALY")

        # 42/100 vs 12/100 -> strongly significant, FI >> 2 -> REPRODUCED_CLEAN
        res_strong = verify_evidential_fragility(mode="fragility_index", table_2x2=[[42, 58], [12, 88]], lost_to_follow_up=4)
        self.assertGreater(res_strong["fragility_index"], 5)
        self.assertEqual(res_strong["verdict_code"], "REPRODUCED_CLEAN")

    def test_extract_evidential_fragility_leads_scanner(self) -> None:
        xml = (
            b"<article><body>"
            b"<p>Experiment 1 showed a marginal effect, t(90) = 2.04, p = 0.044.</p>"
            b"<p>Experiment 2 showed t(84) = 2.07, p = 0.041.</p>"
            b"<p>Experiment 3 found F(1, 95) = 4.10, p = 0.046.</p>"
            b"<p>Experiment 4 yielded t(88) = 2.05, p = 0.043.</p>"
            b"</body></article>"
        )
        leads = extract_evidential_fragility_leads(xml)
        self.assertEqual(leads["significant_tests_scanned"], 4)
        self.assertEqual(leads["marginal_025_to_050_count"], 4)
        self.assertEqual(leads["pcurve_verdict"], "EVIDENTIAL_FRAGILITY_ANOMALY")
        self.assertEqual(leads["total_flagged"], 1)

    def test_verify_audit_accepts_evidential_fragility_with_additional_locators(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="frag_gate_"))
        try:
            (tmp / "catalog").mkdir(parents=True)
            shutil.copy2(ROOT / "catalog" / "taxonomy.json", tmp / "catalog" / "taxonomy.json")
            wid = "psyc-pmc9999999"
            bdir = tmp / "audits" / wid
            (bdir / "diagrams").mkdir(parents=True)
            cdir = tmp / ".desk" / "cache" / wid
            cdir.mkdir(parents=True)

            xml_bytes = (
                b"<article><body>"
                b"<sec id='s1'><p>Experiment 1 confirmed the priming prediction, t(90) = 2.04, p = 0.044.</p></sec>"
                b"<sec id='s2'><p>Experiment 2 replicated the contrast, t(84) = 2.07, p = 0.041.</p></sec>"
                b"<sec id='s3'><p>Experiment 3 tested the interaction, F(1, 95) = 4.10, p = 0.046.</p></sec>"
                b"<sec id='s4'><p>Experiment 4 completed the series, t(88) = 2.05, p = 0.043.</p></sec>"
                b"</body></article>"
            )
            (cdir / "PMC9999999_fullText.xml").write_bytes(xml_bytes)
            xml_sha = sha256_bytes(xml_bytes)

            (bdir / "diagrams" / "mechanism.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="120"><rect width="320" height="120" fill="#fff"/></svg>\n',
                encoding="utf-8",
            )
            (bdir / "source_snapshot.json").write_text(
                json.dumps(
                    {
                        "schema": "academic-audit-snapshot.v1",
                        "work_id": wid,
                        "sources": [
                            {
                                "id": "pmc_xml",
                                "kind": "inline_fixture_xml",
                                "local_file": "PMC9999999_fullText.xml",
                                "sha256": xml_sha,
                            }
                        ],
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            proof = {
                "examination_inventory":[
                    {"role":"primary","claim":"Distribution of reported significance tests","location":"results",
                     "status":"discrepancy","check_id":"c1_pcurve"},
                    *[{"role":role,"claim":role,"location":role,"status":"untested","reason":"Fixture only covers the results section"} for role in ("abstract","table","supplement")]],
                "schema": "academic-audit-proof.v1",
                "work_id": wid,
                "track": "psych-behavior",
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": "Four reported experiments all land between p = 0.041 and p = 0.046. That left-skewed cluster fails Simonsohn's 33 percent power p-curve test.",
                "work_meta": {
                    "id": wid,
                    "title": "Four experiments on framing",
                    "journal_name": "Psychological Science",
                    "pub_year": 2014,
                    "pmcid": "PMC9999999",
                },
                "checks": [
                    {
                        "id": "c1_pcurve",
                        "check_type": "evidential_fragility",
                        "claimed_verdict": "EVIDENTIAL_FRAGILITY_ANOMALY",
                        "source_locator": {
                            "source_id": "pmc_xml",
                            "source_kind": "jats_xml",
                            "xpath": "//sec[@id='s1']/p",
                            "verbatim_quote": "Experiment 1 confirmed the priming prediction, t(90) = 2.04, p = 0.044.",
                        },
                        "additional_locators": [
                            {
                                "source_id": "pmc_xml",
                                "source_kind": "jats_xml",
                                "xpath": "//sec[@id='s2']/p",
                                "verbatim_quote": "Experiment 2 replicated the contrast, t(84) = 2.07, p = 0.041.",
                            },
                            {
                                "source_id": "pmc_xml",
                                "source_kind": "jats_xml",
                                "xpath": "//sec[@id='s3']/p",
                                "verbatim_quote": "Experiment 3 tested the interaction, F(1, 95) = 4.10, p = 0.046.",
                            },
                            {
                                "source_id": "pmc_xml",
                                "source_kind": "jats_xml",
                                "xpath": "//sec[@id='s4']/p",
                                "verbatim_quote": "Experiment 4 completed the series, t(88) = 2.05, p = 0.043.",
                            },
                        ],
                        "params": {
                            "mode": "p_curve",
                            "focal_tests": [
                                {"label": "Exp 1", "stat_type": "t", "stat_value": 2.04, "df1": 90, "two_sided": True},
                                {"label": "Exp 2", "stat_type": "t", "stat_value": 2.07, "df1": 84, "two_sided": True},
                                {"label": "Exp 3", "stat_type": "f", "stat_value": 4.10, "df1": 1, "df2": 95, "two_sided": True},
                                {"label": "Exp 4", "stat_type": "t", "stat_value": 2.05, "df1": 88, "two_sided": True},
                            ],
                        },
                        "falsification_checks": {
                            "all_focal_tests_or_arms_included": True,
                            "attrition_or_selection_rule_checked": True,
                            "methods_quote": "All four focal experiments from Sections 1 through 4 were included without omission.",
                        },
                    }
                ],
            }
            (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")

            filler = " ".join(["Canonical analytical verification confirms every anchored test statistic from the public text."] * 9)
            report = "\n\n".join(
                [
                    "# Audit Report",
                    "## Target Work & Canonical Source Anchors\n" + filler,
                    "## Audited Claims & Verbatim Quotes\n" + filler,
                    "## Deterministic Forensic Verification\n" + filler + "\n\n![Mechanism](diagrams/mechanism.svg)",
                    "## Counterfactual Mechanism & Sensitivity Analysis\n" + filler,
                    "## Falsification Checks & Alternative Explanations\n" + filler,
                    "## Limitations & Scope of Verdict\n" + filler,
                    "## License & AI-Assistance Disclosure\n" + filler,
                ]
            )
            (bdir / "report.md").write_text(report + "\n", encoding="utf-8", newline="\n")
            (bdir / "timestamp.tsr").write_bytes(b"mock-tsr")
            payload_sha, entries = compute_bundle_payload_sha256(bdir)
            (bdir / "timestamp_proof.json").write_text(
                json.dumps({"payload_sha256": payload_sha, "tsa_url": "https://example.org/tsr"}) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            (bdir / "manifest.json").write_text(
                json.dumps(
                    {
                        "schema": "academic-audit-manifest.v1",
                        "work_id": wid,
                        "track": "psych-behavior",
                        "overall_verdict": "FINDING_CONFIRMED",
                        "verdict_codes": ["EVIDENTIAL_FRAGILITY_ANOMALY"],
                        "plain_summary": proof["plain_summary"],
                        "payload_sha256": payload_sha,
                        "files": {rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size} for rel, sha in entries.items()},
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
                newline="\n",
            )
            render_audit(tmp, wid, model_name="unit-test")

            with patch("verify_audit.verify_tsr", return_value=(True, "ok")):
                ok, errors, _ = verify_audit(tmp, wid, live_fetch=False, trusted_kernel_only=True)
            self.assertTrue(ok, f"Unexpected verification errors: {errors}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
