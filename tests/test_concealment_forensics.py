#!/usr/bin/env python3
"""Unit tests for all 8 adversarial concealment forensic detectors and taxonomy/Gate-A wiring."""
from __future__ import annotations

import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.correlation_and_matrix import (  # noqa: E402
    extract_jats_correlation_matrices,
    verify_correlation_matrix_psd,
    verify_ols_from_correlations,
)
from forensics.funding_and_coi import (  # noqa: E402
    KNOWN_INDUSTRY_FUNDREF_PARENTS,
    verify_undisclosed_coi,
)
from forensics.plot_digitizer import verify_plot_geometry  # noqa: E402
from forensics.portfolio_and_figures import (  # noqa: E402
    scan_pmc_figure_set,
    verify_cross_paper_summary_reuse,
    verify_portfolio_carlisle_meta,
)
from forensics.registry_diff import (  # noqa: E402
    parse_historical_registry_snapshot,
    verify_trial_registry_alignment,
)
from forensics.spreadsheet_forensics import (  # noqa: E402
    inspect_tabular_microdata,
    inspect_xlsx_xml_bytes,
    verify_spreadsheet_forensics,
)
from forensics.structural_isomorphism import (  # noqa: E402
    extract_jats_in_text_citation_order,
    extract_jats_reference_dois,
    verify_citation_sequence_isomorphism,
    verify_retracted_citation_dependency,
    verify_table_skeleton_clone,
)
from forensics.supplement_conservation import (  # noqa: E402
    extract_supplement_text_and_tables,
    verify_covariate_suppression_bounds,
    verify_denominator_conservation,
)
from plain_summary import PLAIN_VERDICT_EXPLANATIONS  # noqa: E402
from verify_audit import _run_kernel_check  # noqa: E402


def _build_synthetic_xlsx(override_row: int | None = None) -> bytes:
    """Construct a minimal valid .xlsx ZIP in memory with a 15-row formula column (optionally overridden)."""
    rows_xml = ['<row r="1"><c r="A1" t="inlineStr"><is><t>id</t></is></c><c r="B1" t="inlineStr"><is><t>raw</t></is></c><c r="C1" t="inlineStr"><is><t>score</t></is></c></row>']
    cc_cells = []
    for r in range(2, 17):
        val = r * 1.5
        if override_row == r:
            # Interior hardcoded literal override breaking the formula column
            c_xml = f'<c r="C{r}"><v>99.9</v></c>'
        else:
            c_xml = f'<c r="C{r}"><f>B{r}*2</f><v>{val * 2:.4f}</v></c>'
            cc_cells.append(f'<c r="C{r}" i="1"/>')
        rows_xml.append(f'<row r="{r}"><c r="A{r}"><v>{r - 1}</v></c><c r="B{r}"><v>{val:.4f}</v></c>{c_xml}</row>')

    sheet_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        "<sheetData>" + "".join(rows_xml) + "</sheetData></worksheet>"
    )
    calc_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<calcChain xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        + "".join(cc_cells)
        + "</calcChain>"
    )
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("xl/worksheets/sheet1.xml", sheet_xml)
        zf.writestr("xl/calcChain.xml", calc_xml)
    return buf.getvalue()


class TestConcealmentForensics(unittest.TestCase):
    # ---- Detector 1: Historical Registry & Timeline Diffing ----
    def test_registry_historical_wayback_outcome_switch_and_retrospective(self) -> None:
        nct_current = {
            "protocolSection": {
                "identificationModule": {"nctId": "NCT09999999"},
                "statusModule": {
                    "startDateStruct": {"date": "2019-01-10"},
                    "studyFirstSubmitDate": "2019-11-15",
                    "primaryCompletionDateStruct": {"date": "2020-06-01"},
                    "lastUpdatePostDateStruct": {"date": "2021-03-10"},
                },
                "outcomesModule": {
                    "primaryOutcomes": [
                        {"measure": "Change in Secondary Anxiety Composite Score", "timeFrame": "12 weeks"}
                    ]
                },
                "designModule": {"enrollmentInfo": {"count": 120}},
            }
        }
        wayback_html = (
            b"<html><body><h3>Primary Outcome Measures:</h3>"
            b"<ul><li>All-Cause Hospital Readmission Rate [ Time Frame: 24 weeks ]</li></ul>"
            b"<p>Estimated Enrollment: 240 participants</p></body></html>"
        )
        parsed = parse_historical_registry_snapshot(wayback_html)
        self.assertEqual(parsed["enrollment"], 240)
        self.assertTrue(parsed["primary_outcomes"])

        res = verify_trial_registry_alignment(
            nct_current,
            {
                "published_primary_outcomes": ["Change in Secondary Anxiety Composite Score"],
                "analyzed_n": 120,
                "disclosed_in_paper": False,
                "retrospective_registration_checked": True,
            },
            historical_snapshot_bytes=wayback_html,
        )
        self.assertEqual(res["verdict_code"], "REGISTERED_ENDPOINT_DIVERGENCE")
        kinds = {d["kind"] for d in res["divergences"]}
        self.assertIn("retrospective_registration", kinds)
        self.assertIn("post_completion_outcome_or_enrollment_amendment", kinds)

        # An unscoped disclosure cannot settle individual deviations
        res_clean = verify_trial_registry_alignment(
            nct_current,
            {
                "published_primary_outcomes": ["Change in Secondary Anxiety Composite Score"],
                "analyzed_n": 120,
                "disclosed_in_paper": True,
                "retrospective_registration_checked": True,
            },
            historical_snapshot_bytes=wayback_html,
        )
        self.assertEqual(res_clean["verdict_code"], "INCONCLUSIVE")

    # ---- Detector 2: Spreadsheet & Microdata Forensics ----
    def test_xlsx_formula_override_and_clean_control(self) -> None:
        tampered = _build_synthetic_xlsx(override_row=9)
        res_bad = verify_spreadsheet_forensics(tampered, filename="study_data.xlsx")
        self.assertEqual(res_bad["verdict_code"], "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY")
        self.assertEqual(len(res_bad["xlsx_xml_report"]["formula_overrides"]), 1)
        self.assertEqual(res_bad["xlsx_xml_report"]["formula_overrides"][0]["interior_literal_overrides"][0]["ref"], "C9")

        clean = _build_synthetic_xlsx(override_row=None)
        res_ok = verify_spreadsheet_forensics(clean, filename="study_data.xlsx")
        self.assertEqual(res_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_microdata_constant_offset_cloned_rows_and_arm_corr_collapse(self) -> None:
        rng = np.random.default_rng(42)
        header = ["id", "arm", "x1", "x2", "x3", "x4", "x5"]
        rows = [header]
        # Arm A: strong x1-x2 correlation (r ~ 0.85)
        for i in range(40):
            x1 = float(rng.normal(50, 10))
            x2 = 0.85 * x1 + float(rng.normal(0, 4))
            rows.append([str(i + 1), "control", f"{x1:.3f}", f"{x2:.3f}", f"{rng.normal(10, 2):.3f}", f"{rng.normal(20, 3):.3f}", f"{rng.normal(30, 4):.3f}"])
        # Arm B: independent x1-x2 (r ~ 0) plus one constant-offset cloned row (+5.0)
        for i in range(40):
            x1 = float(rng.normal(50, 10))
            x2 = float(rng.normal(42, 9))
            rows.append([str(i + 41), "treated", f"{x1:.3f}", f"{x2:.3f}", f"{rng.normal(10, 2):.3f}", f"{rng.normal(20, 3):.3f}", f"{rng.normal(30, 4):.3f}"])
        # Clone row 5 with constant shift +2.5 across all 5 continuous variables
        base_r = rows[5]
        rows.append(["99", "treated"] + [f"{float(v) + 2.5:.3f}" for v in base_r[2:]])

        rep = inspect_tabular_microdata(rows, group_col=1, has_header=True)
        self.assertTrue(rep["anomaly_detected"])
        self.assertTrue(rep["cloned_or_offset_row_pairs"])
        self.assertTrue(rep["single_arm_correlation_collapses"])

    # ---- Detector 3: Correlation Matrix PSD & Closed-Form OLS ----
    def test_correlation_matrix_psd_impossible_and_clean(self) -> None:
        # Impossible 3x3: r12=0.80, r13=0.80 => r23 must be >= 0.8*0.8 - 0.6*0.6 = 0.28, not -0.20!
        bad_mat = [
            [1.00, 0.80, 0.80],
            [0.80, 1.00, -0.20],
            [0.80, -0.20, 1.00],
        ]
        res_bad = verify_correlation_matrix_psd(bad_mat, decimals=2, labels=["A", "B", "C"])
        self.assertEqual(res_bad["verdict_code"], "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY")
        self.assertEqual(len(res_bad["impossible_3x3_triples"]), 1)

        # Clean genuine Pearson correlation matrix rounded to 2 decimals
        rng = np.random.default_rng(7)
        data = rng.multivariate_normal([0, 0, 0, 0], [[1, 0.5, 0.3, 0.2], [0.5, 1, 0.4, 0.1], [0.3, 0.4, 1, 0.6], [0.2, 0.1, 0.6, 1]], size=200)
        r_mat = np.round(np.corrcoef(data, rowvar=False), 2).tolist()
        res_ok = verify_correlation_matrix_psd(r_mat, decimals=2)
        self.assertEqual(res_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_ols_reconstruction_from_correlations(self) -> None:
        # Exact R_XX = [[1, 0.5], [0.5, 1]], r_Xy = [0.6, 0.3] => beta = [0.6, 0.0], R^2 = 0.36
        r_xx = [[1.0, 0.50], [0.50, 1.0]]
        r_xy = [0.60, 0.30]
        res_ok = verify_ols_from_correlations(r_xx, r_xy, n=150, reported_betas=[0.60, 0.00], reported_r2=0.36, corr_decimals=2)
        self.assertEqual(res_ok["verdict_code"], "REPRODUCED_CLEAN")

        # Contradictory reported beta_2 = 0.45 and R^2 = 0.58 cannot arise from R_XX, r_Xy under rounding
        res_bad = verify_ols_from_correlations(r_xx, r_xy, n=150, reported_betas=[0.60, 0.45], reported_r2=0.58, corr_decimals=2)
        self.assertEqual(res_bad["verdict_code"], "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY")
        kinds = {i["kind"] for i in res_bad["inconsistencies"]}
        self.assertIn("beta_mismatch", kinds)
        self.assertIn("r2_mismatch", kinds)

    def test_jats_correlation_matrix_extraction(self) -> None:
        jats = b"""<article><body><table-wrap id="T1"><label>Table 1</label>
        <caption><p>Zero-order Pearson correlations among study variables</p></caption>
        <table><tbody>
          <tr><td>1. Anxiety</td><td>1.00</td><td></td><td></td></tr>
          <tr><td>2. Sleep</td><td>0.80**</td><td>1.00</td><td></td></tr>
          <tr><td>3. Stress</td><td>0.80**</td><td>-0.20*</td><td>1.00</td></tr>
        </tbody></table></table-wrap></body></article>"""
        mats = extract_jats_correlation_matrices(jats)
        self.assertEqual(len(mats), 1)
        self.assertEqual(mats[0]["dimension"], 3)
        res = verify_correlation_matrix_psd(mats[0]["corr_matrix"], decimals=mats[0]["decimals"])
        self.assertEqual(res["verdict_code"], "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY")

    # ---- Detector 4: Supplement Conservation & Covariate Suppression ----
    def test_supplement_denominator_conservation_and_docx_extract(self) -> None:
        buf = io.BytesIO()
        doc_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'
            "<w:p><w:r><w:t>Supplemental Table S1 (N = 180): Site A n = 72, Site B n = 81.</w:t></w:r></w:p>"
            "</w:body></w:document>"
        )
        with zipfile.ZipFile(buf, "w") as zf:
            zf.writestr("word/document.xml", doc_xml)
        ext = extract_supplement_text_and_tables(buf.getvalue(), "supp_s1.docx")
        self.assertIn(180, ext["n_mentions"])

        res_bad = verify_denominator_conservation(main_text_n=180, supplement_subgroup_ns=[72, 81], declared_missing_or_excluded=5)
        self.assertEqual(res_bad["verdict_code"], "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY")
        self.assertEqual(res_bad["min_unexplained_gap"], 22)

        res_ok = verify_denominator_conservation(main_text_n=180, supplement_subgroup_ns=[72, 103], declared_missing_or_excluded=5)
        self.assertEqual(res_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_covariate_suppression_bounds(self) -> None:
        # Impossible: r_xy = -0.30, beta_x_adj = +0.65, reported R^2_total = 0.08
        res_bad = verify_covariate_suppression_bounds(r_xy=-0.30, beta_x_adj=0.65, n=120, reported_r2_total=0.08)
        self.assertEqual(res_bad["verdict_code"], "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY")
        self.assertTrue(res_bad["algebraically_impossible"])

        # Valid classical suppression: r_xy = 0.0, r_xz = 0.6, r_zy = -0.5 => beta_x = 0.30 / 0.64 = 0.46875, R^2 = 0.3906
        res_ok = verify_covariate_suppression_bounds(r_xy=0.0, beta_x_adj=0.47, n=120, reported_r2_total=0.40)
        self.assertEqual(res_ok["verdict_code"], "REPRODUCED_CLEAN")

    # ---- Detector 5: Portfolio Reuse, Meta-Carlisle & D4 Figure Clone ----
    def test_portfolio_summary_reuse_and_carlisle_meta(self) -> None:
        a = [
            {"mean": 12.34, "sd": 2.41, "decimals": 2},
            {"mean": 18.72, "sd": 3.19, "decimals": 2},
            {"mean": 24.15, "sd": 4.08, "decimals": 2},
            {"mean": 31.66, "sd": 5.27, "decimals": 2},
            {"mean": 45.09, "sd": 6.83, "decimals": 2},
        ]
        # Affine-shifted by +1.25 with identical SDs
        b = [{"mean": round(x["mean"] + 1.25, 2), "sd": x["sd"], "decimals": 2} for x in a]
        res_bad = verify_cross_paper_summary_reuse(a, b, disjoint_cohorts_verified=True)
        self.assertEqual(res_bad["verdict_code"], "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY")
        self.assertAlmostEqual(res_bad["best_constant_mean_shift"], 1.25, places=3)

        # Portfolio Carlisle meta-baseline across 4 hyper-uniform trials (each Z = -2.2, individually p~0.028)
        res_meta = verify_portfolio_carlisle_meta(
            [{"trial_id": f"T{i}", "stouffer_z_corr_adjusted": -2.2} for i in range(4)]
        )
        self.assertEqual(res_meta["verdict_code"], "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY")
        self.assertLess(res_meta["meta_p_two_sided"], 0.0005)

    def test_automated_d4_contrast_stretched_figure_clone(self) -> None:
        rng = np.random.default_rng(123)
        # Create a textured 120x120 blot/microscopy synthetic patch with high entropy & strong gradients
        yy, xx = np.mgrid[0:120, 0:120]
        base = (
            120.0
            + 45.0 * np.sin(xx / 6.0) * np.cos(yy / 7.5)
            + 30.0 * np.exp(-((xx - 40) ** 2 + (yy - 55) ** 2) / 180.0)
            - 35.0 * np.exp(-((xx - 82) ** 2 + (yy - 32) ** 2) / 140.0)
            + rng.normal(0, 12.0, size=(120, 120))
        )
        patch_a = np.clip(base, 15, 230).astype(np.uint8)
        # Panel B: 90-degree rotation + contrast stretch of Panel A
        patch_b = np.clip((np.rot90(patch_a, 1).astype(float) - 120.0) * 1.15 + 125.0, 10, 235).astype(np.uint8)
        # Panel C: genuinely independent synthetic texture
        patch_c = np.clip(
            125.0 + 40.0 * np.cos(xx / 4.2 + yy / 9.0) + rng.normal(0, 18.0, size=(120, 120)),
            15,
            230,
        ).astype(np.uint8)

        canvas = np.full((340, 460), 255, dtype=np.uint8)
        canvas[20:140, 20:140] = patch_a
        canvas[20:140, 180:300] = patch_b
        canvas[180:300, 20:140] = patch_c

        with tempfile.TemporaryDirectory() as td:
            img_p = Path(td) / "fig1_test.png"
            Image.fromarray(canvas, mode="L").save(img_p)
            scan = scan_pmc_figure_set([img_p], hamming_threshold=14, ssim_threshold=0.78, min_inliers=8)
            self.assertEqual(scan["subpanels_segmented"], 3)
            self.assertTrue(scan["anomaly_detected"])
            self.assertGreaterEqual(len(scan["confirmed_duplications"]), 1)

    # ---- Detector 6: Plot Geometry ----
    def test_plot_geometry_sem_as_sd_and_starred_p_mismatch(self) -> None:
        dots_ctrl = [10.0, 12.0, 14.0, 16.0, 18.0, 20.0]  # mean=15, sd=3.7417, sem=1.5275
        dots_tx = [12.0, 14.0, 16.0, 18.0, 20.0, 22.0]    # mean=17, t-test p=0.376 (far above 0.05!)
        res_bad = verify_plot_geometry(
            groups=[
                {"label": "Control", "stated_n": 6, "dot_values": dots_ctrl, "bar_height": 15.0, "error_bar_length": 1.53},
                {"label": "Treated", "stated_n": 6, "dot_values": dots_tx, "bar_height": 17.0, "error_bar_length": 1.53},
            ],
            claimed_error_bar_type="SD",
            claimed_p_threshold=0.05,
        )
        self.assertEqual(res_bad["verdict_code"], "PLOT_GEOMETRY_STAT_MISMATCH")
        kinds = {f["kind"] for f in res_bad["findings"]}
        self.assertIn("sem_mislabeled_as_sd", kinds)
        self.assertIn("starred_significance_contradicted_by_plotted_dots", kinds)

        # Clean control: true SD plotted and p < 0.05 genuinely satisfied
        res_ok = verify_plot_geometry(
            groups=[
                {"label": "Control", "stated_n": 6, "dot_values": dots_ctrl, "bar_height": 15.0, "error_bar_length": 3.74},
                {"label": "Treated", "stated_n": 6, "dot_values": [24.0, 26.0, 28.0, 30.0, 32.0, 34.0], "bar_height": 29.0, "error_bar_length": 3.74},
            ],
            claimed_error_bar_type="SD",
            claimed_p_threshold=0.05,
        )
        self.assertEqual(res_ok["verdict_code"], "REPRODUCED_CLEAN")

    # ---- Detector 7: Expanded FundRef + CMS Open Payments + Patents ----
    def test_expanded_fundref_cms_and_patent_coi(self) -> None:
        self.assertGreaterEqual(len(KNOWN_INDUSTRY_FUNDREF_PARENTS), 25)
        target_xml = b"""<article><front><contrib-group><contrib contrib-type="author">
        <name><surname>Smith</surname><given-names>Jane</given-names></name></contrib></contrib-group></front>
        <body><p>We evaluated AcmeDrugX in a randomized clinical trial.</p>
        <sec><title>Competing interests</title><p>The authors declare no competing financial interests.</p></sec>
        </body></article>"""

        cms_payload = json.dumps(
            {
                "npi": "1234567890",
                "records": [
                    {
                        "record_id": "1",
                        "program_year": "2022",
                        "covered_recipient_npi": "1234567890",
                        "applicable_manufacturer_or_applicable_gpo_making_payment_name": "Acme Pharma Inc",
                        "total_amount_of_payment_usdollars": "18500.00",
                        "name_of_drug_or_biological_or_device_or_medical_supply_1": "AcmeDrugX",
                    }
                ],
            }
        ).encode("utf-8")

        res_cms = verify_undisclosed_coi(
            target_xml_bytes=target_xml,
            claimed_no_coi_quote="The authors declare no competing financial interests.",
            check_mode="cms_open_payments_contradiction",
            cms_payments_json_bytes=cms_payload,
            author_npi="1234567890",
            shared_author_surname="Smith",
            manufacturer_terms=["Acme Pharma"],
            intervention_terms=["AcmeDrugX"],
            paper_pub_year=2023,
        )
        self.assertEqual(res_cms["verdict_code"], "UNDISCLOSED_FUNDING_OR_COI")
        self.assertEqual(res_cms["matched_payment_total_usd"], 18500.0)

        pat_payload = json.dumps(
            {
                "publication_number": "US11223344B2",
                "title": "Compositions of AcmeDrugX for metabolic therapy",
                "inventors": ["Jane Smith", "Alan Doe"],
                "priority_date": "2020-05-12",
            }
        ).encode("utf-8")
        res_pat = verify_undisclosed_coi(
            target_xml_bytes=target_xml,
            claimed_no_coi_quote="The authors declare no competing financial interests.",
            check_mode="patent_inventor_coi_contradiction",
            patent_record_json_bytes=pat_payload,
            shared_author_surname="Smith",
            intervention_terms=["AcmeDrugX"],
            paper_submission_or_pub_date="2023-02-01",
        )
        self.assertEqual(res_pat["verdict_code"], "UNDISCLOSED_FUNDING_OR_COI")

    # ---- Detector 8: Retracted Citations, Citation Sequence Isomorphism & Table Skeletons ----
    def test_structural_isomorphism_all_three_modes(self) -> None:
        canon_ret = {
            "doi": "https://doi.org/10.1000/retracted.1",
            "title": "Flawed Trial of Substance Y",
            "publication_year": 2016,
            "is_retracted": True,
        }
        # Retracted in 2018, cited in 2022 without disclosure => confirmed
        res_ret_bad = verify_retracted_citation_dependency(
            cited_entry_quote="Doe et al. Flawed Trial of Substance Y. 2016. 10.1000/retracted.1",
            cited_doi="10.1000/retracted.1",
            canonical_retraction_obj=canon_ret,
            target_pub_year=2022,
            retraction_notice_year=2018,
        )
        self.assertEqual(res_ret_bad["verdict_code"], "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY")

        # Retracted AFTER target publication (2024 vs 2022) => clean with post-pub warning
        res_ret_post = verify_retracted_citation_dependency(
            cited_entry_quote="Doe et al. Flawed Trial of Substance Y. 2016. 10.1000/retracted.1",
            cited_doi="10.1000/retracted.1",
            canonical_retraction_obj=canon_ret,
            target_pub_year=2022,
            retraction_notice_year=2024,
        )
        self.assertEqual(res_ret_post["verdict_code"], "REPRODUCED_CLEAN")
        self.assertTrue(res_ret_post["post_pub_retraction_warning"])

        # Citation-sequence isomorphism (8 ordered shared DOIs in a dense 9-ref span)
        prior_seq = [f"10.1000/ref.{i}" for i in range(1, 12)]
        target_seq = ["10.1000/intro.0"] + [f"10.1000/ref.{i}" for i in range(1, 9)] + ["10.1000/extra.9"]
        res_seq = verify_citation_sequence_isomorphism(
            target_cited_sequence=target_seq,
            prior_cited_sequence=prior_seq,
            target_pub_year=2023,
            prior_pub_year=2019,
            shared_authors=[],
            prior_work_cited_in_target=False,
        )
        self.assertEqual(res_seq["verdict_code"], "CITATION_SEQUENCE_PARAPHRASE_OVERLAP")
        self.assertEqual(res_seq["lcs_length"], 8)

        # Table skeleton clone
        rows_lbl = [f"biomarker_panel_metric_{i}" for i in range(1, 15)]
        ratios = [14.23, 28.47, 51.09, 63.82, 77.14, 88.91]
        res_tbl = verify_table_skeleton_clone(rows_lbl, rows_lbl, ratios, ratios)
        self.assertEqual(res_tbl["verdict_code"], "TABLE_SKELETON_TEMPLATE_CLONE")

        # JATS extraction smoke check
        jats = b"""<article><body><p>See <xref ref-type="bibr" rid="R1">1</xref> and <xref ref-type="bibr" rid="R2">2</xref>.</p></body>
        <back><ref-list>
          <ref id="R1"><mixed-citation>Alpha <pub-id pub-id-type="doi">10.1000/a1</pub-id></mixed-citation></ref>
          <ref id="R2"><mixed-citation>Beta <pub-id pub-id-type="doi">10.1000/b2</pub-id></mixed-citation></ref>
        </ref-list></back></article>"""
        self.assertEqual(len(extract_jats_reference_dois(jats)), 2)
        self.assertEqual(extract_jats_in_text_citation_order(jats), ["10.1000/a1", "10.1000/b2"])

    # ---- Taxonomy & Gate A Integration ----
    def test_taxonomy_and_gate_a_dispatch_completeness(self) -> None:
        taxonomy = json.loads((ROOT / "catalog" / "taxonomy.json").read_text(encoding="utf-8"))["verdicts"]
        new_codes = [
            "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY",
            "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY",
            "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY",
            "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY",
            "PLOT_GEOMETRY_STAT_MISMATCH",
            "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY",
            "CITATION_SEQUENCE_PARAPHRASE_OVERLAP",
            "TABLE_SKELETON_TEMPLATE_CLONE",
        ]
        for code in new_codes:
            self.assertIn(code, taxonomy)
            self.assertIn(code, PLAIN_VERDICT_EXPLANATIONS)

        # Direct Gate A kernel check execution for correlation_matrix_forensics
        chk = {
            "id": "chk_psd_1",
            "check_type": "correlation_matrix_forensics",
            "claimed_verdict": "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY",
            "params": {
                "mode": "psd_feasibility",
                "corr_matrix": [[1.0, 0.80, 0.80], [0.80, 1.0, -0.20], [0.80, -0.20, 1.0]],
                "decimals": 2,
            },
        }
        with tempfile.TemporaryDirectory() as td:
            res, errs = _run_kernel_check(chk, Path(td), Path(td), sources={})
            self.assertEqual(errs, [])
            self.assertEqual(res["verdict_code"], "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY")


if __name__ == "__main__":
    unittest.main()
