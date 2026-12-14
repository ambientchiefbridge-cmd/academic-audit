#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Standalone network-free verification for PMC13157340 (Zhang et al., The Oncologist 2026)."""
from __future__ import annotations

import json
import math


def _betacf(a: float, b: float, x: float) -> float:
    maxit = 200
    eps = 3e-14
    fpmin = 1e-300
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, maxit + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def betainc(a: float, b: float, x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def t_critical_95(df: int) -> float:
    # Bisection solve two-sided p(t, df) == 0.05
    lo, hi = 1.9, 2.2
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        p = betainc(df / 2.0, 0.5, df / (df + mid * mid))
        if p > 0.05:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main() -> None:
    # 1. Table 2 (N = 710) full percentage verification across all 10 categorical sections
    table2_blocks = {
        "study_arm": [("GA intervention", 344, 48.5), ("Usual care", 366, 51.5)],
        "sex": [("Male", 402, 56.6), ("Female", 308, 43.4)],
        "race": [("Non-Hispanic White", 623, 87.7), ("Other", 86, 12.1), ("Missing", 1, 0.1)],
        "education": [("<=High school", 351, 49.4), (">High school", 359, 50.6)],
        "marital_status": [("Married/domestic partner", 446, 62.8), ("Other", 264, 47.2)],
        "income": [("<=$50000", 366, 51.5), (">$50000", 190, 26.8), ("Decline", 154, 21.7)],
        "living_status": [("Live alone", 171, 24.1), ("Live with others", 539, 75.9)],
        "cancer_type": [("GI", 246, 34.6), ("Lung", 177, 24.9), ("GU", 109, 15.4), ("Other", 178, 25.1)],
        "treatment_type": [("Single", 146, 20.6), ("Multi", 328, 46.2), ("Combo", 151, 21.3), ("Non-chemo", 85, 12.0)],
        "standard_treatment": [("Standard", 430, 60.6), ("Non-standard", 280, 39.4)],
    }
    t2_mismatches = {}
    for sec, cats in table2_blocks.items():
        for label, cnt, rep_pct in cats:
            exact = 100.0 * cnt / 710.0
            if abs(rep_pct - exact) > 0.055:
                t2_mismatches[f"{sec}:{label}"] = {"reported_pct": rep_pct, "exact_pct": round(exact, 3)}

    marital_other_exact = 100.0 * 264.0 / 710.0
    marital_pct_sum = 62.8 + 47.2
    abstract_female_exact = 100.0 * 308.0 / 710.0

    # 2. Table 3 GMM 1-7 class sizes (alive at 6 months, n = 521)
    gmm_models = {
        "k1": [(521, 100.0)],
        "k2": [(147, 28.2), (374, 71.8)],
        "k3": [(192, 36.9), (30, 5.8), (299, 57.4)],
        "k4": [(144, 27.6), (29, 5.6), (126, 24.2), (222, 42.6)],
        "k5": [(222, 42.6), (5, 1.0), (113, 21.7), (25, 4.8), (156, 29.9)],
        "k6": [(12, 2.3), (218, 41.8), (116, 22.3), (5, 1.0), (27, 5.2), (143, 27.4)],
        "k7": [(15, 2.9), (25, 4.8), (5, 1.0), (138, 26.5), (117, 22.5), (216, 41.5), (5, 1.0)],
    }
    gmm_sums = {k: sum(c for c, _ in v) for k, v in gmm_models.items()}
    table3_group4_resilience_pct = 100.0 * 126.0 / 521.0

    # 3. Results text Non-resilience subgroup partition vs Table 3 and Figure 2
    results_nonres_text = 220 + 143 + 29
    table3_nonres = 222 + 144 + 29
    overall_resilience_pct = 100.0 * 126.0 / 710.0
    overall_nonres_pct = 100.0 * (395 + 189) / 710.0

    # 4. Embedded Figure S1 (chart1.xml) and Figure S2 (chart2.xml) error-bar check
    # Figure S1 reports "95% CI" but stores 1x SD in chart1.xml errBars
    s1_n = [706, 621, 521, 451]
    s1_plotted_err = [9.28416, 9.61472, 9.36058, 9.10917]
    s1_true_95ci = [round(t_critical_95(n - 1) * sd / math.sqrt(n), 4) for n, sd in zip(s1_n, s1_plotted_err)]
    s1_ratios = [round(sd / ci, 2) for sd, ci in zip(s1_plotted_err, s1_true_95ci)]

    # Figure S2 reports 95% CI and matches t * SD / sqrt(N)
    s2_n = [710, 622, 522, 452]
    s2_sd = [2.5, 2.8, 2.6, 2.6]
    s2_plotted_err = [0.19, 0.22, 0.22, 0.24]
    s2_true_95ci = [round(t_critical_95(n - 1) * sd / math.sqrt(n), 4) for n, sd in zip(s2_n, s2_sd)]

    result = {
        "declared_methods_run": {
            "table2_marital_other_exact_pct": round(marital_other_exact, 3),
            "table2_marital_reported_pct": 47.2,
            "table2_marital_pct_sum": round(marital_pct_sum, 1),
            "table2_clean_blocks_count": 9,
            "table2_mismatches_count": len(t2_mismatches),
            "abstract_female_exact_pct": round(abstract_female_exact, 2),
            "table3_all_7_models_conserve_521": all(s == 521 for s in gmm_sums.values()),
            "table3_group4_resilience_pct": round(table3_group4_resilience_pct, 2),
            "results_nonresilience_text_sum": results_nonres_text,
            "table3_and_fig2_nonresilience_sum": table3_nonres,
            "overall_resilience_pct": round(overall_resilience_pct, 1),
            "overall_nonresilience_pct": round(overall_nonres_pct, 1),
            "fig_s1_baseline_plotted_err": s1_plotted_err[0],
            "fig_s1_baseline_true_95ci": s1_true_95ci[0],
            "fig_s1_inflation_ratios": s1_ratios,
            "fig_s2_plotted_95ci": s2_plotted_err,
            "fig_s2_expected_95ci": s2_true_95ci,
        }
    }
    print(json.dumps(result))


if __name__ == "__main__":
    main()
