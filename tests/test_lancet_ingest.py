#!/usr/bin/env python3
"""Offline unit tests for tools/ingest_lancet.py."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from ingest_lancet import (  # noqa: E402
    build_lancet_catalog_entry,
    classify_lancet_track,
    ingest_lancet,
    is_noise_record,
    screen_jats_xml_for_triage,
)
from verify_queue import verify_queue_additions  # noqa: E402


class TestLancetIngest(unittest.TestCase):
    def test_track_classification_and_noise_filtering(self) -> None:
        self.assertEqual(
            classify_lancet_track(["Journal Article", "Randomized Controlled Trial"], "Drug A in stroke"),
            ("clinical-trials", "clin", "Clinical Trials & Interventional Medicine"),
        )
        self.assertEqual(
            classify_lancet_track(["Journal Article"], "A double-blind placebo-controlled phase 3 study"),
            ("clinical-trials", "clin", "Clinical Trials & Interventional Medicine"),
        )
        self.assertEqual(
            classify_lancet_track(["Journal Article"], "Global burden of cardiovascular diseases 1990-2023"),
            ("nutrition-epi", "nutr", "Global Health & Epidemiology"),
        )
        self.assertTrue(is_noise_record(["Published Erratum"], "Department of Error"))
        self.assertTrue(is_noise_record(["Letter"], "Short clinical letter on vaccine rollout"))
        self.assertFalse(is_noise_record(["Journal Article"], "Global prevalence of diabetes trends"))

    def test_ingest_deduplicates_and_passes_queue_verifier(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            (tmp / "catalog").mkdir()
            (tmp / "catalog" / "tracks.json").write_text(
                (ROOT / "catalog" / "tracks.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            existing_work = {
                "id": "clin-pmc1111111",
                "track": "clinical-trials",
                "stratum": "community_added",
                "score": 80,
                "pmcid": "PMC1111111",
                "doi": "10.1016/s0140-6736(20)00001-1",
                "title": "Existing Lancet Trial",
                "pub_year": 2020,
                "journal_name": "The Lancet",
                "cited_by_count": 50,
            }
            (tmp / "catalog" / "works.json").write_text(
                json.dumps({"schema": "academic-audit-works.v1", "works": [existing_work]}) + "\n",
                encoding="utf-8",
            )

            mock_summaries = [
                # Duplicate by PMCID -> skipped
                {
                    "uid": "101",
                    "title": "Existing Lancet Trial.",
                    "pubdate": "2020 May 1",
                    "pubtype": ["Journal Article", "Randomized Controlled Trial"],
                    "articleids": [
                        {"idtype": "pmc", "value": "PMC1111111"},
                        {"idtype": "doi", "value": "10.1016/s0140-6736(20)00001-1"},
                    ],
                },
                # Erratum noise -> skipped
                {
                    "uid": "102",
                    "title": "Department of Error.",
                    "pubdate": "2022 Jan 1",
                    "pubtype": ["Published Erratum"],
                    "articleids": [
                        {"idtype": "pmc", "value": "PMC2222222"},
                        {"idtype": "doi", "value": "10.1016/s0140-6736(22)00002-2"},
                    ],
                },
                # Valid new RCT -> added as clin-pmc3333333
                {
                    "uid": "103",
                    "title": "Antiviral therapy versus placebo in adults: a randomised trial.",
                    "pubdate": "2023 Jun 10",
                    "pubtype": ["Journal Article", "Randomized Controlled Trial"],
                    "articleids": [
                        {"idtype": "pmc", "value": "PMC3333333"},
                        {"idtype": "doi", "value": "10.1016/s0140-6736(23)00003-3"},
                    ],
                    "authors": [{"name": "Smith J"}, {"name": "Jones K"}],
                },
                # Valid new observational study -> added as nutr-pmc4444444
                {
                    "uid": "104",
                    "title": "Global burden of respiratory infections across 204 countries.",
                    "pubdate": "2024 Mar 5",
                    "pubtype": ["Journal Article"],
                    "articleids": [
                        {"idtype": "pmc", "value": "PMC4444444"},
                        {"idtype": "doi", "value": "10.1016/s0140-6736(24)00004-4"},
                    ],
                    "authors": [{"name": "Doe A"}],
                },
            ]
            mock_oa = {
                "10.1016/s0140-6736(23)00003-3": {
                    "id": "https://openalex.org/W9990001",
                    "title": "Antiviral therapy versus placebo in adults: a randomised trial",
                    "publication_year": 2023,
                    "publication_date": "2023-06-10",
                    "cited_by_count": 320,
                    "is_retracted": False,
                    "authorships": [
                        {
                            "author": {"display_name": "Jane Smith", "orcid": "https://orcid.org/0000-0001-2345-6789"},
                            "author_position": "first",
                            "is_corresponding": True,
                            "institutions": [{"display_name": "University of Oxford", "ror": "https://ror.org/052gg0110"}],
                        }
                    ],
                    "grants": [],
                }
            }

            with (
                patch("ingest_lancet.fetch_pubmed_lancet_pmids", return_value=(4, ["101", "102", "103", "104"])),
                patch("ingest_lancet.fetch_pubmed_summaries", return_value=mock_summaries),
                patch("ingest_lancet.fetch_openalex_by_dois", return_value=mock_oa),
            ):
                summary = ingest_lancet(tmp, dry_run=False)

            self.assertEqual(summary["added_total"], 2)
            self.assertEqual(summary["added_clinical_trials"], 1)
            self.assertEqual(summary["added_nutrition_epi"], 1)
            self.assertEqual(summary["already_in_catalog"], 1)
            self.assertEqual(summary["skipped_noise_or_no_pmc"], 1)

            head_data = json.loads((tmp / "catalog" / "works.json").read_text(encoding="utf-8"))
            base_data = {"schema": "academic-audit-works.v1", "works": [existing_work]}
            ok, errs, added = verify_queue_additions(tmp, base_data, head_data, live_fetch=False)
            self.assertTrue(ok, f"Unexpected errors: {errs}")
            self.assertEqual([w["id"] for w in added], ["clin-pmc3333333", "nutr-pmc4444444"])

            # Verify fallback PubMed metadata still produces valid entry when OpenAlex has no hit
            fallback_entry = build_lancet_catalog_entry(mock_summaries[3], oa_work=None)
            self.assertIsNotNone(fallback_entry)
            assert fallback_entry is not None
            self.assertEqual(fallback_entry["authors"][0]["name"], "Doe A")

    def test_triage_flags_planted_nhst_and_passes_clean_control(self) -> None:
        flagged_xml = (
            b"<article><front><article-meta>"
            b"<title-group><article-title>Planted Trial</article-title></title-group>"
            b"</article-meta></front><body>"
            b"<p>The primary outcome differed significantly, t(28) = 2.80, p = 0.250 between groups.</p>"
            b"</body></article>"
        )
        clean_xml = (
            b"<article><front><article-meta>"
            b"<title-group><article-title>Clean Trial</article-title></title-group>"
            b"</article-meta></front><body>"
            b"<p>The primary outcome differed significantly, t(28) = 2.80, p = 0.009 between groups.</p>"
            b"</body></article>"
        )
        f_res = screen_jats_xml_for_triage(flagged_xml, work_id="clin-pmc9000001", title="Planted Trial")
        c_res = screen_jats_xml_for_triage(clean_xml, work_id="clin-pmc9000002", title="Clean Trial")
        self.assertEqual(f_res["nhst_decision_errors"], 1)
        self.assertTrue(any(r.startswith("nhst_decision_error") for r in f_res["flag_reasons"]))
        self.assertEqual(c_res["nhst_decision_errors"], 0)
        self.assertEqual(c_res["flag_reasons"], [])

    def test_triage_handles_lancet_interpunct_and_ignores_bayesian_ui(self) -> None:
        interpunct_ci_xml = (
            "<article><front><article-meta>"
            "<title-group><article-title>Lancet Ratio Test</article-title></title-group>"
            "</article-meta></front><body>"
            "<p>Risk was elevated (RR 1\u00b702; 95% CI 0\u00b788\u20131\u00b707).</p>"
            "</body></article>"
        ).encode("utf-8")
        bayesian_ui_xml = (
            "<article><front><article-meta>"
            "<title-group><article-title>Lancet GBD UI Control</article-title></title-group>"
            "</article-meta></front><body>"
            "<p>Modelled ratio was RR 1\u00b766 (95% UI 1\u00b733\u20132\u00b708). "
            "Threshold was 1\u00b720 or 1\u00b783 (0\u00b747\u20132\u00b747); ARR 1\u00b78 (0\u00b70 to 3\u00b71).</p>"
            "</body></article>"
        ).encode("utf-8")
        ci_res = screen_jats_xml_for_triage(interpunct_ci_xml, work_id="clin-pmc9000003", title="Lancet Ratio Test")
        ui_res = screen_jats_xml_for_triage(bayesian_ui_xml, work_id="nutr-pmc9000004", title="Lancet GBD UI Control")
        self.assertGreaterEqual(ci_res["ratio_ci_flagged"], 1)
        self.assertTrue(any(r.startswith("log_ratio_ci") for r in ci_res["flag_reasons"]))
        self.assertEqual(ui_res["ratio_ci_flagged"], 0)
        self.assertEqual(ui_res["flag_reasons"], [])


if __name__ == "__main__":
    unittest.main()
