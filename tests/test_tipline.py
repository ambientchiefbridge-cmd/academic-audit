#!/usr/bin/env python3
"""Offline unit tests for the anonymous tipline sync, priority boost, CLI, and static page."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import desk  # noqa: E402
from priority_scorer import score_catalog_works  # noqa: E402
from render_site import render_site  # noqa: E402
from sync_tips import merge_tip_records, sync_tips  # noqa: E402


class TestAnonymousTipline(unittest.TestCase):
    def test_merge_tip_records_monotonic_and_dedup(self) -> None:
        existing = [
            {
                "key": "doi:10.1257/aer.20190001",
                "doi": "10.1257/aer.20190001",
                "title": "Sample Study",
                "tip_count": 2,
                "categories": ["panel_or_historical_record"],
                "locators": ["Table 2"],
                "public_evidence_urls": ["https://www.openicpsr.org/project/1"],
                "first_tipped_utc": "2026-12-01T00:00:00Z",
                "last_tipped_utc": "2026-12-02T00:00:00Z",
            }
        ]
        incoming = [
            {
                "doi": "https://doi.org/10.1257/AER.20190001",
                "tip_count": 4,
                "categories": ["panel_or_historical_record", "raw_data_or_code_mismatch"],
                "locators": ["table 2", "Figure 3B"],
                "public_evidence_urls": ["https://pubpeer.com/publications/abc"],
                "last_tipped_utc": "2026-12-10T12:00:00Z",
            }
        ]
        merged = merge_tip_records(existing, incoming)
        self.assertEqual(len(merged), 1)
        rec = merged[0]
        self.assertEqual(rec["tip_count"], 4)
        self.assertEqual(rec["categories"], ["panel_or_historical_record", "raw_data_or_code_mismatch"])
        self.assertEqual(rec["locators"], ["Table 2", "Figure 3B"])
        self.assertEqual(len(rec["public_evidence_urls"]), 2)
        self.assertEqual(rec["last_tipped_utc"], "2026-12-10T12:00:00Z")

    def test_priority_scorer_tipline_boost_and_sync_tips_cli(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            (tmp_root / "catalog").mkdir(parents=True)
            raw_feed = tmp_root / "feed.json"
            raw_feed.write_text(
                json.dumps(
                    {
                        "items": [
                            {
                                "key": "doi:10.1000/tipped-paper",
                                "doi": "10.1000/tipped-paper",
                                "title": "Tipped Empirical Paper",
                                "tip_count": 3,
                                "categories": ["figure_or_image_duplication", "statistical_or_table_math"],
                                "locators": ["Figure 3B", "Table 1"],
                                "last_tipped_utc": "2026-12-10T12:00:00Z",
                            }
                        ]
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            payload = sync_tips(tmp_root, from_file=raw_feed, local_cache=False)
            self.assertEqual(len(payload["tips"]), 1)
            self.assertTrue((tmp_root / "catalog" / "tips.json").is_file())

            works = [
                {
                    "id": "work-tipped",
                    "track": "psych-behavior",
                    "title": "Tipped Empirical Paper",
                    "doi": "10.1000/tipped-paper",
                    "pmcid": "PMC1111111",
                    "journal_name": "PLoS ONE",
                    "pub_year": 2022,
                    "cited_by_count": 15,
                    "authors": [{"name": "Alice Doe"}],
                },
                {
                    "id": "work-untipped",
                    "track": "psych-behavior",
                    "title": "Untipped Control Paper",
                    "doi": "10.1000/untipped-paper",
                    "pmcid": "PMC2222222",
                    "journal_name": "PLoS ONE",
                    "pub_year": 2022,
                    "cited_by_count": 15,
                    "authors": [{"name": "Bob Roe"}],
                },
            ]
            scored = score_catalog_works(tmp_root, works=works, audits=[], check_local_precheck=False)
            by_id = {x["work_id"]: x for x in scored}
            self.assertEqual(by_id["work-tipped"]["tipline_count"], 3)
            self.assertGreater(by_id["work-tipped"]["tipline_boost"], 9.0)
            self.assertEqual(by_id["work-untipped"]["tipline_boost"], 0.0)
            self.assertGreater(by_id["work-tipped"]["priority_score"], by_id["work-untipped"]["priority_score"])
            self.assertIn("tipline_flagged(3)", by_id["work-tipped"]["associations"]["association_tags"])

            # Smoke test desk.py tips --offline-json
            rc = desk.main(["tips", "--offline-json", str(raw_feed), "--json"])
            self.assertEqual(rc, 0)

    def test_render_site_builds_tipline_page_and_sitemap(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            (tmp_root / "catalog").mkdir(parents=True)
            (tmp_root / "catalog" / "works.json").write_text('{"works":[]}\n', encoding="utf-8")
            (tmp_root / "catalog" / "tracks.json").write_text('{"tracks":[]}\n', encoding="utf-8")
            (tmp_root / "catalog" / "taxonomy.json").write_text(
                (ROOT / "catalog" / "taxonomy.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            (tmp_root / "audits").mkdir(parents=True)
            render_site(tmp_root)

            tip_html = (tmp_root / "docs" / "tipline" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Anonymous Tipline", tip_html)
            self.assertIn("/api/v1/tips", tip_html)
            self.assertIn("Zero accounts, cookies, email fields", tip_html)
            self.assertIn("Tip a paper", tip_html)
            self.assertNotIn('href="../tipline/index.html">Anonymous Tipline</a>', tip_html)

            sitemap = (tmp_root / "docs" / "sitemap.xml").read_text(encoding="utf-8")
            self.assertIn("https://academicaudit.site/tipline/", sitemap)


if __name__ == "__main__":
    unittest.main()
