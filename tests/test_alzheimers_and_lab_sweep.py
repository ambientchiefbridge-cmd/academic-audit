from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import citation_exposure  # noqa: E402
from forensics.baseline_and_figures import verify_subpanel_duplication  # noqa: E402
from forensics.portfolio_and_figures import scan_pmc_figure_set, verify_portfolio_reuse  # noqa: E402
from forensics.source_anchor import ALLOWED_PUBLIC_BLOB_HOSTS, fetch_pmc_s3_manifest  # noqa: E402
from network_graph import build_network_graph  # noqa: E402
from render_site import render_site  # noqa: E402
import verify_audit  # noqa: E402


def _make_textured_panel(seed: int = 42, size: int = 260) -> np.ndarray:
    rng = np.random.default_rng(seed)
    base = ndimage.gaussian_filter(rng.normal(0.5, 0.25, (size, size)), 1.4)
    yy, xx = np.ogrid[:size, :size]
    for _ in range(36):
        cy, cx = int(rng.integers(24, size - 24)), int(rng.integers(24, size - 24))
        rr = int(rng.integers(5, 15))
        base += (0.35 if rng.random() > 0.5 else -0.35) * np.exp(-((yy - cy) ** 2 + (xx - cx) ** 2) / (2.0 * rr * rr))
    base = (base - base.min()) / max(1e-9, float(base.max() - base.min()))
    return np.clip(base, 0.0, 1.0)


def _make_learning_curve_plot(path: Path, curve_pts: list[tuple[int, int]]) -> None:
    im = Image.new("L", (320, 240), 255)
    dr = ImageDraw.Draw(im)
    dr.rectangle([24, 18, 300, 214], outline=30, width=2)
    for x in range(40, 290, 40):
        dr.line([(x, 214), (x, 220)], fill=30, width=2)
    dr.line(curve_pts, fill=20, width=3)
    for x, y in curve_pts:
        dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=20)
        dr.line([(x, y - 14), (x, y + 14)], fill=40, width=2)
        dr.line([(x - 4, y - 14), (x + 4, y - 14)], fill=40, width=2)
        dr.line([(x - 4, y + 14), (x + 4, y + 14)], fill=40, width=2)
    im.save(path)


class TestAlzheimersLabSweepAndExposure(unittest.TestCase):
    def test_pmc_s3_manifest_highest_version_and_supplement_filtering(self) -> None:
        self.assertIn("pmc-oa-opendata.s3.amazonaws.com", ALLOWED_PUBLIC_BLOB_HOSTS)
        fake_xml = b"""<?xml version="1.0" encoding="UTF-8"?>
<ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
  <Contents><Key>PMC123456.1/PMC123456.1.xml</Key></Contents>
  <Contents><Key>PMC123456.1/old_fig1.jpg</Key></Contents>
  <Contents><Key>PMC123456.2/PMC123456.2.xml</Key></Contents>
  <Contents><Key>PMC123456.2/PMC123456.2.pdf</Key></Contents>
  <Contents><Key>PMC123456.2/Fig1.jpg</Key></Contents>
  <Contents><Key>PMC123456.2/Fig2_blot.png</Key></Contents>
  <Contents><Key>PMC123456.2/Fig1_S1.jpg</Key></Contents>
  <Contents><Key>PMC123456.2/mmc1.pdf</Key></Contents>
  <Contents><Key>PMC123456.2/ESM_table.xlsx</Key></Contents>
  <Contents><Key>PMC1234560.1/wrong_paper.jpg</Key></Contents>
</ListBucketResult>
"""
        with tempfile.TemporaryDirectory(prefix="aca-s3-") as td:
            cdir = Path(td)
            with mock.patch("forensics.source_anchor._http_get", return_value=fake_xml):
                mf = fetch_pmc_s3_manifest("123456", cdir)
            self.assertEqual(mf["pmcid"], "PMC123456")
            self.assertEqual(mf["version"], 2)
            fig_names = [f["filename"] for f in mf["figures"]]
            supp_names = [s["filename"] for s in mf["supplements"]]
            self.assertEqual(fig_names, ["Fig1.jpg", "Fig2_blot.png"])
            self.assertIn("Fig1_S1.jpg", supp_names)
            self.assertIn("mmc1.pdf", supp_names)
            self.assertIn("ESM_table.xlsx", supp_names)
            self.assertNotIn("old_fig1.jpg", fig_names)
            self.assertNotIn("wrong_paper.jpg", fig_names)
            self.assertTrue(mf["jats_xml_url"].endswith("PMC123456.2/PMC123456.2.xml"))

    def test_multiscale_rootsift_contrast_inversion_scale_warp_and_green_magenta_svg(self) -> None:
        base = _make_textured_panel(seed=42, size=280)
        other = _make_textured_panel(seed=999, size=280)
        with tempfile.TemporaryDirectory(prefix="aca-fig-") as td:
            td_p = Path(td)
            pa = td_p / "panel_a.png"
            pb = td_p / "panel_b_zoom_rot_inv.png"
            pc = td_p / "panel_c_distinct.png"
            svg_out = td_p / "overlay_proof.svg"

            Image.fromarray((base * 255.0).astype(np.uint8), mode="L").save(pa)
            # Crop 160x160 sub-region, zoom 1.7x -> 272x272, rotate 90 deg, and contrast-invert (255 - gray)
            sub = base[40:200, 50:210]
            Image.fromarray(((1.0 - sub) * 255.0).astype(np.uint8), mode="L").resize(
                (272, 272), Image.Resampling.BILINEAR
            ).rotate(90).save(pb)
            Image.fromarray((other * 255.0).astype(np.uint8), mode="L").save(pc)

            res_match = verify_subpanel_duplication(pa, None, pb, None, output_svg_path=svg_out)
            self.assertEqual(res_match["verdict_code"], "SUBPANEL_DUPLICATION_MATCH")
            self.assertTrue(res_match["is_contrast_inverted"])
            self.assertGreater(res_match["highpass_ncc"], 0.60)
            self.assertLess(res_match["shifted_control_ncc"], 0.25)
            self.assertTrue(svg_out.is_file())
            svg_txt = svg_out.read_text(encoding="utf-8")
            self.assertIn("<svg", svg_txt)
            self.assertIn("Green=A, Magenta=B", svg_txt)
            self.assertNotIn("<script", svg_txt.lower())

            res_clean = verify_subpanel_duplication(pa, None, pc, None)
            self.assertEqual(res_clean["verdict_code"], "REPRODUCED_CLEAN")

    def test_plot_curve_ink_channel_catches_duplicated_curve_and_ignores_bare_axes(self) -> None:
        c1 = [(50, 180), (95, 145), (140, 160), (185, 95), (230, 115), (275, 55)]
        c2 = [(50, 65), (95, 110), (140, 80), (185, 165), (230, 140), (275, 185)]
        with tempfile.TemporaryDirectory(prefix="aca-plot-") as td:
            td_p = Path(td)
            p1, p2, p3 = td_p / "p1.png", td_p / "p2.png", td_p / "p3.png"
            _make_learning_curve_plot(p1, c1)
            _make_learning_curve_plot(p2, [(x + 4, y - 3) for x, y in c1])
            _make_learning_curve_plot(p3, c2)

            res_same = verify_subpanel_duplication(p1, None, p2, None, channel_mode="plot_curve")
            self.assertEqual(res_same["verdict_code"], "SUBPANEL_DUPLICATION_MATCH")
            self.assertEqual(res_same["channel_matched"], "plot_curve")

            res_diff = verify_subpanel_duplication(p1, None, p3, None, channel_mode="plot_curve")
            self.assertEqual(res_diff["verdict_code"], "REPRODUCED_CLEAN")

    def test_cross_paper_figure_duplication_gate_a_with_source_id_blobs(self) -> None:
        base = _make_textured_panel(seed=77, size=240)
        with tempfile.TemporaryDirectory(prefix="aca-xpaper-") as td:
            tmp_root = Path(td)
            bdir = tmp_root / "audits" / "alzh-pmc9990002"
            cdir = tmp_root / ".desk" / "cache" / "alzh-pmc9990002"
            bdir.mkdir(parents=True, exist_ok=True)
            cdir.mkdir(parents=True, exist_ok=True)

            xml_bytes = b"<article><body><p>Figure 2 shows APP/PS1 hippocampus western blot.</p></body></article>"
            (cdir / "PMC9990002_fullText.xml").write_bytes(xml_bytes)

            img_a_path = cdir / "blob_fig_a.png"
            img_b_path = cdir / "blob_fig_b.png"
            Image.fromarray((base * 255.0).astype(np.uint8), mode="L").save(img_a_path)
            Image.fromarray(((1.0 - np.fliplr(base)) * 255.0).astype(np.uint8), mode="L").save(img_b_path)
            raw_a = img_a_path.read_bytes()
            raw_b = img_b_path.read_bytes()

            snap = {
                "schema": "academic-audit-snapshot.v1",
                "work_id": "alzh-pmc9990002",
                "sources": [
                    {
                        "id": "pmc_pmc9990002",
                        "kind": "inline_fixture_xml",
                        "local_file": "PMC9990002_fullText.xml",
                        "sha256": hashlib.sha256(xml_bytes).hexdigest(),
                    },
                    {
                        "id": "fig_a_blob",
                        "kind": "local_private_file",
                        "local_file": "blob_fig_a.png",
                        "sha256": hashlib.sha256(raw_a).hexdigest(),
                    },
                    {
                        "id": "fig_b_blob",
                        "kind": "local_private_file",
                        "local_file": "blob_fig_b.png",
                        "sha256": hashlib.sha256(raw_b).hexdigest(),
                    },
                ],
            }
            proof = {
                "schema": "academic-audit-proof.v1",
                "work_id": "alzh-pmc9990002",
                "track": "alzheimers-neuro",
                "overall_verdict": "FINDING_CONFIRMED",
                "checks": [
                    {
                        "id": "chk-fig-1",
                        "check_type": "portfolio_reuse",
                        "claimed_verdict": "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY",
                        "source_locator": {
                            "source_id": "pmc_pmc9990002",
                            "source_kind": "jats_xml",
                            "verbatim_quote": "Figure 2 shows APP/PS1 hippocampus western blot.",
                        },
                        "params": {
                            "mode": "cross_paper_figure_duplication",
                            "paper_a_id": "PMC9990002",
                            "paper_b_id": "PMC8880001",
                            "img_a_source_id": "fig_a_blob",
                            "img_b_source_id": "fig_b_blob",
                            "uncredited_or_contradictory_reuse": True,
                        },
                        "falsification_checks": {
                            "overlapping_cohort_disclosure_searched": True,
                            "comparator_source_verified": True,
                            "methods_quote": "Figure 2 shows APP/PS1 hippocampus western blot.",
                        },
                    }
                ],
            }
            (bdir / "source_snapshot.json").write_text(json.dumps(snap, indent=2), encoding="utf-8")
            (bdir / "proof.json").write_text(json.dumps(proof, indent=2), encoding="utf-8")

            ok_a, errs_a, meta_a = verify_audit._run_gate_a(
                root=tmp_root,
                work_id="alzh-pmc9990002",
                bundle_dir=bdir,
                cache_dir=cdir,
                live_fetch=False,
            )
            self.assertTrue(ok_a, errs_a)
            self.assertEqual(meta_a["verdict_codes"], ["PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY"])
            kres = meta_a["kernel_results"][0]["result"]
            self.assertTrue(kres["is_contrast_inverted"])

    def test_citation_exposure_offline_and_network_page_rendering(self) -> None:
        with tempfile.TemporaryDirectory(prefix="aca-exp-") as td:
            tmp_root = Path(td)
            (tmp_root / "catalog").mkdir(parents=True, exist_ok=True)
            (tmp_root / "audits" / "alzh-pmc1001").mkdir(parents=True, exist_ok=True)
            (tmp_root / "docs").mkdir(parents=True, exist_ok=True)

            tracks_obj = {
                "schema": "academic-audit-tracks.v1",
                "tracks": [
                    {"id": "alzheimers-neuro", "name": "Alzheimer's & Neurodegeneration"},
                    {"id": "clinical-trials", "name": "Clinical Trials & Interventional Medicine"},
                ],
            }
            (tmp_root / "catalog" / "tracks.json").write_text(json.dumps(tracks_obj), encoding="utf-8")
            works_obj = {
                "schema": "academic-audit-works.v1",
                "works": [
                    {
                        "id": "alzh-pmc1001",
                        "track": "alzheimers-neuro",
                        "pmcid": "PMC1001",
                        "doi": "10.1000/a1",
                        "title": "Amyloid oligomer toxicity in APP/PS1 mice",
                        "pub_year": 2018,
                        "journal_name": "Journal of Neuro",
                        "authors": [{"name": "Jane Researcher", "orcid": "0000-0001-1111-1111"}],
                        "institutions": [{"name": "State University", "ror": "01abc2345"}],
                    },
                    {
                        "id": "alzh-pmc1002",
                        "track": "alzheimers-neuro",
                        "pmcid": "PMC1002",
                        "doi": "10.1000/a2",
                        "title": "Downstream tau oligomer study citing seed directly",
                        "pub_year": 2020,
                        "journal_name": "Journal of Neuro",
                        "referenced_works": ["PMC1001"],
                        "authors": [{"name": "Jane Researcher", "orcid": "0000-0001-1111-1111"}],
                        "institutions": [{"name": "State University", "ror": "01abc2345"}],
                    },
                    {
                        "id": "alzh-pmc1003",
                        "track": "alzheimers-neuro",
                        "pmcid": "PMC1003",
                        "doi": "10.1000/a3",
                        "title": "Two-hop microglia response in Alzheimer mouse model",
                        "pub_year": 2022,
                        "journal_name": "Journal of Neuro",
                        "referenced_works": ["PMC1002"],
                        "authors": [{"name": "Other Scientist", "orcid": "0000-0002-2222-2222"}],
                        "institutions": [{"name": "State University", "ror": "01abc2345"}],
                    },
                ],
            }
            (tmp_root / "catalog" / "works.json").write_text(json.dumps(works_obj), encoding="utf-8")
            mf = {
                "schema": "academic-audit-manifest.v1",
                "work_id": "alzh-pmc1001",
                "track": "alzheimers-neuro",
                "overall_verdict": "FINDING_CONFIRMED",
                "verdict_codes": ["PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY"],
                "plain_summary": "A western blot panel was reused across two publications.",
                "published_at_utc": "2026-12-10T12:00:00Z",
                "work_meta": works_obj["works"][0],
            }
            (tmp_root / "audits" / "alzh-pmc1001" / "manifest.json").write_text(json.dumps(mf), encoding="utf-8")
            (tmp_root / "audits" / "alzh-pmc1001" / "proof.json").write_text(
                json.dumps({"work_id": "alzh-pmc1001", "track": "alzheimers-neuro", "overall_verdict": "FINDING_CONFIRMED", "work_meta": works_obj["works"][0], "checks": []}),
                encoding="utf-8",
            )

            exp = citation_exposure.load_or_compute_offline_citation_exposure(tmp_root)
            self.assertEqual(exp["summary"]["marked_seeds"], 1)
            self.assertEqual(exp["summary"]["catalog_hop1_count"], 1)
            self.assertEqual(exp["summary"]["catalog_within_2_hops_count"], 2)
            self.assertEqual(exp["catalog_hits"]["alzh-pmc1002"], 1)
            self.assertEqual(exp["catalog_hits"]["alzh-pmc1003"], 2)

            recs = [{**mf, "effective_verdict": "FINDING_CONFIRMED"}]
            graph = build_network_graph(tmp_root, records=recs, works=works_obj["works"])
            self.assertIn("citation_exposure", graph)
            art_by_wid = {n["work_id"]: n for n in graph["nodes"] if n["kind"] == "article"}
            self.assertEqual(art_by_wid["alzh-pmc1001"]["citation_hop"], 0)
            self.assertEqual(art_by_wid["alzh-pmc1002"]["citation_hop"], 1)

            render_site(tmp_root)
            self.assertTrue((tmp_root / "docs" / "data" / "citation_exposure.json").is_file())
            self.assertTrue((tmp_root / "docs" / "data" / "citation_exposure.csv").is_file())
            net_html = (tmp_root / "docs" / "network" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Downstream citation exposure (one-hop and two-hop)", net_html)
            self.assertIn("citation-exposure-track-table", net_html)
            self.assertIn("citation-exposure-alz-table", net_html)


if __name__ == "__main__":
    unittest.main()
