#!/usr/bin/env python3
"""Deterministic algebraic consistency verifier for regression, SEM, and ANOVA parameter tuples."""
from __future__ import annotations

import math
from typing import Any

from scipy import stats


def verify_regression_parameter(
    beta: float | None = None,
    t_stat: float | None = None,
    f_stat: float | None = None,
    df_resid: float | None = None,
    se: float | None = None,
    ci_low: float | None = None,
    ci_high: float | None = None,
    reported_p: float | None = None,
    reported_r: float | None = None,
    reported_r2: float | None = None,
    sample_n: int | None = None,
    ci_level: float = 0.95,
    reference: str = "t",
    beta_decimals: int | None = None,
    se_decimals: int | None = None,
    stat_decimals: int | None = None,
    p_decimals: int | None = None,
    ci_tol: float = 0.03,
    r2_tol: float = 0.03,
    f_rel_tol: float = 0.15,
) -> dict[str, Any]:
    """Verify point-estimate CI containment, SE/t/CI algebraic consistency, F-vs-CI consistency, and t-vs-R2 conservation."""
    if not 0 < ci_level < 1 or reference not in ("t", "normal"):
        raise ValueError("Use a fractional CI level and declare t or normal reference")
    if df_resid is not None and df_resid <= 0 or se is not None and se <= 0:
        raise ValueError("df_resid and se must be positive")
    if any(x is not None and not math.isfinite(x) for x in
           (beta, t_stat, se, ci_low, ci_high, reported_p, df_resid, f_stat, reported_r, reported_r2)):
        raise ValueError("Regression values must be finite")
    if reported_p is not None and not 0 <= reported_p <= 1:
        raise ValueError("Invalid probability")
    def half(value, decimals):
        from decimal import Decimal
        places = -Decimal(str(value)).as_tuple().exponent if decimals is None else decimals
        return .5 * 10 ** (-max(0, places))
    anomalies: list[dict[str, Any]] = []
    comparisons = []
    skipped = []
    dist = stats.norm if reference == "normal" else stats.t(df_resid) if df_resid else None
    t_crit = float(dist.ppf(.5 + ci_level / 2)) if dist else None
    bounds = None
    if beta is not None and se is not None:
        db, ds = half(beta, beta_decimals), half(se, se_decimals)
        if se > ds:
            ratios = [(beta + x*db)/(se + y*ds) for x in (-1,1) for y in (-1,1)]
            bounds = min(ratios), max(ratios)
    if t_stat is not None:
        h = half(t_stat, stat_decimals)
        if bounds:
            comparisons.append("signed_statistic")
            if bounds[1] < t_stat-h-1e-12 or bounds[0] > t_stat+h+1e-12:
                anomalies.append({"kind":"coefficient_se_stat_mismatch", "range":bounds})
        bounds = t_stat-h, t_stat+h
    if reported_p is not None:
        if dist and bounds:
            comparisons.append("two_sided_p")
            lo, hi = bounds
            pmin = float(2*dist.sf(max(abs(lo), abs(hi))))
            pmax = 1. if lo <= 0 <= hi else float(2*dist.sf(min(abs(lo), abs(hi))))
            dp = half(reported_p, p_decimals)
            if reported_p < pmin-dp or reported_p > pmax+dp:
                anomalies.append({"kind":"stat_p_mismatch","range":[pmin, pmax]})
        else:
            skipped.append("reported_p requires a statistic and known reference distribution")
    if beta is not None and ci_low is not None and ci_high is not None:
        comparisons.append("containment")

    # 1. Point estimate containment inside reported CI
    if beta is not None and ci_low is not None and ci_high is not None:
        if not (ci_low - 1e-9 <= beta <= ci_high + 1e-9):
            anomalies.append(
                {
                    "kind": "point_estimate_outside_ci",
                    "beta": beta,
                    "reported_ci": [ci_low, ci_high],
                }
            )

    # 2. SE / t-stat / CI algebraic consistency
    implied_se: float | None = se
    if implied_se is None and beta is not None and t_stat is not None and abs(t_stat) > 1e-9:
        implied_se = abs(beta / t_stat)

    expected_ci: list[float] | None = None
    if beta is not None and implied_se is not None and ci_low is not None and ci_high is not None and t_crit:
        comparisons.append("standard_error_ci")
        exp_lo = beta - t_crit * implied_se
        exp_hi = beta + t_crit * implied_se
        expected_ci = [round(exp_lo, 4), round(exp_hi, 4)]
        if abs(exp_lo - ci_low) > ci_tol or abs(exp_hi - ci_high) > ci_tol:
            anomalies.append(
                {
                    "kind": "ci_se_algebraic_mismatch",
                    "beta": beta,
                    "implied_se": round(implied_se, 6),
                    "reported_ci": [ci_low, ci_high],
                    "expected_ci": expected_ci,
                    "expected_crosses_zero": (exp_lo < 0.0 < exp_hi),
                    "reported_crosses_zero": (ci_low < 0.0 < ci_high),
                }
            )

    # 3. 1-df F-stat vs scalar SE & 95% CI midpoint consistency
    implied_f_from_ci: float | None = None
    if f_stat is not None and se is not None and se > 0 and ci_low is not None and ci_high is not None:
        comparisons.append("f_identity")
        est_beta = beta if beta is not None else 0.5 * (ci_low + ci_high)
        implied_t = est_beta / se
        implied_f_from_ci = implied_t * implied_t
        if abs(implied_f_from_ci - f_stat) / max(1e-9, max(implied_f_from_ci, f_stat)) > f_rel_tol:
            anomalies.append(
                {
                    "kind": "f_stat_ci_se_contradiction",
                    "reported_f": f_stat,
                    "implied_f_from_ci_se": round(implied_f_from_ci, 4),
                    "est_beta": round(est_beta, 4),
                    "se": se,
                    "reported_ci": [ci_low, ci_high],
                }
            )

    # 4. Single-predictor bivariate t vs r / R^2 conservation
    implied_r2: float | None = None
    expected_t_from_r2: float | None = None
    if t_stat is not None and sample_n is not None and sample_n > 2 and (reported_r is not None or reported_r2 is not None):
        comparisons.append("r2_identity")
        target_r2 = reported_r2 if reported_r2 is not None else (reported_r * reported_r)
        implied_r2 = (t_stat * t_stat) / (t_stat * t_stat + (sample_n - 2))
        if target_r2 < 1.0:
            expected_t_from_r2 = math.sqrt((target_r2 * (sample_n - 2)) / max(1e-12, 1.0 - target_r2))
        if abs(implied_r2 - target_r2) > r2_tol:
            anomalies.append(
                {
                    "kind": "t_stat_r2_contradiction",
                    "reported_t": t_stat,
                    "sample_n": sample_n,
                    "implied_r2_from_t": round(implied_r2, 4),
                    "reported_r2": round(target_r2, 4),
                    "expected_t_from_r2": round(expected_t_from_r2, 4) if expected_t_from_r2 is not None else None,
                }
            )

    if not comparisons:
        raise ValueError("No testable regression relationship. Supply CI bounds, a signed statistic with coefficient and SE, or a probability with its reference distribution.")
    feasible = not anomalies
    return {
        "check_type": "regression_consistency",
        "comparisons": comparisons, "skipped": skipped,
        "beta": beta,
        "t_stat": t_stat,
        "f_stat": f_stat,
        "df_resid": df_resid,
        "implied_se": round(implied_se, 6) if implied_se is not None else None,
        "expected_ci": expected_ci,
        "implied_f_from_ci_se": round(implied_f_from_ci, 4) if implied_f_from_ci is not None else None,
        "implied_r2_from_t": round(implied_r2, 4) if implied_r2 is not None else None,
        "expected_t_from_r2": round(expected_t_from_r2, 4) if expected_t_from_r2 is not None else None,
        "anomalies": anomalies,
        "feasible": feasible,
        "verdict_code": "REPRODUCED_CLEAN" if feasible else "REGRESSION_CI_STAT_IMPOSSIBILITY",
    }
