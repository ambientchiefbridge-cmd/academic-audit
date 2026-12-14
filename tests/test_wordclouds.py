"""Tests for author and institution homepage word clouds and aggregation."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import time
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from render_site import render_site  # noqa: E402
from render_wordclouds import (  # noqa: E402
    WC_HEIGHT,
    WC_WIDTH,
    collect_wordcloud_counts,
    render_site_wordclouds,
    render_wordcloud_png,
)


def _sample_records() -> list[dict]:
    return [
        {
            "work_id": "clin-pmc1001",
            "effective_verdict": "FINDING_CONFIRMED",
            "authors": [
                {"name": "Jane Doe", "orcid": "0000-0001-1111-1111"},
                {"name": "Alex Smith", "orcid": ""},
            ],
            "institutions": [
                {"name": "Stanford University", "ror": "00f54p054"},
                {"name": "School of Medicine", "ror": ""},
                {"name": "and Blood Institute", "ror": ""},
            ],
        },
        {
            "work_id": "clin-pmc1002",
            "effective_verdict": "FINDING_CONFIRMED",
            "authors": [
                # Missing ORCID here, but unambiguous name match to clin-pmc1001
                {"name": "Jane Doe", "orcid": ""},
                {"name": "Sam Lee", "orcid": "0000-0002-2222-2222"},
            ],
            "institutions": [
                # Same institution without ROR + duplicate label inside one paper must count once
                {"name": "Stanford University", "ror": ""},
                {"name": "The Stanford University", "ror": ""},
                {"name": "*Department of Biology, University of Washington, Seattle, WA 98195.", "ror": ""},
            ],
        },
        {
            "work_id": "clin-pmc1003",
            "effective_verdict": "REPRODUCED_CLEAN",
            "authors": [
                {"name": "Jane Doe", "orcid": "0000-0001-1111-1111"},
                {"name": "Clean Only Author", "orcid": "0000-0003-3333-3333"},
            ],
            "institutions": [
                {"name": "Stanford University", "ror": "00f54p054"},
                {"name": "Clean Only College", "ror": ""},
            ],
        },
    ]


class WordCloudTests(unittest.TestCase):
    def test_collect_counts_deduplicates_authors_and_institutions(self) -> None:
        counts = collect_wordcloud_counts(_sample_records())
        auth = counts["authors"]
        inst = counts["institutions"]

        self.assertEqual(auth["finding_papers"], 2)
        a_by_label = {x["label"]: x for x in auth["items"]}
        self.assertIn("Jane Doe", a_by_label)
        self.assertEqual(a_by_label["Jane Doe"]["finding_count"], 2)
        self.assertEqual(a_by_label["Jane Doe"]["audited_count"], 3)
        self.assertNotIn("Clean Only Author", a_by_label)

        self.assertEqual(inst["finding_papers"], 2)
        i_by_label = {x["label"]: x for x in inst["items"]}
        self.assertIn("Stanford University", i_by_label)
        # Double mention in clin-pmc1002 + ROR vs non-ROR should collapse to 2 findings / 3 audited
        self.assertEqual(i_by_label["Stanford University"]["finding_count"], 2)
        self.assertEqual(i_by_label["Stanford University"]["audited_count"], 3)
        # Department wrapper strips down cleanly to parent university
        self.assertIn("University of Washington", i_by_label)
        # Generic bare department, broken fragments, and clean-only institutions excluded
        self.assertNotIn("School of Medicine", i_by_label)
        self.assertNotIn("and Blood Institute", i_by_label)
        self.assertNotIn("Clean Only College", i_by_label)

    def test_render_wordcloud_png_deterministic_fast_and_handles_empty(self) -> None:
        counts = collect_wordcloud_counts(_sample_records())
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            p1 = td_path / "wc1.png"
            p2 = td_path / "wc2.png"
            p_empty = td_path / "empty.png"

            t0 = time.perf_counter()
            meta1 = render_wordcloud_png(counts["authors"]["items"], p1, seed=42)
            elapsed = time.perf_counter() - t0
            meta2 = render_wordcloud_png(counts["authors"]["items"], p2, seed=42)
            meta_empty = render_wordcloud_png([], p_empty, seed=42)

            self.assertLess(elapsed, 2.0)
            self.assertEqual(meta1["placed_count"], 3)
            self.assertEqual(meta1["sha8"], meta2["sha8"])
            self.assertEqual(p1.read_bytes(), p2.read_bytes())

            with Image.open(p1) as im:
                self.assertEqual(im.size, (WC_WIDTH, WC_HEIGHT))
                # Ensure pixels are not all white
                extrema = im.getextrema()
                self.assertTrue(any(lo < 250 for lo, _ in extrema))

            self.assertEqual(meta_empty["placed_count"], 0)
            self.assertTrue(p_empty.is_file())
            with Image.open(p_empty) as im_e:
                self.assertEqual(im_e.size, (WC_WIDTH, WC_HEIGHT))

    def test_render_site_integrates_wordclouds_on_homepage(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "catalog").mkdir()
            (root / "audits").mkdir()
            (root / "docs" / "data").mkdir(parents=True)
            (root / "catalog" / "tracks.json").write_text(
                (ROOT / "catalog" / "tracks.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            (root / "catalog" / "taxonomy.json").write_text(
                (ROOT / "catalog" / "taxonomy.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            (root / "catalog" / "works.json").write_text(
                json.dumps({"works": []}),
                encoding="utf-8",
            )

            stats = render_site(root)
            self.assertEqual(stats["audits"], 0)
            idx_html = (root / "docs" / "index.html").read_text(encoding="utf-8")
            self.assertIn("wordcloud-band", idx_html)
            self.assertIn("assets/wordcloud-authors.png", idx_html)
            self.assertIn("assets/wordcloud-institutions.png", idx_html)
            self.assertTrue((root / "docs" / "assets" / "wordcloud-authors.png").is_file())
            self.assertTrue((root / "docs" / "assets" / "wordcloud-institutions.png").is_file())

            wc_meta = render_site_wordclouds(_sample_records(), root / "docs" / "assets")
            self.assertEqual(wc_meta["authors"]["placed_count"], 3)
            self.assertEqual(wc_meta["institutions"]["placed_count"], 2)


if __name__ == "__main__":
    unittest.main()
