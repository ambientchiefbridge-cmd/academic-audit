# SPDX-License-Identifier: Apache-2.0
"""Network-free verification script for Cox and Wallace (2022) Tables 1-4 and prose comparisons."""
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
    raise FileNotFoundError(f"Missing required CSV input: {rel_path}")


def main() -> None:
    # 1. Verify all 68 Table 1 weighted means and 95% confidence intervals
    t1_rows = list(csv.DictReader(_resolve_data("data/table1_summary_ci.csv").open(encoding="utf-8", newline="")))
    ci_contained = 0
    ci_max_asym = 0.0
    category_sums: dict[tuple[str, str], float] = {}
    for row in t1_rows:
        mean_v = float(row["mean"])
        lo = float(row["ci_low"])
        hi = float(row["ci_high"])
        if lo <= mean_v <= hi:
            ci_contained += 1
        ci_max_asym = max(ci_max_asym, abs((mean_v - lo) - (hi - mean_v)))
        grp = row["group"]
        if grp == "Net worth":
            category_sums[(grp, row["status"])] = round(category_sums.get((grp, row["status"]), 0.0) + mean_v, 4)
        elif grp == "Education" and row["variable"] != "1980 Armed Forces Qualification Test":
            category_sums[(grp, row["status"])] = round(category_sums.get((grp, row["status"]), 0.0) + mean_v, 4)
        elif grp == "Cognition outcomes" and row["variable"] in ("Normal", "CIND", "Dementia"):
            category_sums[("Cognition_3cat", row["status"])] = round(category_sums.get(("Cognition_3cat", row["status"]), 0.0) + mean_v, 4)

    # 2. Verify all 175 regression estimates and SEs across Tables 2, 3, and 4
    reg_rows = list(csv.DictReader(_resolve_data("data/tables_2_3_4_regressions.csv").open(encoding="utf-8", newline="")))
    normal_star_consistent = 0
    boundary_cases: list[dict[str, object]] = []
    ace_table2_signs: dict[str, dict[str, object]] = {}

    for row in reg_rows:
        tname = row["table_name"]
        scale = row["scale"]
        model = row["model"]
        var = row["variable"]
        val = float(row["estimate"])
        star = row["sig_star"]
        se = float(row["se"])

        is_or = scale != "ols_coef"
        if is_or:
            v_lo, v_hi = max(1e-6, val - 0.0005), val + 0.0005
            s_lo, s_hi = max(1e-6, se - 0.0005), se + 0.0005
            z_est = abs(math.log(val)) * val / se
            zs = [abs(math.log(vv)) * vv / ss_ for vv in (v_lo, v_hi) for ss_ in (s_lo, s_hi)]
            z_min, z_max = min(zs), max(zs)
        else:
            v_lo, v_hi = val - 0.0005, val + 0.0005
            s_lo, s_hi = max(1e-6, se - 0.0005), se + 0.0005
            z_est = abs(val) / se
            zs = [abs(vv) / ss_ for vv in (v_lo, v_hi) for ss_ in (s_lo, s_hi)]
            z_min, z_max = (0.0 if (v_lo <= 0.0 <= v_hi) else min(zs)), max(zs)

        p_norm = float(2.0 * stats.norm.sf(z_est))
        p_min = float(2.0 * stats.norm.sf(z_max))
        p_max = float(2.0 * stats.norm.sf(z_min))

        bad = False
        if star == "***" and p_min >= 0.001:
            bad = True
        elif star == "**" and (p_max < 0.001 or p_min >= 0.01):
            bad = True
        elif star == "*" and (p_max < 0.01 or p_min >= 0.05):
            bad = True
        elif star == "+" and (p_max < 0.05 or p_min >= 0.10):
            bad = True
        elif star == "" and p_max < 0.10:
            bad = True

        if not bad:
            normal_star_consistent += 1
        else:
            # Evaluate Student's t boundary under MICE multiple imputation df=80
            p_t80 = float(2.0 * stats.t.sf(z_est, df=80))
            boundary_cases.append({
                "table": tname,
                "model": model,
                "variable": var,
                "estimate": val,
                "star": star,
                "se": se,
                "abs_z": round(z_est, 4),
                "p_normal": round(p_norm, 5),
                "p_t_df80": round(p_t80, 5),
            })

        if tname == "Table 2" and model == "Model_10" and (
            var.startswith("Lived with someone") or var.startswith("Physically harmed")
        ):
            ace_table2_signs[var] = {"table2_model10_coef": val, "sig_star": star, "se": se}

    # 3. Verify Underweight TICS-m exact p-value claim (-0.755 / 0.535, p = 0.159)
    t_uw = -0.755 / 0.535
    p_uw_norm = float(2.0 * stats.norm.sf(abs(t_uw)))

    payload = {
        "declared_methods_run": {
            "table1_ci_contained_fraction": round(ci_contained / len(t1_rows), 6),
            "table1_rows_checked": len(t1_rows),
            "table1_ci_containment_count": ci_contained,
            "table1_ci_max_asymmetry": round(ci_max_asym, 6),
            "table1_category_sums": {f"{k[0]}|{k[1]}": v for k, v in sorted(category_sums.items())},
            "regressions_total_cells": len(reg_rows),
            "normal_wald_consistent_cells": normal_star_consistent,
            "underweight_t_stat": round(t_uw, 4),
            "underweight_p_normal": round(p_uw_norm, 6),
        },
        "secondary_observations": {
            "mice_t_boundary_cells": boundary_cases,
            "table2_model10_positive_ace_coefs_vs_negative_prose": ace_table2_signs,
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
