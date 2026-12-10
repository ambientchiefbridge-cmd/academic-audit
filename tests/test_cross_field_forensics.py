#!/usr/bin/env python3
"""Offline unit tests for cross-field forensics: .sav/.rds, generalized registries, PDF vector/JCAMP,
bio reagents/cell lines/GEO, clinical/psych algebra, STEM/ML/chemistry/physics, and archival humanities."""
from __future__ import annotations

import gzip
import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.archival_humanities_forensics import verify_archival_humanities_forensics  # noqa: E402
from forensics.bio_reagent_forensics import verify_bio_reagent_forensics  # noqa: E402
from forensics.clinical_psych_algebra import verify_clinical_psych_algebra  # noqa: E402
from forensics.pdf_vector_forensics import verify_pdf_vector_forensics  # noqa: E402
from forensics.registry_diff import verify_trial_registry_alignment  # noqa: E402
from forensics.source_anchor import ALLOWED_PUBLIC_BLOB_HOSTS, sha256_bytes  # noqa: E402
from forensics.spreadsheet_forensics import (  # noqa: E402
    parse_r_rds_bytes,
    parse_spss_sav_bytes,
    verify_spreadsheet_forensics,
)
from forensics.stem_metrics_forensics import verify_stem_metrics_forensics  # noqa: E402
from verify_audit import _run_gate_a, _run_gate_b  # noqa: E402


def _build_spss_sav(columns: list[tuple[str, list[float]]]) -> bytes:
    """Build a valid uncompressed little-endian SPSS .sav ($FL2) file with numeric columns."""
    n_vars = len(columns)
    n_cases = len(columns[0][1]) if columns else 0
    hdr = bytearray(176)
    hdr[0:4] = b"$FL2"
    hdr[4:64] = b"@(#) SPSS DATA FILE".ljust(60, b" ")
    struct.pack_into("<iiiiii", hdr, 64, 2, n_vars, 0, 0, n_cases, 0)
    struct.pack_into("<d", hdr, 88, 100.0)

    body = bytearray()
    for name, _ in columns:
        body.extend(struct.pack("<iiiiii", 2, 0, 0, 0, 0, 0))
        body.extend(name.encode("latin-1")[:8].ljust(8, b" "))
    body.extend(struct.pack("<ii", 999, 0))
    for r_idx in range(n_cases):
        for _, vals in columns:
            body.extend(struct.pack("<d", float(vals[r_idx])))
    return bytes(hdr) + bytes(body)


def _build_r_rds_dataframe(columns: list[tuple[str, list[float]]]) -> bytes:
    """Build a valid gzipped R XDR v2 .rds data.frame (VECSXP with REALSXP columns + names attr)."""
    buf = bytearray()
    buf.extend(b"X\n")
    buf.extend(struct.pack(">iii", 2, 0x00040300, 0x00030500))

    def _pack_charsxp(s: str) -> bytes:
        b = s.encode("utf-8")
        return struct.pack(">ii", 9, len(b)) + b

    def _pack_symsxp(s: str) -> bytes:
        return struct.pack(">i", 1) + _pack_charsxp(s)

    # VECSXP (19) with has_attr bit (1 << 9 = 512)
    buf.extend(struct.pack(">ii", 19 | (1 << 9), len(columns)))
    for _, vals in columns:
        buf.extend(struct.pack(">ii", 14, len(vals)))
        for v in vals:
            buf.extend(struct.pack(">d", float(v)))

    # Attribute LISTSXP (2) with has_tag (1 << 10 = 1024), tag = SYMSXP("names"), car = STRSXP(col_names), cdr = NIL (254)
    buf.extend(struct.pack(">i", 2 | (1 << 10)))
    buf.extend(_pack_symsxp("names"))
    buf.extend(struct.pack(">ii", 16, len(columns)))
    for name, _ in columns:
        buf.extend(_pack_charsxp(name))
    buf.extend(struct.pack(">i", 254))
    return gzip.compress(bytes(buf))


def _build_vector_pdf(stream_bytes: bytes, xobjects: dict[str, bytes] | None = None) -> bytes:
    """Build a valid minimal single-page PDF with arbitrary vector drawing stream and optional Image XObjects."""
    objs: list[bytes] = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
    ]
    xobj_entries = []
    extra_objs: list[bytes] = []
    next_id = 5
    for xname, xdata in (xobjects or {}).items():
        xobj_entries.append(f"/{xname} {next_id} 0 R")
        extra_objs.append(
            f"{next_id} 0 obj\n<< /Type /XObject /Subtype /Image /Width 64 /Height 64 /ColorSpace /DeviceGray /BitsPerComponent 8 /Length {len(xdata)} >>\nstream\n".encode("ascii")
            + xdata
            + b"\nendstream\nendobj\n"
        )
        next_id += 1
    res_str = f"<< /XObject << {' '.join(xobj_entries)} >> >>" if xobj_entries else "<< >>"
    objs.append(
        f"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources {res_str} /Contents 4 0 R >>\nendobj\n".encode("ascii")
    )
    objs.append(
        f"4 0 obj\n<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii")
        + stream_bytes
        + b"\nendstream\nendobj\n"
    )
    objs.extend(extra_objs)

    out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for o in objs:
        offsets.append(len(out))
        out.extend(o)
    xref = len(out)
    out.extend(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii"))
    return bytes(out)


class TestCrossFieldForensics(unittest.TestCase):
    def test_cross_field_hosts_and_spss_sav_r_rds_parsers(self) -> None:
        for h in (
            "eutils.ncbi.nlm.nih.gov", "rest.ensembl.org", "web.expasy.org", "www.crd.york.ac.uk",
            "www.isrctn.com", "aspredicted.org", "www.socialscienceregistry.org", "huggingface.co",
            "arxiv.org", "crystallography.net", "chroniclingamerica.loc.gov", "archive.org",
        ):
            self.assertIn(h, ALLOWED_PUBLIC_BLOB_HOSTS)

        rng = np.random.default_rng(17)
        n = 35
        cols = [(f"v{i}", rng.normal(50.0 + 10.0 * i, 8.0, size=n).round(4).tolist()) for i in range(5)]

        sav_clean = _build_spss_sav(cols)
        sav_rows = parse_spss_sav_bytes(sav_clean)
        self.assertEqual(sav_rows[0], ["v0", "v1", "v2", "v3", "v4"])
        self.assertEqual(len(sav_rows), n + 1)
        self.assertEqual(verify_spreadsheet_forensics(sav_clean, filename="study.sav")["detected_format"], "spss_sav")
        self.assertEqual(verify_spreadsheet_forensics(sav_clean, filename="study.sav")["verdict_code"], "REPRODUCED_CLEAN")

        rds_clean = _build_r_rds_dataframe(cols)
        rds_rows = parse_r_rds_bytes(rds_clean)
        self.assertEqual(rds_rows[0], ["v0", "v1", "v2", "v3", "v4"])
        self.assertEqual(verify_spreadsheet_forensics(rds_clean, filename="study.rds")["detected_format"], "r_rds")
        self.assertEqual(verify_spreadsheet_forensics(rds_clean, filename="study.rds")["verdict_code"], "REPRODUCED_CLEAN")

        # Tamper 8 rows with constant offset across all 5 columns and test both .sav and .rds
        t_cols = [(nm, list(vs)) for nm, vs in cols]
        for k in range(8):
            for _, vs in t_cols:
                vs[18 + k] = round(vs[k] + 3.5, 4)
        self.assertEqual(
            verify_spreadsheet_forensics(_build_spss_sav(t_cols), filename="tamper.sav")["verdict_code"],
            "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY",
        )
        self.assertEqual(
            verify_spreadsheet_forensics(_build_r_rds_dataframe(t_cols), filename="tamper.rds")["verdict_code"],
            "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY",
        )

    def test_generalized_preregistration_prospero_isrctn_aea(self) -> None:
        prospero_obj = {
            "registry_type": "prospero",
            "registration_id": "CRD42023400001",
            "primary_outcomes": ["All-cause mortality at 12 months"],
            "enrollment": 1200,
            "start_date": "2023-01-01",
            "registration_date": "2023-01-10",
        }
        res_div = verify_trial_registry_alignment(
            prospero_obj,
            {"published_primary_outcomes": ["Self-reported fatigue score"], "analyzed_n": 600, "disclosed_in_paper": False},
        )
        self.assertEqual(res_div["verdict_code"], "REGISTERED_ENDPOINT_DIVERGENCE")

        aea_obj = {
            "registry_type": "aea_rct",
            "registration_id": "AEARCTR-0009999",
            "primary_outcomes": ["Household quarterly earnings in USD"],
            "enrollment": 800,
            "start_date": "2022-05-01",
            "registration_date": "2022-04-20",
        }
        res_ok = verify_trial_registry_alignment(
            aea_obj,
            {"published_primary_outcomes": ["Household quarterly earnings in USD"], "analyzed_n": 760},
        )
        self.assertEqual(res_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_pdf_vector_curves_xobject_masking_and_jcamp_spectra(self) -> None:
        # 1. Cloned affine-rescaled 1D vector curve inside a PDF
        xs = np.linspace(50.0, 250.0, 40)
        ys1 = 300.0 + 25.0 * np.sin(xs / 14.0) + 12.0 * np.cos(xs / 7.0) + 5.0 * np.sin(xs / 3.5)
        ys2 = 120.0 + 1.4 * ys1  # translated & rescaled clone
        ops = [f"{xs[0]:.2f} {ys1[0]:.2f} m"] + [f"{x:.2f} {y:.2f} l" for x, y in zip(xs[1:], ys1[1:])] + ["S"]
        ops += [f"{xs[0]:.2f} {ys2[0]:.2f} m"] + [f"{x:.2f} {y:.2f} l" for x, y in zip(xs[1:], ys2[1:])] + ["S"]
        vec_pdf = _build_vector_pdf("\n".join(ops).encode("ascii"))
        res_vec = verify_pdf_vector_forensics(mode="vector_curve_cloning", pdf_bytes=vec_pdf)
        self.assertEqual(res_vec["verdict_code"], "VECTOR_CURVE_OR_MASKING_ANOMALY")
        self.assertTrue(res_vec["cloned_curve_pairs"])

        # 2. Duplicated XObject image binary + opaque white masking rectangle over embedded blot image
        img_blob = bytes([i % 251 for i in range(4096)])
        mask_stream = b"q 200 0 0 150 50 400 cm /Im1 Do Q\n1 1 1 rg 80 430 40 30 re f\n"
        mask_pdf = _build_vector_pdf(mask_stream, xobjects={"Im1": img_blob, "Im2": img_blob})
        res_mask = verify_pdf_vector_forensics(mode="pdf_xobject_or_mask_tamper", pdf_bytes=mask_pdf)
        self.assertEqual(res_mask["verdict_code"], "VECTOR_CURVE_OR_MASKING_ANOMALY")
        self.assertTrue(res_mask["duplicated_xobjects"])
        self.assertTrue(res_mask["white_masking_rectangles"])

        # 3. JCAMP-DX spectrum with repeated noise window & flatline
        rng = np.random.default_rng(5)
        seg = (50.0 + rng.normal(0.0, 4.0, size=35)).tolist()
        jdx_vals = seg + [25.0] * 45 + seg
        jdx_lines = ["##TITLE=Test XPS", "##XYDATA=(X++(Y..Y))"] + [f"{100 + i} {v:.5f}" for i, v in enumerate(jdx_vals)] + ["##END="]
        res_jdx = verify_pdf_vector_forensics(mode="jcamp_spectral_cloning", raw_bytes="\n".join(jdx_lines).encode("ascii"))
        self.assertEqual(res_jdx["verdict_code"], "VECTOR_CURVE_OR_MASKING_ANOMALY")
        self.assertTrue(res_jdx["flatline_anomaly"])
        self.assertTrue(res_jdx["cloned_spectral_windows"])

        clean_vals = (50.0 + rng.normal(0.0, 4.0, size=110)).tolist()
        jdx_clean = ["##TITLE=Clean XPS", "##XYDATA=(X++(Y..Y))"] + [f"{100 + i} {v:.5f}" for i, v in enumerate(clean_vals)] + ["##END="]
        self.assertEqual(
            verify_pdf_vector_forensics(mode="jcamp_spectral_cloning", raw_bytes="\n".join(jdx_clean).encode("ascii"))["verdict_code"],
            "REPRODUCED_CLEAN",
        )

    def test_bio_reagent_primers_cell_lines_and_geo(self) -> None:
        # 1. Primer pair exact match vs wrong gene & non-targeting control hitting real gene
        target_seq = "ATGCTAGCTAGCTGATCGATCGTAGCTAGCTAGCTAGCTACGATCGATCGATCGATGCTAGCTAGCTGATCGATCG"
        fwd = target_seq[:20]
        rev_ok = target_seq[-20:].translate(str.maketrans("ACGT", "TGCA"))[::-1]
        self.assertEqual(
            verify_bio_reagent_forensics(
                mode="nucleotide_reagent_mismatch",
                reagent_kind="primer_pair",
                claimed_gene="TP53",
                forward_seq=fwd,
                reverse_seq=rev_ok,
                canonical_target_sequence=target_seq,
                claimed_amplicon_bp=len(target_seq),
            )["verdict_code"],
            "REPRODUCED_CLEAN",
        )
        res_ntc = verify_bio_reagent_forensics(
            mode="nucleotide_reagent_mismatch",
            reagent_kind="sirna",
            reagent_seq="ATGCTAGCTAGCTGATCGAT",
            claimed_non_targeting_control=True,
            canonical_actual_hit_sequence=target_seq,
            actual_hit_gene="TP53",
        )
        self.assertEqual(res_ntc["verdict_code"], "NUCLEOTIDE_REAGENT_MISMATCH")

        # 2. Misidentified cell line L-02 claimed as normal hepatocyte
        self.assertEqual(
            verify_bio_reagent_forensics(
                mode="misidentified_cell_line",
                cell_line_name="L-02",
                claimed_tissue_or_cancer="normal human hepatocyte",
            )["verdict_code"],
            "MISIDENTIFIED_CELL_LINE_OR_ACCESSION",
        )
        self.assertEqual(
            verify_bio_reagent_forensics(
                mode="misidentified_cell_line",
                cell_line_name="L-02",
                claimed_tissue_or_cancer="normal human hepatocyte",
                paper_full_text="We acknowledge L-02 is a known HeLa cross-contaminated line per ICLAC.",
            )["verdict_code"],
            "REPRODUCED_CLEAN",
        )

        # 3. GEO accession sample count & organism contradiction
        geo_obj = {"accession": "GSE99999", "sample_count": 24, "organism": "Mus musculus", "title": "Mouse liver transcriptomics"}
        self.assertEqual(
            verify_bio_reagent_forensics(
                mode="geo_sra_accession_mismatch",
                accession="GSE99999",
                canonical_record_obj=geo_obj,
                claimed_sample_n=120,
                claimed_organism="Homo sapiens",
                claimed_tissue_or_disease="glioblastoma",
            )["verdict_code"],
            "MISIDENTIFIED_CELL_LINE_OR_ACCESSION",
        )

    def test_clinical_meta_consort_sem_cronbach_and_survey_tamper(self) -> None:
        # 1. Meta-analysis recalculation + retracted-study removal flip
        studies = [
            {"effect": 0.05, "se": 0.12},
            {"effect": 0.08, "se": 0.11},
            {"effect": 0.02, "se": 0.13},
            {"effect": 0.95, "se": 0.08},  # retracted outlier driving significance
        ]
        res_meta_bad = verify_clinical_psych_algebra(
            mode="meta_analysis_recalculation",
            studies=studies,
            reported_pooled_effect=0.65,
            model="fixed",
            exclude_retracted_indices=[3],
        )
        self.assertEqual(res_meta_bad["verdict_code"], "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY")

        # 2. CONSORT & KM risk-table violation + IRB inversion
        res_cons = verify_clinical_psych_algebra(
            mode="consort_and_km_conservation",
            screened_n=300,
            excluded_n=80,
            randomized_n=250,
            km_risk_tables=[{"arm": "Treatment", "at_risk": [100, 82, 85, 60]}],
            irb_approval_date="2023-06-01",
            enrollment_start_date="2023-01-15",
        )
        self.assertEqual(res_cons["verdict_code"], "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY")
        self.assertEqual(len(res_cons["issues"]), 3)

        # 3. SEM RMSEA closed-form check & Cronbach's alpha
        self.assertEqual(
            verify_clinical_psych_algebra(mode="sem_cfa_fit_consistency", chi2=420.0, df=50, sample_n=200, reported_rmsea=0.041)["verdict_code"],
            "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY",
        )
        exact_rmsea = math.sqrt((420.0 - 50.0) / (50.0 * 199.0))
        self.assertEqual(
            verify_clinical_psych_algebra(mode="sem_cfa_fit_consistency", chi2=420.0, df=50, sample_n=200, reported_rmsea=round(exact_rmsea, 3))["verdict_code"],
            "REPRODUCED_CLEAN",
        )
        self.assertEqual(
            verify_clinical_psych_algebra(mode="cronbach_alpha_bounds", item_count_k=5, reported_alpha=0.92, mean_inter_item_r=0.20)["verdict_code"],
            "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY",
        )

        # 4. Qualtrics single-column independent sorting + impossible durations
        rng = np.random.default_rng(21)
        n = 30
        sorted_score = sorted(rng.normal(50.0, 10.0, size=n).round(3).tolist())
        u1 = rng.normal(20.0, 5.0, size=n).round(3).tolist()
        u2 = rng.normal(30.0, 6.0, size=n).round(3).tolist()
        csv_lines = ["resp_id,duration_sec,outcome_a,outcome_b,outcome_c"]
        for i in range(n):
            csv_lines.append(f"R{i:03d},5,{sorted_score[i]},{u1[i]},{u2[i]}")
        res_surv = verify_clinical_psych_algebra(
            mode="survey_sort_and_timestamp_tamper",
            raw_bytes="\n".join(csv_lines).encode("utf-8"),
            filename="qualtrics.csv",
            id_col="resp_id",
            duration_col="duration_sec",
            item_count=50,
        )
        self.assertEqual(res_surv["verdict_code"], "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY")
        self.assertEqual(len(res_surv["issues"]), 2)

    def test_stem_ml_chemistry_cif_and_physical_bounds(self) -> None:
        # 1. Classification F1 / confusion matrix
        self.assertEqual(
            verify_stem_metrics_forensics(mode="classification_metric_algebra", reported_precision=0.80, reported_recall=0.60, reported_f1=0.85)["verdict_code"],
            "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY",
        )
        self.assertEqual(
            verify_stem_metrics_forensics(mode="classification_metric_algebra", tp=40, fp=10, tn=45, fn=5, reported_accuracy=0.85, reported_precision=0.80, reported_recall=0.889, reported_f1=0.842)["verdict_code"],
            "REPRODUCED_CLEAN",
        )

        # 2. Notebook unexecuted output + train/test split leakage
        nb = {"cells": [{"cell_type": "code", "execution_count": None, "source": ["print(0.99)"], "outputs": [{"output_type": "stream", "text": ["0.99"]}]}]}
        tr_csv = "x,y\n" + "\n".join(f"row_{i},{i % 2}" for i in range(40))
        te_csv = "x,y\n" + "\n".join(f"row_{i},{i % 2}" for i in range(10)) + "\n" + "\n".join(f"new_{i},1" for i in range(10))
        res_nb = verify_stem_metrics_forensics(
            mode="notebook_and_split_integrity",
            ipynb_bytes=json.dumps(nb).encode("utf-8"),
            train_bytes=tr_csv.encode("utf-8"),
            test_bytes=te_csv.encode("utf-8"),
        )
        self.assertEqual(res_nb["verdict_code"], "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY")
        self.assertEqual(len(res_nb["issues"]), 2)

        # 3. Copied baseline table drift
        self.assertEqual(
            verify_stem_metrics_forensics(
                mode="copied_baseline_table_drift",
                prior_paper_text="Table 1 shows ResNet-50 achieves 76.2% Top-1 accuracy.",
                comparisons=[{"metric": "ResNet-50 Top-1", "target_reported_baseline": 71.0, "prior_canonical_score": 76.2}],
            )["verdict_code"],
            "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY",
        )

        # 4. Aspirin C9H8O4 elemental analysis, HRMS, and .cif clash
        # Aspirin: C=60.00%, H=4.48%, O=35.52%; [M+H]+ = 181.04954 Da
        self.assertEqual(
            verify_stem_metrics_forensics(
                mode="chemical_stoichiometry_and_hrms",
                formula="C9H8O4",
                reported_elemental_pct={"C": 60.05, "H": 4.50},
                hrms_ion="[M+H]+",
                reported_hrms_mz=181.0496,
            )["verdict_code"],
            "REPRODUCED_CLEAN",
        )
        bad_cif = (
            "data_test\n_cell_length_a 10.0\n_cell_length_b 10.0\n_cell_length_c 10.0\n"
            "_refine_ls_R_factor_gt 0.085\nloop_\n_atom_site_label\n_atom_site_fract_x\n_atom_site_fract_y\n_atom_site_fract_z\n"
            "C1 0.100 0.200 0.300\nC2 0.101 0.200 0.300\n"
        ).encode("ascii")
        res_chem_bad = verify_stem_metrics_forensics(
            mode="chemical_stoichiometry_and_hrms",
            formula="C9H8O4",
            reported_elemental_pct={"C": 65.50},
            hrms_ion="[M+H]+",
            reported_hrms_mz=181.2500,
            cif_bytes=bad_cif,
            reported_cif_r_factor=0.032,
        )
        self.assertEqual(res_chem_bad["verdict_code"], "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION")
        self.assertEqual(len(res_chem_bad["issues"]), 4)

        # 5. Physical device bounds (solar PCE, Faradaic > 100%, battery capacity > Faraday limit)
        res_phys_bad = verify_stem_metrics_forensics(
            mode="physical_device_bounds",
            jsc_ma_cm2=20.0,
            voc_v=1.0,
            ff=0.75,
            reported_pce_pct=22.5,
            reported_faradaic_efficiency_pct=114.0,
            reported_capacity_mah_g=500.0,
            electrons_transferred=1.0,
            active_molar_mass_g_mol=100.0,  # theoretical max = 268.01 mAh/g
        )
        self.assertEqual(res_phys_bad["verdict_code"], "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION")
        self.assertEqual(len(res_phys_bad["issues"]), 3)

    def test_archival_humanities_cross_language_and_primary_quote(self) -> None:
        german_src = (
            "Im Jahr 1848 berichtete Bismarck in Frankfurt, nachdem Metternich 1849 nach London floh, "
            "und 1862 diskutierte Lassalle in Berlin mit Engels 1864 in Manchester sowie Marx 1867 in Hamburg."
        )
        english_target = (
            "In 1848 Bismarck reported in Frankfurt after Metternich fled in 1849 to London, "
            "and in 1862 Lassalle debated in Berlin with Engels in 1864 in Manchester and Marx in 1867 in Hamburg."
        )
        res_xl = verify_archival_humanities_forensics(
            mode="cross_language_citation_and_entity_overlap",
            target_passage=english_target,
            prior_foreign_passage=german_src,
            target_pub_year=2018,
            prior_pub_year=1998,
            prior_author_surnames=["Keller"],
        )
        self.assertEqual(res_xl["verdict_code"], "CROSS_LANGUAGE_OVERLAP_ANOMALY")
        self.assertGreaterEqual(res_xl["ordered_lcs_length"], 10)

        canon_archive = "On March 4, 1892, the committee did not approve the tariff amendment and voted to table it indefinitely."
        res_pq = verify_archival_humanities_forensics(
            mode="primary_source_quote_verification",
            claimed_quote="the committee did approve the tariff amendment and voted to table it",
            canonical_primary_source_text=canon_archive,
            claimed_source_year=1895,
            canonical_source_year=1892,
        )
        self.assertEqual(res_pq["verdict_code"], "PRIMARY_SOURCE_MISQUOTATION")
        self.assertEqual(len(res_pq["issues"]), 2)

    def test_gate_a_and_b_end_to_end_all_five_new_check_types(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            cache_dir = tmp_root / "cache"
            cache_dir.mkdir(parents=True)
            bundle_dir = tmp_root / "audits" / "cross-demo"
            (bundle_dir / "diagrams").mkdir(parents=True)

            xml_bytes = b"<article><body><p>L-02 normal human hepatocytes showed RMSEA = 0.041 and PCE = 22.5%.</p></body></article>"
            (cache_dir / "paper.xml").write_bytes(xml_bytes)

            img_blob = bytes([i % 251 for i in range(4096)])
            mask_pdf = _build_vector_pdf(b"q 200 0 0 150 50 400 cm /Im1 Do Q\n1 1 1 rg 80 430 40 30 re f\n", xobjects={"Im1": img_blob})
            (cache_dir / "fig.pdf").write_bytes(mask_pdf)

            arch_bytes = b"The committee did not approve the tariff amendment in 1892."
            (cache_dir / "archive.txt").write_bytes(arch_bytes)

            loc = {
                "source_id": "paper_xml",
                "source_kind": "jats_xml",
                "verbatim_quote": "L-02 normal human hepatocytes showed RMSEA = 0.041 and PCE = 22.5%.",
            }
            snap = {
                "work_id": "cross-demo",
                "sources": [
                    {"id": "paper_xml", "kind": "inline_fixture_xml", "local_file": "paper.xml", "sha256": sha256_bytes(xml_bytes)},
                    {"id": "fig_pdf", "kind": "inline_fixture_xml", "local_file": "fig.pdf", "sha256": sha256_bytes(mask_pdf)},
                    {"id": "arch_txt", "kind": "inline_fixture_xml", "local_file": "archive.txt", "sha256": sha256_bytes(arch_bytes)},
                ],
            }
            proof = {
                "work_id": "cross-demo",
                "track": "preclinical-bio",
                "overall_verdict": "FINDING_CONFIRMED",
                "checks": [
                    {
                        "id": "c1",
                        "check_type": "pdf_vector_forensics",
                        "claimed_verdict": "VECTOR_CURVE_OR_MASKING_ANOMALY",
                        "source_locator": loc,
                        "params": {"mode": "pdf_xobject_or_mask_tamper", "pdf_source_id": "fig_pdf"},
                        "falsification_checks": {
                            "distinct_experimental_conditions_verified": True,
                            "figure_caption_and_source_verified": True,
                            "figure_caption_quote": "Figure 1 blot panel.",
                        },
                    },
                    {
                        "id": "c2",
                        "check_type": "bio_reagent_forensics",
                        "claimed_verdict": "MISIDENTIFIED_CELL_LINE_OR_ACCESSION",
                        "source_locator": loc,
                        "params": {"mode": "misidentified_cell_line", "cell_line_name": "L-02", "claimed_tissue_or_cancer": "normal human hepatocyte"},
                        "falsification_checks": {
                            "canonical_registry_or_accession_verified": True,
                            "misidentification_or_subset_disclosure_searched": True,
                            "methods_quote": "L-02 normal human hepatocytes.",
                        },
                    },
                    {
                        "id": "c3",
                        "check_type": "clinical_psych_algebra",
                        "claimed_verdict": "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY",
                        "source_locator": loc,
                        "params": {"mode": "sem_cfa_fit_consistency", "chi2": 420.0, "df": 50, "sample_n": 200, "reported_rmsea": 0.041},
                        "falsification_checks": {
                            "model_fit_or_raw_survey_verified": True,
                            "scale_or_sorting_disclosure_checked": True,
                            "table_or_methods_quote": "RMSEA = 0.041.",
                        },
                    },
                    {
                        "id": "c4",
                        "check_type": "stem_metrics_forensics",
                        "claimed_verdict": "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION",
                        "source_locator": loc,
                        "params": {"mode": "physical_device_bounds", "jsc_ma_cm2": 20.0, "voc_v": 1.0, "ff": 0.75, "reported_pce_pct": 22.5},
                        "falsification_checks": {
                            "formula_adduct_or_units_verified": True,
                            "measurement_conditions_checked": True,
                            "methods_or_table_quote": "PCE = 22.5%.",
                        },
                    },
                    {
                        "id": "c5",
                        "check_type": "archival_humanities_forensics",
                        "claimed_verdict": "PRIMARY_SOURCE_MISQUOTATION",
                        "source_locator": loc,
                        "params": {
                            "mode": "primary_source_quote_verification",
                            "canonical_source_id": "arch_txt",
                            "claimed_quote": "The committee did approve the tariff amendment in 1892.",
                        },
                        "falsification_checks": {
                            "canonical_archival_edition_verified": True,
                            "ocr_variant_or_translation_checked": True,
                            "claimed_and_canonical_quotes": "Claimed approve vs canonical did not approve.",
                        },
                    },
                ],
            }
            (bundle_dir / "source_snapshot.json").write_text(json.dumps(snap, indent=2) + "\n", encoding="utf-8", newline="\n")
            (bundle_dir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
            (bundle_dir / "diagrams" / "d.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"></svg>\n', encoding="utf-8", newline="\n")
            filler = " ".join(["verification"] * 430)
            report = (
                "## Target Work & Canonical Source Anchors\nAnchor.\n\n"
                "## Audited Claims & Verbatim Quotes\nQuote.\n\n"
                "## Deterministic Forensic Verification\n![D](diagrams/d.svg)\n\n"
                f"## Counterfactual Mechanism & Sensitivity Analysis\n{filler}\n\n"
                "## Falsification Checks & Alternative Explanations\nChecked.\n\n"
                "## Limitations & Scope of Verdict\nScoped.\n"
            )
            (bundle_dir / "report.md").write_text(report, encoding="utf-8", newline="\n")

            ok_a, errs_a, meta_a = _run_gate_a(ROOT, "cross-demo", bundle_dir, cache_dir, live_fetch=False)
            self.assertTrue(ok_a, f"Gate A failed: {errs_a}")
            self.assertEqual(len(meta_a["verdict_codes"]), 5)

            ok_b, errs_b = _run_gate_b(ROOT, bundle_dir)
            self.assertTrue(ok_b, f"Gate B failed: {errs_b}")


if __name__ == "__main__":
    unittest.main()
