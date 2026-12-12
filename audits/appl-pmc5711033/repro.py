#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic re-execution witness for appl-pmc5711033 (Hemani et al. 2017, PLOS Genetics).

Re-executes the two-sample MR Steiger, Wald ratio, and measurement-error sensitivity analyses
directly on Shakhbazov et al. (2016, CC BY 4.0) summary files (`MOESM16_ESM.csv`, `MOESM8_ESM.csv`),
comparing the literal prose and Methods specifications against the exact specifications encoded in
the authors' companion script (`explodecomputer/causal-directions/scripts/mr_directionality_analysis.R`).
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy import optimize, stats
from scipy.special import betaincinv


def qf_upper_exact(p: float, df2: int) -> float:
    """Exact inverse upper tail of F(1, df2) using incomplete beta inversion without overflow."""
    x = float(betaincinv(df2 / 2.0, 0.5, p))
    return df2 * (1.0 - x) / x


def get_r_from_pn_r_impl(p: float, n: int) -> float:
    """Exact replica of R get_r_from_pn(p, n): F = qf(p, 1, n-1, low=FALSE); R2 = F / (n - 2 + F)."""
    fval = qf_upper_exact(p, n - 1)
    return math.sqrt(fval / (n - 2 + fval))


def steiger_sensitivity_ratio(rgx_o: float, rgy_o: float) -> tuple[float, float, float, float]:
    """Return (vz, vz0, vz1, sensitivity_ratio = |vz - vz0| / vz0) from S2 Text equations."""
    a, b = (rgy_o, rgx_o) if rgy_o > rgx_o else (rgx_o, rgy_o)
    vz = a * math.log(a) - b * math.log(b) + a * b * (math.log(b) - math.log(a))
    vz0 = -2.0 * b - b * math.log(a) - a * b * math.log(a) + 2.0 * a * b
    vz1 = abs(vz - vz0)
    return vz, vz0, vz1, vz1 / vz0


def psych_r_test_indep(n1: int, n2: int, r12: float, r34: float) -> float:
    """Two-sided p-value for independent correlations via Fisher z-transformation."""
    z1 = 0.5 * math.log((1.0 + r12) / (1.0 - r12))
    z2 = 0.5 * math.log((1.0 + r34) / (1.0 - r34))
    se = math.sqrt(1.0 / (n1 - 3) + 1.0 / (n2 - 3))
    return float(2.0 * stats.norm.sf(abs(z1 - z2) / se))


def exact_fisher_cond_or(mat_2x2: list[list[int]]) -> tuple[float, float, float, float]:
    """Compute R fisher.test() conditional MLE odds ratio, exact two-sided 95% CI, and p-value."""
    a, b = mat_2x2[0]
    c, d = mat_2x2[1]
    M = a + b + c + d
    n_row1 = a + b
    N_col1 = a + c
    _, pval = stats.fisher_exact(mat_2x2)
    or_mle = optimize.brentq(
        lambda w: float(stats.nchypergeom_fisher.mean(M, n_row1, N_col1, w)) - a,
        1e-6,
        100.0,
    )
    ci_lo = optimize.brentq(
        lambda w: float(stats.nchypergeom_fisher.sf(a - 1, M, n_row1, N_col1, w)) - 0.025,
        1e-6,
        100.0,
    )
    ci_hi = optimize.brentq(
        lambda w: float(stats.nchypergeom_fisher.cdf(a, M, n_row1, N_col1, w)) - 0.025,
        1e-6,
        100.0,
    )
    return float(or_mle), float(ci_lo), float(ci_hi), float(pval)


def get_p_from_r2n(r2: float, n: int) -> float:
    """Exact replica of R get_p_from_r2n(r2, n): pf(r2 * (n-2)/(1-r2), 1, n-1, low=FALSE)."""
    fval = r2 * (n - 2) / (1.0 - r2)
    return float(stats.f.sf(fval, 1, n - 1))


def main() -> None:
    data_dir = Path("data")
    with (data_dir / "shakhbazov_moesm16.csv").open(newline="", encoding="utf-8") as fh:
        moesm16 = sorted(csv.DictReader(fh), key=lambda r: float(r["PVALUE_expr"]))
    with (data_dir / "shakhbazov_moesm8.csv").open(newline="", encoding="utf-8") as fh:
        cors_map = {(r["meth_ind"], r["exp_ind"]): float(r["pearson"]) for r in csv.DictReader(fh)}

    seen: set[tuple[str, str]] = set()
    qtl_orig = []
    for row in moesm16:
        key = (row["meth_ind"], row["exp_ind"])
        if key not in seen:
            seen.add(key)
            qtl_orig.append(row)

    rows = []
    for row in qtl_orig:
        rm = get_r_from_pn_r_impl(float(row["PVALUE_meth"]), 420)
        re_val = get_r_from_pn_r_impl(float(row["PVALUE_expr"]), 862)
        _, _, _, rel = steiger_sensitivity_ratio(rm, re_val)
        m_to_e = rm > re_val
        dir_p = psych_r_test_indep(420, 862, rm, re_val)

        eff_meth = float(row["EFFECT_meth"])
        if row["AL1_meth"] != row["AL1_expr"]:
            eff_meth = -eff_meth
        eff_expr = float(row["EFFECT_expr"])
        se_meth = float(row["SE_meth"])
        se_expr = float(row["SE_expr"])

        if m_to_e:
            b = eff_expr / eff_meth
            se_w = se_expr / abs(eff_meth)
        else:
            b = eff_meth / eff_expr
            se_w = se_meth / abs(eff_expr)

        mr_p = float(2.0 * stats.norm.sf(abs(b) / se_w))
        z_code = abs(float(stats.norm.isf(mr_p)))
        mr_r = math.copysign(1.0, b) * math.sqrt((z_code ** 2) / (z_code ** 2 + 400.0))
        rows.append(
            {
                "m_to_e": m_to_e,
                "dir_p": dir_p,
                "mr_eff": b,
                "mr_r": mr_r,
                "pearson": cors_map[(row["meth_ind"], row["exp_ind"])],
                "rel": rel,
            }
        )

    rels = np.array([r["rel"] for r in rows], dtype=float)
    n_total = len(rows)
    n_me = sum(1 for r in rows if r["m_to_e"])
    binom_p = float(stats.binomtest(n_me, n_total, 0.5).pvalue)
    corr_abs = float(np.corrcoef([abs(r["mr_r"]) for r in rows], [abs(r["pearson"]) for r in rows])[0, 1])

    # Reliability quantiles: literal 5%-95% vs coded 2.5%-97.5%
    q_05, q_95 = float(np.quantile(rels, 0.05)), float(np.quantile(rels, 0.95))
    q_025, q_975 = float(np.quantile(rels, 0.025)), float(np.quantile(rels, 0.975))

    # Odds ratio tests on all 458 vs dir_p < 0.05 subset (n=307)
    neg_em_all = sum(1 for r in rows if r["mr_eff"] < 0 and not r["m_to_e"])
    neg_me_all = sum(1 for r in rows if r["mr_eff"] < 0 and r["m_to_e"])
    pos_em_all = sum(1 for r in rows if r["mr_eff"] > 0 and not r["m_to_e"])
    pos_me_all = sum(1 for r in rows if r["mr_eff"] > 0 and r["m_to_e"])
    or_all_direct, or_all_lo, or_all_hi, p_all = exact_fisher_cond_or([[neg_me_all, pos_me_all], [neg_em_all, pos_em_all]])

    sub307 = [r for r in rows if r["dir_p"] < 0.05]
    neg_em_307 = sum(1 for r in sub307 if r["mr_eff"] < 0 and not r["m_to_e"])
    neg_me_307 = sum(1 for r in sub307 if r["mr_eff"] < 0 and r["m_to_e"])
    pos_em_307 = sum(1 for r in sub307 if r["mr_eff"] > 0 and not r["m_to_e"])
    pos_me_307 = sum(1 for r in sub307 if r["mr_eff"] > 0 and r["m_to_e"])
    or_307_r_inv, inv_lo, inv_hi, p_307 = exact_fisher_cond_or([[neg_em_307, neg_me_307], [pos_em_307, pos_me_307]])
    or_307_direct, dir307_lo, dir307_hi, _ = exact_fisher_cond_or([[neg_me_307, pos_me_307], [neg_em_307, pos_em_307]])

    # Fig 4a sensitivity ratio: literal R^2=(0.01, 0.001) vs code double-sqrt get_p_from_r2n(sqrt(...))
    _, _, _, fig4_literal_r = steiger_sensitivity_ratio(math.sqrt(0.01), math.sqrt(0.01 * 0.1))
    p_gx_code = get_p_from_r2n(math.sqrt(0.01), 10001)
    p_gy_code = get_p_from_r2n(math.sqrt(0.01 * 0.1), 10001)
    _, _, _, fig4_code_r = steiger_sensitivity_ratio(
        get_r_from_pn_r_impl(p_gx_code, 10001),
        get_r_from_pn_r_impl(p_gy_code, 10001),
    )

    out = {
        "declared_methods_run": {
            "n_associations": n_total,
            "n_meth_to_expr": n_me,
            "n_expr_to_meth": n_total - n_me,
            "binomial_p_458": round(binom_p, 10),
            "median_reliability": round(float(np.median(rels)), 6),
            "corr_abs_mr_r_pearson": round(corr_abs, 6),
            "reliability_lower_quantile": round(q_05, 6),
            "reliability_upper_quantile": round(q_95, 6),
            "negative_effect_or_m_to_e_vs_e_to_m": round(or_all_direct, 6),
            "or_all_458_ci": [round(or_all_lo, 4), round(or_all_hi, 4)],
            "or_all_458_fisher_p": round(p_all, 6),
            "fig4a_sensitivity_ratio": round(fig4_literal_r, 6),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "n_subset_dir_p_lt_005": len(sub307),
            "reliability_lower_quantile": round(q_025, 6),
            "reliability_upper_quantile": round(q_975, 6),
            "negative_effect_or_m_to_e_vs_e_to_m": round(or_307_r_inv, 6),
            "or_307_inverted_ci": [round(inv_lo, 4), round(inv_hi, 4)],
            "or_307_direct_m_to_e_vs_e_to_m": round(or_307_direct, 6),
            "or_307_direct_ci": [round(dir307_lo, 4), round(dir307_hi, 4)],
            "or_307_fisher_p": round(p_307, 6),
            "fig4a_sensitivity_ratio": round(fig4_code_r, 6),
        },
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
