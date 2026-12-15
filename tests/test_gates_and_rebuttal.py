#!/usr/bin/env python3
"""Unit tests for Gates A, B, and C (verify_audit.py) and [REBUTTAL] verification (verify_rebuttal.py)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from render_audit import render_audit  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256  # noqa: E402
from verify_audit import verify_audit  # noqa: E402
from verify_rebuttal import verify_rebuttal  # noqa: E402


def _make_prose_report(extra_sentence: str = "") -> str:
    filler = (
        "This audit evaluates published summary statistics strictly against canonical JATS XML text using "
        "exact decimal granularity arithmetic and exact analytical distribution functions. All inputs are "
        "anchored verbatim to the published article and no personal intent is inferred from numerical output. "
    ) * 14
    return f"""# Computational audit fixture

## Target Work & Canonical Source Anchors

Canonical XML source anchored via SHA-256 digest. {filler[:450]}

## Audited Claims & Verbatim Quotes

Table 1 states: "Mean score was 3.47 (N = 18) on a 1 to 5 single-item integer scale." {filler[:450]}

## Deterministic Forensic Verification

Running `verify_grim` with `n=18`, `reported_mean=3.47`, `decimals=2`, and `items_per_score=1` returns `ARITHMETIC_IMPOSSIBILITY`. {filler[:450]}

![GRIM counterfactual diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The nearest feasible integer sums for N=18 are 62 (mean 3.4444) and 63 (mean 3.5000). {extra_sentence} {filler[:450]}

## Falsification Checks & Alternative Explanations

Methods section verified single-item integer scoring (L=1) and unweighted responses. {filler[:450]}

## Limitations & Scope of Verdict

This finding documents an arithmetic impossibility under the stated N=18 and L=1 parameters; it does not assert intent. {filler[:450]}

## License & AI-Assistance Disclosure

Audit text and SVG diagrams are dedicated under CC0-1.0. Verification scripts are licensed under Apache-2.0. {filler[:450]}
"""


class TestGatesAndRebuttal(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="aca-gate-test-"))
        shutil.copytree(ROOT / "catalog", self.tmp / "catalog")
        self.work_id = "psych-pmc9999991"
        self.bdir = self.tmp / "audits" / self.work_id
        self.cdir = self.tmp / ".desk" / "cache" / self.work_id
        (self.bdir / "diagrams").mkdir(parents=True, exist_ok=True)
        self.cdir.mkdir(parents=True, exist_ok=True)

        self.xml_bytes = (
            b"<article><body><p>Mean score was 3.47 (N = 18) on a 1 to 5 single-item integer scale.</p>"
            b"<p>Participants answered a single integer item from 1 to 5.</p></body></article>"
        )
        (self.cdir / "fixture.xml").write_bytes(self.xml_bytes)
        xml_sha = hashlib.sha256(self.xml_bytes).hexdigest()

        (self.bdir / "source_snapshot.json").write_text(
            json.dumps(
                {
                    "schema": "academic-audit-snapshot.v1",
                    "work_id": self.work_id,
                    "sources": [{"id": "src1", "kind": "inline_fixture_xml", "local_file": "fixture.xml", "sha256": xml_sha}],
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        (self.bdir / "diagrams" / "mechanism.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="120"><rect width="320" height="120" fill="#fff"/><text x="10" y="60">GRIM delta</text></svg>\n',
            encoding="utf-8",
            newline="\n",
        )
        self._write_proof_and_report()

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _write_proof_and_report(self, proof_overrides: dict | None = None, extra_sentence: str = "") -> None:
        proof = {
            "schema": "academic-audit-proof.v1",
            "work_id": self.work_id,
            "track": "psych-behavior",
            "overall_verdict": "FINDING_CONFIRMED",
            "work_meta": {
                "title": "Synthetic GRIM benchmark fixture",
                "doi": "10.1000/test.grim",
                "pmcid": "PMC9999991",
                "journal_name": "Journal of Benchmark Tests",
                "journal_issn": "1234-5678",
                "subfield": "Psychology",
                "authors": [{"name": "Ada Test", "orcid": "0000-0001-2345-6789"}],
                "editors": [{"name": "Grace Editor", "orcid": "0000-0002-1825-0097", "role": "academic_editor"}],
                "review_timeline": {"turnaround_days": 21},
            },
            "checks": [
                {
                    "id": "chk-grim-1",
                    "check_type": "grim",
                    "claimed_verdict": "ARITHMETIC_IMPOSSIBILITY",
                    "source_locator": {
                        "source_id": "src1",
                        "source_kind": "jats_xml",
                        "xpath": "//body/p",
                        "verbatim_quote": "Mean score was 3.47 (N = 18) on a 1 to 5 single-item integer scale.",
                        "anchored_numbers": ["3.47", "18"],
                    },
                    "params": {
                        "n": 18,
                        "reported_mean": "3.47",
                        "decimals": 2,
                        "items_per_score": 1,
                        "scale_min": 1,
                        "scale_max": 5,
                    },
                    "falsification_checks": {
                        "instrument_items_per_score_verified": True,
                        "items_quote": "Participants answered a single integer item from 1 to 5.",
                        "unweighted_sample_confirmed": True,
                    },
                    "counterfactual_summary": "Closest feasible means for N=18 are 3.4444 (62/18) and 3.5000 (63/18).",
                }
            ],
        }
        if proof_overrides:
            proof.update(proof_overrides)
        (self.bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
        (self.bdir / "report.md").write_text(_make_prose_report(extra_sentence), encoding="utf-8", newline="\n")
        render_audit(self.tmp, self.work_id, model_name="unit-test")
        payload_sha, entries = compute_bundle_payload_sha256(self.bdir)
        mf = {
            "work_id": self.work_id,
            "track": "psych-behavior",
            "overall_verdict": proof["overall_verdict"],
            "payload_sha256": payload_sha,
            "files": {k: {"sha256": v, "bytes": (self.bdir / k).stat().st_size} for k, v in entries.items()},
        }
        (self.bdir / "manifest.json").write_text(json.dumps(mf, indent=2) + "\n", encoding="utf-8", newline="\n")

    def test_valid_bundle_accepted(self) -> None:
        ok, errs, meta = verify_audit(self.tmp, self.work_id, skip_timestamp=True, cache_dir=self.cdir)
        self.assertTrue(ok, errs)
        self.assertEqual(meta["verdict"], "FINDING_CONFIRMED")

    def test_quote_tamper_rejected(self) -> None:
        proof = json.loads((self.bdir / "proof.json").read_text(encoding="utf-8"))
        proof["checks"][0]["source_locator"]["verbatim_quote"] = "Mean score was 3.48 (N = 18) on a 1 to 5 single-item integer scale."
        self._write_proof_and_report(proof)
        ok, errs, _ = verify_audit(self.tmp, self.work_id, skip_timestamp=True, cache_dir=self.cdir)
        self.assertFalse(ok)
        self.assertTrue(any("quote anchor failed" in e for e in errs))

    def test_missing_falsification_rejected(self) -> None:
        proof = json.loads((self.bdir / "proof.json").read_text(encoding="utf-8"))
        proof["checks"][0]["falsification_checks"]["instrument_items_per_score_verified"] = False
        self._write_proof_and_report(proof)
        ok, errs, _ = verify_audit(self.tmp, self.work_id, skip_timestamp=True, cache_dir=self.cdir)
        self.assertFalse(ok)
        self.assertTrue(any("required falsification field" in e for e in errs))

    def test_defamation_intent_language_rejected(self) -> None:
        self._write_proof_and_report(extra_sentence="This proves the authors intentionally fabricated the data and committed fraud.")
        ok, errs, _ = verify_audit(self.tmp, self.work_id, skip_timestamp=True, cache_dir=self.cdir)
        self.assertFalse(ok)
        self.assertTrue(any("intent_" in e for e in errs))

    def test_manifest_tamper_rejected(self) -> None:
        # Modify report.md without updating manifest.json
        (self.bdir / "report.md").write_text(_make_prose_report("Altered post-manifest."), encoding="utf-8", newline="\n")
        ok, errs, _ = verify_audit(self.tmp, self.work_id, skip_timestamp=True, cache_dir=self.cdir)
        self.assertFalse(ok)
        self.assertTrue(any("manifest SHA-256 mismatch" in e for e in errs))

    def test_rebuttal_counterproof_accepted_without_breaking_parent_hash(self) -> None:
        parent_sha_before, _ = compute_bundle_payload_sha256(self.bdir)
        reb_id = "reb-2026-01"
        reb_dir = self.bdir / "rebuttals" / reb_id
        reb_dir.mkdir(parents=True, exist_ok=True)
        rdata = {
            "schema": "academic-audit-rebuttal.v1",
            "work_id": self.work_id,
            "rebuttal_id": reb_id,
            "rebuttal_type": "counter_proof",
            "claimed_outcome": "AUDIT_SUPERSEDED_BY_COUNTERPROOF",
            "evidence": {
                "target_check_id":"chk-grim-1", "correction_basis":"Four-item scale in the codebook",
                "check_type": "grim",
                "params": {"n": 18, "reported_mean": "3.47", "decimals": 2, "items_per_score": 4, "scale_min": 1, "scale_max": 5},
            },
        }
        (reb_dir / "rebuttal.json").write_text(json.dumps(rdata, indent=2) + "\n", encoding="utf-8", newline="\n")
        (reb_dir / "rebuttal.md").write_text(
            ("# Counter-proof clarifying 4-item composite scale\n\n" +
             ("The supplementary codebook confirms that the reported score is an unweighted average of four Likert items (L=4) per participant, giving effective denominator 72 where 250/72 = 3.4722 rounds to 3.47. " * 5) + "\n"),
            encoding="utf-8",
            newline="\n",
        )
        r_sha, r_entries = compute_bundle_payload_sha256(reb_dir)
        (reb_dir / "manifest.json").write_text(
            json.dumps(
                {
                    "work_id": self.work_id,
                    "rebuttal_id": reb_id,
                    "payload_sha256": r_sha,
                    "files": {k: {"sha256": v, "bytes": (reb_dir / k).stat().st_size} for k, v in r_entries.items()},
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
            newline="\n",
        )

        # Parent bundle payload SHA-256 must remain unchanged after adding rebuttals/
        parent_sha_after, _ = compute_bundle_payload_sha256(self.bdir)
        self.assertEqual(parent_sha_before, parent_sha_after)

        ok, errs, meta = verify_rebuttal(self.tmp, self.work_id, reb_id, skip_timestamp=True)
        self.assertTrue(ok, errs)
        self.assertEqual(meta["outcome"], "AUDIT_SUPERSEDED_BY_COUNTERPROOF")

    def test_local_private_file_passes_local_and_fails_live_ci(self) -> None:
        wid = "byop-private-001"
        bdir = self.tmp / "audits" / wid
        cdir = self.tmp / ".desk" / "cache" / wid
        (bdir / "diagrams").mkdir(parents=True, exist_ok=True)
        cdir.mkdir(parents=True, exist_ok=True)
        raw = b"Draft manuscript text. Mean score was 3.47 (N = 18) on a 1 to 5 single-item integer scale.\n"
        (cdir / "draft.txt").write_bytes(raw)
        sha = hashlib.sha256(raw).hexdigest()
        (bdir / "source_snapshot.json").write_text(
            json.dumps(
                {
                    "schema": "academic-audit-snapshot.v1",
                    "work_id": wid,
                    "stratum": "bring_your_own",
                    "local_only": True,
                    "sources": [{"id": "local_source", "kind": "local_private_file", "local_file": "draft.txt", "sha256": sha}],
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        (bdir / "diagrams" / "mechanism.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="80"><rect width="200" height="80" fill="#fff"/></svg>\n',
            encoding="utf-8",
            newline="\n",
        )
        proof = json.loads((self.bdir / "proof.json").read_text(encoding="utf-8"))
        proof["work_id"] = wid
        proof["checks"][0]["source_locator"] = {
            "source_id": "local_source",
            "source_kind": "local_private_file",
            "verbatim_quote": "Mean score was 3.47 (N = 18) on a 1 to 5 single-item integer scale.",
            "anchored_numbers": ["3.47", "18"],
        }
        (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
        (bdir / "report.md").write_text(_make_prose_report(), encoding="utf-8", newline="\n")
        render_audit(self.tmp, wid, model_name="unit-test")
        psha, entries = compute_bundle_payload_sha256(bdir)
        (bdir / "manifest.json").write_text(
            json.dumps(
                {
                    "work_id": wid,
                    "track": "psych-behavior",
                    "overall_verdict": "FINDING_CONFIRMED",
                    "payload_sha256": psha,
                    "files": {k: {"sha256": v, "bytes": (bdir / k).stat().st_size} for k, v in entries.items()},
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        ok_local, errs_local, _ = verify_audit(self.tmp, wid, live_fetch=False, skip_timestamp=True, cache_dir=cdir)
        self.assertTrue(ok_local, errs_local)
        ok_ci, errs_ci, _ = verify_audit(self.tmp, wid, live_fetch=True, skip_timestamp=True, cache_dir=cdir)
        self.assertFalse(ok_ci)
        self.assertTrue(any("local_private_file" in e or "local_only" in e for e in errs_ci))

    def test_authorized_text_rights_and_sources_gate_c(self) -> None:
        wid = "byop-open-001"
        bdir = self.tmp / "audits" / wid
        (bdir / "diagrams").mkdir(parents=True, exist_ok=True)
        (bdir / "sources").mkdir(parents=True, exist_ok=True)
        # Source discusses accounting fraud as subject matter (allowed in sources/ while blocked in report.md)
        src_bytes = b"Study of accounting fraud detection. Mean score was 3.47 (N = 18) on a 1 to 5 single-item integer scale.\n"
        (bdir / "sources" / "manuscript.md").write_bytes(src_bytes)
        src_sha = hashlib.sha256(src_bytes).hexdigest()

        def _write_snap(lic: str) -> None:
            (bdir / "source_snapshot.json").write_text(
                json.dumps(
                    {
                        "schema": "academic-audit-snapshot.v1",
                        "work_id": wid,
                        "stratum": "bring_your_own",
                        "local_only": False,
                        "sources": [
                            {
                                "id": "bundle_source",
                                "kind": "authorized_text",
                                "bundle_file": "sources/manuscript.md",
                                "sha256": src_sha,
                                "rights_basis": "author_own_work",
                                "rights_license": lic,
                                "rights_declaration": "Submitted under CC-BY-4.0 by corresponding author.",
                            }
                        ],
                    },
                    indent=2,
                ) + "\n",
                encoding="utf-8",
                newline="\n",
            )

        _write_snap("CC-BY-4.0")
        (bdir / "diagrams" / "mechanism.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="80"><rect width="200" height="80" fill="#fff"/></svg>\n',
            encoding="utf-8",
            newline="\n",
        )
        proof = json.loads((self.bdir / "proof.json").read_text(encoding="utf-8"))
        proof["work_id"] = wid
        proof["checks"][0]["source_locator"] = {
            "source_id": "bundle_source",
            "source_kind": "authorized_text",
            "verbatim_quote": "Mean score was 3.47 (N = 18) on a 1 to 5 single-item integer scale.",
            "anchored_numbers": ["3.47", "18"],
        }
        (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
        (bdir / "report.md").write_text(_make_prose_report(), encoding="utf-8", newline="\n")
        render_audit(self.tmp, wid, model_name="unit-test")

        def _remake_manifest() -> None:
            psha, entries = compute_bundle_payload_sha256(bdir)
            (bdir / "manifest.json").write_text(
                json.dumps(
                    {
                        "work_id": wid,
                        "track": "psych-behavior",
                        "overall_verdict": "FINDING_CONFIRMED",
                        "payload_sha256": psha,
                        "files": {k: {"sha256": v, "bytes": (bdir / k).stat().st_size} for k, v in entries.items()},
                    },
                    indent=2,
                ) + "\n",
                encoding="utf-8",
                newline="\n",
            )

        _remake_manifest()
        ok, errs, _ = verify_audit(self.tmp, wid, live_fetch=True, skip_timestamp=True)
        self.assertTrue(ok, errs)

        # Unapproved license rejected by Gate A
        _write_snap("all-rights-reserved")
        _remake_manifest()
        ok_bad_lic, errs_bad_lic, _ = verify_audit(self.tmp, wid, live_fetch=True, skip_timestamp=True)
        self.assertFalse(ok_bad_lic)
        self.assertTrue(any("rights_license" in e for e in errs_bad_lic))

        # Confidentiality pattern (SSN) inside sources/ still rejected by Gate C
        _write_snap("CC-BY-4.0")
        bad_src = src_bytes + b"Participant SSN 123-45-6789.\n"
        (bdir / "sources" / "manuscript.md").write_bytes(bad_src)
        src_sha = hashlib.sha256(bad_src).hexdigest()
        _write_snap("CC-BY-4.0")
        _remake_manifest()
        ok_phi, errs_phi, _ = verify_audit(self.tmp, wid, live_fetch=True, skip_timestamp=True)
        self.assertFalse(ok_phi)
        self.assertTrue(any("personal_financial_tax" in e for e in errs_phi))

    def test_plain_summary_validation_and_rendered_callout(self) -> None:
        valid_summary = (
            "The paper reports an average score of 3.47 across 18 people on a 1-to-5 whole-number scale.\n"
            "No 18 whole numbers can average to 3.47 (the closest possible averages are 3.44 and 3.50), so the printed average contains an arithmetic error."
        )
        self._write_proof_and_report({"plain_summary": valid_summary})
        ok, errs, _ = verify_audit(self.tmp, self.work_id, skip_timestamp=True, cache_dir=self.cdir)
        self.assertTrue(ok, errs)
        htext = (self.tmp / "docs" / "audits" / self.work_id / "index.html").read_text(encoding="utf-8")
        self.assertIn('class="plain-summary"', htext)
        self.assertIn("What this finding means", htext)
        self.assertNotIn("License &amp; AI-Assistance Disclosure", htext)
        self.assertNotIn("alleges no personal intent", htext)

        # Reject >5-line plain_summary
        too_many_lines = "\n".join(f"Line {i} explains one detail about the sample average." for i in range(1, 7))
        self._write_proof_and_report({"plain_summary": too_many_lines})
        ok_lines, errs_lines, _ = verify_audit(self.tmp, self.work_id, skip_timestamp=True, cache_dir=self.cdir)
        self.assertFalse(ok_lines)
        self.assertTrue(any("maximum is 5 lines" in e for e in errs_lines))

        # Reject raw taxonomy enum code inside plain_summary
        raw_enum_summary = (
            "This paper failed ARITHMETIC_IMPOSSIBILITY on Table 1 because 18 whole numbers cannot average to 3.47."
        )
        self._write_proof_and_report({"plain_summary": raw_enum_summary})
        ok_enum, errs_enum, _ = verify_audit(self.tmp, self.work_id, skip_timestamp=True, cache_dir=self.cdir)
        self.assertFalse(ok_enum)
        self.assertTrue(any("raw taxonomy code" in e for e in errs_enum))


if __name__ == "__main__":
    unittest.main()
