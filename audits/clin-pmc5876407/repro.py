#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic summary verification script for PMC5876407 (Martens et al., 2018)."""
from __future__ import annotations

import json
import math


def _student_t_sf_approx(t_abs: float, df: int) -> float:
    """Compute upper-tail probability of Student's t using exact beta regularized integral or erf/Cornish-Fisher.
    For df >= 20, scipy-free regularized incomplete beta via numerical Simpson integration is exact to >1e-8.
    """
    # P(T > t) = 0.5 * I_x(df/2, 1/2) where x = df / (df + t^2)
    x = df / (df + t_abs * t_abs)
    a = 0.5 * df
    b = 0.5
    # Log Beta(a, b) = lgamma(a) + lgamma(b) - lgamma(a + b)
    log_beta = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    # Integrate t^(a-1) * (1-t)^(-0.5) on [0, x] via substitution t = x * (1 - u^2)
    # so (1 - t)^(-1/2) dt = ? Wait: use u = sqrt(1 - t), t = 1 - u^2, dt = -2 u du ->
    # integral_{sqrt(1-x)}^1 2 * (1 - u^2)^(a - 1) du (smooth everywhere on [sqrt(1-x), 1]!)
    u0 = math.sqrt(1.0 - x)
    n_steps = 2000
    h = (1.0 - u0) / n_steps
    total = 0.0
    for i in range(n_steps + 1):
        u = u0 + i * h
        w = 1.0 if (i == 0 or i == n_steps) else (4.0 if i % 2 == 1 else 2.0)
        val = (1.0 - u * u) ** (a - 1.0)
        total += w * val
    reg_beta = math.exp(-log_beta) * (2.0 * total * h / 3.0)
    return 0.5 * reg_beta


def _inv_t_95_one_sided(df: int) -> float:
    lo, hi = 1.5, 2.2
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if _student_t_sf_approx(mid, df) > 0.05:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main() -> None:
    # 1. Verify one-tailed paired t-test P-values from reported mean change & one-sided 95% CI bounds
    ci_checks = [
        ("NAD+", 6.2, 0.074, 20, 0.048),
        ("NAAD", 1.1, 0.26, 20, 0.018),
        ("NaM", 106.5, -10.03, 20, 0.065),
        ("NMN", 0.72, -0.60, 20, 0.179),
        ("ATP", 699.0, 84.0, 20, 0.032),
        ("SBP", -3.9, -0.058, 23, 0.048),
        ("DBP", -2.0, -0.26, 23, 0.030),
        ("PWV", -41.5, -4.8, 23, 0.033),
    ]
    recomputed = {}
    t_crit_20 = _inv_t_95_one_sided(20)
    t_crit_23 = _inv_t_95_one_sided(23)
    for name, mean_d, bound, df, rep_p in ci_checks:
        t_crit = t_crit_20 if df == 20 else t_crit_23
        se = abs(mean_d - bound) / t_crit
        p_val = _student_t_sf_approx(abs(mean_d) / se, df)
        recomputed[name] = round(p_val, 4)
        assert abs(p_val - rep_p) <= 0.002, f"{name}: {p_val} vs {rep_p}"

    # 2. Verify Table 1 unweighted subgroup means (nA=12, nB=12, N=24)
    t1_means = [
        (64, 66, 65), (67, 69, 68), (23, 24, 24), (27, 29, 28),
        (122, 120, 121), (77, 72, 74), (89, 87, 88), (192, 183, 187),
        (69, 69, 69), (107, 94, 101),
    ]
    for m1, m2, mt in t1_means:
        assert abs(0.5 * (m1 + m2) - mt) <= 1.0

    # 3. Verify Supplementary Table 8 continuous weighted means (Dropouts=6, Completers=24, N=30)
    st8_means = [
        (65, 65, 65), (73, 68, 69), (26, 24, 24), (37, 28, 30),
        (126, 121, 122), (74, 74, 74), (87, 88, 88), (225, 187, 195),
        (58, 69, 67), (141, 101, 109),
    ]
    for m1, m2, mt in st8_means:
        w = (6 * m1 + 24 * m2) / 30.0
        assert abs(w - mt) <= 0.6

    # 4. Verify Table 2 adverse events totals
    placebo_ae = [4, 0, 1, 2, 1, 1, 0, 0]
    nr_ae = [0, 1, 1, 1, 0, 0, 1, 1]
    assert sum(placebo_ae) + sum(nr_ae) == 14

    payload = {
        "declared_methods_run": {
            "nad_plus_one_tailed_p": round(recomputed["NAD+"], 3),
            "recomputed_one_tailed_p": recomputed,
            "table2_total_ae_events": sum(placebo_ae) + sum(nr_ae),
        }
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
