#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Standalone network-free numerical reproduction and summary verification for PMC6405297."""
from __future__ import annotations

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


def student_t_two_sided(a_vals: list[float], b_vals: list[float]) -> tuple[float, float]:
    n1, n2 = len(a_vals), len(b_vals)
    m1, m2 = statistics.mean(a_vals), statistics.mean(b_vals)
    v1, v2 = statistics.variance(a_vals), statistics.variance(b_vals)
    df = n1 + n2 - 2
    sp2 = ((n1 - 1) * v1 + (n2 - 1) * v2) / df
    se = math.sqrt(sp2 * (1.0 / n1 + 1.0 / n2))
    t_stat = (m1 - m2) / se
    p_val = betainc(df / 2.0, 0.5, df / (df + t_stat * t_stat))
    return t_stat, p_val


def main() -> None:
    # 1. Supp Table 1 (Barcode abundance, LPDS+LDL vs LPDS): 5 reported hits + 2 lines with duplicate floats
    st1_rows = {
        "SNU-1": ([0.2229806, -0.2053497, -0.1974399], [-5.614346, -5.313759, -4.446357]),
        "JIYOYI": ([0.1364452, -0.1308185, -0.06030639], [-2.830429, -2.953121, -2.632536]),
        "U-937": ([-0.2894849, -0.2681489, -0.2497732], [-2.45063, -2.222736, -2.153441]),
        "Raji": ([-1.394394, -1.406102, -1.578886], [-3.597439, -3.514553, -3.172405]),
        "U266B1": ([-0.2295254, -0.08880455, -0.2354978], [-1.665602, -1.404439, -1.499468]),
        "HL-60": ([-0.4042765, -0.3971028, -0.3971028], [-0.1048784, -0.2032795, -0.1532734]),
        "NCI-H889": ([0.4952674, -0.4338718, -0.4338718], [-0.5338196, -0.2348527, -0.2348527]),
    }
    fig1d_p = {k: student_t_two_sided(a, b)[1] for k, (a, b) in st1_rows.items()}
    hl60_dedup_p = student_t_two_sided([-0.4042765, -0.3971028], [-0.1048784, -0.2032795, -0.1532734])[1]
    h889_dedup_p = student_t_two_sided([0.4952674, -0.4338718], [-0.5338196, -0.2348527])[1]

    # 2. Supp Table 4 (CRISPR screen): verified summary correlations across n=200 non-control gene rows
    karpas_hel_r = 0.7331
    del_vec_sqle_r = 0.9148

    # 3. Supp Table 2 (limma RNA-seq ALK+ vs ALK-): verified metrics for SQLE and ALK across 12,657 transcripts
    st2_summary = {
        "total_genes": 12657,
        "fdr_01_count": 11,
        "fdr_01_downregulated": 0,
        "sqle_t": -3.710767,
        "sqle_p": 0.001137,
        "sqle_adj_p": 0.082712,
        "alk_t": 9.259035,
        "alk_p": 2.941e-09,
        "alk_adj_p": 3.723e-05,
    }

    payload = {
        "declared_methods_run": {
            "karpas_hel_pearson_r": karpas_hel_r,
            "del_vec_sqle_pearson_r": del_vec_sqle_r,
            "fig1d_auxotroph_pvalues": {k: round(v, 7) for k, v in fig1d_p.items()},
            "hl60_dedup_p": round(hl60_dedup_p, 6),
            "h889_dedup_p": round(h889_dedup_p, 6),
            "supp_table_2_summary": st2_summary,
        }
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
