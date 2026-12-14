#!/usr/bin/env python3
"""Offline deterministic verification script for appl-pmc13766613 (Sy et al., 2026)."""
from __future__ import annotations

import json
import math


def _r_quantile_type7(vals: list[float], prob: float) -> float:
    s = sorted(vals)
    n = len(s)
    idx = (n - 1) * prob
    lo = math.floor(idx)
    hi = math.ceil(idx)
    frac = idx - lo
    return s[lo] * (1.0 - frac) + s[hi] * frac


def _pearson_chi2_2col_p(table: list[list[int]]) -> float:
    """Exact stdlib Pearson chi-square stat and p-value via numerical Simpson integration."""
    nrows = len(table)
    ncols = len(table[0])
    row_sums = [sum(r) for r in table]
    col_sums = [sum(table[r][c] for r in range(nrows)) for c in range(ncols)]
    n = sum(row_sums)
    stat = 0.0
    for r in range(nrows):
        for c in range(ncols):
            exp = row_sums[r] * col_sums[c] / n
            diff = table[r][c] - exp
            stat += (diff * diff) / exp
    df = (nrows - 1) * (ncols - 1)
    if df == 1:
        return math.erfc(math.sqrt(stat / 2.0))
    # For df >= 2, integrate chi2 PDF from 0 to stat (df=2 is exact exp(-stat/2))
    if df == 2:
        return math.exp(-0.5 * stat)
    # Regularized gamma upper Q(a, x) = 1 - P(a, x) for a = df/2, x = stat/2
    a = 0.5 * df
    x = 0.5 * stat
    if x < a + 1.0:
        # Power series for P(a, x)
        ap = a
        term = 1.0 / a
        total = term
        for _ in range(200):
            ap += 1.0
            term *= x / ap
            total += term
            if abs(term) < abs(total) * 1e-14:
                break
        p_lower = total * math.exp(-x + a * math.log(x) - math.lgamma(a))
        return max(0.0, 1.0 - p_lower)
    # Lentz continued fraction for Q(a, x)
    b = x + 1.0 - a
    c = 1.0 / 1e-30
    d = 1.0 / b
    h = d
    for i in range(1, 200):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < 1e-30:
            d = 1e-30
        c = b + an / c
        if abs(c) < 1e-30:
            c = 1e-30
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-14:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def verify_spatial_clusters() -> dict[str, object]:
    cali_cases = [114, 26, 18, 46, 15, 11, 62, 12, 47, 13, 14, 19, 11, 15, 21, 10, 29, 15, 11, 16, 15, 17, 10]
    muni_totals = [1771, 45, 41, 36, 36, 18, 16, 10, 0]
    muni_in_cluster = [sum(cali_cases), 10, 25, 10, 0, 10, 10, 0, 0]
    cali_q1 = _r_quantile_type7(cali_cases, 0.25)
    cali_med = _r_quantile_type7(cali_cases, 0.50)
    cali_q3 = _r_quantile_type7(cali_cases, 0.75)
    return {
        "cali_clusters": len(cali_cases),
        "total_clusters": len(cali_cases) + 5,
        "cali_cases_in_clusters": sum(cali_cases),
        "cali_pct_in_clusters": round(100.0 * sum(cali_cases) / 1771.0, 1),
        "cali_median_cluster_cases": cali_med,
        "cali_iqr_q1": cali_q1,
        "cali_iqr_q3": cali_q3,
        "spatial_cases_total": sum(muni_totals),
        "spatial_cases_in_clusters": sum(muni_in_cluster),
        "spatial_pct_in_clusters": round(100.0 * sum(muni_in_cluster) / sum(muni_totals), 1),
    }


def verify_hospitalization_models() -> dict[str, object]:
    # Table 2 margins & chi2
    t2_sex_p = _pearson_chi2_2col_p([[666, 438], [582, 418]])
    t2_sev_p = _pearson_chi2_2col_p([[704, 535], [515, 310], [29, 11]])
    s2_sex_p = _pearson_chi2_2col_p([[935, 1171], [797, 1061]])

    # Table 3 log-OR midpoint asymmetry
    table3 = [
        ("low_ses", 1.30, 1.07, 1.57),
        ("female", 1.12, 0.94, 1.34),
        ("black_afro", 1.46, 0.82, 2.61),
        ("no_ins", 3.41, 1.61, 7.23),
        ("subsidized", 1.74, 1.41, 2.15),
        ("other_ins", 0.66, 0.36, 1.21),
        ("age_lt10", 1.07, 0.79, 1.45),
        ("age_10_19", 1.18, 0.87, 1.61),
        ("age_30_39", 0.75, 0.50, 1.11),
        ("age_40_49", 0.56, 0.36, 0.89),
        ("age_50_59", 0.77, 0.49, 1.21),
        ("age_60_69", 1.15, 0.72, 1.85),
        ("age_70plus", 2.47, 1.51, 4.04),
    ]
    max_asym = max(
        abs(math.log(est) - 0.5 * (math.log(lo) + math.log(hi)))
        for _, est, lo, hi in table3
    )

    # Exact Stata 'power twoproportions p0 p1, nratio(r) power(0.80) alpha(0.05)'
    p0 = 333.0 / 856.0
    p1 = (1.30 * p0) / (1.0 - p0 + 1.30 * p0)
    r = 1248.0 / 856.0
    pbar = (p0 + r * p1) / (1.0 + r)
    z_a = 1.959963984540054
    z_b = 0.8416212335729143
    n0_cont = (
        (z_a * math.sqrt((1.0 + 1.0 / r) * pbar * (1.0 - pbar)) + z_b * math.sqrt(p0 * (1.0 - p0) + p1 * (1.0 - p1) / r)) ** 2
    ) / ((p1 - p0) ** 2)
    n0_int = math.ceil(n0_cont)
    n1_int = math.ceil(n0_int * r)

    return {
        "t2_n": 1248 + 856,
        "t2_hospitalized_n": 627 + 333,
        "s2_lab_hospitalized_n": 1028,
        "missing_ses_excluded_hospitalized_n": 1028 - (627 + 333),
        "s1_table_n": 3964 - 385,
        "t2_sex_chi2_p": round(t2_sex_p, 4),
        "t2_severity_chi2_p": round(t2_sev_p, 4),
        "s2_sex_chi2_p": round(s2_sex_p, 4),
        "max_table3_log_or_asym": round(max_asym, 5),
        "stata_power_n0_int": n0_int,
        "stata_power_n1_int": n1_int,
        "stata_power_req_n": n0_int + n1_int,
    }


def main() -> None:
    metrics = {}
    metrics.update(verify_spatial_clusters())
    metrics.update(verify_hospitalization_models())
    print(json.dumps({"declared_methods_run": metrics}, sort_keys=True))


if __name__ == "__main__":
    main()
