#!/usr/bin/env python3
"""Deterministic Table 1 margin and denominator check for clin-pmc6898227 (Apache-2.0)."""
from __future__ import annotations

import csv
import json
from pathlib import Path


def main() -> None:
    data_path = Path(__file__).resolve().parent / "data" / "table1_counts.csv"
    rows = []
    with data_path.open("r", encoding="utf-8", newline="") as fh:
        for rec in csv.DictReader(fh):
            rows.append(
                {
                    "trial": rec["trial"],
                    "arm": rec["arm"],
                    "n": int(rec["n"]),
                    "male_pct_reported": int(rec["male_pct_reported"]),
                    "nr": int(rec["nr"]),
                    "nr_pct_reported": int(rec["nr_pct_reported"]),
                    "nr_paired": int(rec["nr_paired"]),
                    "nr_paired_pct_reported": int(rec["nr_paired_pct_reported"]),
                    "r": int(rec["r"]),
                    "r_paired": int(rec["r_paired"]),
                    "r_paired_pct_reported": int(rec["r_paired_pct_reported"]),
                }
            )

    total_n = sum(x["n"] for x in rows)
    total_nr = sum(x["nr"] for x in rows)
    total_r = sum(x["r"] for x in rows)
    sum_reported_nr_pct = sum(x["nr_pct_reported"] for x in rows)

    arm_gaps = []
    pooled_diffs = []
    nr_paired_diffs = []
    r_paired_diffs = []
    male_grim_ok = []

    for x in rows:
        true_pct = 100.0 * x["nr"] / x["n"]
        pooled_pct_rounded = round(100.0 * x["nr"] / total_nr)
        arm_gaps.append(round(abs(true_pct - x["nr_pct_reported"]), 4))
        pooled_diffs.append(abs(pooled_pct_rounded - x["nr_pct_reported"]))

        nr_paired_diffs.append(abs(round(100.0 * x["nr_paired"] / x["nr"]) - x["nr_paired_pct_reported"]))
        r_paired_diffs.append(abs(round(100.0 * x["r_paired"] / x["r"]) - x["r_paired_pct_reported"]))

        implied_male = round(x["n"] * x["male_pct_reported"] / 100.0)
        male_grim_ok.append(round(100.0 * implied_male / x["n"]) == x["male_pct_reported"])

    payload = {
        "declared_methods_run": {
            "total_n": total_n,
            "total_nr": total_nr,
            "total_r": total_r,
            "sum_reported_nr_pct": sum_reported_nr_pct,
            "max_abs_pp_gap_vs_declared": max(arm_gaps),
            "pooled_denom_exact_match_max_diff": float(max(pooled_diffs)),
            "clean_nr_paired_max_diff": float(max(nr_paired_diffs)),
            "clean_r_paired_max_diff": float(max(r_paired_diffs)),
            "all_male_pct_grim_feasible": all(male_grim_ok),
        },
        "mechanism_counterfactual_run": {
            "true_per_arm_nr_pcts": [round(100.0 * x["nr"] / x["n"], 2) for x in rows],
            "pooled_denom_nr_pcts": [round(100.0 * x["nr"] / total_nr) for x in rows],
            "arm_abs_pp_gaps": arm_gaps,
        },
    }
    print(json.dumps(payload))


if __name__ == "__main__":
    main()
