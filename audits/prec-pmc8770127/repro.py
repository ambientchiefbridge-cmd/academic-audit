#!/usr/bin/env python3
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0
"""Deterministic reproduction script for prec-pmc8770127 (PMC8770127, Nature 2022)."""
from __future__ import annotations

import csv
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_UP
import json
import math
from pathlib import Path
import statistics


def _round_variants(val: Decimal, dec: int = 0) -> set[Decimal]:
    q = Decimal("1") if dec <= 0 else Decimal(f"1e-{dec}")
    modes = (ROUND_HALF_UP, ROUND_HALF_EVEN, ROUND_DOWN, ROUND_UP)
    return {val.quantize(q, rounding=m) for m in modes}


def _can_denominator_produce_pcts(denominator: int, pcts: list[int]) -> list[tuple[int, ...]]:
    matches: list[tuple[int, ...]] = []
    if len(pcts) != 3 or denominator <= 0:
        return matches
    for a in range(denominator + 1):
        pa = Decimal(a * 100) / Decimal(denominator)
        if Decimal(pcts[0]) not in _round_variants(pa, 0):
            continue
        for b in range(denominator - a + 1):
            c = denominator - a - b
            pb = Decimal(b * 100) / Decimal(denominator)
            pc = Decimal(c * 100) / Decimal(denominator)
            if Decimal(pcts[1]) in _round_variants(pb, 0) and Decimal(pcts[2]) in _round_variants(pc, 0):
                matches.append((a, b, c))
    return matches


def _load_csv(rel_path: str) -> list[dict[str, str]]:
    base = Path(__file__).resolve().parent
    cand = base / rel_path
    if not cand.is_file():
        cand = base / "data" / Path(rel_path).name
    with cand.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _mean_sem(vals: list[float]) -> tuple[float, float]:
    n = len(vals)
    m = sum(vals) / n
    if n < 2:
        return m, 0.0
    s = math.sqrt(sum((x - m) ** 2 for x in vals) / (n - 1))
    return m, s / math.sqrt(n)


def main() -> None:
    fig4_rows = _load_csv("data/fig4ab_vcap_crpc_tumors.csv")
    ed12b_rows = _load_csv("data/ed12b_mda_pca_tumors.csv")
    ed12c_rows = _load_csv("data/ed12c_mda_pca_weights.csv")
    herg_rows = _load_csv("data/supp_table3_herg.csv")

    # 1. Re-verify Fig. 4a, b RECIST counts and percentages directly from caliper measurements
    arm_order = [
        "Vehicle",
        "Enzalutamide 10mg/kg",
        "AU-15330 60mg/kg",
        "AU-15330+Enzalutamide",
    ]
    fig4_summary: dict[str, dict[str, object]] = {}
    for arm in arm_order:
        sub = [r for r in fig4_rows if r["arm"] == arm]
        n = len(sub)
        pd_cnt = 0
        sd_cnt = 0
        pr_cnt = 0
        non_pd_items = []
        for r in sub:
            d1 = float(r["day1_mm3"])
            d33 = float(r["day33_mm3"])
            pct = ((d33 - d1) / d1) * 100.0
            if pct >= 20.0:
                pd_cnt += 1
            elif pct <= -30.0:
                pr_cnt += 1
            else:
                sd_cnt += 1
                non_pd_items.append({"col": r["excel_col"], "day1": d1, "day33": d33, "pct_change": round(pct, 4)})
        fig4_summary[arm] = {
            "n_tumors": n,
            "pd_count": pd_cnt,
            "sd_count": sd_cnt,
            "pr_count": pr_cnt,
            "pd_pct": round(pd_cnt / n * 100.0, 4),
            "sd_pct": round(sd_cnt / n * 100.0, 4),
            "pr_pct": round(pr_cnt / n * 100.0, 4),
            "non_pd_outliers_for_enzalutamide_check": non_pd_items if arm == "Enzalutamide 10mg/kg" else [],
        }

    feasible_n20 = _can_denominator_produce_pcts(20, [61, 33, 6])
    feasible_n18 = _can_denominator_produce_pcts(18, [61, 33, 6])

    # 2. Re-verify Extended Data Fig. 12b Day 18 -> Day 22 attrition and mean trajectory reversal
    days = ["day_1", "day_4", "day_8", "day_11", "day_15", "day_18", "day_22"]
    ed12b_counts: dict[str, dict[str, int]] = {}
    ed12b_means: dict[str, dict[str, float]] = {}
    for arm in ["Vehicle", "Enzalutamide 10mg/kg", "AU-15330+Enzalutamide"]:
        sub = [r for r in ed12b_rows if r["arm"] == arm]
        ed12b_counts[arm] = {}
        ed12b_means[arm] = {}
        for dk in days:
            vals = [float(r[dk]) for r in sub if r[dk] != ""]
            ed12b_counts[arm][dk] = len(vals)
            ed12b_means[arm][dk] = round(sum(vals) / len(vals), 4)

    combo_sub = [r for r in ed12b_rows if r["arm"] == "AU-15330+Enzalutamide"]
    combo_retained = [r for r in combo_sub if r["day_22"] != ""]
    combo_dropped = [r for r in combo_sub if r["day_22"] == ""]

    ret_d18 = [float(r["day_18"]) for r in combo_retained]
    ret_d22 = [float(r["day_22"]) for r in combo_retained]
    drop_d18 = [float(r["day_18"]) for r in combo_dropped]
    locf_d22 = [float(r["day_22"]) if r["day_22"] != "" else float(r["day_18"]) for r in combo_sub]

    diffs_ret = [b - a for a, b in zip(ret_d18, ret_d22)]
    mean_diff_ret, sem_diff_ret = _mean_sem(diffs_ret)
    paired_t_ret = mean_diff_ret / sem_diff_ret

    # 3. Verify Extended Data Fig. 12c weight counts
    ed12c_counts = {
        arm: len([r for r in ed12c_rows if r["arm"] == arm])
        for arm in ["Vehicle", "Enzalutamide 10mg/kg", "AU-15330+Enzalutamide"]
    }

    # 4. Verify Supplementary Table 3 (hERG) raw vs summary clamping (-1% -> 0%)
    raw_herg = [float(r["raw_pct_inhibition"]) for r in herg_rows]
    sum_herg = [float(r["summary_reported_pct_inhibition"]) for r in herg_rows]
    raw_mean = statistics.mean(raw_herg)
    raw_sd = statistics.stdev(raw_herg)
    sum_mean = statistics.mean(sum_herg)
    sum_sd = statistics.stdev(sum_herg)

    rows_ok = int(
        len(fig4_rows) == 72
        and len(ed12b_rows) == 52
        and len(ed12c_rows) == 44
        and len(herg_rows) == 3
    )

    payload = {
        "declared_methods_run": {
            "source_data_audit_rows_verified_fraction": float(rows_ok),
            "fig4ab_summary": fig4_summary,
            "au15330_61_33_6_integer_solutions_at_n20": feasible_n20,
            "au15330_61_33_6_integer_solutions_at_n18": feasible_n18,
            "ed12b_arm_counts_by_day": ed12b_counts,
            "ed12b_arm_means_by_day": ed12b_means,
            "ed12b_combo_retained_n": len(combo_retained),
            "ed12b_combo_dropped_n": len(combo_dropped),
            "ed12b_combo_dropped_cols": [r["excel_col"] for r in combo_dropped],
            "ed12b_combo_dropped_d18_mean": round(sum(drop_d18) / len(drop_d18), 4),
            "ed12b_combo_retained_d18_mean": round(sum(ret_d18) / len(ret_d18), 4),
            "ed12b_combo_retained_d22_mean": round(sum(ret_d22) / len(ret_d22), 4),
            "ed12b_combo_retained_growth_pct": round((sum(ret_d22) / sum(ret_d18) - 1.0) * 100.0, 4),
            "ed12b_combo_retained_paired_t": round(paired_t_ret, 4),
            "ed12b_combo_locf_d22_mean": round(sum(locf_d22) / len(locf_d22), 4),
            "ed12c_weight_counts": ed12c_counts,
            "herg_raw_mean_sd": [round(raw_mean, 4), round(raw_sd, 4)],
            "herg_summary_recomputed_mean_sd": [round(sum_mean, 4), round(sum_sd, 4)],
        }
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
