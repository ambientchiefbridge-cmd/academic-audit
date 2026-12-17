#!/usr/bin/env python3
"""Summary re-execution witness for educ-pmc8984264 (Wang, Zhang, & Wang 2022, PMC8984264)."""
from __future__ import annotations

import json
import math


def compute_cr_and_ave(loadings: list[float]) -> tuple[float, float]:
    s_lam = sum(loadings)
    s_lam2 = sum(lam * lam for lam in loadings)
    s_err = sum(1.0 - lam * lam for lam in loadings)
    cr = (s_lam ** 2) / ((s_lam ** 2) + s_err)
    ave = s_lam2 / (s_lam2 + s_err)
    return cr, ave


def compute_rmsea(chi2: float, df: int, sample_n: int) -> float:
    return math.sqrt(max(0.0, (chi2 - df) / (df * (sample_n - 1))))


def solve_3var_ols_r2(r_xx: list[list[float]], r_xy: list[float]) -> float:
    # Cramer's rule / Gaussian elimination without external dependencies for sandbox portability
    a = [row[:] + [rhs] for row, rhs in zip(r_xx, r_xy)]
    n = len(a)
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[piv] = a[piv], a[col]
        div = a[col][col]
        for j in range(col, n + 1):
            a[col][j] /= div
        for r in range(n):
            if r != col:
                fac = a[r][col]
                for j in range(col, n + 1):
                    a[r][j] -= fac * a[col][j]
    betas = [a[i][n] for i in range(n)]
    return sum(b * ry for b, ry in zip(betas, r_xy))


def main() -> None:
    table2 = {
        "ITT": ([0.699, 0.979], 0.836, 0.724),
        "ATT": ([0.884, 0.893, 0.847], 0.907, 0.765),
        "PU": ([0.909, 0.898, 0.898], 0.929, 0.813),
        "PEU": ([0.796, 0.915, 0.910], 0.907, 0.766),
        "ISM": ([0.740, 0.810, 0.755, 0.821], 0.863, 0.612),
        "ESM": ([0.697, 0.686, 0.719, 0.650], 0.783, 0.491),
    }

    construct_checks = {}
    for name, (lams, rep_cr, rep_ave) in table2.items():
        cr, ave = compute_cr_and_ave(lams)
        construct_checks[name] = {
            "cr_recomputed": round(cr, 6),
            "cr_reported": rep_cr,
            "ave_recomputed": round(ave, 6),
            "ave_reported": rep_ave,
            "ave_abs_delta": round(abs(ave - rep_ave), 6),
        }

    cfa_rmsea = compute_rmsea(286.61, 137, 445)
    sem_rmsea = compute_rmsea(308.270, 141, 445)

    # Table 1 correlation submatrix for PU(0), PEU(1), ISM(4) -> ATT(2)
    r_xx_att = [
        [1.00, 0.49, 0.34],
        [0.49, 1.00, 0.32],
        [0.34, 0.32, 1.00],
    ]
    r_xy_att = [0.63, 0.64, 0.38]
    att_ols_r2 = solve_3var_ols_r2(r_xx_att, r_xy_att)

    payload = {
        "declared_methods_run": {
            "esm_cr_recomputed": round(construct_checks["ESM"]["cr_recomputed"], 6),
            "esm_ave_recomputed": round(construct_checks["ESM"]["ave_recomputed"], 6),
            "cfa_rmsea_recomputed": round(cfa_rmsea, 6),
            "sem_rmsea_recomputed": round(sem_rmsea, 6),
            "att_ols_r2_from_table1": round(att_ols_r2, 6),
            "table2_construct_checks": construct_checks,
        },
        "notes": {
            "esm_ave_delta": round(0.491 - construct_checks["ESM"]["ave_recomputed"], 6),
            "att_r2_results": 0.544,
            "att_r2_discussion": 0.619,
        },
    }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
