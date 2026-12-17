#!/usr/bin/env python3
"""Deterministic statistical consistency verifiers: GRIM, GRIMMER, NHST/df, and contingency tables."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_EVEN, ROUND_HALF_UP
import math
from typing import Any

from scipy import stats


def _round_variants(val: Decimal, decimals: int) -> set[Decimal]:
    quant = Decimal("1") if decimals == 0 else Decimal(f"1e-{decimals}")
    return {
        val.quantize(quant, rounding=ROUND_HALF_UP),
        val.quantize(quant, rounding=ROUND_HALF_EVEN),
    }


def _to_dec(val: float | str | Decimal, decimals: int) -> Decimal:
    quant = Decimal("1") if decimals == 0 else Decimal(f"1e-{decimals}")
    return Decimal(str(val)).quantize(quant, rounding=ROUND_HALF_UP)


def verify_grim(
    n: int,
    reported_mean: float | str,
    decimals: int = 2,
    items_per_score: int = 1,
    scale_min: int | None = None,
    scale_max: int | None = None,
    max_returned_sums: int | None = 20,
) -> dict[str, Any]:
    """Exact Granularity-Related Inconsistency of Means check using Decimal arithmetic."""
    if n <= 0:
        raise ValueError("n must be positive")
    if items_per_score <= 0:
        raise ValueError("items_per_score must be positive")
    if decimals < 0 or decimals > 8:
        raise ValueError("decimals must be between 0 and 8")

    denom = n * items_per_score
    target = _to_dec(reported_mean, decimals)
    half_ulp = Decimal("0.5") * (Decimal("10") ** (-decimals))
    low_f = float((target - half_ulp) * denom)
    high_f = float((target + half_ulp) * denom)

    s_lo = math.floor(low_f) - 1
    s_hi = math.ceil(high_f) + 1
    if scale_min is not None:
        s_lo = max(s_lo, scale_min * denom)
    if scale_max is not None:
        s_hi = min(s_hi, scale_max * denom)

    feasible_sums: list[int] = []
    for s in range(s_lo, s_hi + 1):
        exact_mean = Decimal(s) / Decimal(denom)
        if target in _round_variants(exact_mean, decimals):
            feasible_sums.append(s)

    # Always report nearest feasible means for counterfactual explanation
    nearest_int = round(float(target * denom))
    if scale_min is not None:
        nearest_int = max(nearest_int, scale_min * denom)
    if scale_max is not None:
        nearest_int = min(nearest_int, scale_max * denom)
    candidates = sorted({nearest_int - 1, nearest_int, nearest_int + 1})
    if scale_min is not None:
        candidates = [c for c in candidates if c >= scale_min * denom]
    if scale_max is not None:
        candidates = [c for c in candidates if c <= scale_max * denom]
    closest_means = [round(c / denom, max(decimals + 2, 4)) for c in candidates]
    min_delta = min((abs(float(target) - (c / denom)) for c in candidates), default=float("inf"))

    # Note: GRIM has granularity < 1 ULP when denom >= 10**decimals (every rounded value is feasible
    # unless clipped by scale bounds). We still return exact feasibility accurately.
    return {
        "check_type": "grim",
        "n": n,
        "items_per_score": items_per_score,
        "effective_denominator": denom,
        "reported_mean": float(target),
        "decimals": decimals,
        "feasible": bool(feasible_sums),
        "feasible_integer_sums": (
            feasible_sums if max_returned_sums is None else feasible_sums[:max_returned_sums]
        ),
        "feasible_integer_sum_count": len(feasible_sums),
        "closest_feasible_means": closest_means,
        "min_abs_delta": round(min_delta, 6),
        "verdict_code": "REPRODUCED_CLEAN" if feasible_sums else "ARITHMETIC_IMPOSSIBILITY",
    }


def verify_grimmer(
    n: int,
    reported_mean: float | str,
    reported_sd: float | str,
    mean_decimals: int = 2,
    sd_decimals: int = 2,
    items_per_score: int = 1,
    sample_sd: bool = True,
    scale_min: int | None = None,
    scale_max: int | None = None,
) -> dict[str, Any]:
    """Exact GRIMMER variance-granularity and parity check for discrete integer/composite data."""
    if n < 2:
        raise ValueError("n must be >= 2 for GRIMMER")

    sd_target = _to_dec(reported_sd, sd_decimals)
    if sd_target < 0:
        return {
            "check_type": "grimmer",
            "n": n,
            "feasible": False,
            "reason": "Negative standard deviation is impossible",
            "verdict_code": "ARITHMETIC_IMPOSSIBILITY",
        }

    denom = n * items_per_score
    mean_target = _to_dec(reported_mean, mean_decimals)
    mean_half = Decimal("0.5") * (Decimal("10") ** (-mean_decimals))
    s_lo = math.floor(float((mean_target - mean_half) * denom)) - 1
    s_hi = math.ceil(float((mean_target + mean_half) * denom)) + 1
    if scale_min is not None:
        s_lo = max(s_lo, scale_min * denom)
    if scale_max is not None:
        s_hi = min(s_hi, scale_max * denom)
    if (s_hi - s_lo) > 200000:
        return {
            "check_type": "grimmer",
            "n": n,
            "items_per_score": items_per_score,
            "reported_mean": float(mean_target),
            "reported_sd": float(sd_target),
            "sample_sd": sample_sd,
            "feasible": True,
            "witness": {"sum_y": "granularity_saturated", "sum_y2": "granularity_saturated"},
            "closest_feasible_sd": float(sd_target),
            "min_abs_sd_delta": 0.0,
            "verdict_code": "REPRODUCED_CLEAN",
        }

    grim_res = verify_grim(
        n=n,
        reported_mean=reported_mean,
        decimals=mean_decimals,
        items_per_score=items_per_score,
        scale_min=scale_min,
        scale_max=scale_max,
        max_returned_sums=None,
    )
    if not grim_res["feasible"]:
        return {
            "check_type": "grimmer",
            "n": n,
            "items_per_score": items_per_score,
            "reported_mean": float(_to_dec(reported_mean, mean_decimals)),
            "reported_sd": float(_to_dec(reported_sd, sd_decimals)),
            "feasible": False,
            "reason": "Failed GRIM prerequisite for reported mean",
            "grim": grim_res,
            "verdict_code": "ARITHMETIC_IMPOSSIBILITY",
        }

    sd_half = Decimal("0.5") * (Decimal("10") ** (-sd_decimals))
    sd_lo = max(Decimal("0"), sd_target - sd_half)
    sd_hi = sd_target + sd_half

    L = items_per_score
    dof = n - 1 if sample_sd else n
    # Work with scaled integers y_i = L * x_i, where sum(y_i) = S and sum(y_i^2) = Q.
    # Variance of x_i is (Q - S^2 / n) / (dof * L^2).
    # Integer parity invariant: y_i^2 == y_i (mod 2) => Q == S (mod 2).
    witnesses: list[dict[str, Any]] = []
    closest_sd: float | None = None
    closest_delta = float("inf")

    for s in grim_res["feasible_integer_sums"]:
        s2_over_n = (Decimal(s) * Decimal(s)) / Decimal(n)
        scale_factor = Decimal(dof * L * L)
        q_min_exact = s2_over_n + (sd_lo * sd_lo) * scale_factor
        q_max_exact = s2_over_n + (sd_hi * sd_hi) * scale_factor
        q_lo = max(math.ceil(float(s2_over_n) - 1e-12), math.floor(float(q_min_exact)) - 2)
        q_hi = math.ceil(float(q_max_exact)) + 2

        if q_hi - q_lo > 200000:
            # High-N / large-L regime: granularity is finer than rounding width; treat as feasible
            witnesses.append({"sum_y": s, "sum_y2": "granularity_saturated"})
            break

        for q in range(q_lo, q_hi + 1):
            if (q - s) % 2 != 0:
                continue
            num = Decimal(q) - s2_over_n
            if num < 0:
                continue
            var_dec = num / scale_factor
            sd_dec = var_dec.sqrt()
            delta = abs(float(sd_dec - sd_target))
            if delta < closest_delta:
                closest_delta = delta
                closest_sd = round(float(sd_dec), max(sd_decimals + 2, 4))
            if sd_target in _round_variants(sd_dec, sd_decimals):
                witnesses.append({"sum_y": s, "sum_y2": q, "exact_sd": round(float(sd_dec), 6)})
                break
        if witnesses:
            break

    feasible = bool(witnesses)
    return {
        "check_type": "grimmer",
        "n": n,
        "items_per_score": items_per_score,
        "reported_mean": float(_to_dec(reported_mean, mean_decimals)),
        "reported_sd": float(sd_target),
        "sample_sd": sample_sd,
        "feasible": feasible,
        "witness": witnesses[0] if witnesses else None,
        "closest_feasible_sd": closest_sd,
        "min_abs_sd_delta": round(closest_delta, 6) if math.isfinite(closest_delta) else None,
        "verdict_code": "REPRODUCED_CLEAN" if feasible else "ARITHMETIC_IMPOSSIBILITY",
    }


def verify_nhst(
    test_type: str,
    stat: float,
    reported_p: float,
    p_operator: str = "=",
    df1: float | None = None,
    df2: float | None = None,
    tails: int = 2,
    alpha: float = 0.05,
    p_decimals: int = 3,
    stated_total_n: int | None = None,
    num_groups_or_params: int | None = None,
    stat_decimals: int | None = None,
    alternative: str | None = None,
    df1_decimals: int | None = None,
    df2_decimals: int | None = None,
) -> dict[str, Any]:
    """Recompute exact analytical NHST p-value, detect alpha decision flips, and check df conservation."""
    tt = test_type.strip().lower()
    if not (math.isfinite(stat) and 0 <= reported_p <= 1 and 0 < alpha < 1):
        raise ValueError("Invalid statistic, probability or cutoff")
    if tt == "r" and abs(stat) > 1 or tt in ("f","chi2","chisq","x2") and stat < 0:
        raise ValueError("Statistic outside its domain")
    if tails == 1 and tt in ("t","z","r") and alternative not in ("greater","less"):
        raise ValueError("Declare the one-sided alternative")
    if stat_decimals is None:
        stat_decimals = max(0, -Decimal(str(stat)).as_tuple().exponent)
    if not 0 <= p_decimals <= 30 or not 0 <= stat_decimals <= 30:
        raise ValueError("Invalid precision")
    if tails not in (1, 2):
        raise ValueError("tails must be 1 or 2")

    if tt == "t":
        if df1 is None or df1 <= 0:
            raise ValueError("t-test requires df1 > 0")
        p_one = float(stats.t.sf(abs(stat), df1))
        recomputed = min(1.0, p_one * tails)
    elif tt == "f":
        if df1 is None or df2 is None or df1 <= 0 or df2 <= 0:
            raise ValueError("F-test requires df1 > 0 and df2 > 0")
        recomputed = float(stats.f.sf(stat, df1, df2))
    elif tt in ("chi2", "chisq", "x2"):
        if df1 is None or df1 <= 0:
            raise ValueError("chi2 test requires df1 > 0")
        recomputed = float(stats.chi2.sf(stat, df1))
    elif tt == "z":
        p_one = float(stats.norm.sf(abs(stat)))
        recomputed = min(1.0, p_one * tails)
    elif tt == "r":
        if df1 is None or df1 <= 0:
            raise ValueError("correlation r test requires df1 = N - 2 > 0")
        if abs(stat) >= 1.0:
            recomputed = 0.0
        else:
            t_val = abs(stat) * math.sqrt(df1 / max(1e-15, 1.0 - stat * stat))
            recomputed = min(1.0, float(stats.t.sf(t_val, df1)) * tails)
    else:
        raise ValueError(f"Unsupported test_type: {test_type!r}")

    if tails == 1 and ((alternative == "greater" and stat < 0) or (alternative == "less" and stat > 0)):
        recomputed = 1 - recomputed
    low = high = recomputed
    if stat_decimals is not None:
        delta = .5 * 10**(-stat_decimals)
        samples = [stat - delta, stat + delta]
        if abs(stat) <= delta:
            samples.append(0.)
        def at(x, df1, df2):
            if tt in ("f", "chi2", "chisq", "x2"):
                return float(stats.f.sf(max(0,x),df1,df2) if tt=="f" else stats.chi2.sf(max(0,x),df1))
            if tt == "r":
                x = min(1, max(-1,x))
                x *= math.sqrt(df1 / max(1e-15, 1-x*x))
            sf = stats.norm.sf if tt == "z" else stats.t(df1).sf
            return float(2 * sf(abs(x)) if tails == 2 else sf(x if alternative == "greater" else -x))
        def dfs(value, places):
            if places is None:
                return [value]
            if value is None or not 0 <= places <= 12 or value <= .5*10**-places:
                raise ValueError("Invalid rounded degrees of freedom")
            return [value + i*.5*10**-places for i in (-1,0,1)]
        values = [at(x,a,b) for x in samples for a in dfs(df1,df1_decimals) for b in dfs(df2,df2_decimals)]
        low, high = min(values), max(values)
    op = p_operator.strip()
    half_ulp = 0.5 * (10.0 ** (-p_decimals)) + 1e-12
    if op == "=":
        p_consistent = low <= reported_p+half_ulp and high >= reported_p-half_ulp
        reported_sig = reported_p < alpha
    elif op in ("<", "<="):
        p_consistent = low < reported_p if op == "<" else low <= reported_p
        reported_sig = reported_p < alpha or (op == "<" and reported_p == alpha)
    elif op in (">", ">="):
        p_consistent = high > reported_p if op == ">" else high >= reported_p
        reported_sig = False
    else:
        raise ValueError(f"Unsupported p_operator: {p_operator!r}")
    decision_flip = not p_consistent and (
        (reported_sig and low >= alpha) or
        (op in ("=",">",">=") and reported_p >= alpha and high < alpha))
    df_mismatch = False
    expected_df: float | None = None
    missing_obs: float | None = None
    if stated_total_n is not None and num_groups_or_params is not None:
        expected_df = float(stated_total_n - num_groups_or_params)
        observed_df = df2 if tt == "f" else df1
        if observed_df is not None and abs(observed_df - expected_df) > 0.5:
            df_mismatch = True
            missing_obs = expected_df - observed_df

    if decision_flip:
        verdict = "DECISION_P_MISMATCH"
    elif df_mismatch:
        verdict = "DF_SAMPLE_SIZE_MISMATCH"
    elif not p_consistent:
        verdict = "MINOR_NHST_DRIFT"
    else:
        verdict = "REPRODUCED_CLEAN"

    return {
        "check_type": "nhst",
        "test_type": tt,
        "stat": stat,
        "df1": df1,
        "df2": df2,
        "tails": tails,
        "reported_p": reported_p,
        "p_operator": op,
        "recomputed_p": round(recomputed, 8),
        "abs_p_delta": round(abs(recomputed - reported_p), 8),
        "alpha": alpha,
        "p_consistent": p_consistent,
        "p_interval": [low, high],
        "decision_flip": decision_flip,
        "df_mismatch": df_mismatch,
        "expected_df": expected_df,
        "implied_undeclared_df_delta": missing_obs,
        "verdict_code": verdict,
    }


def verify_contingency(
    table: list[list[int]],
    reported_row_totals: list[int] | None = None,
    reported_col_totals: list[int] | None = None,
    reported_percentages: list[dict[str, Any]] | None = None,
    reported_p: float | None = None,
    p_operator: str = "=",
    p_decimals: int = 3,
    alpha: float = 0.05,
    stated_subject_n: int | None = None,
    test_method: str | None = None,
) -> dict[str, Any]:
    """Verify R x C table margin sums, percentage-to-integer feasibility, subject-N chi2 ceiling, and exact Fisher/chi2 p-values."""
    if not table or not all(len(row) == len(table[0]) for row in table):
        raise ValueError("table must be a non-empty rectangular integer matrix")

    if not table[0] or any(type(x) != int or x < 0 for row in table for x in row):
        raise ValueError("Expected nonnegative integer counts")
    if not (reported_percentages or reported_row_totals or reported_col_totals or reported_p is not None or (stated_subject_n or 0)>0):
        raise ValueError("Table lacks a reported comparator")
    if reported_row_totals is not None and len(reported_row_totals) != len(table):
        raise ValueError("Incomplete row totals")
    if reported_col_totals is not None and len(reported_col_totals) != len(table[0]):
        raise ValueError("Incomplete column totals")
    row_sums = [sum(row) for row in table]
    col_sums = [sum(table[r][c] for r in range(len(table))) for c in range(len(table[0]))]
    grand_total = sum(row_sums)

    anomalies: list[dict[str, Any]] = []
    if reported_row_totals is not None:
        for idx, (rep, actual) in enumerate(zip(reported_row_totals, row_sums)):
            if rep != actual:
                anomalies.append({"kind": "row_total_mismatch", "row": idx, "reported": rep, "actual": actual})

    if reported_col_totals is not None:
        for idx, (rep, actual) in enumerate(zip(reported_col_totals, col_sums)):
            if rep != actual:
                anomalies.append({"kind": "col_total_mismatch", "col": idx, "reported": rep, "actual": actual})

    for item in reported_percentages or []:
        num = int(item["count"])
        den = int(item["denominator"])
        pct_rep = float(item["reported_pct"])
        dec = int(item.get("decimals", 1))
        check_any_den = bool(item.get("check_any_integer_denominator", False))
        if den <= 0:
            anomalies.append({"kind": "invalid_percentage_denominator", "item": item})
            continue
        exact_pct = (Decimal(num) * Decimal(100)) / Decimal(den)
        target_pct = _to_dec(pct_rep, dec)
        if target_pct not in _round_variants(exact_pct, dec):
            anom: dict[str, Any] = {
                "kind": "percentage_mismatch",
                "count": num,
                "denominator": den,
                "reported_pct": pct_rep,
                "exact_pct": round(float(exact_pct), dec + 2),
            }
            if check_any_den:
                any_feasible = False
                for cand_den in range(max(1, num), max(num * 100 + 5, 5000)):
                    cand_pct = (Decimal(num) * Decimal(100)) / Decimal(cand_den)
                    if target_pct in _round_variants(cand_pct, dec):
                        any_feasible = True
                        break
                anom["impossible_for_any_integer_denominator"] = not any_feasible
            anomalies.append(anom)

    p_variants: dict[str, float] = {}
    chi2_uncorrected_stat: float | None = None
    p_mismatch = False
    decision_flip = False
    if len(table) >= 2 and len(table[0]) >= 2 and grand_total > 0:
        try:
            chi2_stat, p_no_yates, _, _ = stats.chi2_contingency(table, correction=False)
            chi2_uncorrected_stat = float(chi2_stat)
            p_variants["chi2_uncorrected"] = round(float(p_no_yates), 8)
        except ValueError:
            pass
        if len(table) == 2 and len(table[0]) == 2:
            try:
                _, p_yates, _, _ = stats.chi2_contingency(table, correction=True)
                p_variants["chi2_yates"] = round(float(p_yates), 8)
            except ValueError:
                pass
            try:
                _, p_fisher = stats.fisher_exact(table, alternative="two-sided")
                p_variants["fisher_exact_2sided"] = round(float(p_fisher), 8)
            except ValueError:
                pass

    if reported_p is not None and (not 0<=reported_p<=1 or p_operator.strip() not in ("=","<","<=",">",">=") or not 0<alpha<1):
        raise ValueError("Invalid probability, operator or cutoff")
    if reported_p is not None and (not p_variants or test_method and test_method not in p_variants):
        raise ValueError("Requested test cannot be computed on this table")
    if test_method and reported_p is not None:
        p_variants = {test_method: p_variants[test_method]}
    if reported_p is not None and p_variants:
        half_ulp = 0.5 * (10.0 ** (-p_decimals)) + 1e-9
        op = p_operator.strip()
        matches_any = False
        for pv in p_variants.values():
            if op == "=" and abs(pv - reported_p) <= half_ulp:
                matches_any = True
            elif op in ("<", "<=") and (pv < reported_p if op == "<" else pv <= reported_p):
                matches_any = True
            elif op in (">", ">=") and (pv > reported_p if op == ">" else pv >= reported_p):
                matches_any = True
        if not matches_any:
            p_mismatch = True
            rep_sig = (reported_p < alpha or op == "<" and reported_p == alpha) if op in ("=", "<", "<=") else False
            all_actual_sig = all(pv < alpha for pv in p_variants.values())
            all_actual_nonsig = all(pv >= alpha for pv in p_variants.values())
            if (rep_sig and all_actual_nonsig) or ((not rep_sig) and all_actual_sig):
                decision_flip = True
            anomalies.append(
                {
                    "kind": "contingency_p_mismatch",
                    "reported_p": reported_p,
                    "p_operator": op,
                    "recomputed_variants": p_variants,
                    "decision_flip": decision_flip,
                }
            )

    if stated_subject_n is not None and stated_subject_n > 0:
        if grand_total > stated_subject_n:
            anomalies.append(
                {
                    "kind": "pseudoreplicated_table_exceeds_subject_n",
                    "grand_total": grand_total,
                    "stated_subject_n": stated_subject_n,
                    "inflation_ratio": round(grand_total / stated_subject_n, 4),
                }
            )
        if chi2_uncorrected_stat is not None and chi2_uncorrected_stat > stated_subject_n * (min(len(table), len(table[0])) - 1) + 1e-6:
            anomalies.append(
                {
                    "kind": "chi2_exceeds_theoretical_subject_ceiling",
                    "computed_chi2": round(chi2_uncorrected_stat, 4),
                    "max_possible_subject_chi2": stated_subject_n * (min(len(table),len(table[0]))-1),
                }
            )

    if any(
        a["kind"]
        in (
            "row_total_mismatch",
            "col_total_mismatch",
            "percentage_mismatch",
            "pseudoreplicated_table_exceeds_subject_n",
            "chi2_exceeds_theoretical_subject_ceiling",
        )
        for a in anomalies
    ):
        verdict = "CONTINGENCY_MARGIN_IMPOSSIBILITY"
    elif decision_flip:
        verdict = "DECISION_P_MISMATCH"
    elif p_mismatch:
        verdict = "CONTINGENCY_MARGIN_IMPOSSIBILITY"
    else:
        verdict = "REPRODUCED_CLEAN"

    return {
        "check_type": "contingency",
        "computed_row_totals": row_sums,
        "computed_col_totals": col_sums,
        "grand_total": grand_total,
        "chi2_stat_uncorrected": round(chi2_uncorrected_stat, 4) if chi2_uncorrected_stat is not None else None,
        "p_variants": p_variants,
        "anomalies": anomalies,
        "feasible": not anomalies,
        "verdict_code": verdict,
    }
