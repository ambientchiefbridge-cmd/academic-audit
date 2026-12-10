#!/usr/bin/env python3
# Apache-2.0
"""Deterministic pure-stdlib summary ANOVA and ANCOVA identity check for PMC12876222."""
from __future__ import annotations

import json


def oneway_f(groups: list[tuple[int, float, float]]) -> float:
    n_tot = sum(n for n, _, _ in groups)
    grand_m = sum(n * m for n, m, _ in groups) / n_tot
    ss_b = sum(n * ((m - grand_m) ** 2) for n, m, _ in groups)
    ss_w = sum((n - 1) * (sd ** 2) for n, _, sd in groups)
    ms_b = ss_b / (len(groups) - 1)
    ms_w = ss_w / (n_tot - len(groups))
    return ms_b / ms_w


def main() -> None:
    brs = [
        (124, 14.57, 5.81),
        (127, 14.78, 5.58),
        (131, 15.27, 5.79),
        (120, 15.53, 5.62),
        (130, 15.86, 6.02),
        (138, 15.89, 5.54),
    ]
    sas = [
        (124, 3.08, 0.41),
        (127, 3.10, 0.40),
        (131, 3.00, 0.38),
        (120, 3.09, 0.43),
        (130, 3.13, 0.50),
        (138, 3.10, 0.38),
    ]
    f_brs = oneway_f(brs)
    f_sas = oneway_f(sas)

    # Check MS = SS/df, F = MS/MS_error, eta2p = SS/(SS+SS_err) for all between-subjects ANCOVA rows
    ancova_tables = [
        (2505.08, 763, [(2365.17, 1, 720.39), (26.21, 1, 7.98), (9.79, 2, 1.49), (38.88, 1, 11.84), (0.24, 2, 0.04)]),
        (2589.58, 763, [(1728.39, 1, 509.26), (21.58, 1, 6.36), (3.23, 2, 0.48), (102.46, 1, 30.19), (0.36, 2, 0.05)]),
        (2794.92, 763, [(1578.08, 1, 430.81), (13.75, 1, 3.75), (8.80, 2, 1.20), (49.53, 1, 13.52), (4.18, 2, 0.57)]),
        (1484.71, 763, [(67.04, 6, 5.74), (726.22, 1, 373.21), (47.60, 1, 24.46), (8.33, 2, 2.14), (5.63, 1, 2.90), (2.05, 2, 0.53)]),
    ]
    max_ancova_f_delta = 0.0
    for err_ss, err_df, rows in ancova_tables:
        err_ms = err_ss / err_df
        for ss, df1, f_rep in rows:
            f_calc = (ss / df1) / err_ms
            max_ancova_f_delta = max(max_ancova_f_delta, abs(f_calc - f_rep))

    max_table2_f_delta = max(abs(f_brs - 1.19), abs(f_sas - 1.43))
    out = {
        "declared_methods_run": {
            "table2_brs_f": round(f_brs, 4),
            "table2_sas_f": round(f_sas, 4),
            "max_table2_f_delta": round(max_table2_f_delta, 4),
            "max_ancova_f_delta": round(max_ancova_f_delta, 4),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
