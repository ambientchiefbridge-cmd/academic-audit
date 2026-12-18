#!/usr/bin/env python3
"""Unit tests for Wilson 95% CI rollups, factual ORCID author and JATS editor tables, and render_site."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from render_site import render_site, wilson_ci  # noqa: E402


class TestSiteAndActorRollups(unittest.TestCase):
    def test_wilson_ci_bounds(self) -> None:
        lo, hi = wilson_ci(0, 10)
        self.assertEqual(lo, 0.0)
        self.assertGreater(hi, 0.20)
        self.assertLess(hi, 0.35)

        lo2, hi2 = wilson_ci(5, 10)
        self.assertAlmostEqual((lo2 + hi2) / 2.0, 0.5, places=2)

    def test_factual_author_and_editor_rollups_thresholding(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-site-test-"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            (tmp / "catalog" / "works.json").write_text(json.dumps({"works": []}) + "\n", encoding="utf-8", newline="\n")

            # Create 6 audited papers sharing one ORCID author and one JATS editor (exceeds threshold N>=5)
            # plus 1 paper for a second ORCID author (below threshold N=1 -> exported in CSV, omitted from public HTML)
            for idx in range(6):
                wid = f"clin-pmc10000{idx}"
                ad = tmp / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                verdict = "FINDING_CONFIRMED" if idx < 2 else "REPRODUCED_CLEAN"
                code = "DECISION_P_MISMATCH" if idx < 2 else "REPRODUCED_CLEAN"
                authors = [{"name": "Jane Researcher", "orcid": "0000-0001-1111-1111"}]
                if idx == 0:
                    authors.append({"name": "Solo Coauthor", "orcid": "0000-0002-2222-2222"})
                work_meta = {
                    "title": f"Trial paper {idx}",
                    "doi": f"10.1000/trial.{idx}",
                    "pmcid": f"PMC10000{idx}",
                    "journal_name": "Open Clinical Journal",
                    "journal_issn": "2044-6055",
                    "subfield": "Clinical Medicine",
                    "authors": authors,
                    "institutions": [{"name": "Example Medical Center", "ror": "012345678"}],
                    "editors": [{"name": "Alex Handling", "orcid": "0000-0003-3333-3333", "role": "academic_editor"}],
                    "review_timeline": {"turnaround_days": 30 + idx},
                }
                (ad / "proof.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "clinical-trials",
                            "overall_verdict": verdict,
                            "work_meta": work_meta,
                            "checks": [{"id": "c1", "claimed_verdict": code}],
                        }
                    ) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
                (ad / "manifest.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "clinical-trials",
                            "overall_verdict": verdict,
                            "published_at_utc": f"2026-12-0{idx + 1}T00:00:00Z",
                            "work_meta": work_meta,
                        }
                    ) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )

            stats = render_site(tmp, min_actor_papers=5)
            self.assertEqual(stats["audits"], 6)
            self.assertEqual(stats["findings"], 2)
            self.assertEqual(stats["clean"], 4)
            self.assertEqual(stats["authors_tracked"], 2)
            self.assertEqual(stats["editors_tracked"], 1)

            # Full CSV exports both authors; HTML table shows only N>=5 author
            with (tmp / "docs" / "data" / "by_author_orcid.csv").open("r", encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(len(rows), 2)
            by_key = {r["key"]: r for r in rows}
            self.assertEqual(by_key["0000-0001-1111-1111"]["audited_papers"], "6")
            self.assertEqual(by_key["0000-0001-1111-1111"]["confirmed_finding_papers"], "2")
            self.assertEqual(by_key["0000-0001-1111-1111"]["meets_display_threshold"], "True")
            self.assertEqual(by_key["0000-0002-2222-2222"]["meets_display_threshold"], "False")

            authors_html = (tmp / "docs" / "authors" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Jane Researcher", authors_html)
            self.assertNotIn("Solo Coauthor", authors_html)

            editors_html = (tmp / "docs" / "editors" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Alex Handling", editors_html)
            self.assertIn("32.5", editors_html)  # median of 30..35

            home_html = (tmp / "docs" / "index.html").read_text(encoding="utf-8")
            self.assertIn('class="entry-summary"', home_html)
            audits_jsonl_lines = [
                json.loads(ln)
                for ln in (tmp / "docs" / "data" / "audits.jsonl").read_text(encoding="utf-8").splitlines()
                if ln.strip()
            ]
            self.assertEqual(len(audits_jsonl_lines), 6)
            self.assertTrue(all(str(rec.get("plain_summary") or "").strip() for rec in audits_jsonl_lines))

            audit_card = tmp / "docs" / "assets" / "audits" / "clin-pmc100000.png"
            self.assertTrue(audit_card.is_file())
            with Image.open(audit_card) as im:
                self.assertEqual(im.size, (1200, 630))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_law_review_roster_csv_and_filterable_html(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-roster-test-"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            (tmp / "catalog" / "law_review_authors.json").write_text(
                json.dumps(
                    {
                        "schema": "academic-audit-law-review-authors.v1",
                        "cutoff_max_pub_year": 2015,
                        "authors": [
                            {
                                "author_id": "judge-alpha",
                                "name": "Alice Judge",
                                "role": "sitting_judge",
                                "current_position": "Circuit Judge, US Court of Appeals",
                                "institution": "US Court of Appeals",
                                "political_affiliation": "Republican",
                                "affiliation_basis": "Appointed by Republican President (FJC record)",
                            },
                            {
                                "author_id": "sen-beta",
                                "name": "Bob Senator",
                                "role": "politician",
                                "current_position": "US Senator",
                                "institution": "United States Senate",
                                "political_affiliation": "Democratic",
                                "affiliation_basis": "Elected US Senator, Democratic Party",
                            },
                        ],
                    }
                ) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            (tmp / "catalog" / "works.json").write_text(
                json.dumps(
                    {
                        "works": [
                            {
                                "id": "lawr-judge-2009-abc123",
                                "track": "law-reviews",
                                "roster_author_id": "judge-alpha",
                                "roster_author_name": "Alice Judge",
                                "author_role": "sitting_judge",
                                "political_affiliation": "Republican",
                                "pub_year": 2009,
                                "journal_name": "Minnesota Law Review",
                                "title": "Historical Separation Analysis",
                                "oa_pdf_url": "https://web.archive.org/web/20240101000000id_/https://example.edu/paper.pdf",
                            }
                        ]
                    }
                ) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            render_site(tmp, min_actor_papers=5)
            csv_path = tmp / "docs" / "data" / "law_review_authors.csv"
            self.assertTrue(csv_path.is_file())
            with csv_path.open("r", encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(len(rows), 2)
            by_id = {r["author_id"]: r for r in rows}
            self.assertEqual(by_id["judge-alpha"]["cataloged_pre2016_articles"], "1")
            self.assertEqual(by_id["judge-alpha"]["pdf_verified_articles"], "1")

            roster_html = (tmp / "docs" / "roster" / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="filter-affiliation"', roster_html)
            self.assertIn('id="filter-role"', roster_html)
            self.assertIn("Appointed by Republican President (FJC record)", roster_html)
            self.assertIn("Historical Separation Analysis", roster_html)

            # Verify /help/, /donate/, /contributors/, and mirrored join.txt/llms.txt
            (tmp / "join.txt").write_text("Join runbook\n", encoding="utf-8", newline="\n")
            (tmp / "llms.txt").write_text("# LLMs\n", encoding="utf-8", newline="\n")
            render_site(tmp, min_actor_papers=5)
            index_html = (tmp / "docs" / "index.html").read_text(encoding="utf-8")
            self.assertIn('class="cta-mega"', index_html)
            self.assertNotIn("Open archive of machine-verified research audits", index_html)
            self.assertIn("Search published papers", index_html)
            self.assertIn("plagiarism", index_html)
            self.assertIn("rebuttal", index_html)
            self.assertIn('id="network-home-heading"', index_html)
            self.assertIn('id="home-network-canvas"', index_html)
            self.assertIn('id="home-network-graph-data"', index_html)
            self.assertIn('class="dual-ledger"', index_html)
            self.assertIn('id="completed-audits"', index_html)
            self.assertIn('id="audits-table"', index_html)
            self.assertIn('id="priority-queue"', index_html)
            self.assertIn('id="home-queue-table"', index_html)
            self.assertIn("Read the contributor guide", index_html)
            self.assertIn('href="assets/academic.css"', index_html)
            self.assertIn('href="../assets/academic.css"', roster_html)
            self.assertIn("add those open-access papers to the repo queue", index_html)
            self.assertIn('<link rel="canonical" href="https://academicaudit.site/">', index_html)
            self.assertIn('"@type": "Dataset"', index_html)
            self.assertIn('content="summary_large_image"', index_html)
            self.assertIn("<h1>Machine-Verified Audits of Academia</h1>", index_html)
            self.assertIn("https://academicaudit.site/assets/og-main.png?v=3", index_html)
            self.assertIn("O0G82C50DL", index_html)
            self.assertIn("Widget_2.js", index_html)
            cta_svg = tmp / "docs" / "assets" / "help-cta.svg"
            self.assertTrue(cta_svg.is_file())
            self.assertIn("Click here to help with spare agent usage", cta_svg.read_text(encoding="utf-8"))
            self.assertTrue((tmp / "docs" / "robots.txt").is_file())
            sitemap_xml = (tmp / "docs" / "sitemap.xml").read_text(encoding="utf-8")
            self.assertIn("<lastmod>", sitemap_xml)
            self.assertIn("https://academicaudit.site/network/", sitemap_xml)
            self.assertIn('<link rel="canonical" href="https://academicaudit.site/roster/">', roster_html)
            for cname in ("og-main.png", "og-help.png", "og-donate.png", "og-network.png"):
                cpath = tmp / "docs" / "assets" / cname
                self.assertTrue(cpath.is_file(), f"Missing {cname}")
                with Image.open(cpath) as im:
                    self.assertEqual(im.size, (1200, 630))
            network_html = (tmp / "docs" / "network" / "index.html").read_text(encoding="utf-8")
            self.assertIn('<link rel="canonical" href="https://academicaudit.site/network/">', network_html)
            self.assertIn('id="full-network-canvas"', network_html)
            self.assertIn('id="network-graph-data"', network_html)
            self.assertIn("https://academicaudit.site/assets/og-network.png?v=3", network_html)
            net_json_path = tmp / "docs" / "data" / "network_graph.json"
            net_csv_path = tmp / "docs" / "data" / "network_clusters.csv"
            self.assertTrue(net_json_path.is_file())
            self.assertTrue(net_csv_path.is_file())
            net_payload = json.loads(net_json_path.read_text(encoding="utf-8"))
            self.assertEqual(net_payload["schema"], "academic-audit-network-graph.v2")
            self.assertIn("regions", net_payload)
            help_html = (tmp / "docs" / "help" / "index.html").read_text(encoding="utf-8")
            donate_html = (tmp / "docs" / "donate" / "index.html").read_text(encoding="utf-8")
            contrib_html = (tmp / "docs" / "contributors" / "index.html").read_text(encoding="utf-8")
            self.assertIn("https://academicaudit.site/help/", help_html)
            self.assertIn('<link rel="canonical" href="https://academicaudit.site/help/">', help_html)
            self.assertIn('content="summary_large_image"', help_html)
            self.assertIn("https://academicaudit.site/assets/og-help.png?v=3", help_html)
            self.assertIn("Run any paper you want (if you have the rights)", help_html)
            self.assertIn("add those open-access papers to the repo queue", help_html)
            self.assertIn("desk.py enqueue", help_html)
            self.assertIn("submit-queue", help_html)
            self.assertIn('id="agent-bootstrap"', help_html)
            self.assertIn("--local-only", help_html)
            self.assertIn("Support Academic Audit", donate_html)
            self.assertIn("O0G82C50DL", donate_html)
            self.assertIn("Widget_2.js", donate_html)
            self.assertIn("Contributors and agent models", contrib_html)
            self.assertTrue((tmp / "docs" / "join.txt").is_file())
            self.assertTrue((tmp / "docs" / "llms.txt").is_file())
            self.assertTrue((tmp / "docs" / "data" / "by_contributor.csv").is_file())
            self.assertTrue((tmp / "docs" / "data" / "by_model.csv").is_file())
            about_html = (tmp / "docs" / "about" / "index.html").read_text(encoding="utf-8")
            self.assertIn("About Academic Audit", about_html)
            self.assertIn("CC0-1.0", about_html)
            self.assertIn("Apache-2.0", about_html)
            self.assertIn("Checkout leases and duplicate prevention", about_html)
            self.assertIn("https://academicaudit.site/about/", sitemap_xml)
            index_html = (tmp / "docs" / "index.html").read_text(encoding="utf-8")
            queue_html = (tmp / "docs" / "queue" / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="live-checkouts-banner"', index_html)
            self.assertIn('id="live-checkouts-banner"', queue_html)
            self.assertIn("window.__ACA_CHECKOUTS", index_html)
            self.assertIn("window.__ACA_CHECKOUTS", queue_html)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_next_random_skips_metadata_only_and_honors_exclude_track(self) -> None:
        import desk
        from unittest.mock import patch

        tmp = Path(tempfile.mkdtemp(prefix="audit_rand_test_"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            (tmp / "audits").mkdir(parents=True, exist_ok=True)
            works = [
                {"id": "stub-no-ft", "track": "law-reviews", "score": 100, "title": "Metadata Stub Only"},
                {"id": "lawr-pdf-ok", "track": "law-reviews", "score": 99, "title": "Law Review PDF", "oa_pdf_url": "https://example.org/a.pdf"},
                {"id": "psyc-pmc111", "track": "psych-behavior", "score": 50, "title": "Psych Paper", "pmcid": "PMC111"},
            ]
            (tmp / "catalog" / "works.json").write_text(json.dumps({"works": works}) + "\n", encoding="utf-8", newline="\n")

            def fake_fetch_jats(pmcid: str, cache_dir: Path, **_: object) -> tuple[bytes, Path, str, str]:
                xml = b"<article><body><p>Sample text</p></body></article>"
                p = cache_dir / f"{pmcid}_fullText.xml"
                p.write_bytes(xml)
                return xml, p, "abc123", f"https://example.org/{pmcid}.xml"

            with patch.object(desk, "ROOT", tmp), patch.object(desk, "STATE_DIR", tmp / ".desk"), patch.object(
                desk, "fetch_jats_xml", side_effect=fake_fetch_jats
            ):
                rc = desk.main(["next", "--random", "--exclude-track", "law-reviews", "--local-only", "--model", "test"])
                self.assertEqual(rc, 0)
                self.assertTrue((tmp / "audits" / "psyc-pmc111" / "source_snapshot.json").is_file())
                self.assertFalse((tmp / "audits" / "stub-no-ft").exists())
                self.assertFalse((tmp / "audits" / "lawr-pdf-ok").exists())
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_homepage_caps_both_columns_at_25_and_renders_full_audits_page(self) -> None:
        import re

        tmp = Path(tempfile.mkdtemp(prefix="aca-homecap-test-"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            open_works = [
                {
                    "id": f"clin-open-{i:03d}",
                    "track": "clinical-trials",
                    "title": f"Open randomized trial {i}",
                    "journal_name": "Open Clinical Journal",
                    "pub_year": 2024,
                    "cited_by_count": 50 + i,
                    "pmcid": f"PMC900{i:03d}",
                    "score": 80,
                }
                for i in range(30)
            ]
            (tmp / "catalog" / "works.json").write_text(
                json.dumps({"works": open_works}) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            for idx in range(30):
                wid = f"clin-done-{idx:03d}"
                ad = tmp / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                if idx % 6 == 0:
                    verdict, code = "FINDING_CONFIRMED", "UNDISCLOSED_FUNDING_OR_COI"
                elif idx % 6 == 2:
                    verdict, code = "FINDING_CONFIRMED", "REGISTERED_ENDPOINT_DIVERGENCE"
                elif idx % 2 == 0:
                    verdict, code = "FINDING_CONFIRMED", "DECISION_P_MISMATCH"
                else:
                    verdict, code = "REPRODUCED_CLEAN", "REPRODUCED_CLEAN"
                work_meta = {
                    "title": f"Completed audit paper {idx}",
                    "doi": f"10.1000/done.{idx}",
                    "pmcid": f"PMC800{idx:03d}",
                    "journal_name": "Open Clinical Journal",
                    "pub_year": 2024,
                    "subfield": "Clinical Medicine",
                    "authors": [{"name": "Jane Researcher", "orcid": "0000-0001-1111-1111"}],
                    "institutions": [{"name": "Example Medical Center", "ror": "012345678"}],
                    "editors": [],
                }
                (ad / "proof.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "clinical-trials",
                            "overall_verdict": verdict,
                            "work_meta": work_meta,
                            "checks": [{"id": "c1", "claimed_verdict": code}],
                        }
                    )
                    + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
                (ad / "manifest.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "clinical-trials",
                            "overall_verdict": verdict,
                            "published_at_utc": f"2026-12-01T00:{idx:02d}:00Z",
                            "work_meta": work_meta,
                        }
                    )
                    + "\n",
                    encoding="utf-8",
                    newline="\n",
                )

            render_site(tmp, min_actor_papers=5)
            home_html = (tmp / "docs" / "index.html").read_text(encoding="utf-8")
            audits_page = (tmp / "docs" / "audits" / "index.html").read_text(encoding="utf-8")
            methods_page = (tmp / "docs" / "methods" / "index.html").read_text(encoding="utf-8")

            m_left = re.search(r'<table id="audits-table"[^>]*>.*?<tbody>(.*?)</tbody>', home_html, re.S)
            m_right = re.search(r'<table id="home-queue-table"[^>]*>.*?<tbody>(.*?)</tbody>', home_html, re.S)
            m_all = re.search(r'<table id="all-audits-table"[^>]*>.*?<tbody>(.*?)</tbody>', audits_page, re.S)
            self.assertIsNotNone(m_left)
            self.assertIsNotNone(m_right)
            self.assertIsNotNone(m_all)

            left_tr_tags = re.findall(r'<tr data-track="[^>]+>', m_left.group(1))
            left_visible = [t for t in left_tr_tags if 'display:none' not in t]
            left_hidden = [t for t in left_tr_tags if 'display:none' in t]
            right_rows = re.findall(r'<tr data-work-id="', m_right.group(1))
            all_tr_tags = re.findall(r'<tr data-track="[^>]+>', m_all.group(1))
            all_visible = [t for t in all_tr_tags if 'display:none' not in t]

            self.assertEqual(len(left_visible), 25)
            self.assertEqual(len(left_hidden), 5)
            self.assertEqual(len(right_rows), 25)
            self.assertEqual(len(all_visible), 30)
            self.assertIn("Showing 25 of 30 completed audits.", home_html)
            self.assertIn("Showing 25 of 30 open papers with full text.", home_html)
            self.assertIn('href="audits/index.html"', home_html)
            self.assertIn('href="clin-done-029/index.html"', audits_page)
            self.assertNotIn('href="audits/clin-done-029/index.html"', audits_page)

            # Discrepancy-kind & category filter controls on both homepage and /audits/
            for page_html in (home_html, audits_page):
                self.assertIn('<optgroup label="Discrepancy category">', page_html)
                self.assertIn('<optgroup label="Specific discrepancy kind">', page_html)
                self.assertIn('value="family:coi"', page_html)
                self.assertIn('value="code:UNDISCLOSED_FUNDING_OR_COI"', page_html)
                self.assertIn('value="code:DECISION_P_MISMATCH"', page_html)
                self.assertIn('value="code:REGISTERED_ENDPOINT_DIVERGENCE"', page_html)
                self.assertIn('class="finding-chip"', page_html)
                self.assertIn('data-finding-codes="UNDISCLOSED_FUNDING_OR_COI"', page_html)
            self.assertIn("URLSearchParams", audits_page)
            self.assertIn("../audits/index.html?kind=DECISION_P_MISMATCH", methods_page)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_site_consistency_invariants(self) -> None:
        import re
        from network_graph import FRONTIER_SUBJECT_LAYOUT, SUBJECT_LATENT_LAYOUT

        # 1. Zero pairwise ellipse overlap across all active + frontier Audit Map regions
        all_regs = list(SUBJECT_LATENT_LAYOUT.items()) + list(FRONTIER_SUBJECT_LAYOUT.items())
        for i in range(len(all_regs)):
            for j in range(i + 1, len(all_regs)):
                id_a, a = all_regs[i]
                id_b, b = all_regs[j]
                dx = abs(a["cx"] - b["cx"]) / (a["rx"] + b["rx"])
                dy = abs(a["cy"] - b["cy"]) / (a["ry"] + b["ry"])
                dist = (dx * dx + dy * dy) ** 0.5
                self.assertGreaterEqual(dist, 0.98, f"Audit Map regions overlap: {id_a} vs {id_b} (dist={dist:.2f})")

        # 2. Build a synthetic site with real catalog/tracks.json + mixed-verdict paper (finding + clean sub-check)
        tmp = Path(tempfile.mkdtemp(prefix="aca-consistency-test-"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "catalog" / "tracks.json", tmp / "catalog" / "tracks.json")
            tracks = json.loads((tmp / "catalog" / "tracks.json").read_text(encoding="utf-8")).get("tracks") or []
            (tmp / "catalog" / "works.json").write_text(json.dumps({"works": []}) + "\n", encoding="utf-8", newline="\n")

            # Finding paper with BOTH a confirmed discrepancy check AND a clean control sub-check
            for wid, verdict, checks in (
                (
                    "clin-pmc90001",
                    "FINDING_CONFIRMED",
                    [
                        {"id": "c1", "claimed_verdict": "DECISION_P_MISMATCH"},
                        {"id": "c2", "claimed_verdict": "REPRODUCED_CLEAN"},
                    ],
                ),
                (
                    "alzh-pmc90002",
                    "REPRODUCED_CLEAN",
                    [
                        {"id": "c1", "claimed_verdict": "REPRODUCED_CLEAN"},
                        {"id": "c2", "claimed_verdict": "REPRODUCED_CLEAN"},
                    ],
                ),
            ):
                ad = tmp / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                track = "clinical-trials" if wid.startswith("clin") else "alzheimers-neuro"
                wm = {
                    "title": f"Synthetic work {wid}",
                    "journal_name": "Test Journal",
                    "pub_year": 2024,
                    "subfield": "Neuroscience",
                    "authors": [{"name": "Test Author", "orcid": "0000-0001-0000-0001"}],
                    "institutions": [{"name": "Test University", "ror": "000000001"}],
                    "editors": [],
                }
                (ad / "proof.json").write_text(
                    json.dumps({"work_id": wid, "track": track, "overall_verdict": verdict, "work_meta": wm, "checks": checks}) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
                (ad / "manifest.json").write_text(
                    json.dumps({"work_id": wid, "track": track, "overall_verdict": verdict, "published_at_utc": "2026-12-10T00:00:00Z", "work_meta": wm}) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )

            stats = render_site(tmp, min_actor_papers=5)
            self.assertEqual(stats["clean"], 1)
            self.assertEqual(stats["findings"], 1)

            # Paper-level taxonomy REPRODUCED_CLEAN count must equal stats["clean"] (1, not 2!)
            with (tmp / "docs" / "data" / "by_taxonomy.csv").open("r", encoding="utf-8") as fh:
                tax_rows = {r["verdict_code"]: int(r["paper_count"]) for r in csv.DictReader(fh)}
            self.assertEqual(tax_rows.get("REPRODUCED_CLEAN"), 1)
            self.assertEqual(tax_rows.get("DECISION_P_MISMATCH"), 1)

            # Only the full explorer needs the graph. Every active subject links into it.
            home_html = (tmp / "docs" / "index.html").read_text(encoding="utf-8")
            m_ins = re.search(r'<aside id="home-network-inspector".*?</aside>', home_html, re.S)
            self.assertIsNotNone(m_ins)
            self.assertNotIn('class="net-toolbar"', m_ins.group(0))
            self.assertNotIn('academic-audit-network-graph.v2', home_html)
            self.assertEqual(m_ins.group(0).count('class="subject-count"'), len(tracks))
            for t in tracks:
                tid = t["id"]
                self.assertIn(f'network/index.html?subject=sub%3A{tid}#full-network-canvas', m_ins.group(0))
                self.assertIn(f'data-region-id="sub:{tid}"', m_ins.group(0), f"Missing track {tid} in homepage Audit Map sidebar")

            # About page dynamically states ten active tracks
            about_html = (tmp / "docs" / "about" / "index.html").read_text(encoding="utf-8")
            self.assertIn("ten active research tracks", about_html)

            # Zero stale "8 active tracks" / "eight active research tracks" and zero undefined CSS classes
            for html_path in (tmp / "docs").rglob("*.html"):
                raw = html_path.read_text(encoding="utf-8")
                self.assertEqual(raw.count('class="site-header"'), 1, html_path)
                self.assertEqual(raw.count('class="site-footer"'), 1, html_path)
                self.assertEqual(raw.count('id="main"'), 1, html_path)
                self.assertIn('href="#main" class="skip"', raw)
                self.assertIn('aria-label="Main"', raw)
                script = re.search(r'<script defer src="([^"]*assets/navigation.js)"', raw)
                self.assertIsNotNone(script, html_path)
                self.assertTrue((html_path.parent / script.group(1)).is_file())
                header = raw.split('<header class="site-header"', 1)[1].split("</header>", 1)[0]
                for href in re.findall(r'href="([^"]+index.html)"', header):
                    self.assertTrue((html_path.parent / href).is_file(), (html_path, href))
                self.assertNotIn("8 active tracks", raw, f"Stale '8 active tracks' in {html_path}")
                self.assertNotIn("eight active research tracks", raw, f"Stale 'eight active research tracks' in {html_path}")
                styles = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", raw, re.S))
                for href in re.findall(r'<link rel="stylesheet" href="([^"]+)"', raw):
                    styles += "\n" + (html_path.parent / href).read_text(encoding="utf-8")
                defined = set(re.findall(r"\.([a-zA-Z_][a-zA-Z0-9_-]*)", styles))
                no_script = re.sub(r"<script\b[^>]*>.*?</script>", "", raw, flags=re.S | re.I)
                no_svg = re.sub(r"<svg\b[^>]*>.*?</svg>", "", no_script, flags=re.S | re.I)
                used = {c.strip() for m in re.finditer(r'\bclass="([^"]+)"', no_svg) for c in m.group(1).split()}
                self.assertEqual(sorted(used - defined), [], f"Undefined CSS classes in {html_path}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_linked_external_source_verification_and_render(self) -> None:
        from render_audit import render_audit
        from scope_metadata import infer_examination_scope
        from timestamp_proof import compute_bundle_payload_sha256
        from verify_audit import verify_audit

        tmp = Path(tempfile.mkdtemp(prefix="aca-ext-link-test-"))
        try:
            wid = "appl-ext999"
            bdir = tmp / "audits" / wid
            (bdir / "diagrams").mkdir(parents=True, exist_ok=True)
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "catalog" / "taxonomy.json", tmp / "catalog" / "taxonomy.json")

            repro_code = (
                "import json\n"
                'print(json.dumps({"declared_methods_run": {"ifr_pct": 0.25}}))\n'
            )
            (bdir / "repro_check.py").write_text(repro_code, encoding="utf-8", newline="\n")
            (bdir / "diagrams" / "mechanism.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 40"><rect width="100" height="40"/></svg>\n',
                encoding="utf-8",
                newline="\n",
            )
            snap = {
                "schema": "academic-audit-snapshot.v1",
                "work_id": wid,
                "stratum": "community_added",
                "retrieved_at_utc": "2026-12-10T20:00:00Z",
                "sources": [
                    {
                        "id": "ext_art",
                        "kind": "linked_external_source",
                        "url": "https://example.org/article/999",
                        "access_note": "Hosted behind publisher verification; linked externally without redistributing protected text.",
                    }
                ],
            }
            (bdir / "source_snapshot.json").write_text(json.dumps(snap, indent=2) + "\n", encoding="utf-8", newline="\n")

            prose_words = " ".join(["verification"] * 430)
            report_md = (
                "# Audit Report: External Linked Article\n\n"
                "## Target Work & Canonical Source Anchors\n\nTarget work anchor.\n\n"
                "## Audited Claims & Verbatim Quotes\n\nConcise quote.\n\n"
                "## Deterministic Forensic Verification\n\nExact arithmetic.\n\n"
                "## Counterfactual Mechanism & Sensitivity Analysis\n\n![Diagram](diagrams/mechanism.svg)\n\nSensitivity bounds.\n\n"
                "## Falsification Checks & Alternative Explanations\n\nAlternative checks.\n\n"
                f"## Limitations & Scope of Verdict\n\n{prose_words}\n"
            )
            (bdir / "report.md").write_text(report_md, encoding="utf-8", newline="\n")

            proof = {
                "schema": "academic-audit-proof.v1",
                "work_id": wid,
                "track": "applied-econ",
                "overall_verdict": "REPRODUCED_CLEAN",
                "plain_summary": "This audit checks the published table formula using an independent sandbox script and confirms exact numerical agreement while linking directly to the external article.",
                "work_meta": {
                    "title": "External Linked Article",
                    "doi": "",
                    "pmcid": "",
                    "external_url": "https://example.org/article/999",
                    "pub_year": 2026,
                    "journal_name": "Observational Studies",
                    "subfield": "Applied Econometrics",
                    "stratum": "community_added",
                    "is_retracted": False,
                    "nct_ids": [],
                    "authors": [{"name": "Jane Author", "orcid": None, "position": "first", "is_corresponding": True, "institutions": []}],
                    "institutions": [],
                    "funders": [],
                    "editors": [],
                    "review_timeline": {"received_date": None, "accepted_date": "2026-07-15", "published_date": "2026-07-15", "turnaround_days": None},
                },
                "checks": [
                    {
                        "id": "chk-1",
                        "check_type": "reexecution_sandbox",
                        "claimed_verdict": "REPRODUCED_CLEAN",
                        "source_locator": {
                            "source_id": "ext_art",
                            "source_kind": "linked_external_source",
                            "verbatim_quote": "Virus A has an IFR of 0.250% under baseline zero mortality.",
                            "anchored_numbers": ["0.250"],
                        },
                        "params": {
                            "script": "repro_check.py",
                            "datasets": [],
                            "expected_mode": "clean_reproduction",
                            "target_metric_key": "ifr_pct",
                            "published_target": 0.25,
                            "tolerance": 1e-6,
                        },
                        "falsification_checks": {"methods_quote": "Baseline mortality rates are zero."},
                    },
                    {
                        "id": "chk-2",
                        "check_type": "reexecution_sandbox",
                        "claimed_verdict": "REPRODUCED_CLEAN",
                        "source_locator": {
                            "source_id": "ext_art",
                            "source_kind": "linked_external_source",
                            "verbatim_quote": "By contrast, virus B has an IFR of 0.225% under zero baseline.",
                            "anchored_numbers": ["0.225"],
                        },
                        "params": {
                            "script": "repro_check.py",
                            "datasets": [],
                            "expected_mode": "clean_reproduction",
                            "target_metric_key": "ifr_pct",
                            "published_target": 0.25,
                            "tolerance": 1e-6,
                        },
                        "falsification_checks": {"methods_quote": "Population shares are 0.75 and 0.25."},
                    },
                ],
            }
            (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")

            out_html = render_audit(tmp, wid, model_name="TestModel")
            rendered = out_html.read_text(encoding="utf-8")
            self.assertIn('href="https://example.org/article/999"', rendered)
            self.assertIn(">Article link</a>", rendered)
            self.assertIn("linked external article (not redistributed)", rendered)

            payload_sha, entries = compute_bundle_payload_sha256(bdir)
            mf = {
                "schema": "academic-audit-manifest.v1",
                "work_id": wid,
                "track": proof["track"],
                "stratum": "community_added",
                "overall_verdict": proof["overall_verdict"],
                "verdict_codes": ["REPRODUCED_CLEAN"],
                "plain_summary": proof["plain_summary"],
                "examination_scope": infer_examination_scope(proof, snap),
                "verifier_git_commit": "",
                "contributor_model": "TestModel",
                "contributor_github": "test-user",
                "contributor_x": "",
                "published_at_utc": "2026-12-10T20:00:00Z",
                "payload_sha256": payload_sha,
                "work_meta": proof["work_meta"],
                "files": {rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size} for rel, sha in entries.items()},
            }
            (bdir / "manifest.json").write_text(json.dumps(mf, indent=2) + "\n", encoding="utf-8", newline="\n")

            ok, errors, meta = verify_audit(tmp, wid, live_fetch=True, skip_timestamp=True)
            self.assertFalse(ok)
            self.assertTrue(any("external link alone" in e for e in errors))

            # Reject oversized quote (>600 chars) on linked_external_source
            bad_proof = json.loads(json.dumps(proof))
            bad_proof["checks"][0]["source_locator"]["verbatim_quote"] = "0.250 " + ("word " * 140)
            (bdir / "proof.json").write_text(json.dumps(bad_proof, indent=2) + "\n", encoding="utf-8", newline="\n")
            ok_bad, errs_bad, _ = verify_audit(tmp, wid, live_fetch=True, skip_timestamp=True)
            self.assertFalse(ok_bad)
            self.assertTrue(any("15 to 600 characters" in e for e in errs_bad), errs_bad)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
