#!/usr/bin/env python3
"""Deterministic table arithmetic kernels: log-ratio CI midpoints, subgroup mean/SD conservation, and rare-disease recruitment ceilings."""
from __future__ import annotations

import math
from typing import Any

from scipy import stats


def verify_log_ratio_ci_midpoint(
    ratio: float,
    ci_low: float,
    ci_high: float,
    decimals: int = 2,
    ratio_kind: str = "OR",
    asymmetric_method_disclosed: bool = False,
    ci_level: float = 0.95,
    reported_p: float | None = None,
    p_operator: str = "=",
    p_decimals: int = 3,
    alpha: float = 0.05,
) -> dict[str, Any]:
    """Verify exact log-scale symmetry and p-value/CI agreement for OR, HR, RR, or IRR table rows."""
    r = float(ratio)
    lo = float(ci_low)
    hi = float(ci_high)
    dec = max(0, min(6, int(decimals)))
    h = 0.5 * (10.0 ** (-dec))

    anomalies: list[dict[str, Any]] = []
    if r <= 0 or lo <= 0 or hi <= 0:
        anomalies.append(
            {
                "kind": "non_positive_ratio_or_bound",
                "ratio": r,
                "ci_low": lo,
                "ci_high": hi,
            }
        )
        return {
            "check_type": "table_ratio_and_subgroup",
            "mode": "log_ratio_ci_midpoint",
            "ratio_kind": ratio_kind,
            "anomalies": anomalies,
            "feasible": False,
            "verdict_code": "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY",
        }

    if lo > hi + 2.0 * h:
        anomalies.append(
            {
                "kind": "inverted_ci_bounds",
                "ci_low": lo,
                "ci_high": hi,
            }
        )

    # Containment under rounding bounds [val - h, val + h]
    if (r + h) < (lo - h) - 1e-12 or (r - h) > (hi + h) + 1e-12:
        anomalies.append(
            {
                "kind": "point_outside_ci",
                "ratio": r,
                "ci_low": lo,
                "ci_high": hi,
                "half_step_tol": h,
            }
        )

    implied_ratio = math.sqrt(lo * hi)
    log_mid = 0.5 * (math.log(lo) + math.log(hi))
    z_crit = float(stats.norm.ppf(0.5 + float(ci_level) / 2.0))
    log_se = max(0.0, (math.log(hi) - math.log(lo)) / max(1e-9, 2.0 * z_crit))
    asymmetry_z = abs(math.log(r) - log_mid) / max(log_se, 1e-9)

    if not asymmetric_method_disclosed and lo <= hi:
        r_lo_log = math.log(max(1e-9, r - h))
        r_hi_log = math.log(r + h)
        mid_lo_log = 0.5 * (math.log(max(1e-9, lo - h)) + math.log(max(1e-9, hi - h)))
        mid_hi_log = 0.5 * (math.log(lo + h) + math.log(hi + h))
        intervals_overlap = (r_hi_log >= mid_lo_log - 1e-12) and (mid_hi_log >= r_lo_log - 1e-12)
        if (
            not intervals_overlap
            and abs(r - implied_ratio) > max(2.5 * h, 0.03 * r)
            and asymmetry_z >= 0.35
        ):
            anomalies.append(
                {
                    "kind": "log_ci_asymmetry_impossible",
                    "reported_ratio": r,
                    "implied_log_midpoint_ratio": round(implied_ratio, max(3, dec + 1)),
                    "asymmetry_z": round(asymmetry_z, 4),
                    "ci_low": lo,
                    "ci_high": hi,
                }
            )

    implied_p: float | None = None
    if reported_p is not None and log_se > 1e-6 and not asymmetric_method_disclosed:
        z_wald = abs(math.log(r)) / log_se
        implied_p = float(min(1.0, max(1e-15, 2.0 * stats.norm.sf(z_wald))))
        rp = float(reported_p)
        op = str(p_operator or "=").strip()
        if op != ">" and ((lo > 1.0 + 2.0 * h) or (hi < 1.0 - 2.0 * h)) and rp >= float(alpha) + 0.02:
            anomalies.append(
                {
                    "kind": "ci_p_decision_contradiction",
                    "detail": "CI strictly excludes 1.0 while reported p >= alpha",
                    "ci_low": lo,
                    "ci_high": hi,
                    "reported_p": rp,
                    "implied_wald_p": float(f"{implied_p:.4g}"),
                }
            )
        elif op in ("=", "<") and (lo < 1.0 - 2.0 * h) and (hi > 1.0 + 2.0 * h) and rp < float(alpha) and implied_p > float(alpha) + 0.05:
            anomalies.append(
                {
                    "kind": "ci_p_decision_contradiction",
                    "detail": "CI strictly includes 1.0 while reported p < alpha",
                    "ci_low": lo,
                    "ci_high": hi,
                    "reported_p": rp,
                    "implied_wald_p": float(f"{implied_p:.4g}"),
                }
            )

    confirmed = bool(anomalies)
    return {
        "check_type": "table_ratio_and_subgroup",
        "mode": "log_ratio_ci_midpoint",
        "ratio_kind": ratio_kind,
        "reported_ratio": r,
        "ci_low": lo,
        "ci_high": hi,
        "implied_log_midpoint_ratio": round(implied_ratio, max(3, dec + 1)),
        "asymmetry_z": round(asymmetry_z, 4),
        "implied_wald_p": float(f"{implied_p:.4g}") if implied_p is not None else None,
        "asymmetric_method_disclosed": bool(asymmetric_method_disclosed),
        "anomalies": anomalies,
        "feasible": not confirmed,
        "verdict_code": "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_subgroup_weighted_mean_conservation(
    subgroups: list[dict[str, Any]],
    total_n: int,
    total_mean: float,
    total_sd: float | None = None,
    mean_decimals: int = 2,
    sd_decimals: int = 2,
    sample_sd: bool = True,
    missing_data_disclosed: bool = False,
) -> dict[str, Any]:
    """Verify exact N conservation, weighted mean conservation, and ANOVA within+between pooled SD identity."""
    if missing_data_disclosed:
        raise ValueError("Use complete-case counts and matching totals or record an inconclusive comparison")
    if not subgroups or len(subgroups) < 2:
        raise ValueError("subgroup_weighted_mean_conservation requires at least 2 subgroups")

    tot_n = int(total_n)
    tot_mean = float(total_mean)
    h_m = 0.5 * (10.0 ** (-max(0, min(6, int(mean_decimals)))))
    h_sd = 0.5 * (10.0 ** (-max(0, min(6, int(sd_decimals)))))

    anomalies: list[dict[str, Any]] = []
    sub_n_sum = sum(int(sg["n"]) for sg in subgroups)
    if sub_n_sum != tot_n and not missing_data_disclosed:
        anomalies.append(
            {
                "kind": "subgroup_n_sum_mismatch",
                "subgroup_n_sum": sub_n_sum,
                "reported_total_n": tot_n,
            }
        )

    denom_n = max(1, sub_n_sum)
    weighted_mean = sum(int(sg["n"]) * float(sg["mean"]) for sg in subgroups) / denom_n
    # Under rounding [m_i - h_m, m_i + h_m], exact weighted mean must lie within weighted_mean +- h_m
    mean_gap = abs(weighted_mean - tot_mean)
    if mean_gap > (2.0 * h_m + 1e-9) and not missing_data_disclosed:
        anomalies.append(
            {
                "kind": "weighted_mean_conservation_violation",
                "implied_weighted_mean": round(weighted_mean, max(3, int(mean_decimals) + 1)),
                "reported_total_mean": tot_mean,
                "discrepancy": round(mean_gap, 5),
                "max_rounding_gap": round(2.0 * h_m, 5),
            }
        )

    implied_sd_range: list[float] | None = None
    if total_sd is not None and all(sg.get("sd") is not None for sg in subgroups) and denom_n >= 2 and not missing_data_disclosed:
        tot_sd = float(total_sd)
        # Compute conservative min and max pooled SD across subgroup [mean - h_m, mean + h_m] and [sd - h_sd, sd + h_sd]
        ss_within_lo = 0.0
        ss_within_hi = 0.0
        ss_between_nom = 0.0
        for sg in subgroups:
            ni = int(sg["n"])
            mi = float(sg["mean"])
            sdi = float(sg["sd"])
            dof_i = max(0, ni - 1) if sample_sd else max(0, ni)
            sd_lo_i = max(0.0, sdi - h_sd)
            sd_hi_i = max(0.0, sdi + h_sd)
            ss_within_lo += dof_i * (sd_lo_i ** 2)
            ss_within_hi += dof_i * (sd_hi_i ** 2)
            ss_between_nom += ni * ((mi - weighted_mean) ** 2)

        # Max shift of SS_between from h_m perturbation: |d(SS_between)/dm_i| = 2*ni*|mi - M| <= 2*h_m * sum(ni*|mi - M|)
        delta_ss_b = 2.0 * h_m * sum(int(sg["n"]) * abs(float(sg["mean"]) - weighted_mean) for sg in subgroups) + denom_n * (h_m ** 2)
        ss_between_lo = max(0.0, ss_between_nom - delta_ss_b)
        ss_between_hi = ss_between_nom + delta_ss_b

        tot_dof = (denom_n - 1) if sample_sd else denom_n
        sd_lo = math.sqrt(max(0.0, (ss_within_lo + ss_between_lo) / max(1, tot_dof)))
        sd_hi = math.sqrt(max(0.0, (ss_within_hi + ss_between_hi) / max(1, tot_dof)))
        implied_sd_range = [round(sd_lo, 4), round(sd_hi, 4)]

        tol_pad = max(2.0 * h_sd, 0.02 * tot_sd)
        if (tot_sd + h_sd) < (sd_lo - tol_pad) or (tot_sd - h_sd) > (sd_hi + tol_pad):
            anomalies.append(
                {
                    "kind": "pooled_sd_anova_violation",
                    "reported_total_sd": tot_sd,
                    "feasible_total_sd_range": implied_sd_range,
                }
            )

    confirmed = bool(anomalies)
    return {
        "check_type": "table_ratio_and_subgroup",
        "mode": "subgroup_weighted_mean_conservation",
        "subgroup_count": len(subgroups),
        "subgroup_n_sum": sub_n_sum,
        "reported_total_n": tot_n,
        "implied_weighted_mean": round(weighted_mean, max(3, int(mean_decimals) + 1)),
        "reported_total_mean": tot_mean,
        "feasible_total_sd_range": implied_sd_range,
        "anomalies": anomalies,
        "feasible": not confirmed,
        "verdict_code": "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_rare_disease_recruitment_ceiling(
    claimed_n: int,
    catchment_population: int,
    annual_incidence_per_100k: float,
    recruitment_years: float,
    single_or_listed_centers_only: bool = True,
    safety_multiplier: float = 3.0,
) -> dict[str, Any]:
    """Verify claimed sample size against catchment population incidence ceiling over the recruitment window."""
    n = int(claimed_n)
    pop = int(catchment_population)
    inc = float(annual_incidence_per_100k)
    yrs = float(recruitment_years)
    if n <= 0 or pop <= 0 or inc <= 0 or yrs <= 0:
        raise ValueError("rare_disease_recruitment_ceiling requires positive N, catchment_population, incidence, and years")

    expected_cases = (pop / 100000.0) * inc * yrs
    ratio_to_expected = n / max(1e-9, expected_cases)
    exceeds = bool(single_or_listed_centers_only) and (n > float(safety_multiplier) * expected_cases) and ((n - expected_cases) >= 20.0)
    return {
        "check_type": "table_ratio_and_subgroup",
        "mode": "rare_disease_recruitment_ceiling",
        "claimed_n": n,
        "catchment_population": pop,
        "annual_incidence_per_100k": inc,
        "recruitment_years": yrs,
        "expected_incident_cases": round(expected_cases, 2),
        "ratio_to_expected": round(ratio_to_expected, 3),
        "safety_multiplier": float(safety_multiplier),
        "feasible": not exceeds,
        "verdict_code": "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY" if exceeds else "REPRODUCED_CLEAN",
    }


def verify_table_ratio_and_subgroup(mode: str, **kwargs: Any) -> dict[str, Any]:
    """Dispatch table ratio CI midpoint, subgroup weighted-mean conservation, and rare-disease recruitment checks."""
    mode_norm = str(mode or "").strip().lower()
    if mode_norm == "log_ratio_ci_midpoint":
        return verify_log_ratio_ci_midpoint(**kwargs)
    if mode_norm == "subgroup_weighted_mean_conservation":
        return verify_subgroup_weighted_mean_conservation(**kwargs)
    if mode_norm == "rare_disease_recruitment_ceiling":
        return verify_rare_disease_recruitment_ceiling(**kwargs)
    raise ValueError(f"Unsupported table_ratio_and_subgroup mode: {mode!r}")
