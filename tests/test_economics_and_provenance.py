#!/usr/bin/env python3
"""Offline unit tests for economics replication forensics, Stata .dta parsing, document provenance,
retraction cascades, and law-review caselaw/F.R.D. bug fixes."""
from __future__ import annotations

import io
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np
from PIL import Image, PngImagePlugin

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import desk  # noqa: E402
from forensics.document_provenance import verify_document_provenance  # noqa: E402
from forensics.economics_forensics import verify_economics_forensics  # noqa: E402
from forensics.law_review_forensics import extract_bluebook_citations  # noqa: E402
from forensics.portfolio_and_figures import verify_portfolio_reuse  # noqa: E402
from forensics.source_anchor import (  # noqa: E402
    ALLOWED_PUBLIC_BLOB_HOSTS,
    fetch_canonical_caselaw_snapshot,
    sha256_bytes,
)
from forensics.spreadsheet_forensics import (  # noqa: E402
    parse_stata_dta_bytes,
    verify_spreadsheet_forensics,
)
from forensics.version_diff import verify_working_paper_raw_data_diff  # noqa: E402
from priority_scorer import score_catalog_works  # noqa: E402
from verify_audit import _run_gate_a, _run_gate_b  # noqa: E402
from verify_rebuttal import verify_rebuttal  # noqa: E402


def _build_stata_118_dta(columns: list[tuple[str, str, list]]) -> bytes:
    """Build a valid synthetic Stata 118 (<stata_dta>) little-endian binary dataset.

    Each column is (name, kind, values) where kind is 'double', 'long', or 'str:<len>'.
    """
    k = len(columns)
    n = len(columns[0][2]) if columns else 0
    vtypes: list[int] = []
    for _, kind, _ in columns:
        if kind == "double":
            vtypes.append(65526)
        elif kind == "long":
            vtypes.append(65528)
        elif kind.startswith("str:"):
            vtypes.append(int(kind.split(":", 1)[1]))
        else:
            raise ValueError(kind)

    header = (
        b"<header>"
        b"<release>118</release>"
        b"<byteorder>LSF</byteorder>"
        b"<K>" + struct.pack("<H", k) + b"</K>"
        b"<N>" + struct.pack("<Q", n) + b"</N>"
        b"<label>\x00\x00</label>"
        b"<timestamp>\x00</timestamp>"
        b"</header>"
    )
    vt_blob = b"<variable_types>" + b"".join(struct.pack("<H", vt) for vt in vtypes) + b"</variable_types>"
    vn_blob = b"<varnames>" + b"".join(
        name.encode("utf-8")[:128].ljust(129, b"\x00") for name, _, _ in columns
    ) + b"</varnames>"

    row_chunks: list[bytes] = []
    for r_idx in range(n):
        for (_, kind, vals), vt in zip(columns, vtypes):
            val = vals[r_idx]
            if kind == "double":
                row_chunks.append(struct.pack("<d", float(val)))
            elif kind == "long":
                row_chunks.append(struct.pack("<i", int(val)))
            else:
                row_chunks.append(str(val).encode("utf-8")[:vt].ljust(vt, b"\x00"))
    data_blob = b"<data>" + b"".join(row_chunks) + b"</data>"
    return b"<stata_dta>" + header + vt_blob + vn_blob + data_blob + b"</stata_dta>"


def _build_minimal_pdf(
    text: str,
    font_name: str = "Calibri",
    creator: str = "Microsoft Word 2019",
    producer: str = "Microsoft Word",
    invisible_ocr: bool = False,
) -> bytes:
    """Build a valid minimal single-page PDF with specified font, metadata, and visible vs 3 Tr invisible text."""
    tr_op = "3 Tr " if invisible_ocr else "0 Tr "
    # Escape parentheses and encode non-ASCII as PDF octal or UTF-8 bytes
    safe_txt = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    stream_body = f"BT /F1 12 Tf {tr_op}72 720 Td ({safe_txt}) Tj ET\n".encode("latin-1", errors="ignore")

    objs: list[bytes] = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n",
        f"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /{font_name} >>\nendobj\n".encode("ascii"),
        f"5 0 obj\n<< /Length {len(stream_body)} >>\nstream\n".encode("ascii") + stream_body + b"endstream\nendobj\n",
        f"6 0 obj\n<< /Creator ({creator}) /Producer ({producer}) >>\nendobj\n".encode("ascii"),
    ]
    out = bytearray(b"%PDF-1.4\n")
    offsets: list[int] = [0]
    for obj in objs:
        offsets.append(len(out))
        out.extend(obj)
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(
        f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R /Info 6 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii")
    )
    return bytes(out)


class EconomicsAndProvenanceTests(unittest.TestCase):
    def test_economics_replication_hosts_allowlisted(self) -> None:
        for host in ("openicpsr.org", "dataverse.harvard.edu", "nber.org", "aeaweb.org", "www.govinfo.gov", "api.census.gov"):
            self.assertIn(host, ALLOWED_PUBLIC_BLOB_HOSTS)

    def test_stata_dta_parser_and_microdata_tamper(self) -> None:
        rng = np.random.default_rng(42)
        n = 40
        base_x1 = rng.normal(100.0, 15.0, size=n).round(4).tolist()
        base_x2 = rng.normal(50.0, 8.0, size=n).round(4).tolist()
        base_x3 = rng.normal(25.0, 4.0, size=n).round(4).tolist()
        base_x4 = rng.normal(10.0, 2.0, size=n).round(4).tolist()
        base_x5 = rng.normal(75.0, 12.0, size=n).round(4).tolist()

        clean_dta = _build_stata_118_dta(
            [
                ("firm_id", "str:8", [f"F{i:03d}" for i in range(n)]),
                ("rev", "double", base_x1),
                ("emp", "double", base_x2),
                ("cap", "double", base_x3),
                ("tfp", "double", base_x4),
                ("wage", "double", base_x5),
            ]
        )
        all_rows = parse_stata_dta_bytes(clean_dta)
        hdr, rows = all_rows[0], all_rows[1:]
        self.assertEqual(hdr, ["firm_id", "rev", "emp", "cap", "tfp", "wage"])
        self.assertEqual(len(rows), n)
        clean_res = verify_spreadsheet_forensics(clean_dta, filename="clean_panel.dta")
        self.assertEqual(clean_res["detected_format"], "stata_dta")
        self.assertEqual(clean_res["verdict_code"], "REPRODUCED_CLEAN")

        # Clone 8 rows with an exact constant offset across all 5 numeric columns
        t_x1, t_x2, t_x3, t_x4, t_x5 = list(base_x1), list(base_x2), list(base_x3), list(base_x4), list(base_x5)
        for k in range(8):
            t_x1[20 + k] = round(t_x1[k] + 5.0, 4)
            t_x2[20 + k] = round(t_x2[k] + 5.0, 4)
            t_x3[20 + k] = round(t_x3[k] + 5.0, 4)
            t_x4[20 + k] = round(t_x4[k] + 5.0, 4)
            t_x5[20 + k] = round(t_x5[k] + 5.0, 4)
        tamper_dta = _build_stata_118_dta(
            [
                ("firm_id", "str:8", [f"F{i:03d}" for i in range(n)]),
                ("rev", "double", t_x1),
                ("emp", "double", t_x2),
                ("cap", "double", t_x3),
                ("tfp", "double", t_x4),
                ("wage", "double", t_x5),
            ]
        )
        tamper_res = verify_spreadsheet_forensics(tamper_dta, filename="tamper_panel.dta")
        self.assertEqual(tamper_res["verdict_code"], "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY")

    def test_economics_forensics_all_four_modes(self) -> None:
        # 1. Event-study pre-trend hyper-uniformity
        flat_leads = [{"period": -i, "beta": 0.0001 * ((-1) ** i), "se": 0.120, "decimals": 4} for i in range(1, 13)]
        res_flat = verify_economics_forensics(mode="event_study_pretrend_uniformity", pretrend_estimates=flat_leads)
        self.assertEqual(res_flat["verdict_code"], "PANEL_OR_DID_DATA_ANOMALY")

        organic_leads = [
            {"period": -6, "beta": 0.082, "se": 0.075, "decimals": 3},
            {"period": -5, "beta": -0.095, "se": 0.078, "decimals": 3},
            {"period": -4, "beta": 0.064, "se": 0.072, "decimals": 3},
            {"period": -3, "beta": -0.041, "se": 0.068, "decimals": 3},
            {"period": -2, "beta": 0.055, "se": 0.070, "decimals": 3},
            {"period": -1, "beta": -0.073, "se": 0.066, "decimals": 3},
        ]
        res_org = verify_economics_forensics(mode="event_study_pretrend_uniformity", pretrend_estimates=organic_leads)
        self.assertEqual(res_org["verdict_code"], "REPRODUCED_CLEAN")

        # 2. Synthetic panel constant-growth trajectories in .dta
        ents, yrs, vals = [], [], []
        for e in range(10):
            base = 100.0 + 13.7 * e
            for t in range(6):
                ents.append(f"E{e:02d}")
                yrs.append(1950 + t)
                vals.append(base * (1.05 ** t))
        synth_dta = _build_stata_118_dta([("firm", "str:6", ents), ("year", "long", yrs), ("sales", "double", vals)])
        res_panel = verify_economics_forensics(
            mode="synthetic_panel_trajectory",
            raw_bytes=synth_dta,
            filename="synth.dta",
            entity_col="firm",
            time_col="year",
            value_col="sales",
        )
        self.assertEqual(res_panel["verdict_code"], "PANEL_OR_DID_DATA_ANOMALY")
        self.assertGreaterEqual(res_panel["constant_growth_count"], 5)

        rng = np.random.default_rng(7)
        vals_org = [float(100.0 + 10.0 * e + rng.normal(0, 15.0)) for e in range(10) for _ in range(6)]
        org_dta = _build_stata_118_dta([("firm", "str:6", ents), ("year", "long", yrs), ("sales", "double", vals_org)])
        res_panel_clean = verify_economics_forensics(
            mode="synthetic_panel_trajectory",
            raw_bytes=org_dta,
            filename="org.dta",
            entity_col="firm",
            time_col="year",
            value_col="sales",
        )
        self.assertEqual(res_panel_clean["verdict_code"], "REPRODUCED_CLEAN")

        # 3. Cross-table sample conservation
        res_drop = verify_economics_forensics(
            mode="cross_table_sample_conservation",
            table_a_n=3655,
            table_b_n=1850,
            discloses_sample_restriction=False,
        )
        self.assertEqual(res_drop["verdict_code"], "PANEL_OR_DID_DATA_ANOMALY")
        res_drop_ok = verify_economics_forensics(
            mode="cross_table_sample_conservation",
            table_a_n=3655,
            table_b_n=1850,
            paper_full_text="Table 2 is restricted to the balanced panel after dropping missing values.",
        )
        self.assertEqual(res_drop_ok["verdict_code"], "REPRODUCED_CLEAN")

        # 4. Historical/administrative ground-truth contradiction
        canon_text = "Official Marshall Plan registry lists 410 participating enterprises across 12 northern provinces starting in 1952."
        res_hist = verify_economics_forensics(
            mode="historical_or_administrative_ground_truth",
            canonical_record_text=canon_text,
            canonical_quote="410 participating enterprises",
            claimed_count=3655,
            canonical_ceiling_count=410,
            claimed_effective_year=1948,
            canonical_effective_year=1952,
            claimed_eligible_units=["Lombardy", "Piedmont", "Sicily", "Calabria"],
            canonical_eligible_units=["Lombardy", "Piedmont"],
        )
        self.assertEqual(res_hist["verdict_code"], "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION")
        self.assertEqual(len(res_hist["contradictions"]), 3)

        res_hist_ok = verify_economics_forensics(
            mode="historical_or_administrative_ground_truth",
            canonical_record_text=canon_text,
            canonical_quote="410 participating enterprises",
            claimed_count=390,
            canonical_ceiling_count=410,
            claimed_effective_year=1952,
            canonical_effective_year=1952,
        )
        self.assertEqual(res_hist_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_working_paper_raw_data_diff_and_cross_paper_microdata_reuse(self) -> None:
        rng = np.random.default_rng(123)
        wp_y = rng.normal(10.0, 2.0, size=60).tolist()
        pub_y = rng.normal(18.0, 5.0, size=90).tolist()
        wp_dta = _build_stata_118_dta([("output", "double", wp_y)])
        pub_dta = _build_stata_118_dta([("output", "double", pub_y)])

        diff_res = verify_working_paper_raw_data_diff(
            working_paper_bytes=wp_dta,
            working_paper_filename="wp.dta",
            published_bytes=pub_dta,
            published_filename="pub.dta",
            discloses_version_change=False,
        )
        self.assertEqual(diff_res["verdict_code"], "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT")
        self.assertTrue(diff_res["divergences"])

        diff_clean = verify_working_paper_raw_data_diff(
            working_paper_bytes=wp_dta,
            working_paper_filename="wp.dta",
            published_bytes=pub_dta,
            published_filename="pub.dta",
            discloses_version_change=True,
        )
        self.assertEqual(diff_clean["verdict_code"], "REPRODUCED_CLEAN")

        # Cross-paper affine-rescaled microdata column reuse
        col_a = rng.normal(100.0, 20.0, size=50).round(5).tolist()
        col_b = [round(1.15 * x + 12.5, 5) for x in col_a]
        dta_a = _build_stata_118_dta([("rev_1952", "double", col_a)])
        dta_b = _build_stata_118_dta([("sales_1944", "double", col_b)])
        reuse_res = verify_portfolio_reuse(
            mode="cross_paper_microdata_reuse",
            dataset_a_bytes=dta_a,
            dataset_b_bytes=dta_b,
            dataset_a_filename="paper_a.dta",
            dataset_b_filename="paper_b.dta",
            paper_a_id="paper_a",
            paper_b_id="paper_b",
            disjoint_cohorts_verified=True,
        )
        self.assertEqual(reuse_res["verdict_code"], "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY")
        self.assertGreaterEqual(reuse_res["cloned_columns"][0]["r_squared"], 0.9999)

        col_ind = rng.normal(100.0, 20.0, size=50).round(5).tolist()
        dta_ind = _build_stata_118_dta([("sales_1944", "double", col_ind)])
        reuse_clean = verify_portfolio_reuse(
            mode="cross_paper_microdata_reuse",
            dataset_a_bytes=dta_a,
            dataset_b_bytes=dta_ind,
            dataset_a_filename="paper_a.dta",
            dataset_b_filename="paper_ind.dta",
            disjoint_cohorts_verified=True,
        )
        self.assertEqual(reuse_clean["verdict_code"], "REPRODUCED_CLEAN")

    def test_document_provenance_pdf_ocr_guard_image_and_rebuttal_screening(self) -> None:
        # 1. Visible post-dated Calibri font + Word creator on claimed 1955 archival PDF
        bad_pdf = _build_minimal_pdf("Archival letter 1955", font_name="Calibri", creator="Microsoft Word 2019", invisible_ocr=False)
        res_bad = verify_document_provenance(bad_pdf, filename="exhibit_1955.pdf", claimed_origin_year=1955)
        self.assertEqual(res_bad["verdict_code"], "DOCUMENT_PROVENANCE_ANACHRONISM")
        self.assertIn("visible_post_dated_digital_font", res_bad["anomaly_reasons"])

        # 2. Invisible 3 Tr OCR text layer on a genuine scanned historical PDF MUST pass clean
        ocr_pdf = _build_minimal_pdf("OCR layer text 1955", font_name="Calibri", creator="ABBYY FineReader", invisible_ocr=True)
        res_ocr = verify_document_provenance(ocr_pdf, filename="scan_1955_ocr.pdf", claimed_origin_year=1955)
        self.assertEqual(res_ocr["verdict_code"], "REPRODUCED_CLEAN")
        self.assertTrue(res_ocr["ocr_only_document"])

        # 3. PNG with Adobe Photoshop software metadata on claimed raw archival scan
        img = Image.new("RGB", (64, 64), color=(240, 235, 220))
        meta = PngImagePlugin.PngInfo()
        meta.add_text("Software", "Adobe Photoshop 25.0")
        buf = io.BytesIO()
        img.save(buf, format="PNG", pnginfo=meta)
        res_img_bad = verify_document_provenance(buf.getvalue(), filename="archival_photo.png", claimed_raw_archival_scan=True)
        self.assertEqual(res_img_bad["verdict_code"], "DOCUMENT_PROVENANCE_ANACHRONISM")

        buf_clean = io.BytesIO()
        img.save(buf_clean, format="PNG")
        res_img_ok = verify_document_provenance(buf_clean.getvalue(), filename="raw_scan.png", claimed_raw_archival_scan=True)
        self.assertEqual(res_img_ok["verdict_code"], "REPRODUCED_CLEAN")

        # 4. verify_rebuttal automatically screens PDF attachments and rejects provenance anachronisms
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            aud_dir = tmp_root / "audits" / "work-1"
            reb_dir = aud_dir / "rebuttals" / "reb-1"
            reb_dir.mkdir(parents=True)
            (aud_dir / "manifest.json").write_text('{"work_id":"work-1"}\n', encoding="utf-8")
            (reb_dir / "rebuttal.json").write_text(
                json.dumps(
                    {
                        "work_id": "work-1",
                        "rebuttal_id": "reb-1",
                        "rebuttal_type": "author_reply",
                        "claimed_outcome": "AUTHOR_CONTEXT_RECORDED_FINDING_STANDS",
                        "evidence": {"claimed_origin_year": 1955},
                    }
                )
                + "\n",
                encoding="utf-8",
                newline="\n",
            )
            (reb_dir / "rebuttal.md").write_text(
                " ".join(["Author response attaching an archival letter dated 1955 explaining original sampling records."] * 8) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            (reb_dir / "archival_1955.pdf").write_bytes(bad_pdf)
            ok, errs, rmeta = verify_rebuttal(tmp_root, "work-1", "reb-1", skip_timestamp=True)
            self.assertFalse(ok)
            self.assertTrue(any("document provenance verification" in e for e in errs), f"Unexpected errors: {errs}")
            self.assertEqual(rmeta["attachment_provenance"][0]["verdict_code"], "DOCUMENT_PROVENANCE_ANACHRONISM")

    def test_external_retraction_cascade_scoring_and_homonym_guard(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            (tmp_root / "catalog").mkdir(parents=True)
            (tmp_root / "catalog" / "external_retractions.json").write_text(
                json.dumps(
                    {
                        "schema": "academic-audit-external-retractions.v1",
                        "records": [
                            {
                                "doi": "10.1257/aer.20190001",
                                "title": "Retracted Management Study",
                                "authors": [{"name": "Elena Pellegrini", "orcid": "0000-0002-1111-2222"}],
                                "source": "openalex_is_retracted",
                            },
                            {
                                "doi": "10.1000/homonym-retracted",
                                "title": "Retracted Homonym Paper",
                                "authors": [{"name": "J. Smith"}],
                                "source": "openalex_is_retracted",
                            },
                        ],
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            works = [
                {
                    "id": "econ-sibling",
                    "track": "applied-econ",
                    "title": "Productivity Spillovers in Historical Manufacturing",
                    "doi": "10.1086/700002",
                    "oa_pdf_url": "https://example.org/p.pdf",
                    "journal_name": "Journal of Political Economy",
                    "pub_year": 2021,
                    "cited_by_count": 80,
                    "authors": [{"name": "Elena Pellegrini", "orcid": "0000-0002-1111-2222"}],
                },
                {
                    "id": "econ-homonym",
                    "track": "applied-econ",
                    "title": "Unrelated Trade Policy Study",
                    "doi": "10.1086/700003",
                    "oa_pdf_url": "https://example.org/q.pdf",
                    "journal_name": "Journal of Political Economy",
                    "pub_year": 2021,
                    "cited_by_count": 80,
                    "authors": [{"name": "J. Smith"}],
                },
            ]
            scored = score_catalog_works(tmp_root, works=works, audits=[], check_local_precheck=False)
            by_id = {x["work_id"]: x for x in scored}
            self.assertGreater(by_id["econ-sibling"]["score_components"]["external_retraction_cascade"], 15.0)
            self.assertEqual(by_id["econ-homonym"]["score_components"]["external_retraction_cascade"], 0.0)
            self.assertGreater(by_id["econ-sibling"]["priority_score"], by_id["econ-homonym"]["priority_score"])

    def test_law_review_frd_regex_and_multicase_disambiguation(self) -> None:
        cites = extract_bluebook_citations("See In re Enron Corp., 243 F.R.D. 393, 399-400 (S.D. Tex. 2007).")
        self.assertEqual(len(cites), 1)
        self.assertEqual(cites[0]["reporter"], "F.R.D.")
        self.assertEqual(cites[0]["volume"], "243")
        self.assertEqual(cites[0]["first_page"], "393")

        # Multi-case reporter page 680 F.2d 647: 0647-01 is NLRB v. Doral, 0647-02 is Reygo Pacific
        meta_json = json.dumps(
            [
                {"file_name": "0647-01", "first_page": "647", "name": "National Labor Relations Board v. Doral Building Services", "name_abbreviation": "NLRB v. Doral"},
                {"file_name": "0647-02", "first_page": "647", "name": "Reygo Pacific Corp. v. Johnston Pump Co.", "name_abbreviation": "Reygo Pacific Corp. v. Johnston Pump Co."},
            ]
        ).encode("utf-8")
        case_02 = json.dumps(
            {
                "id": 9992,
                "name": "Reygo Pacific Corp. v. Johnston Pump Co.",
                "name_abbreviation": "Reygo Pacific Corp. v. Johnston Pump Co.",
                "decision_date": "1982-06-28",
                "first_page": "647",
                "last_page": "650",
                "citations": [{"cite": "680 F.2d 647"}],
                "casebody": {"opinions": [{"text": "We reverse the discovery sanction."}]},
            }
        ).encode("utf-8")

        def _fake_get(url: str, **kwargs) -> bytes:
            if url.endswith("CasesMetadata.json"):
                return meta_json
            if url.endswith("0647-02.json"):
                return case_02
            raise RuntimeError(f"Unexpected URL: {url}")

        with tempfile.TemporaryDirectory() as td:
            with mock.patch("forensics.source_anchor._http_get_browser_ua", side_effect=_fake_get):
                raw, _, sha_hex = fetch_canonical_caselaw_snapshot(
                    "680 F.2d 647",
                    cache_dir=Path(td),
                    case_name_hint="Reygo Pacific",
                )
            parsed = json.loads(raw.decode("utf-8"))
            self.assertEqual(len(sha_hex), 64)
            self.assertIn("0647-02.json", parsed["source_url"])
            self.assertIn("Reygo Pacific", parsed["name"])

    def test_gate_a_and_b_end_to_end_new_checks_and_desk_cli(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            cache_dir = tmp_root / "cache"
            cache_dir.mkdir(parents=True)
            bundle_dir = tmp_root / "audits" / "econ-demo"
            (bundle_dir / "diagrams").mkdir(parents=True)

            bad_pdf = _build_minimal_pdf("Archival memo 1955", font_name="Calibri", creator="Microsoft Word 2019", invisible_ocr=False)
            (cache_dir / "exhibit_1955.pdf").write_bytes(bad_pdf)
            xml_bytes = b"<article><body><p>Pre-treatment leads in Table 3 show betas near zero.</p></body></article>"
            (cache_dir / "paper.xml").write_bytes(xml_bytes)

            snap = {
                "work_id": "econ-demo",
                "sources": [
                    {"id": "paper_xml", "kind": "inline_fixture_xml", "local_file": "paper.xml", "sha256": sha256_bytes(xml_bytes)},
                    {"id": "exhibit_pdf", "kind": "inline_fixture_xml", "local_file": "exhibit_1955.pdf", "sha256": sha256_bytes(bad_pdf)},
                ],
            }
            proof = {
                "work_id": "econ-demo",
                "track": "applied-econ",
                "overall_verdict": "FINDING_CONFIRMED",
                "checks": [
                    {
                        "id": "chk_pretrend",
                        "check_type": "economics_forensics",
                        "claimed_verdict": "PANEL_OR_DID_DATA_ANOMALY",
                        "source_locator": {
                            "source_id": "paper_xml",
                            "source_kind": "jats_xml",
                            "verbatim_quote": "Pre-treatment leads in Table 3 show betas near zero.",
                        },
                        "params": {
                            "mode": "event_study_pretrend_uniformity",
                            "pretrend_estimates": [
                                {"period": -i, "beta": 0.0001 * ((-1) ** i), "se": 0.120, "decimals": 4}
                                for i in range(1, 13)
                            ],
                        },
                        "falsification_checks": {
                            "panel_definition_and_sample_restriction_checked": True,
                            "interpolation_or_smoothing_disclosure_searched": True,
                            "table_or_methods_quote": "Table 3 event-study pre-trends.",
                        },
                    },
                    {
                        "id": "chk_prov",
                        "check_type": "document_provenance",
                        "claimed_verdict": "DOCUMENT_PROVENANCE_ANACHRONISM",
                        "source_locator": {
                            "source_id": "paper_xml",
                            "source_kind": "jats_xml",
                            "verbatim_quote": "Pre-treatment leads in Table 3 show betas near zero.",
                        },
                        "params": {
                            "document_source_id": "exhibit_pdf",
                            "filename": "exhibit_1955.pdf",
                            "claimed_origin_year": 1955,
                        },
                        "falsification_checks": {
                            "ocr_invisible_layer_excluded": True,
                            "claimed_document_origin_date_verified": True,
                            "document_provenance_quote": "Claimed 1955 archival memorandum.",
                        },
                    },
                ],
            }
            (bundle_dir / "source_snapshot.json").write_text(json.dumps(snap, indent=2) + "\n", encoding="utf-8")
            (bundle_dir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")
            (bundle_dir / "diagrams" / "diag.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"></svg>\n', encoding="utf-8")
            filler = " ".join(["verification"] * 430)
            report_md = (
                "## Target Work & Canonical Source Anchors\nAnchor text.\n\n"
                "## Audited Claims & Verbatim Quotes\nQuote text.\n\n"
                "## Deterministic Forensic Verification\n![Diagram](diagrams/diag.svg)\n\n"
                f"## Counterfactual Mechanism & Sensitivity Analysis\n{filler}\n\n"
                "## Falsification Checks & Alternative Explanations\nChecked.\n\n"
                "## Limitations & Scope of Verdict\nScoped.\n"
            )
            (bundle_dir / "report.md").write_text(report_md, encoding="utf-8", newline="\n")

            ok_a, errs_a, meta_a = _run_gate_a(ROOT, "econ-demo", bundle_dir, cache_dir, live_fetch=False)
            self.assertTrue(ok_a, f"Gate A failed: {errs_a}")
            self.assertIn("PANEL_OR_DID_DATA_ANOMALY", meta_a["verdict_codes"])
            self.assertIn("DOCUMENT_PROVENANCE_ANACHRONISM", meta_a["verdict_codes"])

            ok_b, errs_b = _run_gate_b(ROOT, bundle_dir)
            self.assertTrue(ok_b, f"Gate B failed: {errs_b}")

            # Smoke test desk.py author-data-sweep & econ-feed offline
            ds_dir = tmp_root / "sweep_inputs"
            ds_dir.mkdir()
            rng = np.random.default_rng(9)
            base_v = rng.normal(50.0, 10.0, size=30).round(4).tolist()
            (ds_dir / "paper1.dta").write_bytes(_build_stata_118_dta([("sales", "double", base_v)]))
            (ds_dir / "paper2.dta").write_bytes(_build_stata_118_dta([("rev", "double", [round(2.0 * x + 1.0, 4) for x in base_v])]))
            (ds_dir / "memo1955.pdf").write_bytes(bad_pdf)

            rc_sweep = desk.main(["author-data-sweep", "test-author", "--datasets-dir", str(ds_dir), "--claimed-origin-year", "1955", "--json"])
            self.assertEqual(rc_sweep, 0)

            offline_json = tmp_root / "econ_offline.json"
            offline_json.write_text(
                json.dumps({"results": [{"doi": "10.1257/aer.20200001", "title": "Historical Study", "publication_year": 2020, "cited_by_count": 40, "is_retracted": False}]}),
                encoding="utf-8",
            )
            rc_feed = desk.main(["econ-feed", "--offline-json", str(offline_json), "--json"])
            self.assertEqual(rc_feed, 0)


if __name__ == "__main__":
    unittest.main()
