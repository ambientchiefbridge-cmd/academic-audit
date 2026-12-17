#!/usr/bin/env python3
"""Exact bounded-distribution feasibility verifier (SPRITE via HiGHS MILP + Popoviciu/Bhatia-Davis bounds)."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import math
from typing import Any

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from .stat_consistency import verify_grim


def _dec_bounds(val: float | str, decimals: int) -> tuple[float, float]:
    quant = Decimal("1") if decimals == 0 else Decimal(f"1e-{decimals}")
    d = Decimal(str(val)).quantize(quant, rounding=ROUND_HALF_UP)
    half = Decimal("0.5") * (Decimal("10") ** (-decimals))
    return float(d - half), float(d + half)


def _solve_sum_sq_extrema(
    n: int,
    values: np.ndarray,
    target_sum: int,
    maximize: bool = False,
) -> tuple[bool, float | None, list[int] | None]:
    """Solve exact integer histogram MILP minimizing or maximizing sum(v^2 * c_v)."""
    m = len(values)
    c_obj = -(values.astype(float) ** 2) if maximize else (values.astype(float) ** 2)
    a_eq = np.vstack([np.ones(m, dtype=float), values.astype(float)])
    b_eq = np.array([float(n), float(target_sum)], dtype=float)
    res = milp(
        c=c_obj,
        integrality=np.ones(m, dtype=int),
        bounds=Bounds(np.zeros(m), np.full(m, float(n))),
        constraints=LinearConstraint(a_eq, b_eq, b_eq),
    )
    if not res.success or res.x is None:
        return False, None, None
    counts = [int(round(x)) for x in res.x]
    q_val = float(sum((int(v) ** 2) * cnt for v, cnt in zip(values, counts)))
    return True, q_val, counts


def _solve_feasible_histogram(
    n: int,
    values: np.ndarray,
    target_sum: int,
    q_lo: float,
    q_hi: float,
) -> tuple[bool, list[int] | None]:
    """Solve exact integer histogram MILP for sum(c_v)=n, sum(v*c_v)=target_sum, q_lo <= sum(v^2*c_v) <= q_hi."""
    m = len(values)
    v_f = values.astype(float)
    v2_f = v_f ** 2
    a_mat = np.vstack([np.ones(m, dtype=float), v_f, v2_f])
    lb = np.array([float(n), float(target_sum), q_lo - 1e-9], dtype=float)
    ub = np.array([float(n), float(target_sum), q_hi + 1e-9], dtype=float)
    res = milp(
        c=np.zeros(m, dtype=float),
        integrality=np.ones(m, dtype=int),
        bounds=Bounds(np.zeros(m), np.full(m, float(n))),
        constraints=LinearConstraint(a_mat, lb, ub),
    )
    if not res.success or res.x is None:
        return False, None
    counts = [int(round(x)) for x in res.x]
    # Verify exact integer constraints after rounding
    if sum(counts) != n or sum(int(v) * cnt for v, cnt in zip(values, counts)) != target_sum:
        return False, None
    q_actual = sum((int(v) ** 2) * cnt for v, cnt in zip(values, counts))
    if q_actual < q_lo - 1e-6 or q_actual > q_hi + 1e-6:
        return False, None
    return True, counts


def check_bounded_moment_feasibility(
    n: int,
    scale_min: int,
    scale_max: int,
    reported_mean: float | str,
    reported_sd: float | str,
    mean_decimals: int = 2,
    sd_decimals: int = 2,
    items_per_score: int = 1,
    sample_sd: bool = True,
) -> dict[str, Any]:
    """Prove via Popoviciu/Bhatia-Davis bounds and exact HiGHS integer histogram MILP whether any
    sample x in {scale_min .. scale_max}^n (with step 1/items_per_score) fits (reported_mean, reported_sd).
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    if scale_max <= scale_min:
        raise ValueError("scale_max must exceed scale_min")
    if items_per_score <= 0:
        raise ValueError("items_per_score must be positive")

    mu_lo, mu_hi = _dec_bounds(reported_mean, mean_decimals)
    sd_lo_raw, sd_hi = _dec_bounds(reported_sd, sd_decimals)
    sd_lo = max(0.0, sd_lo_raw)

    if mu_hi < scale_min or mu_lo > scale_max:
        return {
            "check_type": "sprite_milp",
            "n": n,
            "scale_min": scale_min,
            "scale_max": scale_max,
            "feasible": False,
            "certificate": "MEAN_OUT_OF_BOUNDS",
            "verdict_code": "BOUNDED_DISTRIBUTION_INFEASIBLE",
        }

    # 1. Exact continuous Bhatia-Davis & Popoviciu variance ceiling across rounding interval [mu_lo, mu_hi]
    clamped_lo = max(float(scale_min), mu_lo)
    clamped_hi = min(float(scale_max), mu_hi)
    mid = 0.5 * (scale_min + scale_max)
    best_mu_for_var = mid if clamped_lo <= mid <= clamped_hi else (clamped_lo if abs(clamped_lo - mid) < abs(clamped_hi - mid) else clamped_hi)
    max_pop_var = max(0.0, (scale_max - best_mu_for_var) * (best_mu_for_var - scale_min))
    max_sd_bhatia = math.sqrt(max_pop_var * (n / (n - 1) if sample_sd else 1.0))

    if sd_lo > max_sd_bhatia + 1e-9:
        return {
            "check_type": "sprite_milp",
            "n": n,
            "scale_min": scale_min,
            "scale_max": scale_max,
            "items_per_score": items_per_score,
            "reported_mean": float(reported_mean),
            "reported_sd": float(reported_sd),
            "feasible": False,
            "certificate": "BHATIA_DAVIS_VARIANCE_BOUND_VIOLATED",
            "max_possible_sd": round(max_sd_bhatia, 6),
            "closest_feasible_sd": round(max_sd_bhatia, 6),
            "min_sd_perturbation": round(float(reported_sd) - max_sd_bhatia, 6),
            "verdict_code": "BOUNDED_DISTRIBUTION_INFEASIBLE",
        }

    # 2. Exact GRIM integer sum enumeration + HiGHS MILP over integer histogram counts c_v
    grim = verify_grim(
        n=n,
        reported_mean=reported_mean,
        decimals=mean_decimals,
        items_per_score=items_per_score,
        scale_min=scale_min,
        scale_max=scale_max,
        max_returned_sums=2000,
    )
    if not grim["feasible"]:
        return {
            "check_type": "sprite_milp",
            "n": n,
            "scale_min": scale_min,
            "scale_max": scale_max,
            "items_per_score": items_per_score,
            "reported_mean": float(reported_mean),
            "reported_sd": float(reported_sd),
            "feasible": False,
            "certificate": "GRIM_MEAN_INFEASIBLE",
            "grim": grim,
            "verdict_code": "BOUNDED_DISTRIBUTION_INFEASIBLE",
        }

    L = items_per_score
    values = np.arange(scale_min * L, scale_max * L + 1, dtype=int)
    if len(values) > 250:
        # Guard solver size for very wide scales; continuous Bhatia-Davis already checked above
        return {
            "check_type": "sprite_milp",
            "n": n,
            "scale_min": scale_min,
            "scale_max": scale_max,
            "items_per_score": items_per_score,
            "reported_mean": float(reported_mean),
            "reported_sd": float(reported_sd),
            "feasible": True,
            "certificate": "CONTINUOUS_BOUNDS_SATISFIED_WIDE_GRID",
            "max_possible_sd": round(max_sd_bhatia, 6),
            "verdict_code": "REPRODUCED_CLEAN",
        }

    dof = n - 1 if sample_sd else n
    scale_factor = float(dof * L * L)

    best_min_sd = float("inf")
    best_max_sd = -1.0
    for s in grim["feasible_integer_sums"]:
        s2_over_n = (float(s) ** 2) / float(n)
        q_lo = s2_over_n + (sd_lo ** 2) * scale_factor
        q_hi = s2_over_n + (sd_hi ** 2) * scale_factor
        ok, counts = _solve_feasible_histogram(n, values, s, q_lo, q_hi)
        if ok and counts is not None:
            hist = {str(round(int(v) / L, 4)): cnt for v, cnt in zip(values, counts) if cnt > 0}
            return {
                "check_type": "sprite_milp",
                "n": n,
                "scale_min": scale_min,
                "scale_max": scale_max,
                "items_per_score": items_per_score,
                "reported_mean": float(reported_mean),
                "reported_sd": float(reported_sd),
                "feasible": True,
                "certificate": "EXACT_MILP_WITNESS_FOUND",
                "witness_histogram": hist,
                "verdict_code": "REPRODUCED_CLEAN",
            }
        # Compute exact min/max achievable SD for this candidate integer sum S
        ok_min, q_min_val, _ = _solve_sum_sq_extrema(n, values, s, maximize=False)
        ok_max, q_max_val, _ = _solve_sum_sq_extrema(n, values, s, maximize=True)
        if ok_min and q_min_val is not None:
            sd_min_s = math.sqrt(max(0.0, (q_min_val - s2_over_n) / scale_factor))
            best_min_sd = min(best_min_sd, sd_min_s)
        if ok_max and q_max_val is not None:
            sd_max_s = math.sqrt(max(0.0, (q_max_val - s2_over_n) / scale_factor))
            best_max_sd = max(best_max_sd, sd_max_s)

    rep_sd_f = float(reported_sd)
    if best_max_sd >= 0 and rep_sd_f > best_max_sd:
        closest_sd = best_max_sd
        delta = rep_sd_f - best_max_sd
    elif math.isfinite(best_min_sd) and rep_sd_f < best_min_sd:
        closest_sd = best_min_sd
        delta = best_min_sd - rep_sd_f
    else:
        closest_sd = best_max_sd if best_max_sd >= 0 else None
        delta = abs(rep_sd_f - closest_sd) if closest_sd is not None else None

    return {
        "check_type": "sprite_milp",
        "n": n,
        "scale_min": scale_min,
        "scale_max": scale_max,
        "items_per_score": items_per_score,
        "reported_mean": float(reported_mean),
        "reported_sd": rep_sd_f,
        "feasible": False,
        "certificate": "EXACT_MILP_INFEASIBLE_ALL_SUMS",
        "achievable_sd_range": [
            round(best_min_sd, 6) if math.isfinite(best_min_sd) else None,
            round(best_max_sd, 6) if best_max_sd >= 0 else None,
        ],
        "closest_feasible_sd": round(closest_sd, 6) if closest_sd is not None else None,
        "min_sd_perturbation": round(delta, 6) if delta is not None else None,
        "verdict_code": "BOUNDED_DISTRIBUTION_INFEASIBLE",
    }
