#!/usr/bin/env python3
"""Deterministic sufficient-statistics reproduction for educ-ej1220808 (Polatcan & Sahin, 2019).

Uses only Python 3.12 stdlib, numpy, and scipy to reproduce from Table 1 (N = 290):
1. Correlation matrix eigenvalues & PSD verification.
2. Unconstrained ML SEM (df = 32, Figure 5 / Table 2) showing exact fit mismatch and Heywood case.
3. Counterfactual unit-weighted composite OLS showing positive self-efficacy effect when discriminant collapse is removed.
"""
from __future__ import annotations

import json
import math
import numpy as np
from scipy import optimize, stats


LOWER_TABLE_1 = [
    [1.0],
    [0.16, 1.0],
    [0.36, 0.42, 1.0],
    [0.42, 0.44, 0.77, 1.0],
    [0.40, 0.13, 0.34, 0.47, 1.0],
    [0.47, 0.24, 0.49, 0.57, 0.62, 1.0],
    [0.42, 0.20, 0.37, 0.45, 0.37, 0.46, 1.0],
    [0.38, 0.28, 0.44, 0.46, 0.31, 0.46, 0.56, 1.0],
    [0.33, 0.23, 0.36, 0.41, 0.32, 0.46, 0.64, 0.51, 1.0],
    [0.30, 0.08, 0.30, 0.38, 0.38, 0.36, 0.46, 0.32, 0.45, 1.0],
]


def build_table1_matrix() -> np.ndarray:
    r = np.eye(10, dtype=float)
    for i, row in enumerate(LOWER_TABLE_1):
        for j, val in enumerate(row):
            r[i, j] = r[j, i] = val
    return r


def fit_unconstrained_ml_sem(r_mat: np.ndarray, sample_n: int = 290) -> dict[str, object]:
    """Fit Figure 5 3-factor 10-indicator SEM allowing unconstrained disturbance variance (AMOS default)."""
    log_det_s = float(np.linalg.slogdet(r_mat)[1])

    def unpack(theta: np.ndarray):
        l0, l1, l2, l4, l5, l6, l7, l8, l9 = theta[:9]
        rho12 = theta[9]
        g1, g2 = theta[10], theta[11]
        var_zeta = theta[12]
        psi = theta[13:23]

        lam = np.zeros((10, 3), dtype=float)
        lam[0, 0], lam[1, 0], lam[2, 0] = l0, l1, l2
        lam[3, 2], lam[4, 2], lam[5, 2] = 1.0, l4, l5
        lam[6, 1], lam[7, 1], lam[8, 1], lam[9, 1] = l6, l7, l8, l9

        var_wa = g1**2 + g2**2 + 2.0 * g1 * g2 * rho12 + var_zeta
        cov_wt_wa = g1 + g2 * rho12
        cov_wse_wa = g1 * rho12 + g2
        phi = np.array(
            [
                [1.0, rho12, cov_wt_wa],
                [rho12, 1.0, cov_wse_wa],
                [cov_wt_wa, cov_wse_wa, var_wa],
            ],
            dtype=float,
        )
        sigma = lam @ phi @ lam.T + np.diag(psi)
        return sigma, lam, phi, g1, g2, rho12, var_wa, var_zeta

    def fml(theta: np.ndarray) -> float:
        sigma = unpack(theta)[0]
        sign, logdet = np.linalg.slogdet(sigma)
        if sign <= 0 or float(np.min(np.linalg.eigvalsh(sigma))) <= 1e-8:
            return 1e9
        tr = float(np.trace(np.linalg.solve(sigma, r_mat)))
        return float(logdet + tr - log_det_s - 10.0)

    x0 = np.array(
        [
            0.52, 0.45, 0.79, 0.56 / 0.88, 0.69 / 0.88,
            0.82, 0.69, 0.77, 0.57, 0.70, 0.90, -0.02, -0.05,
            0.73, 0.80, 0.37, 0.22, 0.68, 0.52, 0.33, 0.52, 0.41, 0.68,
        ],
        dtype=float,
    )
    res = optimize.minimize(fml, x0, method="BFGS", options={"maxiter": 5000, "gtol": 1e-8})
    res = optimize.minimize(fml, res.x, method="Nelder-Mead", options={"maxiter": 15000, "xatol": 1e-10})
    res = optimize.minimize(fml, res.x, method="BFGS", options={"maxiter": 5000, "gtol": 1e-10})

    sigma, lam, phi, g1, g2, rho12, var_wa, var_zeta = unpack(res.x)
    df = 32
    chi2 = (sample_n - 1) * float(res.fun)
    rmsea = math.sqrt(max(0.0, (chi2 - df) / (df * (sample_n - 1))))
    chi2_null = (sample_n - 1) * (-log_det_s)
    df_null = 45
    cfi = 1.0 - max(chi2 - df, 0.0) / max(chi2_null - df_null, 0.0)
    s_inv_err = np.linalg.solve(sigma, r_mat) - np.eye(10)
    s_inv_s = np.linalg.solve(sigma, r_mat)
    gfi = 1.0 - float(np.trace(s_inv_err @ s_inv_err) / np.trace(s_inv_s @ s_inv_s))
    agfi = 1.0 - (10.0 * 11.0 / (2.0 * df)) * (1.0 - gfi)

    sd_lat = np.sqrt(np.diag(phi))
    beta_wt = float(g1 / sd_lat[2])
    beta_wse = float(g2 / sd_lat[2])
    r2_wa = 1.0 - float(var_zeta / var_wa)
    return {
        "chi2": round(chi2, 4),
        "df": df,
        "cmin_df": round(chi2 / df, 4),
        "rmsea": round(rmsea, 5),
        "cfi": round(cfi, 4),
        "gfi": round(gfi, 4),
        "agfi": round(agfi, 4),
        "beta_wt_to_wa": round(beta_wt, 4),
        "beta_wse_to_wa": round(beta_wse, 4),
        "latent_corr_wt_wse": round(float(rho12), 4),
        "var_disturbance_e11": round(float(var_zeta), 4),
        "r2_wa": round(r2_wa, 4),
    }


def composite_ols_counterfactual(r_mat: np.ndarray, sample_n: int = 290) -> dict[str, object]:
    """Fit OLS regression on unit-weighted construct composites derived from Table 1."""
    weights = np.array(
        [
            [1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 1, 1, 1, 1],
            [0, 0, 0, 1, 1, 1, 0, 0, 0, 0],
        ],
        dtype=float,
    )
    cov_c = weights @ r_mat @ weights.T
    sd_c = np.sqrt(np.diag(cov_c))
    corr_c = cov_c / np.outer(sd_c, sd_c)
    rxx = corr_c[:2, :2]
    rxy = corr_c[:2, 2]
    betas = np.linalg.solve(rxx, rxy)
    r2 = float(rxy @ betas)
    se = np.sqrt(np.diag(np.linalg.inv(rxx)) * (1.0 - r2) / (sample_n - 3))
    t_vals = betas / se
    p_vals = 2.0 * stats.t.sf(np.abs(t_vals), sample_n - 3)
    return {
        "corr_wt_wa": round(float(corr_c[0, 2]), 4),
        "corr_wse_wa": round(float(corr_c[1, 2]), 4),
        "corr_wt_wse": round(float(corr_c[0, 1]), 4),
        "beta_wt_to_wa": round(float(betas[0]), 4),
        "t_wt": round(float(t_vals[0]), 4),
        "p_wt": float(f"{p_vals[0]:.3e}"),
        "beta_wse_to_wa": round(float(betas[1]), 4),
        "t_wse": round(float(t_vals[1]), 4),
        "p_wse": float(f"{p_vals[1]:.3e}"),
        "r2": round(r2, 4),
    }


def main() -> int:
    r_mat = build_table1_matrix()
    min_eig = float(np.min(np.linalg.eigvalsh(r_mat)))
    sem = fit_unconstrained_ml_sem(r_mat, sample_n=290)
    ols = composite_ols_counterfactual(r_mat, sample_n=290)
    rmsea_from_reported_ratio = math.sqrt((4.14 * 32 - 32) / (32 * 289))
    rmsea_from_literal_chi2 = math.sqrt(max(0.0, (4.14 - 32) / (32 * 289)))

    out = {
        "work_id": "educ-ej1220808",
        "declared_methods_run": {
            "method": "Unconstrained ML SEM (df=32, N=290) on published Table 1 correlation matrix",
            "table1_min_eigenvalue": round(min_eig, 6),
            "reported_grade_sum": sum([20, 30, 104, 122]),
            "reported_total_n": 290,
            "rmsea_literal_chi2_4_14": round(rmsea_from_literal_chi2, 5),
            "rmsea_ratio_4_14_times_32": round(rmsea_from_reported_ratio, 5),
            **sem,
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "composite_ols_counterfactual",
            **ols,
        },
    }
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
