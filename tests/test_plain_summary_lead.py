#!/usr/bin/env python3
"""Unit and integration tests for jargon-free opening sentences in What this finding means."""
from __future__ import annotations

import html
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from plain_summary import (  # noqa: E402
    LAY_VERDICT_LEADS,
    PLAIN_VERDICT_EXPLANATIONS,
    RAW_ENUM_RE,
    build_lay_lead_sentence,
)
from render_audit import render_audit  # noqa: E402
from render_site import render_site  # noqa: E402

BANNED_JARGON_RE = re.compile(
    r"\b(?:R-squared|RMSEA|OLS|t-statistic|degrees of freedom|p-value|contingency margin)\b",
    re.IGNORECASE,
)


class TestPlainSummaryLead(unittest.TestCase):
    def test_lay_verdict_leads_cover_all_codes_without_jargon(self) -> None:
        tax = json.loads((ROOT / "catalog" / "taxonomy.json").read_text(encoding="utf-8"))
        tax_codes = set((tax.get("verdict_codes") or {}).keys())
        expected_codes = {c for c in (set(PLAIN_VERDICT_EXPLANATIONS) | tax_codes) if c != "REPRODUCED_CLEAN"}
        missing = sorted(expected_codes - set(LAY_VERDICT_LEADS))
        self.assertEqual(missing, [], f"Missing LAY_VERDICT_LEADS entries: {missing}")

        for code, sentence in LAY_VERDICT_LEADS.items():
            self.assertTrue(sentence.strip().endswith("."), code)
            self.assertIsNone(RAW_ENUM_RE.search(sentence), code)
            self.assertIsNone(BANNED_JARGON_RE.search(sentence), f"{code}: {sentence!r}")

    def test_build_lay_lead_sentence_priority_and_exclusions(self) -> None:
        # CLEAN / INCONCLUSIVE / REVIEW_REQUIRED / superseded -> empty string
        self.assertEqual(build_lay_lead_sentence({"overall_verdict": "REPRODUCED_CLEAN", "checks": []}), "")
        self.assertEqual(build_lay_lead_sentence({"overall_verdict": "INCONCLUSIVE", "checks": []}), "")
        self.assertEqual(build_lay_lead_sentence({"overall_verdict": "REVIEW_REQUIRED", "checks": []}), "")
        self.assertEqual(
            build_lay_lead_sentence(
                {
                    "overall_verdict": "FINDING_CONFIRMED",
                    "checks": [{"claimed_verdict": "DECISION_P_MISMATCH"}],
                },
                superseded=True,
            ),
            "",
        )

        # Correlation mismatch lead
        corr_lead = build_lay_lead_sentence(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "checks": [
                    {"claimed_verdict": "REPRODUCED_CLEAN"},
                    {"claimed_verdict": "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY"},
                ],
            }
        )
        self.assertEqual(
            corr_lead,
            "Two tables in this paper contradict each other, so the reported results cannot come from the paper's own summary numbers.",
        )

        # Higher-severity DECISION_P_MISMATCH wins over MINOR_NHST_DRIFT regardless of order
        mixed_lead = build_lay_lead_sentence(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "checks": [
                    {"claimed_verdict": "MINOR_NHST_DRIFT"},
                    {"claimed_verdict": "DECISION_P_MISMATCH"},
                ],
            }
        )
        self.assertEqual(mixed_lead, LAY_VERDICT_LEADS["DECISION_P_MISMATCH"])

    def test_render_audit_and_render_site_emit_lay_lead_without_duplication(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cat_dir = root / "catalog"
            cat_dir.mkdir(parents=True, exist_ok=True)
            (cat_dir / "works.json").write_text(json.dumps({"works": []}), encoding="utf-8")
            (cat_dir / "tracks.json").write_text(
                json.dumps({"tracks": [{"id": "education-policy", "name": "Education Policy"}]}),
                encoding="utf-8",
            )

            expected_corr_lead = LAY_VERDICT_LEADS["CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY"]
            bundles = [
                (
                    "educ-find1",
                    "FINDING_CONFIRMED",
                    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY",
                    "The check compared printed correlations in Table 2 with regressions in Table 3.",
                ),
                (
                    "educ-dedup1",
                    "FINDING_CONFIRMED",
                    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY",
                    f"{expected_corr_lead}\nTable 2 and Table 3 disagree on the predictor estimates.",
                ),
                (
                    "educ-clean1",
                    "REPRODUCED_CLEAN",
                    "REPRODUCED_CLEAN",
                    "All five checks reproduced cleanly.",
                ),
            ]
            for wid, verdict, code, ps in bundles:
                ad = root / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                meta = {
                    "title": f"Study {wid}",
                    "doi": f"10.1000/{wid}",
                    "pmcid": wid.upper(),
                    "journal_name": "Journal of Education",
                    "journal_issn": "1234-5678",
                    "subfield": "Education",
                    "stratum": "stratified_random",
                    "authors": [{"name": "Jane Doe", "orcid": "0000-0002-0000-0001"}],
                    "institutions": [{"name": "Test University", "ror": "012345678"}],
                }
                (ad / "proof.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "education-policy",
                            "overall_verdict": verdict,
                            "plain_summary": ps,
                            "work_meta": meta,
                            "checks": [{"id": "c1", "claimed_verdict": code}],
                        }
                    ),
                    encoding="utf-8",
                )
                (ad / "manifest.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "education-policy",
                            "overall_verdict": verdict,
                            "published_at_utc": "2026-12-15T00:00:00Z",
                            "work_meta": meta,
                        }
                    ),
                    encoding="utf-8",
                )
                (ad / "source_snapshot.json").write_text(json.dumps({"sources": []}), encoding="utf-8")
                (ad / "report.md").write_text("## Findings\n\nDetailed report text.\n", encoding="utf-8")

            escaped_lead = html.escape(expected_corr_lead)
            find_html = render_audit(root, "educ-find1").read_text(encoding="utf-8")
            self.assertIn(f'<p class="plain-summary-lead">{escaped_lead}</p>', find_html)
            self.assertIn("<p>The check compared printed correlations in Table 2 with regressions in Table 3.</p>", find_html)

            dedup_html = render_audit(root, "educ-dedup1").read_text(encoding="utf-8")
            self.assertEqual(dedup_html.count(f'<p class="plain-summary-lead">{escaped_lead}</p>'), 1)
            self.assertNotIn(f"<p>{escaped_lead}</p>", dedup_html)

            clean_html = render_audit(root, "educ-clean1").read_text(encoding="utf-8")
            self.assertNotIn('<p class="plain-summary-lead">', clean_html)

            render_site(root)
            audits_html = (root / "docs" / "audits" / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'<p class="entry-summary-lead">{escaped_lead}</p>', audits_html)

            jsonl_rows = {
                row["work_id"]: row
                for row in (
                    json.loads(ln)
                    for ln in (root / "docs" / "data" / "audits.jsonl").read_text(encoding="utf-8").splitlines()
                    if ln.strip()
                )
            }
            self.assertEqual(jsonl_rows["educ-find1"]["lay_summary_lead"], expected_corr_lead)
            self.assertEqual(jsonl_rows["educ-clean1"]["lay_summary_lead"], "")


if __name__ == "__main__":
    unittest.main()
