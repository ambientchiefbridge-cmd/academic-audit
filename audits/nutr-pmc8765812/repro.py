#!/usr/bin/env python3
"""Deterministic verification of Table 1-6 contingency margins, CORs, and AOR CIs in PMC8765812."""
from __future__ import annotations

import json
import math


def wald_or_ci(a: int, b: int, c: int, d: int) -> tuple[float, float, float]:
    odds_r = (a * d) / (b * c)
    se = math.sqrt(1.0 / a + 1.0 / b + 1.0 / c + 1.0 / d)
    lo = math.exp(math.log(odds_r) - 1.959963984540054 * se)
    hi = math.exp(math.log(odds_r) + 1.959963984540054 * se)
    return odds_r, lo, hi


def main() -> None:
    total_n = 198 + 194  # 392 respondents across Sex, Education, Profession, Religion, Marital, Table 5/6

    # 1. Table 1 Age distribution vs Table 5 Age distribution
    t1_age_printed = [157, 156, 16, 13]
    t1_age_sum = sum(t1_age_printed)  # 342 != 392
    t1_age41_pct_if_16 = 16 / total_n * 100.0  # 4.08%
    t5_age_groups = [(59, 98), (57, 99), (21, 45), (4, 9)]
    t5_age_totals = [y + n for y, n in t5_age_groups]  # [157, 156, 66, 13]
    t5_age41_pct = t5_age_totals[2] / total_n * 100.0  # 16.84%

    # 2. Table 2 Vaccine effectiveness variation (N = 150 subset)
    t2_v50_counts = [103, 17, 30]
    t2_v50_exact_pcts = [round(c / 150 * 100.0, 1) for c in t2_v50_counts]  # [68.7, 11.3, 20.0]

    # 3. Attitude & Perception planning to vaccinate (p[25], p[30], Table 5)
    att_pos_refuse_no = 161
    att_pos_total = 44 + 161  # 205
    att_pos_vacc_pct = round(att_pos_refuse_no / att_pos_total * 100.0, 2)  # 78.54%
    per_good_refuse_no = 189
    per_good_total = 48 + 189  # 237
    per_good_vacc_pct = round(per_good_refuse_no / per_good_total * 100.0, 2)  # 79.75%

    # 4. Recompute all 29 crude odds ratios (Table 5)
    cor_specs = [
        ("Sex Male vs Female", 68, 130, 73, 121, 0.87),
        ("Age 20-30 vs 51-60", 59, 98, 4, 9, 1.36),
        ("Age 31-40 vs 51-60", 57, 99, 4, 9, 1.29),
        ("Age 41-50 vs 51-60", 21, 45, 4, 9, 1.05),
        ("Edu <=Secondary vs Univ", 4, 12, 87, 170, 0.65),
        ("Edu Diploma vs Univ", 50, 69, 87, 170, 1.42),
        ("Religion Christian vs Muslim", 96, 146, 45, 105, 1.53),
        ("Marital Single vs Married", 67, 111, 74, 140, 1.14),
        ("Residence Rural vs Urban", 58, 93, 55, 109, 1.24),
        ("Residence Semi-urban vs Urban", 28, 49, 55, 109, 1.13),
        ("Household <=5 vs >5", 103, 174, 38, 77, 1.19),
        ("Duration <=10y vs >10y", 114, 192, 27, 59, 1.29),
        ("Insurance No vs Yes", 117, 198, 24, 53, 1.31),
        ("Family COVID No vs Yes", 107, 156, 34, 95, 1.92),
        ("Tested COVID No vs Yes", 104, 156, 37, 95, 1.71),
        ("Chronic No vs Yes", 130, 228, 11, 23, 1.19),
        ("Current smoker vs Never", 2, 10, 129, 218, 0.34),
        ("Ex-smoker vs Never", 10, 23, 129, 218, 0.74),
        ("Lab tech vs Doctor", 16, 30, 15, 19, 0.68),
        ("Nurse/midwife vs Doctor", 32, 98, 15, 19, 0.41),
        ("Pharmacist vs Doctor", 29, 21, 15, 19, 1.75),
        ("Radiographer vs Doctor", 7, 11, 15, 19, 0.81),
        ("Anesthesiologist vs Doctor", 10, 11, 15, 19, 1.15),
        ("Public health vs Doctor", 8, 28, 15, 19, 0.36),
        ("Non-med aux vs Doctor", 24, 33, 15, 19, 0.92),
        ("Training No vs Yes", 99, 136, 42, 115, 1.99),
        ("Knowledge Poor vs Good", 67, 80, 74, 171, 1.94),
        ("Attitude Negative vs Positive", 97, 90, 44, 161, 3.94),
        ("Perception Poor vs Good", 93, 62, 48, 189, 5.91),
    ]
    cor_deltas = []
    for _, y, n, ry, rn, rep_or in cor_specs:
        ex_or, _, _ = wald_or_ci(y, n, ry, rn)
        cor_deltas.append(abs(round(ex_or, 2) - rep_or))

    aor_rows = [
        ("Nurse/midwife", 0.38, 0.15, 0.97),
        ("Negative attitude", 3.06, 1.86, 5.03),
        ("Poor perception", 4.73, 2.91, 7.68),
    ]
    aor_midpoint_deltas = [round(abs(math.sqrt(lo * hi) - r), 4) for _, r, lo, hi in aor_rows]

    payload = {
        "declared_methods_run": {
            "total_n": total_n,
            "t1_age_sum": t1_age_sum,
            "t1_age41_count_printed": 16,
            "t5_age41_count_sum": t5_age_totals[2],
            "t1_age41_pct_exact_for_16": round(t1_age41_pct_if_16, 2),
            "t5_age41_pct_exact_for_66": round(t5_age41_pct, 2),
            "t2_v50_exact_pcts": t2_v50_exact_pcts,
            "t2_v50_no_pct_delta": round(abs(13.3 - 17 / 150 * 100.0), 2),
            "att_pos_total": att_pos_total,
            "att_pos_refuse_no": att_pos_refuse_no,
            "att_pos_vacc_pct": att_pos_vacc_pct,
            "per_good_total": per_good_total,
            "per_good_refuse_no": per_good_refuse_no,
            "per_good_vacc_pct": per_good_vacc_pct,
            "cor_rows_checked": len(cor_specs),
            "cor_max_abs_delta": round(max(cor_deltas), 4),
            "aor_headline_midpoint_deltas": aor_midpoint_deltas,
            "aor_headline_max_delta": max(aor_midpoint_deltas),
        },
        "mechanism_counterfactual_run": {
            "cor_max_abs_delta": round(max(cor_deltas), 4),
            "aor_headline_max_delta": max(aor_midpoint_deltas),
            "note": "All 29 Table 5 crude ORs and all headline Table 6 adjusted ORs reproduce within 0.01; errors are localized to Table 1 age 41-50 (16 vs 66), Table 2 No percentage (13.3% vs 11.3%), and p[25] attitude numerator (189 vs 161).",
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
