#!/usr/bin/env python3
"""Unit tests for Springer Nature Source Data forensics, interactive audit UX, and client-side /check/."""
from __future__ import annotations

import json
import math
from pathlib import Path
import random
import re
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from forensics.source_anchor import ALLOWED_PUBLIC_BLOB_HOSTS  # noqa: E402
from forensics.spreadsheet_forensics import (  # noqa: E402
    inspect_source_data_arrays,
    verify_joule_law_arrays,
)
from render_audit import render_audit  # noqa: E402
from render_site import render_site  # noqa: E402


class TestBunsenFeatures(unittest.TestCase):
    def test_springer_host_allowlisted(self) -> None:
        self.assertIn("static-content.springer.com", ALLOWED_PUBLIC_BLOB_HOSTS)

    def test_inspect_source_data_arrays_detections_and_clean_controls(self) -> None:
        rng = random.Random(123)
        rows_clean: list[list[str]] = [["X_eV", "Ctrl_Y", "Treat_Y"]]
        rows_dup: list[list[str]] = [["X_eV", "Ctrl_Y", "Clone_Y", "Scaled_Y"]]
        rows_xy: list[list[str]] = [["X1", "Y1", "X2", "Y2"]]

        for i in range(40):
            x = 930.0 + i * 0.1
            y1 = 1000.0 + 500.0 * math.exp(-((i - 20) ** 2) / 30.0) + rng.gauss(0, 12.0)
            y2 = 1050.0 + 480.0 * math.exp(-((i - 18) ** 2) / 32.0) + rng.gauss(0, 12.0)
            rows_clean.append([f"{x:.2f}", f"{y1:.4f}", f"{y2:.4f}"])
            rows_dup.append([f"{x:.2f}", f"{y1:.4f}", f"{y1:.4f}", f"{2.39 * y1:.6f}"])
            rows_xy.append([f"{x:.2f}", f"{y1:.4f}", f"{x - 0.05:.2f}", f"{y1 + 255000.0:.4f}"])

        res_clean = inspect_source_data_arrays(rows_clean)
        self.assertFalse(res_clean["anomaly_detected"])
        self.assertEqual(res_clean["verbatim_column_duplicates"], [])
        self.assertEqual(res_clean["affine_column_transforms"], [])
        self.assertEqual(res_clean["rigid_xy_translations"], [])

        res_dup = inspect_source_data_arrays(rows_dup)
        self.assertTrue(res_dup["anomaly_detected"])
        self.assertEqual(len(res_dup["verbatim_column_duplicates"]), 1)
        scales = [h["scale"] for h in res_dup["affine_column_transforms"]]
        self.assertTrue(any(abs(s - 2.39) < 1e-6 for s in scales))

        res_xy = inspect_source_data_arrays(rows_xy)
        self.assertTrue(res_xy["anomaly_detected"])
        self.assertEqual(len(res_xy["rigid_xy_translations"]), 1)
        xy = res_xy["rigid_xy_translations"][0]
        self.assertAlmostEqual(xy["dx_shift"], -0.05, places=6)
        self.assertAlmostEqual(xy["dy_offset"], 255000.0, places=4)

    def test_verify_joule_law_arrays(self) -> None:
        j = [0.2 * i for i in range(1, 21)]
        v = [0.9 - 0.02 * i for i in range(1, 21)]
        p_clean = [jj * vv for jj, vv in zip(j, v)]
        res_clean = verify_joule_law_arrays(j, v, p_clean)
        self.assertEqual(res_clean["verdict_code"], "REPRODUCED_CLEAN")

        p_inflated = [1.10 * jj * vv for jj, vv in zip(j, v)]
        res_bad = verify_joule_law_arrays(j, v, p_inflated)
        self.assertEqual(res_bad["verdict_code"], "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY")

    def test_render_audit_emits_ux_and_interactive_lab(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-bunsen-audit-"))
        try:
            wid = "prec-pmc999999"
            bdir = tmp / "audits" / wid
            (bdir / "diagrams").mkdir(parents=True, exist_ok=True)
            (bdir / "diagrams" / "diag.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 40"><rect width="100" height="40"/></svg>\n',
                encoding="utf-8",
                newline="\n",
            )
            (bdir / "source_snapshot.json").write_text(
                json.dumps(
                    {
                        "schema": "academic-audit-snapshot.v1",
                        "work_id": wid,
                        "sources": [{"id": "s1", "kind": "jats_xml", "url": "https://example.org/xml"}],
                    }
                )
                + "\n",
                encoding="utf-8",
                newline="\n",
            )
            (bdir / "proof.json").write_text(
                json.dumps(
                    {
                        "schema": "academic-audit-proof.v1",
                        "work_id": wid,
                        "track": "preclinical-bio",
                        "overall_verdict": "FINDING_CONFIRMED",
                        "plain_summary": "Column B equals 2.39 times Column A across 10 paired measurements.",
                        "what_still_stands": "Microscopy images outside Sheet 1 were not re-evaluated.",
                        "work_meta": {
                            "title": "Synthetic Source Data Test",
                            "doi": "10.1038/example-2026",
                            "pmcid": "PMC999999",
                            "journal_name": "Nature",
                            "pub_year": 2026,
                            "cited_by_count": 42,
                            "authors": [{"name": "Test Author", "orcid": "0000-0001-0000-0001"}],
                        },
                        "checks": [
                            {
                                "id": "chk_1",
                                "check_type": "supplement_conservation",
                                "claimed_verdict": "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY",
                                "params": {"mode": "denominator_conservation", "main_text_n": 100, "supplement_subgroup_ns": [40, 50], "declared_missing_or_excluded": 0},
                                "source_locator": {"verbatim_quote": "100 particles"},
                                "counterfactual_summary": "40 + 50 = 90 != 100",
                            }
                        ],
                        "interactive_lab": [
                            {
                                "id": "demo",
                                "title": "Scaled intensity",
                                "subtitle": "Slide k to 2.39",
                                "x": [1, 2, 3, 4, 5, 6],
                                "a": [10.0, 20.0, 15.0, 30.0, 25.0, 12.0],
                                "b": [23.9, 47.8, 35.85, 71.7, 59.75, 28.68],
                                "exact_scale": 2.39,
                                "exact_offset": 0.0,
                            }
                        ],
                    }
                )
                + "\n",
                encoding="utf-8",
                newline="\n",
            )
            (bdir / "report.md").write_text(
                "# Audit Report\n\n"
                "## Target Work & Canonical Source Anchors\n\nAnchor.\n\n"
                "## Audited Claims & Verbatim Quotes\n\nQuote.\n\n"
                "## Deterministic Forensic Verification\n\n![Diag](diagrams/diag.svg)\n\nDetails.\n\n"
                "## Counterfactual Mechanism & Sensitivity Analysis\n\nCounterfactual.\n\n"
                "## Falsification Checks & Alternative Explanations\n\nFalsification.\n\n"
                "## Limitations & Scope of Verdict\n\nLimitations.\n",
                encoding="utf-8",
                newline="\n",
            )
            out = render_audit(tmp, wid)
            html_txt = out.read_text(encoding="utf-8")
            self.assertIn("42 citations", html_txt)
            self.assertIn("pubpeer.com/search?q=", html_txt)
            self.assertIn("Share on X", html_txt)
            self.assertIn("What still stands:", html_txt)
            self.assertIn("Microscopy images outside Sheet 1", html_txt)
            self.assertIn("verify_prec-pmc999999.py", html_txt)
            self.assertIn('id="lab-canvas"', html_txt)
            self.assertIn('id="lab-scale-slider"', html_txt)

            # Check zero undefined CSS classes inside rendered audit page
            styles = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html_txt, re.S))
            for href in re.findall(r'<link rel="stylesheet" href="([^"]+)"', html_txt):
                styles += "\n" + (out.parent / href).read_text(encoding="utf-8")
            self.assertIn('src="../../assets/navigation.js"', html_txt)
            self.assertTrue((tmp / "docs/assets/navigation.js").is_file())
            self.assertIn('aria-label="Paper sections"', html_txt)
            for target in re.findall(r'href="#([\w-]+)"', html_txt):
                self.assertIn(f'id="{target}"', html_txt)
            defined = set(re.findall(r"\.([a-zA-Z_][a-zA-Z0-9_-]*)", styles))
            no_script = re.sub(r"<script\b[^>]*>.*?</script>", "", html_txt, flags=re.S | re.I)
            no_svg = re.sub(r"<svg\b[^>]*>.*?</svg>", "", no_script, flags=re.S | re.I)
            used = {c.strip() for m in re.finditer(r'\bclass="([^"]+)"', no_svg) for c in m.group(1).split()}
            self.assertEqual(sorted(used - defined), [])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_render_site_check_page_and_index(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-check-site-"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            (tmp / "catalog" / "works.json").write_text(json.dumps({"works": []}) + "\n", encoding="utf-8", newline="\n")
            ad = tmp / "audits" / "prec-pmc111111"
            ad.mkdir(parents=True, exist_ok=True)
            wm = {
                "title": "Example Material Paper",
                "doi": "10.1038/example.111",
                "pmcid": "PMC111111",
                "pmid": "9876543",
                "journal_name": "Nature",
                "pub_year": 2025,
                "authors": [{"name": "A. Author", "orcid": "0000-0001-0000-0001"}],
                "institutions": [{"name": "Uni", "ror": "000000001"}],
            }
            (ad / "proof.json").write_text(
                json.dumps({"work_id": "prec-pmc111111", "track": "preclinical-bio", "overall_verdict": "FINDING_CONFIRMED", "work_meta": wm, "checks": [{"id": "c1", "claimed_verdict": "SEEDED_RNG_DATA_GENERATION"}]}) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            (ad / "manifest.json").write_text(
                json.dumps({"work_id": "prec-pmc111111", "track": "preclinical-bio", "overall_verdict": "FINDING_CONFIRMED", "published_at_utc": "2026-12-14T00:00:00Z", "work_meta": wm}) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            render_site(tmp, min_actor_papers=5)
            chk_html = (tmp / "docs" / "check" / "index.html").read_text(encoding="utf-8")
            chk_idx = json.loads((tmp / "docs" / "data" / "check_index.json").read_text(encoding="utf-8"))
            sitemap = (tmp / "docs" / "sitemap.xml").read_text(encoding="utf-8")
            self.assertIn('id="chk-input"', chk_html)
            self.assertIn("../data/check_index.json", chk_html)
            self.assertIn("Check References", chk_html)
            self.assertEqual(len(chk_idx), 1)
            self.assertEqual(chk_idx[0]["doi"], "10.1038/example.111")
            self.assertEqual(chk_idx[0]["pmcid"], "PMC111111")
            self.assertIn("https://academicaudit.site/check/", sitemap)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
