#!/usr/bin/env python3
"""Deterministic clinical meta-analysis, CONSORT/Kaplan-Meier, SEM/CFA, Cronbach's alpha, and survey forensics."""
from __future__ import annotations

from datetime import date, datetime
import math
from typing import Any

import numpy as np

from forensics.spreadsheet_forensics import FLOAT_RE, extract_tabular_rows


def _parse_dt(val: str) -> datetime | None:
    s = str(val or "").strip()
    if not s:
        return None
    for fmt in (
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%SZ",
        "%m/%d/%Y %H:%M:%S",
        "%m/%d/%Y %H:%M",
        "%Y-%m-%d %H:%M",
    ):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def _parse_ymd(val: str) -> date | None:
    s = str(val or "").strip()[:10]
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


def _pool_effects(studies: list[dict[str, Any]], model: str = "random") -> dict[str, float]:
    """Compute inverse-variance fixed-effects or DerSimonian-Laird random-effects pooled estimate."""
    ys: list[float] = []
    vs: list[float] = []
    for st in studies:
        y = float(st["effect"])
        if st.get("se") is not None:
            se = float(st["se"])
        elif st.get("ci_low") is not None and st.get("ci_high") is not None:
            se = (float(st["ci_high"]) - float(st["ci_low"])) / (2.0 * 1.959963984540054)
        else:
            raise ValueError("Each study must provide 'se' or ('ci_low', 'ci_high')")
        if se <= 0.0:
            raise ValueError(f"Non-positive study SE: {se}")
        ys.append(y)
        vs.append(se * se)

    y_arr = np.asarray(ys, dtype=float)
    v_arr = np.asarray(vs, dtype=float)
    w_fe = 1.0 / v_arr
    sum_w = float(np.sum(w_fe))
    theta_fe = float(np.sum(w_fe * y_arr) / sum_w)
    q_stat = float(np.sum(w_fe * ((y_arr - theta_fe) ** 2)))
    df = max(1, len(ys) - 1)
    i2 = max(0.0, (q_stat - df) / q_stat) * 100.0 if q_stat > 0 else 0.0
    c_val = sum_w - float(np.sum(w_fe ** 2) / sum_w)
    tau2 = max(0.0, (q_stat - df) / c_val) if (len(ys) > 1 and c_val > 0) else 0.0

    if str(model or "random").strip().lower() == "fixed":
        w_use = w_fe
    else:
        w_use = 1.0 / (v_arr + tau2)

    theta = float(np.sum(w_use * y_arr) / np.sum(w_use))
    se_pool = math.sqrt(1.0 / float(np.sum(w_use)))
    ci_lo = theta - 1.959963984540054 * se_pool
    ci_hi = theta + 1.959963984540054 * se_pool
    return {
        "pooled_effect": theta,
        "pooled_se": se_pool,
        "ci_low": ci_lo,
        "ci_high": ci_hi,
        "cochran_q": q_stat,
        "i2_pct": i2,
        "tau2": tau2,
    }


def verify_meta_analysis_recalculation(
    studies: list[dict[str, Any]],
    reported_pooled_effect: float,
    reported_ci_low: float | None = None,
    reported_ci_high: float | None = None,
    reported_i2_pct: float | None = None,
    model: str = "random",
    null_value: float = 0.0,
    effect_tol: float = 0.05,
    exclude_retracted_indices: list[int] | None = None,
) -> dict[str, Any]:
    """Recompute fixed- or random-effects meta-analysis pooled estimates and test decision/retraction sensitivity."""
    if len(studies) < 2:
        raise ValueError("meta_analysis_recalculation requires at least 2 studies")

    if model not in ("random", "fixed"):
        raise ValueError("Only fixed inverse variance and random DerSimonian-Laird are supported")
    overlap = {}
    for key in ("trial_id", "cohort_id", "control_id"):
        ids = [s[key] for s in studies if s.get(key)]
        repeated = sorted({v for v in ids if ids.count(v) > 1})
        if repeated:
            overlap[key] = repeated
    fe = _pool_effects(studies, model="fixed")
    re_res = _pool_effects(studies, model="random")
    primary = fe if str(model).lower() == "fixed" else re_res

    issues: list[dict[str, Any]] = []
    # Compare the specified method. An alternate method is only a sensitivity analysis.
    diff_fe = abs(float(reported_pooled_effect) - fe["pooled_effect"])
    diff_re = abs(float(reported_pooled_effect) - re_res["pooled_effect"])
    chosen_diff = diff_fe if model == "fixed" else diff_re
    if chosen_diff > max(float(effect_tol), 0.15 * primary["pooled_se"]):
        issues.append(
            {
                "kind": "pooled_effect_recalculation_mismatch",
                "reported_pooled_effect": float(reported_pooled_effect),
                "recomputed_fixed": round(fe["pooled_effect"], 5),
                "recomputed_random_dl": round(re_res["pooled_effect"], 5),
                "declared_model_abs_diff": round(chosen_diff, 5),
            }
        )

    if reported_ci_low is not None and reported_ci_high is not None:
        nv = float(null_value)
        rep_sig = (float(reported_ci_low) > nv) or (float(reported_ci_high) < nv)
        fe_sig = (fe["ci_low"] > nv) or (fe["ci_high"] < nv)
        re_sig = (re_res["ci_low"] > nv) or (re_res["ci_high"] < nv)
        if rep_sig != (fe_sig if model == "fixed" else re_sig):
            issues.append(
                {
                    "kind": "pooled_ci_significance_flip",
                    "reported_ci": [float(reported_ci_low), float(reported_ci_high)],
                    "recomputed_primary_ci": [round(primary["ci_low"], 4), round(primary["ci_high"], 4)],
                }
            )

    if reported_i2_pct is not None and abs(float(reported_i2_pct) - primary["i2_pct"]) > 15.0:
        issues.append(
            {
                "kind": "heterogeneity_i2_mismatch",
                "reported_i2_pct": float(reported_i2_pct),
                "recomputed_i2_pct": round(primary["i2_pct"], 2),
            }
        )

    retracted_counterfactual: dict[str, Any] | None = None
    if exclude_retracted_indices:
        drop_set = {int(i) for i in exclude_retracted_indices}
        kept = [st for idx, st in enumerate(studies) if idx not in drop_set]
        if len(kept) >= 2:
            cf = _pool_effects(kept, model=model)
            nv = float(null_value)
            orig_sig = (primary["ci_low"] > nv) or (primary["ci_high"] < nv)
            cf_sig = (cf["ci_low"] > nv) or (cf["ci_high"] < nv)
            retracted_counterfactual = {
                "dropped_indices": sorted(drop_set),
                "remaining_studies": len(kept),
                "pooled_effect_without_retracted": round(cf["pooled_effect"], 5),
                "ci_without_retracted": [round(cf["ci_low"], 4), round(cf["ci_high"], 4)],
                "significance_flipped": bool(orig_sig and not cf_sig),
            }
            if orig_sig and not cf_sig:
                issues.append({"kind": "retracted_study_removal_flips_pooled_significance", **retracted_counterfactual})

    leave_one_out = []
    for idx,s in enumerate(studies):
        if s.get("event_direction") and s["event_direction"] != studies[0].get("event_direction"):
            raise ValueError("Harmonize event direction before pooling")
        if s.get("weight_pct") is not None:
            variances = [(float(st["se"]) if st.get("se") is not None else
                         (st["ci_high"]-st["ci_low"])/3.919927969080108)**2 for st in studies]
            weights = [1/(v+(primary["tau2"] if model=="random" else 0)) for v in variances]
            if abs(100*weights[idx]/sum(weights)-s["weight_pct"]) > .5*10**-s.get("weight_decimals",1)+1e-10:
                issues.append({"kind":"weight_mismatch","index":idx})
        if len(studies)>2 and overlap:
            leave_one_out.append(_pool_effects(studies[:idx]+studies[idx+1:],model)["pooled_effect"])
    confirmed = bool(issues)
    return {
        "check_type": "clinical_psych_algebra",
        "mode": "meta_analysis_recalculation",
        "sensitivity_removing_each_study":leave_one_out,
        "study_count": len(studies),
        "model": model,
        "recomputed_fixed": {k: round(v, 5) for k, v in fe.items()},
        "recomputed_random_dl": {k: round(v, 5) for k, v in re_res.items()},
        "retracted_counterfactual": retracted_counterfactual,
        "possible_overlap": overlap,
        "independence_checked": all(s.get("trial_id") for s in studies),
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "INCONCLUSIVE" if overlap else (
            "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN"),
    }


def verify_consort_and_km_conservation(
    screened_n: int | None = None,
    excluded_n: int | None = None,
    randomized_n: int | None = None,
    arm_flows: list[dict[str, Any]] | None = None,
    km_risk_tables: list[dict[str, Any]] | None = None,
    irb_approval_date: str = "",
    enrollment_start_date: str = "",
) -> dict[str, Any]:
    """Verify CONSORT flow conservation, Kaplan-Meier numbers-at-risk monotonicity, and IRB/enrollment chronology."""
    issues: list[dict[str, Any]] = []

    if screened_n is not None and excluded_n is not None and randomized_n is not None:
        if int(screened_n) - int(excluded_n) != int(randomized_n):
            issues.append(
                {
                    "kind": "consort_screening_arithmetic_violation",
                    "screened_n": int(screened_n),
                    "excluded_n": int(excluded_n),
                    "expected_randomized": int(screened_n) - int(excluded_n),
                    "reported_randomized": int(randomized_n),
                }
            )

    if arm_flows:
        sum_arm_rand = sum(int(a.get("randomized") or 0) for a in arm_flows)
        if randomized_n is not None and sum_arm_rand != int(randomized_n):
            issues.append(
                {
                    "kind": "consort_arm_sum_mismatch",
                    "reported_randomized_total": int(randomized_n),
                    "sum_of_arm_randomized": sum_arm_rand,
                }
            )
        for a in arm_flows:
            nm = str(a.get("arm") or "arm")
            ar = a.get("randomized")
            al = a.get("lost_or_excluded")
            aa = a.get("analyzed")
            if ar is not None and al is not None and aa is not None:
                if int(ar) - int(al) != int(aa) and int(aa) > int(ar):
                    issues.append(
                        {
                            "kind": "consort_arm_analyzed_exceeds_randomized",
                            "arm": nm,
                            "randomized": int(ar),
                            "analyzed": int(aa),
                        }
                    )
                elif int(ar) - int(al) != int(aa):
                    issues.append(
                        {
                            "kind": "consort_arm_conservation_violation",
                            "arm": nm,
                            "randomized": int(ar),
                            "lost_or_excluded": int(al),
                            "expected_analyzed": int(ar) - int(al),
                            "reported_analyzed": int(aa),
                        }
                    )

    for tbl in km_risk_tables or []:
        arm_name = str(tbl.get("arm") or "curve")
        at_risk = [int(x) for x in (tbl.get("at_risk") or [])]
        events = [int(x) for x in (tbl.get("interval_events") or [])]
        censored = [int(x) for x in (tbl.get("interval_censored") or [])]
        for i in range(1, len(at_risk)):
            if at_risk[i] > at_risk[i - 1]:
                issues.append(
                    {
                        "kind": "km_at_risk_increases_over_time",
                        "arm": arm_name,
                        "step_index": i,
                        "prev_at_risk": at_risk[i - 1],
                        "next_at_risk": at_risk[i],
                    }
                )
            if i - 1 < len(events) and i - 1 < len(censored):
                drop = at_risk[i - 1] - at_risk[i]
                accounted = events[i - 1] + censored[i - 1]
                if drop < events[i - 1] or abs(drop - accounted) > 1:
                    issues.append(
                        {
                            "kind": "km_at_risk_drop_contradicts_events_and_censoring",
                            "arm": arm_name,
                            "step_index": i,
                            "at_risk_drop": drop,
                            "events_plus_censored": accounted,
                        }
                    )

    d_irb = _parse_ymd(irb_approval_date)
    d_enr = _parse_ymd(enrollment_start_date)
    if d_irb and d_enr and (d_irb - d_enr).days > 30:
        issues.append(
            {
                "kind": "enrollment_predates_irb_approval",
                "enrollment_start_date": enrollment_start_date,
                "irb_approval_date": irb_approval_date,
                "days_before_irb": (d_irb - d_enr).days,
            }
        )

    confirmed = bool(issues)
    return {
        "check_type": "clinical_psych_algebra",
        "mode": "consort_and_km_conservation",
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_sem_cfa_fit_consistency(
    chi2: float,
    df: int,
    sample_n: int,
    reported_rmsea: float,
    rmsea_decimals: int = 3,
    n_groups: int = 1,
) -> dict[str, Any]:
    """Closed-form verification of SEM/CFA RMSEA from reported chi-square, df, and sample size N."""
    c2 = float(chi2)
    d = int(df)
    n = int(sample_n)
    g = max(1, int(n_groups))
    if d <= 0 or n <= g:
        raise ValueError("sem_cfa_fit_consistency requires df > 0 and sample_n > n_groups")

    # Compute exact RMSEA under both N - G (standard) and N (legacy software) denominators
    rmsea_n_minus_g = math.sqrt(max(0.0, (c2 - d) / (d * (n - g))) * g)
    rmsea_n = math.sqrt(max(0.0, (c2 - d) / (d * n)) * g)
    round_tol = 0.55 * (10.0 ** (-max(1, int(rmsea_decimals)))) + 0.002
    min_err = min(abs(float(reported_rmsea) - rmsea_n_minus_g), abs(float(reported_rmsea) - rmsea_n))

    # Flag only when error exceeds rounding tolerance AND crosses > 0.015 (materially distorts fit interpretation)
    confirmed = min_err > max(round_tol, 0.015)
    return {
        "check_type": "clinical_psych_algebra",
        "mode": "sem_cfa_fit_consistency",
        "chi2": c2,
        "df": d,
        "sample_n": n,
        "n_groups": g,
        "reported_rmsea": float(reported_rmsea),
        "recomputed_rmsea_n_minus_g": round(rmsea_n_minus_g, 5),
        "recomputed_rmsea_n": round(rmsea_n, 5),
        "min_abs_error": round(min_err, 5),
        "feasible": not confirmed,
        "verdict_code": "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_cronbach_alpha_bounds(
    item_count_k: int,
    reported_alpha: float,
    mean_inter_item_r: float | None = None,
    alpha_tol: float = 0.03,
) -> dict[str, Any]:
    """Verify Cronbach's alpha mathematical bounds (alpha <= 1.0 and Spearman-Brown consistency with mean r)."""
    k = int(item_count_k)
    a = float(reported_alpha)
    if k < 2:
        raise ValueError("cronbach_alpha_bounds requires item_count_k >= 2")

    issues: list[dict[str, Any]] = []
    if a > 1.0005:
        issues.append({"kind": "cronbach_alpha_exceeds_one", "reported_alpha": a})

    expected_alpha: float | None = None
    if mean_inter_item_r is not None:
        r_bar = float(mean_inter_item_r)
        denom = 1.0 + (k - 1) * r_bar
        if denom > 1e-6:
            expected_alpha = (k * r_bar) / denom
            if abs(a - expected_alpha) > max(float(alpha_tol), 0.03):
                issues.append(
                    {
                        "kind": "cronbach_alpha_contradicts_inter_item_r",
                        "reported_alpha": a,
                        "expected_standardized_alpha": round(expected_alpha, 4),
                        "item_count_k": k,
                        "mean_inter_item_r": r_bar,
                    }
                )

    confirmed = bool(issues)
    return {
        "check_type": "clinical_psych_algebra",
        "mode": "cronbach_alpha_bounds",
        "item_count_k": k,
        "reported_alpha": a,
        "expected_standardized_alpha": round(expected_alpha, 4) if expected_alpha is not None else None,
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_survey_sort_and_timestamp_tamper(
    raw_bytes: bytes,
    filename: str = "survey.csv",
    id_col: str | int | None = None,
    start_col: str | int | None = None,
    end_col: str | int | None = None,
    duration_col: str | int | None = None,
    item_count: int = 0,
    check_independent_column_sort: bool = True,
) -> dict[str, Any]:
    """Audit Qualtrics/survey microdata (.csv/.xlsx/.sav/.rds) for impossible durations or single-column independent sorting."""
    rows = extract_tabular_rows(raw_bytes, filename=filename)
    if len(rows) < 12:
        raise ValueError("Survey dataset must contain at least 12 rows including header")

    header = [str(c).strip() for c in rows[0]]
    data_rows = rows[1:]
    low_map = {h.lower(): i for i, h in enumerate(header)}

    def _col_idx(spec: str | int | None) -> int | None:
        if spec is None or spec == "":
            return None
        if isinstance(spec, int):
            return spec
        s = str(spec).strip()
        if s.isdigit():
            return int(s)
        return low_map.get(s.lower())

    id_idx = _col_idx(id_col)
    st_idx = _col_idx(start_col)
    en_idx = _col_idx(end_col)
    dur_idx = _col_idx(duration_col)

    issues: list[dict[str, Any]] = []

    # 1. Impossible sub-second completion durations for multi-item surveys
    durations: list[float] = []
    if dur_idx is not None:
        for r in data_rows:
            if dur_idx < len(r) and FLOAT_RE.match(str(r[dur_idx]).strip()):
                durations.append(float(str(r[dur_idx]).strip()))
    elif st_idx is not None and en_idx is not None:
        for r in data_rows:
            if max(st_idx, en_idx) < len(r):
                t1, t2 = _parse_dt(r[st_idx]), _parse_dt(r[en_idx])
                if t1 and t2:
                    durations.append((t2 - t1).total_seconds())

    if durations and int(item_count) >= 15:
        min_plausible_sec = 0.4 * int(item_count)
        too_fast = sum(1 for d in durations if d < min_plausible_sec)
        frac_fast = too_fast / len(durations)
        if frac_fast >= 0.25 and too_fast >= 10:
            issues.append(
                {
                    "kind": "impossible_survey_completion_speed",
                    "item_count": int(item_count),
                    "min_plausible_seconds": round(min_plausible_sec, 1),
                    "too_fast_count": too_fast,
                    "total_timed_rows": len(durations),
                    "too_fast_fraction": round(frac_fast, 4),
                }
            )

    # 2. Single-column independent monotonic sorting anomaly (e.g., sorting one outcome column independently of IDs)
    if check_independent_column_sort and len(data_rows) >= 20:
        sorted_outcome_cols: list[str] = []
        unsorted_outcome_cols: list[str] = []
        for c_idx, cname in enumerate(header):
            if c_idx in (id_idx, st_idx, en_idx, dur_idx):
                continue
            cl = cname.lower()
            if any(k in cl for k in ("id", "index", "row", "order", "time", "date", "year", "seq")):
                continue
            vals = [float(r[c_idx].strip()) for r in data_rows if c_idx < len(r) and FLOAT_RE.match(str(r[c_idx]).strip())]
            if len(vals) < 20 or len({round(v, 5) for v in vals}) < 10:
                continue
            arr = np.asarray(vals, dtype=float)
            diffs = np.diff(arr)
            # Exclude constant-step sequences
            if float(np.std(diffs)) < 1e-9:
                continue
            frac_nondec = float(np.mean(diffs >= -1e-9))
            frac_noninc = float(np.mean(diffs <= 1e-9))
            if max(frac_nondec, frac_noninc) >= 0.99:
                sorted_outcome_cols.append(cname)
            else:
                unsorted_outcome_cols.append(cname)

        # Flag when exactly 1-2 continuous outcome columns are >=99% monotonically sorted while >=2 other continuous columns are unsorted
        if 1 <= len(sorted_outcome_cols) <= 2 and len(unsorted_outcome_cols) >= 2:
            issues.append(
                {
                    "kind": "independent_single_column_sort_anomaly",
                    "sorted_columns": sorted_outcome_cols,
                    "unsorted_peer_columns": unsorted_outcome_cols[:6],
                    "rows_checked": len(data_rows),
                }
            )

    confirmed = bool(issues)
    return {
        "check_type": "clinical_psych_algebra",
        "mode": "survey_sort_and_timestamp_tamper",
        "filename": filename,
        "rows_scanned": len(data_rows),
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_clinical_psych_algebra(mode: str, **params: Any) -> dict[str, Any]:
    """Unified dispatcher for clinical_psych_algebra kernel checks."""
    m = str(mode or "").strip().lower()
    if m == "meta_analysis_recalculation":
        return verify_meta_analysis_recalculation(**params)
    if m == "consort_and_km_conservation":
        return verify_consort_and_km_conservation(**params)
    if m == "sem_cfa_fit_consistency":
        return verify_sem_cfa_fit_consistency(**params)
    if m == "cronbach_alpha_bounds":
        return verify_cronbach_alpha_bounds(**params)
    if m == "survey_sort_and_timestamp_tamper":
        return verify_survey_sort_and_timestamp_tamper(**params)
    raise ValueError(f"Unsupported clinical_psych_algebra mode: {mode!r}")
