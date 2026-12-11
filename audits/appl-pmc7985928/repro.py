# SPDX-License-Identifier: Apache-2.0
"""Network-free verification script for Haeder (2021) summary statistics, OLS tables, and Table 4/5 integrity."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from scipy import stats


def _resolve_data(rel_path: str) -> Path:
    for cand in (
        Path(rel_path),
        Path(__file__).resolve().parent / rel_path,
        Path(Path(rel_path).name),
    ):
        if cand.is_file():
            return cand
    raise FileNotFoundError(f"Missing CSV input: {rel_path}")


def main() -> None:
    # 1. Verify binary SD conservation and bounded moment bounds across Table A2 (30 variables)
    a2_binary_checked = 0
    a2_binary_max_sd_diff = 0.0
    a2_bounded_checked = 0
    a2_bounded_within_popoviciu = 0
    with _resolve_data("data/table_a2_descriptive_stats.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            n_val = int(row["n"])
            mean_v = float(row["mean"])
            sd_v = float(row["sd"])
            mn = float(row["min"])
            mx = float(row["max"])
            if mn == 0.0 and mx == 1.0:
                a2_binary_checked += 1
                expected_sd = math.sqrt(mean_v * (1.0 - mean_v) * (n_val / (n_val - 1.0)))
                a2_binary_max_sd_diff = max(a2_binary_max_sd_diff, abs(expected_sd - sd_v))
            else:
                a2_bounded_checked += 1
                max_sd_bd = math.sqrt(max(0.0, (mx - mean_v) * (mean_v - mn)) * (n_val / (n_val - 1.0)))
                if sd_v <= max_sd_bd + 0.02:
                    a2_bounded_within_popoviciu += 1

    # 2. Audit all regression (beta, SE, significance star) pairs across Table 1, Table 4, and Table A3
    reg_total_cells = 0
    reg_nonzero_se_cells = 0
    reg_zero_se_cells = 0
    reg_star_consistent = 0
    reg_star_mismatches: list[dict[str, object]] = []
    t1_map: dict[tuple[str, str], tuple[float, float]] = {}
    t4_map: dict[tuple[str, str], tuple[float, float]] = {}

    with _resolve_data("data/table_regressions_coef_se.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            reg_total_cells += 1
            tname = row["table_name"]
            mcol = row["model_col"]
            n_obs = int(row["n_obs"])
            var = row["variable"]
            coef = float(row["coef"])
            stars = row["stars"]
            se = float(row["se"])

            if tname == "Table 1":
                t1_map[(mcol, var)] = (coef, se)
            elif tname == "Table 4":
                t4_map[(mcol, var)] = (coef, se)

            if se == 0.0:
                reg_zero_se_cells += 1
                continue

            reg_nonzero_se_cells += 1
            df = max(100, n_obs - 60)
            c_lo = max(0.0, abs(coef) - 0.0005)
            c_hi = abs(coef) + 0.0005
            s_lo = max(1e-6, se - 0.0005)
            s_hi = se + 0.0005
            p_min = float(2.0 * stats.t.sf(c_hi / s_lo, df))
            p_max = float(2.0 * stats.t.sf(c_lo / s_hi, df))

            ok = True
            if stars == "***" and p_min >= 0.01:
                ok = False
            elif stars == "**" and (p_max < 0.01 or p_min >= 0.05):
                ok = False
            elif stars == "*" and (p_max < 0.05 or p_min >= 0.10):
                ok = False
            elif stars == "" and p_max < 0.10:
                ok = False

            if ok:
                reg_star_consistent += 1
            else:
                reg_star_mismatches.append({"table": tname, "col": mcol, "var": var, "coef": coef, "stars": stars, "se": se})

    # 3. Document Table 4 Constant vs Democrat row duplication and Table 1 difference alignment
    setting_pairs = [
        ("Diff_Daycare", "Gen_Daycare", "Cov_Stu_Daycare"),
        ("Diff_K12", "Gen_K12", "Cov_Stu_K12"),
        ("Diff_University", "Gen_University", "Cov_Stu_University"),
    ]
    t4_const_vs_democrat_exact_match = True
    t4_const_vs_t1_diff: dict[str, dict[str, float]] = {}
    for dcol, gcol, ccol in setting_pairs:
        d_b, d_se = t4_map[(dcol, "Democrat")]
        k_b, k_se = t4_map[(dcol, "Constant")]
        if (d_b, d_se) != (k_b, k_se):
            t4_const_vs_democrat_exact_match = False
        g_b, _ = t1_map[(gcol, "Constant")]
        c_b, _ = t1_map[(ccol, "Constant")]
        t4_const_vs_t1_diff[dcol] = {
            "reported_constant_coef": k_b,
            "reported_constant_se": k_se,
            "democrat_coef": d_b,
            "democrat_se": d_se,
            "expected_approx_constant": round(c_b - g_b, 3),
        }

    # 4. Inspect Table 5 missing K-12 Democrats row
    t5_within_rows: list[list[str]] = []
    with _resolve_data("data/table5_wald_pvalues.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["panel"] == "within_setting":
                t5_within_rows.append([row["col1_label"], row["party_group"], row["col3_p"], row["col4_p"], row["col5_p"]])

    # 5. Inspect Table A1 party percentages sum
    party_sums: dict[str, int] = {"raw": 0, "weighted": 0}
    with _resolve_data("data/table_a1_benchmarks.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["variable"] in ("Democrat", "Republican", "Independent"):
                party_sums["raw"] += int(row["raw"])
                party_sums["weighted"] += int(row["weighted"])

    star_fraction = reg_star_consistent / reg_nonzero_se_cells if reg_nonzero_se_cells else 0.0
    payload = {
        "declared_methods_run": {
            "consistent_wald_star_fraction": round(star_fraction, 6),
            "reg_total_cells": reg_total_cells,
            "reg_nonzero_se_cells": reg_nonzero_se_cells,
            "reg_zero_se_age_sq_cells": reg_zero_se_cells,
            "reg_star_consistent": reg_star_consistent,
            "table_a2_binary_checked": a2_binary_checked,
            "table_a2_binary_max_sd_diff": round(a2_binary_max_sd_diff, 6),
            "table_a2_bounded_checked": a2_bounded_checked,
            "table_a2_bounded_within_popoviciu": a2_bounded_within_popoviciu,
            "table_a1_party_sums": party_sums,
        },
        "typographical_anomalies_documented": {
            "table4_constant_equals_democrat_row": t4_const_vs_democrat_exact_match,
            "table4_constant_comparison": t4_const_vs_t1_diff,
            "table5_within_setting_rows_count": len(t5_within_rows),
            "table5_within_setting_rows": t5_within_rows,
            "reg_star_mismatches": reg_star_mismatches,
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
