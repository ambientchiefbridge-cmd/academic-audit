#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Standalone network-free numerical reproduction for PMC6690743 (Eckert et al., Nature 2019)."""
from __future__ import annotations

import itertools
import json
import math
import statistics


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


def student_t_two_sided(a_vals: list[float], b_vals: list[float]) -> tuple[float, float, float]:
    n1, n2 = len(a_vals), len(b_vals)
    m1, m2 = statistics.mean(a_vals), statistics.mean(b_vals)
    v1, v2 = statistics.variance(a_vals), statistics.variance(b_vals)
    df = n1 + n2 - 2
    sp2 = ((n1 - 1) * v1 + (n2 - 1) * v2) / df
    se = math.sqrt(sp2 * (1.0 / n1 + 1.0 / n2))
    t_stat = (m1 - m2) / se
    p_val = betainc(df / 2.0, 0.5, df / (df + t_stat * t_stat))
    return t_stat, float(df), p_val


def welch_t_two_sided(a_vals: list[float], b_vals: list[float]) -> tuple[float, float, float]:
    n1, n2 = len(a_vals), len(b_vals)
    m1, m2 = statistics.mean(a_vals), statistics.mean(b_vals)
    s1n, s2n = statistics.variance(a_vals) / n1, statistics.variance(b_vals) / n2
    se = math.sqrt(s1n + s2n)
    t_stat = (m1 - m2) / se
    df = (s1n + s2n) ** 2 / ((s1n**2) / (n1 - 1) + (s2n**2) / (n2 - 1))
    p_val = betainc(df / 2.0, 0.5, df / (df + t_stat * t_stat))
    return t_stat, df, p_val


def mann_whitney_two_sided(a_vals: list[float], b_vals: list[float]) -> float:
    combined = [(v, 0) for v in a_vals] + [(v, 1) for v in b_vals]
    combined.sort(key=lambda pair: pair[0])
    ranks_a = 0.0
    tie_corr = 0.0
    i = 0
    n_tot = len(combined)
    while i < n_tot:
        j = i + 1
        while j < n_tot and combined[j][0] == combined[i][0]:
            j += 1
        t_cnt = j - i
        avg_rank = 0.5 * (i + 1 + j)
        for k in range(i, j):
            if combined[k][1] == 0:
                ranks_a += avg_rank
        if t_cnt > 1:
            tie_corr += t_cnt**3 - t_cnt
        i = j
    n1, n2 = len(a_vals), len(b_vals)
    u1 = ranks_a - n1 * (n1 + 1) / 2.0
    mean_u = n1 * n2 / 2.0
    var_u = (n1 * n2 / 12.0) * ((n_tot + 1) - tie_corr / (n_tot * (n_tot - 1)))
    z = (abs(u1 - mean_u) - 0.5) / math.sqrt(var_u)
    return math.erfc(max(z, 0.0) / math.sqrt(2.0))


def paired_t_two_sided(a_vals: list[float], b_vals: list[float]) -> float:
    diffs = [x - y for x, y in zip(a_vals, b_vals)]
    n = len(diffs)
    se = statistics.stdev(diffs) / math.sqrt(n)
    t_stat = statistics.mean(diffs) / se
    df = n - 1
    return betainc(df / 2.0, 0.5, df / (df + t_stat * t_stat))


def gamma_q(a: float, x: float) -> float:
    if x <= 0.0:
        return 1.0
    if x < a + 1.0:
        ap = a
        term = 1.0 / a
        total = term
        for _ in range(200):
            ap += 1.0
            term *= x / ap
            total += term
            if abs(term) < abs(total) * 1e-14:
                break
        return 1.0 - total * math.exp(-x + a * math.log(x) - math.lgamma(a))
    b = x + 1.0 - a
    fpmin = 1e-300
    c = 1.0 / fpmin
    d = 1.0 / b
    h = d
    for i in range(1, 200):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < fpmin:
            d = fpmin
        c = b + an / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-14:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def pearson_chi2(table: list[list[int]]) -> tuple[float, int, float]:
    rows = len(table)
    cols = len(table[0])
    row_sums = [sum(r) for r in table]
    col_sums = [sum(table[r][c] for r in range(rows)) for c in range(cols)]
    total = float(sum(row_sums))
    chi2_stat = 0.0
    for r in range(rows):
        for c in range(cols):
            exp = row_sums[r] * col_sums[c] / total
            chi2_stat += ((table[r][c] - exp) ** 2) / exp
    dof = (rows - 1) * (cols - 1)
    p_val = gamma_q(dof / 2.0, chi2_stat / 2.0)
    return chi2_stat, dof, p_val


def main() -> None:
    # Digitized Fig. 4b right: HeyA8 + CAF xenograft tumor mass (mg), n=9 vs n=9
    fig4b_mass_shctrl = [59.12, 103.75, 121.67, 122.51, 125.80, 131.05, 162.30, 167.15, 211.73]
    fig4b_mass_shnnmt = [40.38, 60.05, 72.08, 85.98, 90.78, 95.16, 106.63, 106.65, 122.01]
    _, _, p_4b_mass_student = student_t_two_sided(fig4b_mass_shctrl, fig4b_mass_shnnmt)
    _, _, p_4b_mass_welch = welch_t_two_sided(fig4b_mass_shctrl, fig4b_mass_shnnmt)

    # Digitized Fig. 4d: HeyA8 + NNMTi vs PBS Ctrl tumor mass (g), n=9 vs n=10
    fig4d_ctrl = [0.780, 0.793, 0.814, 1.009, 1.019, 1.065, 1.110, 1.174, 1.315]
    fig4d_nnmti = [0.067, 0.107, 0.268, 0.344, 0.348, 0.369, 0.390, 0.564, 0.616, 0.762]
    _, _, p_4d_student = student_t_two_sided(fig4d_ctrl, fig4d_nnmti)

    # Digitized Fig. 4b left: HeyA8 in vivo doubling time (days), n=9 vs n=9
    fig4b_dt_shctrl = [4.304, 3.093, 2.906, 2.906, 2.884, 2.794, 2.353, 1.658, 1.542]
    fig4b_dt_shnnmt = [10.149, 8.700, 6.369, 6.237, 4.513, 2.672, 2.643, 2.384, 2.121]
    _, _, p_4b_dt_student = student_t_two_sided(fig4b_dt_shctrl, fig4b_dt_shnnmt)
    _, _, p_4b_dt_welch = welch_t_two_sided(fig4b_dt_shctrl, fig4b_dt_shnnmt)
    p_4b_dt_mwu = mann_whitney_two_sided(fig4b_dt_shctrl, fig4b_dt_shnnmt)
    _, _, p_4b_dt_log_student = student_t_two_sided(
        [math.log10(x) for x in fig4b_dt_shctrl], [math.log10(x) for x in fig4b_dt_shnnmt]
    )
    _, _, p_4b_dt_rate_student = student_t_two_sided(
        [1.0 / x for x in fig4b_dt_shctrl], [1.0 / x for x in fig4b_dt_shnnmt]
    )

    n_dt = len(fig4b_dt_shctrl)
    sum_diff = sum(fig4b_dt_shctrl) - sum(fig4b_dt_shnnmt)
    mean_diff = sum_diff / n_dt
    df_paired = n_dt - 1
    max_t2 = 0.0
    lt_002 = 0
    # Two-sided t_{0.002, df=8} critical t^2 threshold (p=0.002 at df=8 requires |t| > 4.50079 -> t^2 > 20.2571)
    for perm in itertools.permutations(fig4b_dt_shnnmt):
        ss_diff = 0.0
        for a_v, b_v in zip(fig4b_dt_shctrl, perm):
            d_v = a_v - b_v
            ss_diff += d_v * d_v
        var_diff = (ss_diff - n_dt * mean_diff * mean_diff) / df_paired
        if var_diff <= 0.0:
            continue
        t2 = n_dt * mean_diff * mean_diff / var_diff
        if t2 > max_t2:
            max_t2 = t2
        if t2 > 20.0:
            p_check = betainc(df_paired / 2.0, 0.5, df_paired / (df_paired + t2))
            if p_check < 0.002:
                lt_002 += 1
    min_paired_p = betainc(df_paired / 2.0, 0.5, df_paired / (df_paired + max_t2))

    # Table S12 TMA contingency tables (n=96: 57 NNMT Low, 39 NNMT High)
    figo_chi2, _, figo_p = pearson_chi2([[0, 1], [1, 0], [2, 0], [2, 1], [2, 0], [37, 26], [13, 11]])
    plat_chi2, _, plat_p = pearson_chi2([[14, 22], [33, 9], [10, 6], [0, 2]])
    age_chi2, _, age_p = pearson_chi2([[1, 2], [9, 6], [15, 8], [21, 10], [10, 12], [1, 1]])

    result = {
        "declared_methods_run": {
            "fig4b_mass_student_p": round(p_4b_mass_student, 6),
            "fig4b_mass_welch_p": round(p_4b_mass_welch, 6),
            "fig4d_mass_student_p": round(p_4d_student, 6),
            "fig4b_dt_student_p": round(p_4b_dt_student, 6),
            "fig4b_dt_welch_p": round(p_4b_dt_welch, 6),
            "fig4b_dt_mwu_p": round(p_4b_dt_mwu, 6),
            "fig4b_dt_log_student_p": round(p_4b_dt_log_student, 6),
            "fig4b_dt_rate_student_p": round(p_4b_dt_rate_student, 6),
            "fig4b_dt_min_paired_p": round(min_paired_p, 6),
            "fig4b_dt_paired_p_lt_002_count": lt_002,
            "s12_figo_chi2": round(figo_chi2, 4),
            "s12_figo_p": round(figo_p, 6),
            "s12_platinum_chi2": round(plat_chi2, 4),
            "s12_platinum_p": round(plat_p, 6),
            "s12_age_chi2": round(age_chi2, 4),
            "s12_age_p": round(age_p, 6),
        }
    }
    print(json.dumps(result))


if __name__ == "__main__":
    main()
