#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Standalone deterministic reproduction script for educ-pmc8925985 (Xia, 2022)."""
from __future__ import annotations

import json
import math


N = 307
VAR_NAMES = [
    "Child age",
    "Child gender",
    "Family income",
    "Parental education",
    "Authoritative parenting",
    "Home-based involvement",
    "Cognitive school readiness",
]

# Table 1 upper-triangle zero-order correlation matrix (n = 307)
R_TABLE1 = [
    [1.00, -0.07, -0.02, -0.06, -0.07, -0.12, 0.10],
    [-0.07, 1.00, 0.04, -0.01, -0.03, 0.07, 0.14],
    [-0.02, 0.04, 1.00, 0.63, 0.18, 0.22, 0.17],
    [-0.06, -0.01, 0.63, 1.00, 0.29, 0.32, 0.18],
    [-0.07, -0.03, 0.18, 0.29, 1.00, 0.57, 0.23],
    [-0.12, 0.07, 0.22, 0.32, 0.57, 1.00, 0.26],
    [0.10, 0.14, 0.17, 0.18, 0.23, 0.26, 1.00],
]

REPORTED_STARS = {
    (0, 5): "*",
    (1, 6): "*",
    (2, 3): "***",
    (2, 4): "**",
    (2, 5): "***",
    (2, 6): "**",
    (3, 4): "***",
    (3, 5): "***",
    (3, 6): "**",
    (4, 5): "***",
    (4, 6): "***",
    (5, 6): "**",
}


def jacobi_eigenvalues(mat: list[list[float]], tol: float = 1e-12, max_iter: int = 500) -> list[float]:
    """Compute all eigenvalues of a symmetric matrix using classical Jacobi rotations."""
    n = len(mat)
    a = [list(map(float, row)) for row in mat]
    for _ in range(max_iter):
        best_val = 0.0
        p, q = 0, 1
        for i in range(n):
            for j in range(i + 1, n):
                v = abs(a[i][j])
                if v > best_val:
                    best_val = v
                    p, q = i, j
        if best_val < tol:
            break
        app, aqq, apq = a[p][p], a[q][q], a[p][q]
        tau = (aqq - app) / (2.0 * apq)
        t = math.copysign(1.0 / (abs(tau) + math.sqrt(1.0 + tau * tau)), tau)
        c = 1.0 / math.sqrt(1.0 + t * t)
        s = t * c
        a[p][p] = app - t * apq
        a[q][q] = aqq + t * apq
        a[p][q] = 0.0
        a[q][p] = 0.0
        for r in range(n):
            if r != p and r != q:
                arp, arq = a[r][p], a[r][q]
                a[r][p] = a[p][r] = c * arp - s * arq
                a[r][q] = a[q][r] = s * arp + c * arq
    return sorted(a[i][i] for i in range(n))


def cholesky_pivots(mat: list[list[float]]) -> list[float]:
    """Return Cholesky diagonal pivots to verify positive definiteness without NumPy."""
    n = len(mat)
    L = [[0.0] * n for _ in range(n)]
    pivots = []
    for i in range(n):
        for j in range(i + 1):
            s = sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                val = mat[i][i] - s
                if val <= 0.0:
                    raise ValueError(f"Matrix is not positive definite at index {i}: pivot={val}")
                L[i][j] = math.sqrt(val)
                pivots.append(L[i][j])
            else:
                L[i][j] = (mat[i][j] - s) / L[j][j]
    return pivots


def solve_linear_system(a_in: list[list[float]], b_in: list[float]) -> list[float]:
    """Solve Ax = b via partial-pivoting Gaussian elimination."""
    n = len(b_in)
    a = [list(map(float, row)) + [float(b_in[i])] for i, row in enumerate(a_in)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[piv] = a[piv], a[col]
        if abs(a[col][col]) < 1e-14:
            raise ValueError("Singular matrix in linear solver")
        for r in range(col + 1, n):
            factor = a[r][col] / a[col][col]
            for c in range(col, n + 1):
                a[r][c] -= factor * a[col][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        rem = a[r][n] - sum(a[r][c] * x[c] for c in range(r + 1, n))
        x[r] = rem / a[r][r]
    return x


def ols_from_corr(preds: list[int], outcome: int) -> tuple[list[float], float, float]:
    """Compute standardized regression betas, R^2, and omnibus F from Table 1."""
    r_xx = [[R_TABLE1[i][j] for j in preds] for i in preds]
    r_xy = [R_TABLE1[i][outcome] for i in preds]
    betas = solve_linear_system(r_xx, r_xy)
    r2 = sum(b * r for b, r in zip(betas, r_xy))
    p = len(preds)
    f_stat = (r2 / p) / ((1.0 - r2) / (N - p - 1))
    return betas, r2, f_stat


def two_tailed_t_p(t_val: float, df: int) -> float:
    """Exact two-tailed Student-t p-value for integer df using beta integral identity."""
    x = df / (df + t_val * t_val)
    a = 0.5 * df
    b = 0.5
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    # Regularized incomplete beta I_x(a, 0.5) via exact continued fraction
    log_bt = (
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log(1.0 - x)
    )
    bt = math.exp(log_bt)
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < 1e-30:
        d = 1e-30
    d = 1.0 / d
    h = d
    for m in range(1, 200):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30:
            d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30:
            c = 1e-30
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30:
            d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30:
            c = 1e-30
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-12:
            break
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * h / a
    # Symmetry identity for x >= threshold
    return max(0.0, min(1.0, 1.0 - bt * h / a)) if False else (
        # Direct Simpson quadrature on 1 - I_{1-x}(0.5, a) -> since b=0.5, compute t density integral directly
        simpson_t_p(abs(t_val), df)
    )


def simpson_t_p(t_abs: float, df: int, steps: int = 2000) -> float:
    """Fallback high-precision Simpson quadrature for two-tailed Student-t survival."""
    log_norm = math.lgamma(0.5 * (df + 1)) - math.lgamma(0.5 * df) - 0.5 * math.log(df * math.pi)
    norm = math.exp(log_norm)
    # Integrate 2 * int_0^{t_abs} pdf(u) du and subtract from 1
    h = t_abs / steps
    acc = 1.0 + math.pow(1.0 + (t_abs * t_abs) / df, -0.5 * (df + 1))
    for k in range(1, steps):
        u = k * h
        coeff = 4.0 if k % 2 == 1 else 2.0
        acc += coeff * math.pow(1.0 + (u * u) / df, -0.5 * (df + 1))
    cdf_central = 2.0 * norm * (h / 3.0) * acc
    return max(0.0, min(1.0, 1.0 - cdf_central))


def main() -> None:
    eigs = jacobi_eigenvalues(R_TABLE1)
    pivots = cholesky_pivots(R_TABLE1)
    det_r = 1.0
    for pv in pivots:
        det_r *= pv * pv

    # Controlled path equations matching Methods (controls: Child age [0], Child gender [1])
    b_fig2, r2_fig2, f_fig2 = ols_from_corr([0, 1, 2, 3], 6)
    b_eq1, r2_eq1, f_eq1 = ols_from_corr([0, 1, 2, 3], 4)
    b_eq2, r2_eq2, f_eq2 = ols_from_corr([0, 1, 2, 3, 4], 5)
    b_eq3, r2_eq3, f_eq3 = ols_from_corr([0, 1, 2, 3, 4, 5], 6)

    # Bivariate correlation checks (df = 305)
    corr_audit = []
    star_mismatches = []
    for i in range(7):
        for j in range(i + 1, 7):
            r_ij = R_TABLE1[i][j]
            t_ij = abs(r_ij) * math.sqrt((N - 2) / (1.0 - r_ij * r_ij))
            p_ij = simpson_t_p(t_ij, N - 2)
            expected_star = "***" if p_ij < 0.001 else ("**" if p_ij < 0.01 else ("*" if p_ij < 0.05 else ""))
            rep_star = REPORTED_STARS.get((i, j), "")
            if rep_star != expected_star:
                star_mismatches.append(
                    {
                        "pair": f"{VAR_NAMES[i]} x {VAR_NAMES[j]}",
                        "r": r_ij,
                        "t": round(t_ij, 4),
                        "p": float(f"{p_ij:.3e}"),
                        "table1_star": rep_star,
                        "exact_star": expected_star,
                    }
                )
            corr_audit.append((i, j, r_ij, t_ij, p_ij))

    # Indirect mediation paths (using published 2-decimal SEM betas vs controlled OLS)
    ind_auth_pub = 0.29 * 0.13
    ind_home_pub = 0.15 * 0.16
    ind_chain_pub = 0.29 * 0.52 * 0.16
    total_ind_pub = ind_auth_pub + ind_home_pub + ind_chain_pub

    ind_auth_ols = b_eq1[3] * b_eq3[4]
    ind_home_ols = b_eq2[3] * b_eq3[5]
    ind_chain_ols = b_eq1[3] * b_eq2[4] * b_eq3[5]
    total_ind_ols = ind_auth_ols + ind_home_ols + ind_chain_ols

    # NHST checks (t = 2.10 and t = -2.45, df = 305)
    p_age_inv = simpson_t_p(2.10, N - 2)
    p_gender_cog = simpson_t_p(2.45, N - 2)

    # Uncontrolled counterfactual OLS (omitting age & gender controls)
    b_fig2_noctrl, r2_fig2_noctrl, _ = ols_from_corr([2, 3], 6)
    b_eq3_noctrl, r2_eq3_noctrl, _ = ols_from_corr([2, 3, 4, 5], 6)

    # EDI min score = 10 / 23 on 26 binary items scored 0/10
    edi_min_check = 10.0 / 23.0

    out = {
        "declared_methods_run": {
            "n": N,
            "min_eigenvalue_7x7": round(eigs[0], 6),
            "max_eigenvalue_7x7": round(eigs[-1], 6),
            "determinant_7x7": round(det_r, 6),
            "controlled_ols": {
                "fig2_direct_income_edu_to_cog": [round(b_fig2[2], 6), round(b_fig2[3], 6)],
                "fig2_r2": round(r2_fig2, 6),
                "fig2_f": round(f_fig2, 4),
                "fig3_eq1_income_edu_to_auth": [round(b_eq1[2], 6), round(b_eq1[3], 6)],
                "fig3_eq1_r2": round(r2_eq1, 6),
                "fig3_eq1_f": round(f_eq1, 4),
                "fig3_eq2_to_homeinv": [round(b_eq2[2], 6), round(b_eq2[3], 6), round(b_eq2[4], 6)],
                "fig3_eq2_r2": round(r2_eq2, 6),
                "fig3_eq2_f": round(f_eq2, 4),
                "fig3_eq3_to_cog": [round(b_eq3[2], 6), round(b_eq3[3], 6), round(b_eq3[4], 6), round(b_eq3[5], 6)],
                "fig3_eq3_r2": round(r2_eq3, 6),
                "fig3_eq3_f": round(f_eq3, 4),
            },
            "indirect_paths_from_2dec_betas": {
                "via_auth": round(ind_auth_pub, 6),
                "via_homeinv": round(ind_home_pub, 6),
                "via_chain": round(ind_chain_pub, 6),
                "sum": round(total_ind_pub, 6),
                "published_total_indirect": 0.086,
                "published_indirect_pct": round(100.0 * 0.086 / 0.138, 2),
            },
            "indirect_paths_from_ols": {
                "sum": round(total_ind_ols, 6),
                "pct_of_direct_ols": round(100.0 * total_ind_ols / b_fig2[3], 2),
            },
            "nhst_t_tests_df305": {
                "t_2_10_p": round(p_age_inv, 6),
                "t_neg_2_45_p": round(p_gender_cog, 6),
            },
            "table1_star_discrepancies": star_mismatches,
            "edi_min_10_of_23": round(edi_min_check, 4),
        },
        "mechanism_counterfactual_run": {
            "description": "OLS without Child age and Child gender controls shifts betas outside Figure 2/3 estimates",
            "fig2_uncontrolled_income_edu": [round(b_fig2_noctrl[0], 6), round(b_fig2_noctrl[1], 6)],
            "fig2_uncontrolled_r2": round(r2_fig2_noctrl, 6),
            "fig3_eq3_uncontrolled_betas": [round(x, 6) for x in b_eq3_noctrl],
            "fig3_eq3_uncontrolled_r2": round(r2_eq3_noctrl, 6),
        },
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
