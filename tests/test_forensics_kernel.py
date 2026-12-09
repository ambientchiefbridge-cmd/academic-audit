#!/usr/bin/env python3
"""Deterministic unit tests for the base-branch forensic kernel (tools/forensics/)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from forensics.baseline_and_figures import (  # noqa: E402
    verify_baseline_table_carlisle,
    verify_subpanel_duplication,
)
from forensics.reexecution_sandbox import run_reexecution_witness  # noqa: E402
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


if __name__ == "__main__":
    unittest.main()
