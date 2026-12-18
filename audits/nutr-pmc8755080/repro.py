#!/usr/bin/env python3
"""Offline deterministic verification script for nutr-pmc8755080 (PMC8755080)."""
import json
import math
from statistics import NormalDist


def check_ci_midpoints():
    # Headline estimates reported in Abstract & Results compared with Tables 3, 4, S6, S7
    headline_rows = [
        ("T3 KBIT-II nonverbal M2 T1 High", 4.54, 1.53, 7.56, 4.54, 1.53, 7.56),
        ("T3 KBIT-II nonverbal M2 T2 High", 3.30, 0.23, 6.36, 3.30, 0.23, 6.36),
        ("T3 KBIT-II verbal M2 T1 High", 3.78, 1.37, 6.19, 3.78, 1.37, 6.19),
        ("T3 KBIT-II verbal M2 T2 High", 3.80, 1.40, 6.20, 3.80, 1.40, 6.20),
        ("S6 BRIEF MI parent M2 T1 High", -1.76, -3.25, -0.27, -1.76, -3.25, -0.27),
        ("S7 WRAVMA matching M2 T1 Q4", 2.79, 0.55, 5.04, 2.79, 0.55, 5.04),
        ("T4 KBIT-II verbal M2 T1 Q4", 2.59, 0.13, 5.04, 2.59, 0.13, 5.04),
        ("T4 KBIT-II verbal M2 T2 Q4", 2.89, 0.38, 5.40, 2.89, 0.38, 5.40),
        ("T4 BRIEF GEC parent M2 T1 Q4", -1.61, -3.20, -0.01, -1.61, -3.20, -0.01),
        ("T4 BRIEF GEC parent M2 T2 Q4", -1.73, -3.40, -0.07, -1.73, -3.40, -0.07),
        ("T4 SDQ parent M2 T1 Q3", -0.87, -1.67, -0.07, -0.87, -1.67, -0.07),
    ]
    max_text_delta = 0.0
    max_mid_delta = 0.0
    for label, tb, tlo, thi, rb, rlo, rhi in headline_rows:
        max_text_delta = max(max_text_delta, abs(tb - rb), abs(tlo - rlo), abs(thi - rhi))
        max_mid_delta = max(max_mid_delta, abs(tb - 0.5 * (tlo + thi)))
    return round(max_text_delta, 6), round(max_mid_delta, 6), len(headline_rows)


def check_s3_power():
    # Compare Supplemental Table S3 power using Table 2 overall means/SDs and Q1 vs Q4 equal quartiles (N/4)
    norm = NormalDist()
    z_crit = norm.inv_cdf(0.975)
    rows = [
        ("VRM infancy", 1071, 63.8, 16.3, 0.995),
        ("PPVT-III", 1206, 104.0, 14.4, 1.000),
        ("KBIT-II verbal", 1093, 112.0, 15.0, 1.000),
        ("WRAML summary", 1094, 16.9, 4.4, 0.980),
        ("SDQ total parent", 1191, 6.6, 4.8, 0.443),
        ("SDQ total teacher", 902, 6.4, 5.8, 0.213),
    ]
    out = {}
    for label, n, m0, s0, rep in rows:
        se_diff = s0 * math.sqrt(2.0 / (n / 4.0))
        ncp = (0.10 * m0) / se_diff
        pwr = (1.0 - norm.cdf(z_crit - ncp)) + norm.cdf(-z_crit - ncp)
        out[label] = {"computed": round(pwr, 3), "reported": rep}
    return out


def check_anova_bounds():
    # Worst-case +/- 0.5 ULP bounds for Table 1 (N=1580) & Supp S4 (N=1526) omitting unprinted Moderate SD (>=0)
    cases = [
        ("T1_MDS_P", 1580, 4.9, 1.6, 0.05, 0.05, [(423, 2.4, 0.8), (585, 6.8, 0.9)], 0.05, 0.05),
        ("T1_BW_z", 1580, 0.19, 0.79, 0.005, 0.005, [(423, 0.24, 1.03), (585, 0.17, 0.99)], 0.005, 0.005),
        ("S4_BW_z", 1526, 0.20, 0.78, 0.005, 0.005, [(402, 0.21, 1.00), (561, 0.21, 1.00)], 0.005, 0.005),
    ]
    bounds = {}
    for name, n_tot, m0, s0, um0, us0, sgs, um, us in cases:
        ss_tot_max = (n_tot - 1) * (s0 + us0) ** 2
        ss_w_min = sum((n - 1) * max(0.0, s - us) ** 2 for n, m, s in sgs)
        min_ss_b = min(
            sum(n * max(0.0, abs(m - (m0 + dm0)) - um) ** 2 for n, m, _ in sgs)
            for dm0 in (-um0, 0.0, um0)
        )
        bounds[name] = {
            "max_overall_ss": round(ss_tot_max, 2),
            "min_known_ss": round(ss_w_min + min_ss_b, 2),
            "worst_case_excess": round((ss_w_min + min_ss_b) - ss_tot_max, 2),
        }
    return bounds


def main():
    max_text_delta, max_mid_delta, n_headline = check_ci_midpoints()
    s3_power = check_s3_power()
    anova_bounds = check_anova_bounds()
    payload = {
        "declared_methods_run": {
            "headline_max_abs_delta": max_text_delta,
            "headline_ci_max_midpoint_delta": max_mid_delta,
            "headline_estimates_checked": n_headline,
        },
        "s3_power_estimates": s3_power,
        "anova_sd_bounds": anova_bounds,
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
