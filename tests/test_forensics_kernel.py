#!/usr/bin/env python3
"""Deterministic unit tests for the base-branch forensic kernel (tools/forensics/)."""
from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from forensics.baseline_and_figures import (  # noqa: E402
    verify_baseline_table_carlisle,
    verify_subpanel_duplication,
)
from forensics.fabrication_indicators import (  # noqa: E402
    extract_jats_table_forensic_leads,
    verify_citation_forensics,
    verify_synthetic_data_forensics,
)
from forensics.funding_and_coi import verify_undisclosed_coi  # noqa: E402
from forensics.law_review_overlap import verify_law_review_overlap  # noqa: E402
from forensics.plagiarism_and_mills import verify_spinbot_plagiarism  # noqa: E402
from forensics.reexecution_sandbox import run_reexecution_witness  # noqa: E402
from forensics.regression_consistency import verify_regression_parameter  # noqa: E402
from forensics.registry_diff import verify_trial_registry_alignment  # noqa: E402
from forensics.source_anchor import extract_jats_editorial_metadata, verify_quote_anchor  # noqa: E402
from forensics.sprite_feasibility import check_bounded_moment_feasibility  # noqa: E402
from forensics.stat_consistency import (  # noqa: E402
    verify_contingency,
    verify_grim,
    verify_grimmer,
    verify_nhst,
)


class TestForensicsKernel(unittest.TestCase):
    def test_grim_impossibility_and_multitem_composite_trap(self) -> None:
        # N=18, single-item integer scale: 62/18 = 3.444, 63/18 = 3.500 -> 3.47 is impossible
        res_imp = verify_grim(n=18, reported_mean="3.47", decimals=2, items_per_score=1, scale_min=1, scale_max=5)
        self.assertFalse(res_imp["feasible"])
        self.assertEqual(res_imp["verdict_code"], "ARITHMETIC_IMPOSSIBILITY")

        # Same mean 3.47 with 4-item Likert composite (effective denominator = 72): 250/72 = 3.4722 -> FEASIBLE
        res_comp = verify_grim(n=18, reported_mean="3.47", decimals=2, items_per_score=4, scale_min=1, scale_max=5)
        self.assertTrue(res_comp["feasible"])
        self.assertEqual(res_comp["verdict_code"], "REPRODUCED_CLEAN")

    def test_grimmer_parity_and_feasible_sd(self) -> None:
        # True sample [1, 2, 3, 4, 5]: mean=3.00, sample SD = sqrt(10/4) = 1.5811 -> 1.58 feasible
        ok_res = verify_grimmer(n=5, reported_mean="3.00", reported_sd="1.58", mean_decimals=2, sd_decimals=2)
        self.assertTrue(ok_res["feasible"])
        self.assertEqual(ok_res["verdict_code"], "REPRODUCED_CLEAN")

        # N=5, mean=3.00 -> sum=15 (odd), sum(y^2) must be odd: possible sums of squares for S=15 are 45 (SD=0), 47 (SD=0.71), 49 (SD=1.00), 51 (SD=1.22), 53 (SD=1.41), 55 (SD=1.58)
        # SD=1.10 requires sum(y^2) = 45 + 4*1.21 = 49.84 -> impossible
        bad_res = verify_grimmer(n=5, reported_mean="3.00", reported_sd="1.10", mean_decimals=2, sd_decimals=2)
        self.assertFalse(bad_res["feasible"])
        self.assertEqual(bad_res["verdict_code"], "ARITHMETIC_IMPOSSIBILITY")

    def test_sprite_milp_infeasibility_and_witness(self) -> None:
        # Bhatia-Davis / MILP impossibility on 1..5 Likert scale, N=20, mean=4.80, SD=1.50
        # Max population variance = (5 - 4.8)(4.8 - 1) = 0.76 -> max sample SD ~ 0.894
        infeas = check_bounded_moment_feasibility(
            n=20, scale_min=1, scale_max=5, reported_mean="4.80", reported_sd="1.50", mean_decimals=2, sd_decimals=2
        )
        self.assertFalse(infeas["feasible"])
        self.assertEqual(infeas["verdict_code"], "BOUNDED_DISTRIBUTION_INFEASIBLE")
        self.assertGreater(infeas["min_sd_perturbation"], 0.5)

        # Feasible bounded integer distribution: 10 ones and 10 fives -> mean=3.00, sample SD = 2.05196
        feas = check_bounded_moment_feasibility(
            n=20, scale_min=1, scale_max=5, reported_mean="3.00", reported_sd="2.05", mean_decimals=2, sd_decimals=2
        )
        self.assertTrue(feas["feasible"])
        self.assertEqual(feas["verdict_code"], "REPRODUCED_CLEAN")
        self.assertIsNotNone(feas.get("witness_histogram"))

    def test_nhst_decision_flip_df_mismatch_and_welch_clean(self) -> None:
        # t(40) = 1.45 has 2-sided p = 0.1549; reporting p = 0.041 is a decision flip
        flip = verify_nhst("t", stat=1.45, reported_p=0.041, p_operator="=", df1=40, tails=2)
        self.assertTrue(flip["decision_flip"])
        self.assertEqual(flip["verdict_code"], "DECISION_P_MISMATCH")

        # Valid Welch fractional-df t-test: t(34.7) = 2.15 -> p = 0.0386
        welch = verify_nhst("t", stat=2.15, reported_p=0.039, p_operator="=", df1=34.7, tails=2, p_decimals=3)
        self.assertEqual(welch["verdict_code"], "REPRODUCED_CLEAN")

        # Undeclared df drop: N=60 across 2 groups expects df=58, paper reports df=52
        df_drop = verify_nhst(
            "t", stat=2.40, reported_p=0.020, p_operator="=", df1=52, tails=2,
            stated_total_n=60, num_groups_or_params=2,
        )
        self.assertTrue(df_drop["df_mismatch"])
        self.assertEqual(df_drop["verdict_code"], "DF_SAMPLE_SIZE_MISMATCH")

    def test_contingency_margins_and_fisher_yates(self) -> None:
        # Clean 2x2 table matching Fisher exact / chi2
        clean = verify_contingency(
            table=[[18, 12], [9, 21]],
            reported_row_totals=[30, 30],
            reported_col_totals=[27, 33],
            reported_percentages=[{"count": 18, "denominator": 30, "reported_pct": 60.0, "decimals": 1}],
            reported_p=0.037,
            p_operator="=",
            p_decimals=3,
        )
        self.assertEqual(clean["verdict_code"], "REPRODUCED_CLEAN")

        # Margin violation: row 0 sums to 30, reported as 32
        bad = verify_contingency(table=[[18, 12], [9, 21]], reported_row_totals=[32, 30])
        self.assertEqual(bad["verdict_code"], "CONTINGENCY_MARGIN_IMPOSSIBILITY")

    def test_registry_diff_undisclosed_vs_disclosed(self) -> None:
        nct_json = {
            "protocolSection": {
                "identificationModule": {"nctId": "NCT01234567"},
                "outcomesModule": {
                    "primaryOutcomes": [
                        {"measure": "All-cause mortality at 12 months", "timeFrame": "12 months"}
                    ]
                },
                "designModule": {"enrollmentInfo": {"count": 400}},
            }
        }
        # Undisclosed switch to surrogate biomarker + 50% enrollment drop
        div = verify_trial_registry_alignment(
            nct_json,
            {
                "published_primary_outcomes": ["Serum C-reactive protein change at 4 weeks"],
                "published_timeframe": "4 weeks",
                "analyzed_n": 180,
                "disclosed_in_paper": False,
            },
        )
        self.assertEqual(div["verdict_code"], "REGISTERED_ENDPOINT_DIVERGENCE")
        self.assertGreaterEqual(len(div["divergences"]), 2)

        # Disclosed amendment returns clean
        disclosed = verify_trial_registry_alignment(
            nct_json,
            {
                "published_primary_outcomes": ["Serum C-reactive protein change at 4 weeks"],
                "published_timeframe": "4 weeks",
                "analyzed_n": 180,
                "disclosed_in_paper": True,
            },
        )
        self.assertEqual(disclosed["verdict_code"], "REPRODUCED_CLEAN")

    def test_reexecution_sandbox_leakage_and_network_block(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-test-sandbox-"))
        try:
            ds_path = tmp / "cohort.csv"
            ds_path.write_text("x,y\n1,2\n2,4\n3,6\n", encoding="utf-8", newline="\n")
            ds_sha = hashlib.sha256(ds_path.read_bytes()).hexdigest()

            # 1. Valid leakage mechanism proof
            (tmp / "repro.py").write_text(
                'import json\n'
                'print(json.dumps({\n'
                '  "declared_methods_run": {"statistic": 0.58, "n_analyzed": 100},\n'
                '  "mechanism_counterfactual_run": {"mechanism_type": "preprocessing_leakage", "statistic": 0.91, "n_analyzed": 100}\n'
                '}))\n',
                encoding="utf-8",
                newline="\n",
            )
            res = run_reexecution_witness(
                tmp,
                {
                    "script": "repro.py",
                    "datasets": [{"filename": "cohort.csv", "sha256": ds_sha}],
                    "target_metric_key": "statistic",
                    "published_target": 0.91,
                    "tolerance": 0.01,
                    "divergence_threshold": 0.10,
                },
            )
            self.assertTrue(res["ok"])
            self.assertEqual(res["verdict_code"], "PREPROCESSING_DATA_LEAKAGE")

            # 2. Network call inside repro.py must be blocked
            (tmp / "repro_net.py").write_text(
                'import urllib.request\nurllib.request.urlopen("https://example.com")\n',
                encoding="utf-8",
                newline="\n",
            )
            net_res = run_reexecution_witness(
                tmp,
                {
                    "script": "repro_net.py",
                    "target_metric_key": "statistic",
                    "published_target": 0.91,
                },
            )
            self.assertFalse(net_res["ok"])
            self.assertIn("Network disabled", net_res.get("error", ""))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_carlisle_baseline_and_subpanel_duplication(self) -> None:
        # 12 hyper-identical baseline variables (means practically identical across arms)
        hyper_vars = [
            {"name": f"v{i}", "type": "continuous", "n1": 50, "mean1": 10.0 + i, "sd1": 3.0, "n2": 50, "mean2": 10.0 + i + 0.001, "sd2": 3.0}
            for i in range(12)
        ]
        res_b = verify_baseline_table_carlisle(hyper_vars, max_corr=0.5)
        self.assertEqual(res_b["verdict_code"], "BASELINE_DISTRIBUTION_ANOMALY")
        self.assertEqual(res_b["direction"], "hyper_uniform_means")

        # Synthetic microscopy panel duplicated with 90-deg rotation + horizontal flip
        tmp = Path(tempfile.mkdtemp(prefix="aca-test-fig-"))
        try:
            rng = np.random.default_rng(42)
            base = np.zeros((160, 160), dtype=np.float64)
            for _ in range(45):
                cy, cx = int(rng.integers(14, 146)), int(rng.integers(14, 146))
                rad = int(rng.integers(3, 9))
                yy, xx = np.ogrid[:160, :160]
                mask = (yy - cy) ** 2 + (xx - cx) ** 2 <= rad * rad
                base[mask] = rng.uniform(0.55, 1.0)
            base_u8 = np.clip(base * 255.0, 0, 255).astype(np.uint8)
            dup_u8 = np.rot90(np.fliplr(base_u8), k=1)

            canvas = np.zeros((180, 360), dtype=np.uint8)
            canvas[10:170, 10:170] = base_u8
            canvas[10:170, 190:350] = dup_u8
            img_path = tmp / "fig.png"
            svg_path = tmp / "match.svg"
            Image.fromarray(canvas).save(img_path)

            res_fig = verify_subpanel_duplication(
                img_a_path=img_path,
                box_a=(10, 10, 170, 170),
                img_b_path=img_path,
                box_b=(190, 10, 350, 170),
                output_svg_path=svg_path,
            )
            self.assertEqual(res_fig["verdict_code"], "SUBPANEL_DUPLICATION_MATCH")
            self.assertGreaterEqual(res_fig["ssim"], 0.90)
            self.assertTrue(svg_path.is_file())
            self.assertIn("<svg", svg_path.read_text(encoding="utf-8"))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_jats_editorial_extraction_and_quote_anchor(self) -> None:
        sample_xml = b"""<article>
          <front>
            <article-meta>
              <contrib-group>
                <contrib contrib-type="editor">
                  <contrib-id contrib-id-type="orcid">https://orcid.org/0000-0002-1825-0097</contrib-id>
                  <name><surname>Carberry</surname><given-names>Josiah</given-names></name>
                  <role>Academic Editor</role>
                </contrib>
              </contrib-group>
              <history>
                <date date-type="received"><day>1</day><month>3</month><year>2025</year></date>
                <date date-type="accepted"><day>31</day><month>3</month><year>2025</year></date>
              </history>
            </article-meta>
          </front>
          <body>
            <p>Registered under NCT09998888. Mean score was 3.47 (N = 18) with t(40) = 1.45, p = 0.041.</p>
          </body>
        </article>"""
        meta = extract_jats_editorial_metadata(sample_xml)
        self.assertEqual(len(meta["editors"]), 1)
        self.assertEqual(meta["editors"][0]["orcid"], "0000-0002-1825-0097")
        self.assertEqual(meta["review_timeline"]["turnaround_days"], 30)
        self.assertEqual(meta["nct_ids"], ["NCT09998888"])

        ok, msg = verify_quote_anchor(
            sample_xml,
            {
                "source_kind": "jats_xml",
                "xpath": "//body/p",
                "verbatim_quote": "Mean score was 3.47 (N = 18) with t(40) = 1.45, p = 0.041.",
                "anchored_numbers": ["3.47", "18", "1.45", "0.041"],
            },
        )
        self.assertTrue(ok, msg)

        bad_ok, _ = verify_quote_anchor(
            sample_xml,
            {
                "source_kind": "jats_xml",
                "xpath": "//body/p",
                "verbatim_quote": "Mean score was 3.48 (N = 18) with t(40) = 1.45, p = 0.041.",
            },
        )
        self.assertFalse(bad_ok)

    def test_regression_consistency_ci_and_t_r2_impossibility(self) -> None:
        # B=0.219 outside [1.93, 2.36] and T=16.4 contradicting R2=0.085 at N=350
        bad = verify_regression_parameter(
            beta=0.219, t_stat=16.4, df_resid=348, ci_low=1.93, ci_high=2.36, reported_r2=0.085, sample_n=350
        )
        self.assertEqual(bad["verdict_code"], "REGRESSION_CI_STAT_IMPOSSIBILITY")
        kinds = {a["kind"] for a in bad["anomalies"]}
        self.assertIn("point_estimate_outside_ci", kinds)
        self.assertIn("t_stat_r2_contradiction", kinds)

        # Clean OLS slope: B=0.25, SE=0.05, t=5.0, df=348, 95% CI [0.1517, 0.3483]
        clean = verify_regression_parameter(
            beta=0.25, t_stat=5.0, df_resid=348, se=0.05, ci_low=0.152, ci_high=0.348
        )
        self.assertEqual(clean["verdict_code"], "REPRODUCED_CLEAN")

    def test_spinbot_plagiarism_alignment(self) -> None:
        prior = (
            "BLV users face inadequate image descriptions using screen readers. "
            "We propose Revamp using customer reviews for interactive information retrieval on a reconstructed product page "
            "to understand the visual appearance of a product. Evaluations with eight BLV users showed Revamp helped locate key information efficiently."
        )
        target = (
            "Users face insufficient picture depictions utilizing screen perusers. "
            "Redo relies on client surveys for intuitive data recovery on a rebuilt product page. "
            "From our meeting, we distinguished ways for BLV clients to grasp the ocular exterior of an item. "
            "An evaluation on eight BLV users tested whether Revamp helped locate key information efficiently."
        )
        res = verify_spinbot_plagiarism(
            target_passage=target,
            prior_passage=prior,
            target_pub_year=2023,
            prior_pub_year=2021,
            shared_authors=[],
            documented_synonym_pairs=[
                ["screen readers", "screen perusers"],
                ["inadequate image descriptions", "insufficient picture depictions"],
                ["customer reviews", "client surveys"],
                ["visual appearance of a product", "ocular exterior of an item"],
            ],
            retained_anchor_tokens=["BLV", "product page", "eight", "Revamp", "key information efficiently"],
            first_person_appropriation_tokens=["From our meeting, we distinguished"],
        )
        self.assertEqual(res["verdict_code"], "DISGUISED_PLAGIARISM_SPINBOT")
        self.assertEqual(len(res["first_person_appropriation_matches"]), 1)

    def test_undisclosed_coi_intra_xml_and_comparator_orcid(self) -> None:
        target_xml = b"""<article><front><article-meta>
          <contrib-group><contrib contrib-type="author">
            <contrib-id contrib-id-type="orcid">https://orcid.org/0000-0002-0336-311X</contrib-id>
            <name><surname>Tester</surname><given-names>A</given-names></name>
          </contrib></contrib-group>
          <funding-group><award-group><funding-source><institution-wrap>
            <institution-id institution-id-type="FundRef">http://dx.doi.org/10.13039/100019021</institution-id>
            <institution>Foundation for a Smoke-Free World</institution>
          </institution-wrap></funding-source><award-id>P-0062</award-id></award-group></funding-group>
        </article-meta></front><body><p>Conflict of Interest: The authors declare no competing interests.</p></body></article>"""
        comp_xml = b"""<article><front><article-meta>
          <contrib-group><contrib contrib-type="author">
            <contrib-id contrib-id-type="orcid">https://orcid.org/0000-0002-0336-311X</contrib-id>
            <name><surname>Tester</surname><given-names>A</given-names></name>
          </contrib></contrib-group>
        </article-meta></front><body><p>Conflicts of Interest: Author had a service agreement with KAC funded by Global Action to End Smoking.</p></body></article>"""
        res = verify_undisclosed_coi(
            target_xml_bytes=target_xml,
            claimed_no_coi_quote="The authors declare no competing interests.",
            check_mode="intra_xml_industry_funder_omission",
            expected_fundref_id="10.13039/100019021",
            industry_parent_terms=["Philip Morris"],
            comparator_xml_bytes=comp_xml,
            shared_orcid="0000-0002-0336-311X",
            comparator_coi_quote="Author had a service agreement with KAC funded by Global Action to End Smoking.",
        )
        self.assertEqual(res["verdict_code"], "UNDISCLOSED_FUNDING_OR_COI")
        self.assertTrue(res["comparator_orcid_coi_verified"])

    def test_pseudoreplication_ceiling_and_none_declared_coi(self) -> None:
        pseudo = verify_contingency(
            table=[[32037, 28132], [45896, 135364]],
            stated_subject_n=4848,
        )
        self.assertEqual(pseudo["verdict_code"], "CONTINGENCY_MARGIN_IMPOSSIBILITY")
        self.assertAlmostEqual(pseudo["chi2_stat_uncorrected"], 16114.11, places=1)
        kinds = {a["kind"] for a in pseudo["anomalies"]}
        self.assertIn("pseudoreplicated_table_exceeds_subject_n", kinds)
        self.assertIn("chi2_exceeds_theoretical_subject_ceiling", kinds)

        clean_subj = verify_contingency(
            table=[[785, 546], [2183, 1334]],
            stated_subject_n=4848,
        )
        self.assertEqual(clean_subj["verdict_code"], "REPRODUCED_CLEAN")

        imp_den = verify_contingency(
            table=[[60], [56], [26]],
            reported_percentages=[
                {
                    "count": 60,
                    "denominator": 142,
                    "reported_pct": 41.2,
                    "decimals": 1,
                    "check_any_integer_denominator": True,
                }
            ],
        )
        self.assertEqual(imp_den["verdict_code"], "CONTINGENCY_MARGIN_IMPOSSIBILITY")
        self.assertTrue(imp_den["anomalies"][0]["impossible_for_any_integer_denominator"])

        target_xml = b"""<article><front><article-meta>
          <contrib-group><contrib contrib-type="author">
            <contrib-id contrib-id-type="orcid">https://orcid.org/0000-0001-7925-326X</contrib-id>
            <name><surname>Tester</surname><given-names>J</given-names></name>
          </contrib></contrib-group>
        </article-meta></front><body><p>Conflicts of Interest: None declared.</p></body></article>"""
        comp_xml = b"""<article><front><article-meta>
          <contrib-group><contrib contrib-type="author">
            <contrib-id contrib-id-type="orcid">https://orcid.org/0000-0001-7925-326X</contrib-id>
            <name><surname>Tester</surname><given-names>J</given-names></name>
          </contrib></contrib-group>
        </article-meta></front><body><p>Conflicts of Interest: Author received funding from Facebook for evaluation.</p></body></article>"""
        res_coi = verify_undisclosed_coi(
            target_xml_bytes=target_xml,
            claimed_no_coi_quote="Conflicts of Interest: None declared.",
            check_mode="cross_paper_orcid_coi_contradiction",
            comparator_xml_bytes=comp_xml,
            shared_orcid="0000-0001-7925-326X",
            comparator_coi_quote="Author received funding from Facebook for evaluation.",
        )
        self.assertEqual(res_coi["verdict_code"], "UNDISCLOSED_FUNDING_OR_COI")

    def test_law_review_overlap_finding_and_false_positive_guards(self) -> None:
        passage = (
            "Constitutional review of administrative agencies requires courts to examine whether legislative "
            "delegation supplies an intelligible principle capable of constraining discretionary rulemaking across "
            "independent federal commissions and executive departments operating without direct electoral accountability "
            "over decades of statutory interpretation."
        )
        # 1. Unquoted verbatim overlap >10 years old (2012 vs 2004), disjoint authors, no footnote citation -> FINDING
        res_find = verify_law_review_overlap(
            target_passage=passage,
            prior_passage=passage,
            target_pub_year=2012,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Blackstone"],
            prior_work_title_anchor="Delegation and Federal Commissions",
            target_full_text=f"Part II. {passage} Footnote 14: See Chevron U.S.A. Inc. v. NRDC.",
        )
        self.assertEqual(res_find["verdict_code"], "UNATTRIBUTED_VERBATIM_OVERLAP")
        self.assertGreaterEqual(res_find["max_contiguous_words"], 35)

        # 2. Same passage enclosed in quotation marks -> REPRODUCED_CLEAN (quote guard)
        res_quoted = verify_law_review_overlap(
            target_passage=passage,
            prior_passage=passage,
            target_pub_year=2012,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Blackstone"],
            target_full_text=f'Part II. As scholars note, "{passage}" Footnote 14: Id.',
        )
        self.assertEqual(res_quoted["verdict_code"], "REPRODUCED_CLEAN")
        self.assertTrue(res_quoted["enclosed_in_quotes"])

        # 3. Same passage with prior author surname cited in page footnotes -> REPRODUCED_CLEAN (attribution guard)
        res_cited = verify_law_review_overlap(
            target_passage=passage,
            prior_passage=passage,
            target_pub_year=2012,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Blackstone"],
            target_full_text=f"Part II. {passage} Footnote 14: See Blackstone, Delegation and Federal Commissions (2004).",
        )
        self.assertEqual(res_cited["verdict_code"], "REPRODUCED_CLEAN")
        self.assertTrue(res_cited["cited_in_local_footnotes_or_page"])

        # 4. Article published after 2015 (not >10 years old) -> fails historical_cutoff_ok
        res_recent = verify_law_review_overlap(
            target_passage=passage,
            prior_passage=passage,
            target_pub_year=2020,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Blackstone"],
            target_full_text=f"Part II. {passage}",
        )
        self.assertFalse(res_recent["historical_cutoff_ok"])
        self.assertEqual(res_recent["verdict_code"], "REPRODUCED_CLEAN")

        # 5. Real in-memory pypdf PDF anchor test (source_kind="oa_pdf", page_start=1, page_end=1)
        writer = PdfWriter()
        for page_txt in ("Page one constitutional doctrine analysis.", "Page two unrelated appendix."):
            page = writer.add_blank_page(width=612, height=792)
            font_dict = DictionaryObject(
                {
                    NameObject("/Type"): NameObject("/Font"),
                    NameObject("/Subtype"): NameObject("/Type1"),
                    NameObject("/BaseFont"): NameObject("/Helvetica"),
                }
            )
            page[NameObject("/Resources")] = DictionaryObject(
                {NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font_dict)})}
            )
            stream = DecodedStreamObject()
            stream.set_data(f"BT /F1 12 Tf 72 720 Td ({page_txt}) Tj ET".encode("latin-1"))
            page[NameObject("/Contents")] = writer._add_object(stream)
        buf = io.BytesIO()
        writer.write(buf)
        pdf_bytes = buf.getvalue()

        ok_p1, msg_p1 = verify_quote_anchor(
            pdf_bytes,
            {
                "source_kind": "oa_pdf",
                "page_start": 1,
                "page_end": 1,
                "verbatim_quote": "constitutional doctrine analysis",
            },
        )
        self.assertTrue(ok_p1, msg_p1)
        bad_p1, _ = verify_quote_anchor(
            pdf_bytes,
            {
                "source_kind": "oa_pdf",
                "page_start": 1,
                "page_end": 1,
                "verbatim_quote": "unrelated appendix",
            },
        )
        self.assertFalse(bad_p1)

    def test_pdf_undisclosed_affiliation_or_funder_coi(self) -> None:
        from pypdf import PdfWriter
        from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

        def _make_pdf(text: str) -> bytes:
            writer = PdfWriter()
            page = writer.add_blank_page(width=612, height=792)
            font_dict = DictionaryObject(
                {
                    NameObject("/Type"): NameObject("/Font"),
                    NameObject("/Subtype"): NameObject("/Type1"),
                    NameObject("/BaseFont"): NameObject("/Helvetica"),
                }
            )
            page[NameObject("/Resources")] = DictionaryObject(
                {NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font_dict)})}
            )
            stream = DecodedStreamObject()
            stream.set_data(f"BT /F1 12 Tf 72 720 Td ({text}) Tj ET".encode("latin-1"))
            page[NameObject("/Contents")] = writer._add_object(stream)
            buf = io.BytesIO()
            writer.write(buf)
            return buf.getvalue()

        target_pdf = _make_pdf("By Jane Vance. Professor of Law, State University. No external support reported.")
        comp_pdf = _make_pdf("By Jane Vance. Consulting counsel retained by Acme Energy Corp in 2012 litigation.")

        flagged = verify_undisclosed_coi(
            target_xml_bytes=target_pdf,
            claimed_no_coi_quote="Professor of Law, State University. No external support reported.",
            check_mode="pdf_undisclosed_affiliation_or_funder",
            comparator_xml_bytes=comp_pdf,
            comparator_coi_quote="Consulting counsel retained by Acme Energy Corp in 2012 litigation.",
            undisclosed_entity_terms=["Acme Energy"],
            shared_author_surname="Vance",
        )
        self.assertEqual(flagged["verdict_code"], "UNDISCLOSED_FUNDING_OR_COI")
        self.assertTrue(flagged["entity_omitted_in_target"])
        self.assertTrue(flagged["comparator_disclosure_verified"])

        disclosed_pdf = _make_pdf("By Jane Vance. Professor of Law. Author served as counsel to Acme Energy Corp.")
        clean = verify_undisclosed_coi(
            target_xml_bytes=disclosed_pdf,
            claimed_no_coi_quote="Professor of Law. Author served as counsel to Acme Energy Corp.",
            check_mode="pdf_undisclosed_affiliation_or_funder",
            comparator_xml_bytes=comp_pdf,
            comparator_coi_quote="Consulting counsel retained by Acme Energy Corp in 2012 litigation.",
            undisclosed_entity_terms=["Acme Energy"],
            shared_author_surname="Vance",
        )
        self.assertEqual(clean["verdict_code"], "REPRODUCED_CLEAN")
        self.assertFalse(clean["entity_omitted_in_target"])

    def test_humanities_text_overlap_2022_cutoff_and_clean_control(self) -> None:
        passage = (
            "Archival silence in Atlantic historiography compels historians to confront the limits of colonial "
            "ledgers while testing whether narrative reconstruction introduces speculative claims that exceed "
            "surviving documentary witnesses across early modern maritime records and parish registers."
        )
        res_find = verify_law_review_overlap(
            target_passage=passage,
            prior_passage=passage,
            target_pub_year=2021,
            prior_pub_year=2008,
            shared_authors=[],
            prior_author_surnames=["Hartman"],
            prior_work_title_anchor="Archival Silence and Maritime Records",
            target_pdf_bytes=None,
            target_full_text=f"Section 2. {passage} Endnote 7: See Braudel (1972).",
            max_historical_pub_year=2022,
        )
        self.assertTrue(res_find["historical_cutoff_ok"])
        self.assertEqual(res_find["verdict_code"], "UNATTRIBUTED_VERBATIM_OVERLAP")

        res_clean = verify_law_review_overlap(
            target_passage=passage,
            prior_passage="Early Greek lyric poetry circulated through sympotic performance networks across archaic city states.",
            target_pub_year=2021,
            prior_pub_year=2008,
            shared_authors=[],
            prior_author_surnames=["Nagy"],
            prior_work_title_anchor="Archaic Lyric Performance",
            target_pdf_bytes=None,
            target_full_text=f"Section 2. {passage}",
            max_historical_pub_year=2022,
            check_mode="attribution_control",
        )
        self.assertEqual(res_clean["verdict_code"], "REPRODUCED_CLEAN")
        self.assertLess(res_clean["max_contiguous_words"], 5)

    def test_synthetic_data_variance_cloning_terminal_digits_and_citation_forensics(self) -> None:
        # 1. Variance hyper-uniformity across 4 large independent groups (passes adversarial rounding guard)
        res_var = verify_synthetic_data_forensics(
            mode="variance_hyper_uniformity",
            groups=[
                {"label": "Arm A", "n": 60, "sd": "4.20"},
                {"label": "Arm B", "n": 60, "sd": "4.20"},
                {"label": "Arm C", "n": 60, "sd": "4.20"},
                {"label": "Arm D", "n": 60, "sd": "4.20"},
            ],
            sd_decimals=2,
            independent_groups=True,
        )
        self.assertEqual(res_var["verdict_code"], "SYNTHETIC_DATA_DISPERSION_ANOMALY")
        self.assertLess(res_var["p_left_rounding_guarded"], 0.0005)

        # Coarse 1-decimal rounding with small N must NOT false-positive under adversarial rounding guard
        res_var_coarse = verify_synthetic_data_forensics(
            mode="variance_hyper_uniformity",
            groups=[
                {"label": "G1", "n": 10, "sd": "1.2"},
                {"label": "G2", "n": 10, "sd": "1.2"},
                {"label": "G3", "n": 10, "sd": "1.2"},
            ],
            sd_decimals=1,
            independent_groups=True,
        )
        self.assertEqual(res_var_coarse["verdict_code"], "REPRODUCED_CLEAN")

        # 2. Cloned multi-decimal (mean, SD) tuples across distinct experimental arms
        res_clone = verify_synthetic_data_forensics(
            mode="cloned_summary_tuples",
            cells=[
                {"label": "Biomarker A / Arm 1", "n": 50, "mean": "14.37", "sd": "2.86"},
                {"label": "Biomarker A / Arm 2", "n": 50, "mean": "14.37", "sd": "2.86"},
                {"label": "Biomarker B / Arm 1", "n": 50, "mean": "19.42", "sd": "3.18"},
                {"label": "Biomarker B / Arm 2", "n": 50, "mean": "19.42", "sd": "3.18"},
                {"label": "Biomarker C / Arm 1", "n": 50, "mean": "11.05", "sd": "2.14"},
                {"label": "Biomarker C / Arm 2", "n": 50, "mean": "12.91", "sd": "2.67"},
            ],
            mean_decimals=2,
            sd_decimals=2,
        )
        self.assertEqual(res_clone["verdict_code"], "SYNTHETIC_DATA_DISPERSION_ANOMALY")
        self.assertEqual(res_clone["excess_duplicates"], 2)

        # Distinct cells stay clean
        res_clone_clean = verify_synthetic_data_forensics(
            mode="cloned_summary_tuples",
            cells=[
                {"label": "A1", "n": 40, "mean": "14.37", "sd": "2.86"},
                {"label": "A2", "n": 40, "mean": "15.12", "sd": "3.04"},
                {"label": "B1", "n": 40, "mean": "19.42", "sd": "3.18"},
                {"label": "B2", "n": 40, "mean": "18.88", "sd": "2.95"},
            ],
            mean_decimals=2,
            sd_decimals=2,
        )
        self.assertEqual(res_clone_clean["verdict_code"], "REPRODUCED_CLEAN")

        # 3. Terminal-digit uniformity test on 50 exact strings
        skewed_vals = [f"12.{i % 9}7" for i in range(30)] + [f"14.{i % 9}3" for i in range(20)]
        res_td = verify_synthetic_data_forensics(mode="terminal_digit_anomaly", values=skewed_vals, min_decimals=2)
        self.assertEqual(res_td["verdict_code"], "SYNTHETIC_DATA_DISPERSION_ANOMALY")
        self.assertLess(res_td["p_chi2"], 0.0005)

        uniform_vals = [f"12.{i % 9}{d}" for i in range(5) for d in range(10)]
        res_td_clean = verify_synthetic_data_forensics(mode="terminal_digit_anomaly", values=uniform_vals, min_decimals=2)
        self.assertEqual(res_td_clean["verdict_code"], "REPRODUCED_CLEAN")

        # 4. Phantom / mismatched citation DOI forensics
        canon_oa = {
            "doi": "https://doi.org/10.1000/real-biochem-2019",
            "title": "Crystal Structure of Bacterial Pyruvate Kinase at High Resolution",
            "authors": [{"name": "Elena Rostova"}, {"name": "Kenji Takahashi"}],
        }
        res_cit_bad = verify_citation_forensics(
            cited_entry_quote="Smith, J. (2020). Civic Trust in European Democracies. doi:10.1000/real-biochem-2019",
            cited_doi="10.1000/real-biochem-2019",
            claimed_author_surnames=["Smith"],
            claimed_title="Civic Trust in European Democracies",
            canonical_openalex_obj=canon_oa,
        )
        self.assertEqual(res_cit_bad["verdict_code"], "PHANTOM_OR_MISMATCHED_CITATION")
        self.assertEqual(res_cit_bad["shared_surnames"], [])

        res_cit_ok = verify_citation_forensics(
            cited_entry_quote="Rostova, E., & Takahashi, K. (2019). Crystal Structure of Bacterial Pyruvate Kinase. doi:10.1000/real-biochem-2019",
            cited_doi="10.1000/real-biochem-2019",
            claimed_author_surnames=["Rostova", "Takahashi"],
            claimed_title="Crystal Structure of Bacterial Pyruvate Kinase",
            canonical_openalex_obj=canon_oa,
        )
        self.assertEqual(res_cit_ok["verdict_code"], "REPRODUCED_CLEAN")

        # 5. JATS XML table parser lead extraction
        xml_fixture = b"""<article><body>
          <table-wrap id="t1"><label>Table 1</label><caption><p>Four-arm trial outcomes (scale 1-5)</p></caption>
          <table>
            <thead><tr><th>Measure</th><th>Arm 1 (n=60)</th><th>Arm 2 (n=60)</th><th>Arm 3 (n=60)</th><th>Arm 4 (n=60)</th></tr></thead>
            <tbody>
              <tr><td>Score A</td><td>3.12 +/- 4.20</td><td>3.45 +/- 4.20</td><td>3.88 +/- 4.20</td><td>4.01 +/- 4.20</td></tr>
            </tbody>
          </table></table-wrap>
        </body></article>"""
        leads = extract_jats_table_forensic_leads(xml_fixture)
        self.assertEqual(leads["tables_parsed"], 1)
        self.assertGreaterEqual(len(leads["variance_hyper_uniformity_leads"]), 1)
        self.assertGreaterEqual(len(leads["bounded_scale_leads"]), 1)

        # Comma-formatted sample sizes (e.g., n = 39,152) must not truncate to n = 39 and false-flag GRIM
        xml_comma_n = b"""<article><body>
          <table-wrap id="t2"><label>Table 2</label><caption><p>Number of visits count summary</p></caption>
          <table>
            <thead><tr><th>Measure</th><th>Cohort A (n = 39,152)</th></tr></thead>
            <tbody>
              <tr><td>Number of visits</td><td>1.29 (2.97)</td></tr>
            </tbody>
          </table></table-wrap>
        </body></article>"""
        leads_comma = extract_jats_table_forensic_leads(xml_comma_n)
        self.assertEqual(leads_comma["grim_grimmer_leads"], [])


if __name__ == "__main__":
    unittest.main()
