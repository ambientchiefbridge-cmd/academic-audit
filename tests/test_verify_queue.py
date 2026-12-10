#!/usr/bin/env python3
"""Unit tests for tools/verify_queue.py append-only queue validation gate."""
from __future__ import annotations

import copy
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from verify_queue import verify_queue_additions  # noqa: E402


def _base_catalog() -> dict:
    return {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": "2026-12-09T00:00:00Z",
        "works": [
            {
                "id": "clin-pmc1000001",
                "track": "clinical-trials",
                "stratum": "stratified_random",
                "score": 90,
                "pmcid": "PMC1000001",
                "doi": "10.1000/base.1",
                "title": "Existing randomized trial baseline entry",
                "pub_year": 2022,
                "journal_name": "Open Clinical Journal",
            }
        ],
    }


class TestVerifyQueue(unittest.TestCase):
    def test_valid_pmcid_and_pdf_additions_pass(self) -> None:
        base = _base_catalog()
        head = copy.deepcopy(base)
        head["works"].extend(
            [
                {
                    "id": "clin-pmc2000002",
                    "track": "clinical-trials",
                    "stratum": "community_added",
                    "score": 85,
                    "pmcid": "PMC2000002",
                    "doi": "10.1000/new.2",
                    "title": "Newly added open-access clinical trial",
                    "pub_year": 2024,
                    "journal_name": "PLOS Medicine",
                },
                {
                    "id": "lawr-smith-2011-a1b2c3",
                    "track": "law-reviews",
                    "stratum": "community_added",
                    "score": 80,
                    "pmcid": "",
                    "doi": "",
                    "title": "Historical statutory interpretation analysis",
                    "pub_year": 2011,
                    "journal_name": "Yale Law Journal",
                    "oa_pdf_url": "https://web.archive.org/web/20240101000000id_/https://example.edu/article.pdf",
                },
            ]
        )
        ok, errs, added = verify_queue_additions(ROOT, base, head, live_fetch=False)
        self.assertTrue(ok, f"Unexpected errors: {errs}")
        self.assertEqual(len(added), 2)

    def test_rejects_modifying_or_deleting_existing_work(self) -> None:
        base = _base_catalog()
        head_mod = copy.deepcopy(base)
        head_mod["works"][0]["score"] = 95
        head_mod["works"].append(
            {
                "id": "clin-pmc2000003",
                "track": "clinical-trials",
                "stratum": "community_added",
                "score": 85,
                "pmcid": "PMC2000003",
                "title": "Valid paper alongside tamper",
                "journal_name": "Open Journal",
            }
        )
        ok, errs, _ = verify_queue_additions(ROOT, base, head_mod, live_fetch=False)
        self.assertFalse(ok)
        self.assertTrue(any("existing work modified" in e for e in errs))

        head_del = copy.deepcopy(base)
        head_del["works"] = [
            {
                "id": "clin-pmc2000003",
                "track": "clinical-trials",
                "stratum": "community_added",
                "score": 85,
                "pmcid": "PMC2000003",
                "title": "Valid paper replacing deleted base",
                "journal_name": "Open Journal",
            }
        ]
        ok2, errs2, _ = verify_queue_additions(ROOT, base, head_del, live_fetch=False)
        self.assertFalse(ok2)
        self.assertTrue(any("existing work deleted" in e for e in errs2))

    def test_rejects_bad_stratum_score_duplicates_ssrf_year_and_phi(self) -> None:
        base = _base_catalog()

        # Stratified random smuggling + out-of-range score
        head1 = copy.deepcopy(base)
        head1["works"].append(
            {
                "id": "clin-pmc2000004",
                "track": "clinical-trials",
                "stratum": "stratified_random",
                "score": 999,
                "pmcid": "PMC2000004",
                "title": "Smuggled random stratum paper",
                "journal_name": "Journal",
            }
        )
        ok1, errs1, _ = verify_queue_additions(ROOT, base, head1, live_fetch=False)
        self.assertFalse(ok1)
        self.assertTrue(any("community_added" in e for e in errs1))
        self.assertTrue(any("score must be an integer between 50 and 95" in e for e in errs1))

        # Duplicate PMCID and DOI
        head2 = copy.deepcopy(base)
        head2["works"].append(
            {
                "id": "clin-pmc9999999",
                "track": "clinical-trials",
                "stratum": "community_added",
                "score": 85,
                "pmcid": "PMC1000001",
                "doi": "https://doi.org/10.1000/BASE.1",
                "title": "Duplicate identifiers entry",
                "journal_name": "Journal",
            }
        )
        ok2, errs2, _ = verify_queue_additions(ROOT, base, head2, live_fetch=False)
        self.assertFalse(ok2)
        self.assertTrue(any("duplicate pmcid" in e for e in errs2))
        self.assertTrue(any("duplicate doi" in e for e in errs2))

        # SSRF localhost / IP literal PDF URL + law-reviews pub_year > 2015 + PHI
        head3 = copy.deepcopy(base)
        head3["works"].append(
            {
                "id": "lawr-recent-2024-aa11bb",
                "track": "law-reviews",
                "stratum": "community_added",
                "score": 85,
                "pmcid": "",
                "title": "Recent law review mentioning Patient Name: Jane Doe",
                "pub_year": 2024,
                "journal_name": "Modern Law Review",
                "oa_pdf_url": "https://127.0.0.1/internal.pdf",
            }
        )
        ok3, errs3, _ = verify_queue_additions(ROOT, base, head3, live_fetch=False)
        self.assertFalse(ok3)
        self.assertTrue(any("1850 and 2015" in e for e in errs3))
        self.assertTrue(any("confidentiality/safety scan" in e for e in errs3))
        self.assertTrue(any("public https:// URL" in e for e in errs3))

    def test_humanities_track_year_bounds_and_prefix(self) -> None:
        base = _base_catalog()
        head_ok = copy.deepcopy(base)
        head_ok["works"].append(
            {
                "id": "huma-hartman-2008-a1b2c3",
                "track": "humanities",
                "stratum": "community_added",
                "score": 90,
                "pmcid": "",
                "doi": "10.1215/07990537-2008-004",
                "title": "Venus in Two Acts",
                "pub_year": 2008,
                "journal_name": "Small Axe",
                "oa_pdf_url": "https://example.org/venus.pdf",
            }
        )
        ok, errs, added = verify_queue_additions(ROOT, base, head_ok, live_fetch=False)
        self.assertTrue(ok, errs)
        self.assertEqual(len(added), 1)

        head_bad = copy.deepcopy(base)
        head_bad["works"].append(
            {
                "id": "huma-post2022-2023-ff00aa",
                "track": "humanities",
                "stratum": "community_added",
                "score": 85,
                "pmcid": "",
                "title": "Post-2022 humanities essay exceeding cutoff",
                "pub_year": 2023,
                "journal_name": "Critical Inquiry",
                "oa_pdf_url": "https://example.org/post2022.pdf",
            }
        )
        ok_bad, errs_bad, _ = verify_queue_additions(ROOT, base, head_bad, live_fetch=False)
        self.assertFalse(ok_bad)
        self.assertTrue(any("2000 and 2022" in e for e in errs_bad))


if __name__ == "__main__":
    unittest.main()
