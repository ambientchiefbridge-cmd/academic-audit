#!/usr/bin/env python3
"""Unit and integration tests for confirmed-discrepancy headline-impact subheadings."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from headline_impact import (  # noqa: E402
    resolve_headline_impact,
    validate_headline_impact,
)
from render_audit import render_audit  # noqa: E402
from render_site import render_site  # noqa: E402


class TestHeadlineImpact(unittest.TestCase):
    def test_explicit_override_and_note(self) -> None:
        proof = {
            "work_id": "test-exp-1",
            "overall_verdict": "FINDING_CONFIRMED",
            "headline_finding_impact": "does_not_affect_headline",
            "headline_finding_note": "Primary mortality endpoint reproduced cleanly.",
            "checks": [{"id": "c1", "claimed_verdict": "DECISION_P_MISMATCH"}],
        }
        res = resolve_headline_impact(proof)
        self.assertEqual(res["status"], "does_not_affect_headline")
        self.assertEqual(res["label"], "Does not affect the headline finding")
        self.assertEqual(res["short_label"], "Headline intact")
        self.assertEqual(res["css_class"], "is-contained")
        self.assertEqual(res["note"], "Primary mortality endpoint reproduced cleanly.")
        self.assertEqual(res["source"], "explicit")

    def test_validate_headline_impact_errors(self) -> None:
        self.assertEqual(validate_headline_impact("affects_headline", overall_verdict="FINDING_CONFIRMED"), [])
        self.assertTrue(validate_headline_impact("invalid_value"))
        self.assertTrue(validate_headline_impact("affects_headline", overall_verdict="REPRODUCED_CLEAN"))
        self.assertTrue(validate_headline_impact("unclear", note="Line 1\nLine 2"))
        self.assertTrue(validate_headline_impact("unclear", note="x" * 221))
        self.assertTrue(validate_headline_impact("unclear", note="TODO fill in later"))

    def test_deterministic_inference_buckets(self) -> None:
        # 1. Fabrication / tamper -> affects_headline
        res_fab = resolve_headline_impact(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "what_still_stands": "Table 1 demographics reproduced cleanly.",
                "plain_summary": "Figure 2d Source Data reproduces NumPy RandomState(42) normal draws.",
                "checks": [{"id": "c1", "claimed_verdict": "SEEDED_RNG_DATA_GENERATION"}],
            }
        )
        self.assertEqual(res_fab["status"], "unclear")

        # 2. Primary finding explicitly intact -> does_not_affect_headline
        res_intact = resolve_headline_impact(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "what_still_stands": "The primary progression-free survival finding (HR 0.48) stands unchanged.",
                "plain_summary": "In Table 2, the adverse event row contains a percentage rounding mismatch.",
                "checks": [
                    {"id": "c1", "claimed_verdict": "CONTINGENCY_MARGIN_IMPOSSIBILITY"},
                    {"id": "c2", "claimed_verdict": "REPRODUCED_CLEAN"},
                ],
            }
        )
        self.assertEqual(res_intact["status"], "does_not_affect_headline")

        # 3. Non-headline-only codes (minor drift, citation, grant, COI) -> does_not_affect_headline
        for code in ("MINOR_NHST_DRIFT", "PHANTOM_OR_MISMATCHED_CITATION", "GRANT_OR_ETHICS_RECORD_CONTRADICTION", "UNDISCLOSED_FUNDING_OR_COI"):
            res_non = resolve_headline_impact(
                {
                    "overall_verdict": "FINDING_CONFIRMED",
                    "plain_summary": f"Deterministic verification flagged {code.lower()} in the record.",
                    "checks": [{"id": "c1", "check_type":"nhst","source_locator":{"verbatim_quote":"Primary score improved"}, "claimed_verdict": code}],
                    "headline_evidence":{"check_id":"c1","primary_claim":"Primary score improved","reason":"The primary comparison changes sign","corrected_result":"negative","reviewed_by":"fixture"},
                }
            )
            self.assertEqual(res_non["status"], "does_not_affect_headline", code)

        # 4. A threshold change alone cannot establish primary impact
        res_dec = resolve_headline_impact(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": "Recomputed test statistic yields p = 0.102 instead of reported p = 0.001.",
                "checks": [{"id": "c1", "claimed_verdict": "DECISION_P_MISMATCH"}],
            }
        )
        self.assertEqual(res_dec["status"], "unclear")

        # 5. Secondary Table 1 / adverse-event typo with sibling clean check -> does_not_affect_headline
        res_sec = resolve_headline_impact(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": "In Table 2, serious adverse events print 19 (13%) where 19/150 is 12.7%.",
                "checks": [
                    {"id": "c1", "claimed_verdict": "CONTINGENCY_MARGIN_IMPOSSIBILITY"},
                    {"id": "c2", "claimed_verdict": "REPRODUCED_CLEAN"},
                ],
            }
        )
        self.assertEqual(res_sec["status"], "does_not_affect_headline")

        # 6. Ambiguous arithmetic error with no primary-outcome statement -> unclear
        res_unc = resolve_headline_impact(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": "An unstated subtotal discrepancy appears in Section 3 without clear impact on efficacy.",
                "checks": [{"id": "c1", "claimed_verdict": "ARITHMETIC_IMPOSSIBILITY"}],
            }
        )
        self.assertEqual(res_unc["status"], "unclear")

        # 7. Clean and superseded audits -> empty status
        self.assertEqual(
            resolve_headline_impact({"overall_verdict": "REPRODUCED_CLEAN", "checks": []})["status"],
            "",
        )
        self.assertEqual(
            resolve_headline_impact(
                {"overall_verdict": "FINDING_CONFIRMED", "checks": [{"id": "c1", "claimed_verdict": "DECISION_P_MISMATCH"}]},
                superseded=True,
            )["status"],
            "",
        )

    def test_render_audit_and_render_site_integration(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "catalog").mkdir()
            (root / "audits").mkdir()
            (root / "docs" / "data").mkdir(parents=True)
            for fname in ("tracks.json", "taxonomy.json"):
                (root / "catalog" / fname).write_text(
                    (ROOT / "catalog" / fname).read_text(encoding="utf-8"),
                    encoding="utf-8",
                )
            (root / "catalog" / "works.json").write_text(json.dumps({"works": []}), encoding="utf-8")

            bundles = [
                (
                    "clin-aff1",
                    "FINDING_CONFIRMED",
                    "DECISION_P_MISMATCH",
                    "Recomputed statistic flips significance of the primary endpoint.",
                    "",
                    "affects_headline",
                    "Primary outcome flips from p = 0.02 to p = 0.09.",
                    False,
                ),
                (
                    "clin-con1",
                    "FINDING_CONFIRMED",
                    "CONTINGENCY_MARGIN_IMPOSSIBILITY",
                    "Table 1 baseline count prints 19 (13%) against n=150.",
                    "The trial's primary mortality endpoint stands unchanged.",
                    "",
                    "",
                    False,
                ),
                (
                    "clin-cln1",
                    "REPRODUCED_CLEAN",
                    "REPRODUCED_CLEAN",
                    "All five checks reproduced cleanly against source data.",
                    "",
                    "",
                    "",
                    False,
                ),
                (
                    "clin-sup1",
                    "FINDING_CONFIRMED",
                    "DECISION_P_MISMATCH",
                    "Superseded finding after author counter-proof.",
                    "",
                    "affects_headline",
                    "",
                    True,
                ),
            ]

            for wid, verdict, code, ps, stands, imp, note, is_sup in bundles:
                ad = root / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                meta = {
                    "title": f"Trial {wid}",
                    "doi": f"10.1000/{wid}",
                    "pmcid": wid.upper(),
                    "journal_name": "Test Journal",
                    "journal_issn": "1234-5678",
                    "subfield": "Medicine",
                    "authors": [{"name": "Alex Doe", "orcid": "0000-0001-0000-0001"}],
                    "institutions": [{"name": "Example University", "ror": "012345678"}],
                }
                proof = {
                    "work_id": wid,
                    "track": "clinical-trials",
                    "overall_verdict": verdict,
                    "plain_summary": ps,
                    "work_meta": meta,
                    "checks": [{"id": "c1", "check_type":"nhst","source_locator":{"verbatim_quote":"Primary score improved"}, "claimed_verdict": code}],
                    "headline_evidence":{"check_id":"c1","primary_claim":"Primary score improved","reason":"The primary comparison changes sign","corrected_result":"negative","reviewed_by":"fixture"},
                }
                if stands:
                    proof["what_still_stands"] = stands
                if imp:
                    proof["headline_finding_impact"] = imp
                if note:
                    proof["headline_finding_note"] = note
                (ad / "proof.json").write_text(json.dumps(proof), encoding="utf-8")
                (ad / "manifest.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "clinical-trials",
                            "overall_verdict": verdict,
                            "published_at_utc": "2026-12-15T00:00:00Z",
                            "work_meta": meta,
                        }
                    ),
                    encoding="utf-8",
                )
                (ad / "source_snapshot.json").write_text(json.dumps({"sources": []}), encoding="utf-8")
                (ad / "report.md").write_text("## Findings\n\nDetailed report text.\n", encoding="utf-8")
                if is_sup:
                    rdir = ad / "rebuttals" / "reb-1"
                    rdir.mkdir(parents=True, exist_ok=True)
                    (rdir / "rebuttal.json").write_text(
                        json.dumps({"rebuttal_id": "reb-1", "rebuttal_type":"counter_proof", "evidence":{"target_check_id":"c1","check_type":"nhst"}, "claimed_outcome": "AUDIT_SUPERSEDED_BY_COUNTERPROOF"}),
                        encoding="utf-8",
                    )
                    (rdir / "rebuttal.md").write_text("Counter-proof verified.\n", encoding="utf-8")

            aff_html = render_audit(root, "clin-aff1").read_text(encoding="utf-8")
            self.assertIn('<div class="verdict-head">', aff_html)
            self.assertIn('class="verdict-subhead is-affects" data-headline-impact="affects_headline"', aff_html)
            self.assertIn("Affects the headline finding", aff_html)
            self.assertIn("Primary outcome flips from p = 0.02 to p = 0.09.", aff_html)

            con_html = render_audit(root, "clin-con1").read_text(encoding="utf-8")
            self.assertIn('class="verdict-subhead is-contained" data-headline-impact="does_not_affect_headline"', con_html)
            self.assertIn("Does not affect the headline finding", con_html)

            cln_html = render_audit(root, "clin-cln1").read_text(encoding="utf-8")
            self.assertNotIn('<p class="verdict-subhead', cln_html)

            sup_html = render_audit(root, "clin-sup1").read_text(encoding="utf-8")
            self.assertNotIn('<p class="verdict-subhead', sup_html)

            render_site(root)
            idx_html = (root / "docs" / "index.html").read_text(encoding="utf-8")
            audits_html = (root / "docs" / "audits" / "index.html").read_text(encoding="utf-8")
            jsonl_lines = [
                json.loads(ln)
                for ln in (root / "docs" / "data" / "audits.jsonl").read_text(encoding="utf-8").splitlines()
                if ln.strip()
            ]
            by_wid = {row["work_id"]: row for row in jsonl_lines}

            self.assertEqual(by_wid["clin-aff1"]["headline_finding_impact"], "affects_headline")
            self.assertEqual(by_wid["clin-con1"]["headline_finding_impact"], "does_not_affect_headline")
            self.assertEqual(by_wid["clin-cln1"]["headline_finding_impact"], "")
            self.assertEqual(by_wid["clin-sup1"]["headline_finding_impact"], "")

            self.assertIn('value="impact:affects_headline"', idx_html)
            self.assertIn('value="impact:does_not_affect_headline"', idx_html)
            self.assertIn('data-headline-impact="affects_headline"', audits_html)
            self.assertIn('<span class="impact-mark is-contained"', audits_html)


if __name__ == "__main__":
    unittest.main()
