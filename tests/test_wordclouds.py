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

from render_site import _institution_records, render_site  # noqa: E402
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
            "title": "Longitudinal multi-center cohort analysis of metabolic outcomes",
            "effective_verdict": "FINDING_CONFIRMED",
            "headline_finding_impact": "affects_headline",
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
            "title": "Randomized trial of cognitive behavioral sleep therapy",
            "effective_verdict": "FINDING_CONFIRMED",
            "headline_finding_impact": "affects_headline",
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
            "title": "Replication control study of baseline dietary intake",
            "effective_verdict": "REPRODUCED_CLEAN",
            "headline_finding_impact": "",
            "authors": [
                {"name": "Jane Doe", "orcid": "0000-0001-1111-1111"},
                {"name": "Clean Only Author", "orcid": "0000-0003-3333-3333"},
            ],
            "institutions": [
                {"name": "Stanford University", "ror": "00f54p054"},
                {"name": "Clean Only College", "ror": ""},
            ],
        },
        {
            "work_id": "clin-pmc1004",
            "title": "Localized table arithmetic slip with intact primary outcome",
            "effective_verdict": "FINDING_CONFIRMED",
            "headline_finding_impact": "does_not_affect_headline",
            "authors": [
                {"name": "Jane Doe", "orcid": "0000-0001-1111-1111"},
                {"name": "Localized Only Author", "orcid": "0000-0004-4444-4444"},
            ],
            "institutions": [
                {"name": "Stanford University", "ror": "00f54p054"},
                {"name": "Localized Only College", "ror": ""},
            ],
        },
        {
            # Simultaneous co-publication duplicate of clin-pmc1001: must collapse cleanly
            "work_id": "clin-pmc1005",
            "title": "Longitudinal multi-center cohort analysis of metabolic outcomes",
            "effective_verdict": "FINDING_CONFIRMED",
            "headline_finding_impact": "affects_headline",
            "authors": [
                {"name": "Jane Doe", "orcid": "0000-0001-1111-1111"},
                {"name": "Alex Smith", "orcid": ""},
            ],
            "institutions": [
                {"name": "Stanford University", "ror": "00f54p054"},
            ],
        },
    ]


class WordCloudTests(unittest.TestCase):
    def test_name_only_institution_metadata(self) -> None:
        record = {"name": "Example University", "ror": "00f54p054"}
        legacy = {"name": "Sinop University, Sinop, Turkey"}
        self.assertEqual(_institution_records(legacy["name"]), [legacy])
        self.assertEqual(_institution_records([None, "", record, legacy["name"]]), [record, legacy])
        self.assertEqual(_institution_records(None), [])

    def test_collect_counts_deduplicates_authors_and_institutions(self) -> None:
        counts = collect_wordcloud_counts(_sample_records())
        auth = counts["authors"]
        inst = counts["institutions"]

        self.assertEqual(counts["copub_duplicates_collapsed"], 1)
        self.assertEqual(auth["finding_papers"], 2)
        a_by_label = {x["label"]: x for x in auth["items"]}
        self.assertIn("Jane Doe", a_by_label)
        # 2 headline-affected (clin-pmc1001+clin-pmc1005 collapsed, clin-pmc1002), 4 unique audited papers (1001/1005, 1002, 1003, 1004)
        self.assertEqual(a_by_label["Jane Doe"]["finding_count"], 2)
        self.assertEqual(a_by_label["Jane Doe"]["audited_count"], 4)
        self.assertNotIn("Clean Only Author", a_by_label)
        self.assertNotIn("Localized Only Author", a_by_label)

        self.assertEqual(inst["finding_papers"], 2)
        i_by_label = {x["label"]: x for x in inst["items"]}
        self.assertIn("Stanford University", i_by_label)
        # Double mention in clin-pmc1002 + co-pub clin-pmc1005 collapse to 2 headline-affected / 4 unique audited
        self.assertEqual(i_by_label["Stanford University"]["finding_count"], 2)
        self.assertEqual(i_by_label["Stanford University"]["audited_count"], 4)
        # Department wrapper strips down cleanly to parent university
        self.assertIn("University of Washington", i_by_label)
        # Generic bare department, broken fragments, localized-only, and clean-only institutions excluded
        self.assertNotIn("School of Medicine", i_by_label)
        self.assertNotIn("and Blood Institute", i_by_label)
        self.assertNotIn("Clean Only College", i_by_label)
        self.assertNotIn("Localized Only College", i_by_label)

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
            self.assertIn("0000-0001-1111-1111", wc_meta["record_author_keys"]["clin-pmc1001"])
            self.assertIn("0000-0001-1111-1111", wc_meta["record_author_keys"]["clin-pmc1002"])
            self.assertIn("stanford university", wc_meta["record_institution_keys"]["clin-pmc1001"])
            self.assertIn("00f54p054", wc_meta["record_institution_keys"]["clin-pmc1001"])

    def test_wordcloud_and_rollup_links_match_archive_rows(self) -> None:
        import re
        import urllib.parse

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

            fixtures = [
                ("clin-pmc2001", "FINDING_CONFIRMED", "DECISION_P_MISMATCH", "affects_headline", [{"name": "Jane Doe", "orcid": "0000-0001-1111-1111"}], [{"name": "Stanford University", "ror": "00f54p054"}]),
                ("clin-pmc2002", "FINDING_CONFIRMED", "DECISION_P_MISMATCH", "affects_headline", [{"name": "Jane Doe", "orcid": ""}], ["Department of Medicine, Stanford University"]),
                ("clin-pmc2003", "REPRODUCED_CLEAN", "REPRODUCED_CLEAN", "", [{"name": "Jane Doe", "orcid": "0000-0001-1111-1111"}], [{"name": "Stanford University", "ror": "00f54p054"}]),
                ("clin-pmc2004", "FINDING_CONFIRMED", "MINOR_NHST_DRIFT", "does_not_affect_headline", [{"name": "Jane Doe", "orcid": "0000-0001-1111-1111"}], [{"name": "Stanford University", "ror": "00f54p054"}]),
            ]
            for wid, verdict, code, impact, authors, insts in fixtures:
                ad = root / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                meta = {
                    "title": f"Study {wid}",
                    "doi": f"10.1000/{wid}",
                    "pmcid": wid.upper(),
                    "journal_name": "Journal of Testing",
                    "journal_issn": "1234-5678",
                    "subfield": "Medicine",
                    "authors": authors,
                    "institutions": insts,
                }
                proof_obj = {
                    "work_id": wid,
                    "track": "clinical-trials",
                    "overall_verdict": verdict,
                    "work_meta": meta,
                    "checks": [{"id": "c1", "check_type":"nhst","source_locator":{"verbatim_quote":"Primary score improved"}, "claimed_verdict": code}],
                    "headline_evidence":{"check_id":"c1","primary_claim":"Primary score improved","reason":"The primary comparison changes sign","corrected_result":"negative","reviewed_by":"fixture"},
                }
                if impact:
                    proof_obj["headline_finding_impact"] = impact
                (ad / "proof.json").write_text(json.dumps(proof_obj), encoding="utf-8")
                (ad / "manifest.json").write_text(
                    json.dumps({"work_id": wid, "track": "clinical-trials", "overall_verdict": verdict, "published_at_utc": "2026-12-10T00:00:00Z", "work_meta": meta}),
                    encoding="utf-8",
                )

            render_site(root, min_actor_papers=2)
            idx_html = (root / "docs" / "index.html").read_text(encoding="utf-8")
            audits_html = (root / "docs" / "audits" / "index.html").read_text(encoding="utf-8")
            authors_html = (root / "docs" / "authors" / "index.html").read_text(encoding="utf-8")
            insts_html = (root / "docs" / "institutions" / "index.html").read_text(encoding="utf-8")

            self.assertIn('href="audits/index.html?author=0000-0001-1111-1111&label=Jane%20Doe&filter=impact:affects_headline"', idx_html)
            self.assertIn('href="audits/index.html?institution=stanford%20university&label=Stanford%20University&filter=impact:affects_headline"', idx_html)
            self.assertIn('href="../audits/index.html?author=0000-0001-1111-1111&label=Jane%20Doe"', authors_html)
            self.assertIn('href="../audits/index.html?institution=00f54p054&label=Stanford%20University"', insts_html)
            self.assertIn('<div class="entry-authors">Jane Doe</div>', audits_html)
            self.assertIn("all-audit-entity-bar", audits_html)

            # Every top-N link on index.html must match exact affects_headline and total audited row counts in docs/audits/index.html
            row_matches = re.findall(r'<tr\b([^>]*)>', audits_html)
            parsed_rows = []
            for attrs in row_matches:
                m_v = re.search(r'data-verdict="([^"]*)"', attrs)
                m_h = re.search(r'data-headline-impact="([^"]*)"', attrs)
                m_a = re.search(r'data-author-keys="([^"]*)"', attrs)
                m_i = re.search(r'data-inst-keys="([^"]*)"', attrs)
                if m_v:
                    parsed_rows.append((m_v.group(1), m_h.group(1) if m_h else "", m_a.group(1) if m_a else "", m_i.group(1) if m_i else ""))

            link_pat = re.compile(
                r'href="audits/index\.html\?(author|institution)=([^"&]+)&label=[^"&]+&filter=impact:affects_headline">[^<]+</a></td><td class="sum-val is-finding">(\d+)\s*/\s*(\d+)</td>'
            )
            found_links = link_pat.findall(idx_html)
            self.assertEqual(len(found_links), 2)
            for kind, raw_key, exp_find_s, exp_aud_s in found_links:
                key = urllib.parse.unquote(raw_key).lower()
                needle = f"|{key}|"
                matching = [r for r in parsed_rows if needle in (r[2] if kind == "author" else r[3])]
                self.assertEqual(len(matching), int(exp_aud_s))
                self.assertEqual(sum(1 for r in matching if r[0] == "FINDING_CONFIRMED" and r[1] == "affects_headline"), int(exp_find_s))


if __name__ == "__main__":
    unittest.main()
