#!/usr/bin/env python3
"""Offline summary-level statistical, risk-table, E-value, and hospital-sum audit for ml-pmc7311917 (Apache-2.0)."""
from __future__ import annotations

import json
import math

# Figure 2 day-by-day PSM risk table: day -> (at_risk, death, discharge, loss_of_fu)
FIG2_STATIN_N = 861
FIG2_STATIN = {
    0: (861, 0, 0, 0),
    4: (858, 3, 1, 0),
    8: (845, 10, 26, 6),
    12: (835, 16, 91, 10),
    16: (806, 30, 197, 25),
    20: (790, 36, 295, 35),
    24: (776, 42, 394, 43),
    28: (770, 45, 506, 46),
}

FIG2_NONSTATIN_N = 3444
FIG2_NONSTATIN = {
    0: (3444, 0, 0, 0),
    4: (3389, 44, 27, 11),
    8: (3253, 142, 197, 49),
    12: (3152, 202, 561, 90),
    16: (3015, 250, 991, 179),
    20: (2943, 282, 1383, 219),
    24: (2892, 309, 1795, 243),
    28: (2856, 325, 2204, 263),
}

# Table 3 and Table 4 primary/secondary ratio-CI tuples (point, lo, hi, reported_p_str)
TABLE3_TUPLES = [
    ("T3_unm_statin_IRR", 0.78, 0.61, 0.996, "0.046"),
    ("T3_unm_statin_CoxTV", 0.63, 0.48, 0.84, "0.001"),
    ("T3_unm_statin_MSM", 0.72, 0.54, 0.97, "0.032"),
    ("T3_psm_statin_IRR", 0.53, 0.39, 0.72, "<0.001"),
    ("T3_psm_statin_MixedCox", 0.58, 0.43, 0.80, "0.001"),
    ("T3_unm_ace_IRR", 0.62, 0.34, 1.14, "0.119"),
    ("T3_unm_ace_CoxTV", 0.48, 0.21, 1.07, "0.074"),
    ("T3_unm_ace_MSM_table3", 1.20, 0.63, 2.24, "0.587"),
    ("T3_psm_ace_IRR", 0.34, 0.14, 0.81, "0.010"),
    ("T3_psm_ace_MixedCox", 0.32, 0.12, 0.82, "0.018"),
]

# Table S11 21-hospital patient distribution (statin_n, non_statin_n, total_n)
HOSPITAL_COUNTS = [
    (29, 570, 599), (130, 1232, 1362), (27, 437, 464), (25, 1029, 1054),
    (42, 567, 609), (29, 345, 374), (223, 1669, 1892), (25, 331, 356),
    (42, 831, 873), (0, 17, 17), (12, 301, 313), (0, 33, 33),
    (0, 42, 42), (5, 132, 137), (0, 44, 44), (0, 37, 37),
    (6, 267, 273), (8, 102, 110), (10, 177, 187), (335, 2664, 2999),
    (271, 1935, 2206),
]


def e_value_from_rr(rr: float) -> float:
    r = max(rr, 1.0 / rr)
    return r + math.sqrt(r * (r - 1.0))


def main() -> None:
    # 1. Verify Figure 2 at-risk conservation at every day checkpoint
    fig2_mismatches = []
    for grp_name, total_n, rows in [
        ("Statin", FIG2_STATIN_N, FIG2_STATIN),
        ("Non-Statin", FIG2_NONSTATIN_N, FIG2_NONSTATIN),
    ]:
        for day, (at_risk, death, discharge, loss) in rows.items():
            if total_n - death - loss != at_risk:
                fig2_mismatches.append((grp_name, day, at_risk, total_n - death - loss))

    # 2. Verify PSM 28-day death rates printed in Abstract and p[34] (5.2% vs 9.4%)
    statin_mort_pct = 100.0 * FIG2_STATIN[28][1] / FIG2_STATIN_N
    nonstatin_mort_pct = 100.0 * FIG2_NONSTATIN[28][1] / FIG2_NONSTATIN_N

    # 3. Verify Table 3 log-ratio CI midpoints
    max_log_gap = 0.0
    for _, est, lo, hi, _ in TABLE3_TUPLES:
        geom = math.sqrt(lo * hi)
        max_log_gap = max(max_log_gap, abs(est - geom))

    # 4. Verify Table S11 hospital sums
    s11_statin = sum(s for s, _, _ in HOSPITAL_COUNTS)
    s11_non = sum(ns for _, ns, _ in HOSPITAL_COUNTS)
    s11_tot = sum(t for _, _, t in HOSPITAL_COUNTS)
    row_ok = all(s + ns == t for s, ns, t in HOSPITAL_COUNTS)

    # 5. VanderWeele & Ding (2017) E-value bounds for Mixed Cox aHR = 0.58 (0.43-0.80)
    hr_primary = 0.58
    e_rare = e_value_from_rr(hr_primary)
    rr_sqrt = (1.0 - 0.5 ** math.sqrt(hr_primary)) / (1.0 - 0.5 ** (1.0 / math.sqrt(hr_primary)))
    e_common_sqrt = e_value_from_rr(rr_sqrt)
    p0_matched = FIG2_NONSTATIN[28][1] / FIG2_NONSTATIN_N
    rr_p0 = (1.0 - (1.0 - p0_matched) ** hr_primary) / p0_matched
    e_at_observed_p0 = e_value_from_rr(rr_p0)

    out = {
        "declared_methods_run": {
            "psm_statin_death_pct": round(statin_mort_pct, 4),
            "psm_nonstatin_death_pct": round(nonstatin_mort_pct, 4),
            "fig2_conservation_errors": len(fig2_mismatches),
            "table3_max_geom_midpoint_diff": round(max_log_gap, 4),
            "table_s11_row_sum_ok": row_ok,
            "table_s11_total_n": s11_tot,
            "table_s11_statin_n": s11_statin,
            "table_s11_nonstatin_n": s11_non,
            "e_value_rare_hr_058": round(e_rare, 3),
            "e_value_common_sqrt_058": round(e_common_sqrt, 3),
            "e_value_observed_p0_094": round(e_at_observed_p0, 3),
            "printed_e_value_p38": 3.41,
        }
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
