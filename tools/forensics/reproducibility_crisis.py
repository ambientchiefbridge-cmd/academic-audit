#!/usr/bin/env python3
"""Deterministic reproducibility-crisis forensic verifiers.

Implements two established, closed-form mathematical diagnostics without inferring author intent:
  1. mode="p_curve": Exact Simonsohn, Nelson & Simmons (2014) p-curve left-skew and 33%-power
     evidential-adequacy tests over k >= 3 verbatim-anchored focal hypothesis tests (t, F, chi2, z).
  2. mode="fragility_index": Exact Walsh et al. (2014) 2x2 binary-outcome Fragility Index comparing
     the minimum number of participant outcome toggles required to reverse Fisher's exact p < 0.05
     against documented attrition (lost to follow-up) and sample size.
"""
from __future__ import annotations

import math
import re
from typing import Any

from lxml import etree
from scipy import optimize, stats

_P_CURVE_T_RE = re.compile(
    r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)",
    re.IGNORECASE,
)
_P_CURVE_F_RE = re.compile(
    r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)",
    re.IGNORECASE,
)
_P_CURVE_CHI2_RE = re.compile(
    r"(?:χ2|χ²|chi2|chi-square)\s*\(\s*(?:df\s*=\s*)?(\d+(?:\.\d+)?)(?:\s*,\s*N\s*=\s*\d+)?\s*\)\s*=\s*(\d+(?:\.\d+)?)",
    re.IGNORECASE,
)


def _exact_stat_and_pp33(
    stat_type: str,
    stat_value: float,
    df1: float | None = None,
    df2: float | None = None,
    two_sided: bool = True,
    alpha: float = 0.05,
) -> tuple[float, float, float]:
    """Return (exact_p, ncp_33, pp_33) for a single focal test statistic."""
    st = str(stat_type or "").strip().lower()
    val = float(stat_value)

    if st == "t":
        if df1 is None or float(df1) <= 0:
            raise ValueError("t-test requires positive df1")
        df = float(df1)
        if two_sided:
            exact_p = float(2.0 * stats.t.sf(abs(val), df))
            obs = val * val
            crit = float(stats.f.isf(alpha, 1.0, df))
            ncp_33 = _solve_ncp_33(lambda nc: float(stats.ncf.sf(crit, 1.0, df, nc)))
            sf_obs = min(1.0 / 3.0, float(stats.ncf.sf(obs, 1.0, df, ncp_33)))
        else:
            exact_p = float(stats.t.sf(abs(val), df))
            crit = float(stats.t.isf(alpha, df))
            ncp_33 = _solve_ncp_33(lambda nc: float(stats.nct.sf(crit, df, nc)))
            sf_obs = min(1.0 / 3.0, float(stats.nct.sf(abs(val), df, ncp_33)))
    elif st == "f":
        if df1 is None or df2 is None or float(df1) <= 0 or float(df2) <= 0:
            raise ValueError("F-test requires positive df1 and df2")
        if val < 0:
            raise ValueError("F statistic must be non-negative")
        d1, d2 = float(df1), float(df2)
        exact_p = float(stats.f.sf(val, d1, d2))
        crit = float(stats.f.isf(alpha, d1, d2))
        ncp_33 = _solve_ncp_33(lambda nc: float(stats.ncf.sf(crit, d1, d2, nc)))
        sf_obs = min(1.0 / 3.0, float(stats.ncf.sf(val, d1, d2, ncp_33)))
    elif st == "chi2":
        if df1 is None or float(df1) <= 0:
            raise ValueError("chi2 test requires positive df1")
        if val < 0:
            raise ValueError("chi2 statistic must be non-negative")
        d1 = float(df1)
        exact_p = float(stats.chi2.sf(val, d1))
        crit = float(stats.chi2.isf(alpha, d1))
        ncp_33 = _solve_ncp_33(lambda nc: float(stats.ncx2.sf(crit, d1, nc)))
        sf_obs = min(1.0 / 3.0, float(stats.ncx2.sf(val, d1, ncp_33)))
    elif st == "z":
        if two_sided:
            exact_p = float(2.0 * stats.norm.sf(abs(val)))
            obs = val * val
            crit = float(stats.chi2.isf(alpha, 1.0))
            ncp_33 = _solve_ncp_33(lambda nc: float(stats.ncx2.sf(crit, 1.0, nc)))
            sf_obs = min(1.0 / 3.0, float(stats.ncx2.sf(obs, 1.0, ncp_33)))
        else:
            exact_p = float(stats.norm.sf(abs(val)))
            crit = float(stats.norm.isf(alpha))
            ncp_33 = float(crit - stats.norm.isf(1.0 / 3.0))
            sf_obs = min(1.0 / 3.0, float(stats.norm.sf(abs(val) - ncp_33)))
    else:
        raise ValueError(f"Unsupported stat_type for evidential_fragility p_curve: {stat_type!r}")

    pp_33 = max(1e-12, min(1.0 - 1e-12, 1.0 - 3.0 * sf_obs))
    return exact_p, ncp_33, pp_33


def _solve_ncp_33(power_fn: Any) -> float:
    """Solve power_fn(nc) == 1/3 deterministically via bracketed Brent root finding."""
    target = 1.0 / 3.0
    lo = 1e-9
    hi = 8.0
    while power_fn(hi) < target and hi < 1e6:
        hi *= 2.0
    if power_fn(hi) < target:
        return hi
    return float(optimize.brentq(lambda x: power_fn(x) - target, lo, hi, xtol=1e-10, rtol=1e-10))


def _verify_p_curve(
    focal_tests: list[dict[str, Any]],
    alpha: float = 0.05,
) -> dict[str, Any]:
    if not isinstance(focal_tests, list) or len(focal_tests) < 3:
        raise ValueError("p_curve mode requires at least 3 focal_tests")
    if not (0.001 <= float(alpha) <= 0.10):
        raise ValueError("alpha must be between 0.001 and 0.10")

    alpha_f = float(alpha)
    evaluated: list[dict[str, Any]] = []
    sig_tests: list[dict[str, Any]] = []

    for idx, item in enumerate(focal_tests):
        label = str(item.get("label") or f"test_{idx + 1}")
        st = str(item.get("stat_type") or "").strip().lower()
        sv = float(item["stat_value"])
        df1 = float(item["df1"]) if item.get("df1") is not None else None
        df2 = float(item["df2"]) if item.get("df2") is not None else None
        two_sided = bool(item.get("two_sided", True))

        exact_p, ncp_33, pp_33 = _exact_stat_and_pp33(st, sv, df1=df1, df2=df2, two_sided=two_sided, alpha=alpha_f)
        is_sig = 0.0 < exact_p < alpha_f
        pp_right = max(1e-12, min(1.0 - 1e-12, exact_p / alpha_f)) if is_sig else None
        pp_left = max(1e-12, min(1.0 - 1e-12, 1.0 - (exact_p / alpha_f))) if is_sig else None
        rec = {
            "label": label,
            "stat_type": st,
            "stat_value": sv,
            "df1": df1,
            "df2": df2,
            "two_sided": two_sided,
            "exact_p": round(exact_p, 8),
            "significant_at_alpha": is_sig,
            "pp_right": round(pp_right, 6) if pp_right is not None else None,
            "pp_left": round(pp_left, 6) if pp_left is not None else None,
            "ncp_33": round(ncp_33, 6),
            "pp_33": round(pp_33, 6) if is_sig else None,
            "_pp_right_raw": pp_right,
            "_pp_left_raw": pp_left,
            "_pp_33_raw": pp_33 if is_sig else None,
        }
        evaluated.append(rec)
        if is_sig:
            sig_tests.append(rec)

    k_sig = len(sig_tests)
    if k_sig < 3:
        raise ValueError(f"p_curve requires at least 3 focal tests with exact p < {alpha_f} (found {k_sig})")

    chi2_right = float(-2.0 * sum(math.log(max(1e-12, float(t["_pp_right_raw"]))) for t in sig_tests))
    p_right_skew = float(stats.chi2.sf(chi2_right, 2 * k_sig))

    chi2_left = float(-2.0 * sum(math.log(max(1e-12, float(t["_pp_left_raw"]))) for t in sig_tests))
    p_left_skew = float(stats.chi2.sf(chi2_left, 2 * k_sig))

    chi2_33 = float(-2.0 * sum(math.log(max(1e-12, float(t["_pp_33_raw"]))) for t in sig_tests))
    p_inadequate_33 = float(stats.chi2.sf(chi2_33, 2 * k_sig))

    for rec in evaluated:
        rec.pop("_pp_right_raw", None)
        rec.pop("_pp_left_raw", None)
        rec.pop("_pp_33_raw", None)

    p_vals_sorted = sorted(t["exact_p"] for t in sig_tests)
    mid = k_sig // 2
    median_p = p_vals_sorted[mid] if k_sig % 2 == 1 else 0.5 * (p_vals_sorted[mid - 1] + p_vals_sorted[mid])
    n_upper_half = sum(1 for p in p_vals_sorted if p >= 0.5 * alpha_f)
    n_below_01 = sum(1 for p in p_vals_sorted if p < 0.01)

    is_fragile = bool((p_left_skew < 0.05) or (p_inadequate_33 < 0.05 and p_right_skew > 0.50))
    verdict = "EVIDENTIAL_FRAGILITY_ANOMALY" if is_fragile else "REPRODUCED_CLEAN"

    return {
        "check_type": "evidential_fragility",
        "mode": "p_curve",
        "verdict_code": verdict,
        "alpha": alpha_f,
        "focal_tests_total": len(evaluated),
        "focal_tests_significant": k_sig,
        "median_exact_p": round(median_p, 6),
        "count_p_in_upper_half_alpha": n_upper_half,
        "count_p_below_001": n_below_01,
        "fisher_chi2_right_skew": round(chi2_right, 4),
        "p_right_skew": round(p_right_skew, 8),
        "fisher_chi2_left_skew": round(chi2_left, 4),
        "p_left_skew": round(p_left_skew, 8),
        "fisher_chi2_inadequate_33": round(chi2_33, 4),
        "p_inadequate_33": round(p_inadequate_33, 8),
        "tests": evaluated,
    }


def _verify_fragility_index(
    table_2x2: list[list[int]],
    lost_to_follow_up: int = 0,
    alpha: float = 0.05,
) -> dict[str, Any]:
    if (
        not isinstance(table_2x2, list)
        or len(table_2x2) != 2
        or any(not isinstance(r, list) or len(r) != 2 for r in table_2x2)
    ):
        raise ValueError("table_2x2 must be a 2x2 list of non-negative integers [[e1, ne1], [e2, ne2]]")
    a, b = int(table_2x2[0][0]), int(table_2x2[0][1])
    c, d = int(table_2x2[1][0]), int(table_2x2[1][1])
    if min(a, b, c, d) < 0 or (a + b) <= 0 or (c + d) <= 0:
        raise ValueError("table_2x2 cells must be non-negative with positive row totals")
    ltfu = max(0, int(lost_to_follow_up))
    alpha_f = float(alpha)

    n1 = a + b
    n2 = c + d
    total_n = n1 + n2

    _, p_fisher = stats.fisher_exact([[a, b], [c, d]], alternative="two-sided")
    p_fisher = float(p_fisher)
    try:
        _, p_chi2, _, _ = stats.chi2_contingency([[a, b], [c, d]], correction=False)
        p_chi2 = float(p_chi2)
    except ValueError:
        p_chi2 = p_fisher

    if min(p_fisher, p_chi2) >= alpha_f:
        raise ValueError(
            f"fragility_index requires a significant baseline 2x2 outcome (min(p_fisher={p_fisher:.5f}, p_chi2={p_chi2:.5f}) >= {alpha_f})"
        )

    # Exact Walsh et al. (2014) minimum participant outcome flips preserving arm denominators
    fragility_index = 0
    witness_table = [[a, b], [c, d]]
    witness_p = p_fisher
    if p_fisher < alpha_f:
        max_flips = min(total_n, 200)
        found = False
        for k in range(1, max_flips + 1):
            candidates: list[list[list[int]]] = []
            # Toggle k participants within arm 1 or arm 2 in either direction (or split across arms for k>=2)
            for k1 in range(0, k + 1):
                k2 = k - k1
                for s1 in (-1, 1) if k1 > 0 else (0,):
                    na = a + s1 * k1
                    nb = b - s1 * k1
                    if na < 0 or nb < 0:
                        continue
                    for s2 in (-1, 1) if k2 > 0 else (0,):
                        nc = c + s2 * k2
                        nd = d - s2 * k2
                        if nc < 0 or nd < 0:
                            continue
                        candidates.append([[na, nb], [nc, nd]])
            best_p = -1.0
            best_tbl: list[list[int]] | None = None
            for cand in candidates:
                _, cp = stats.fisher_exact(cand, alternative="two-sided")
                cp_f = float(cp)
                if cp_f > best_p:
                    best_p = cp_f
                    best_tbl = cand
            if best_p >= alpha_f and best_tbl is not None:
                fragility_index = k
                witness_table = best_tbl
                witness_p = best_p
                found = True
                break
        if not found:
            fragility_index = max_flips

    fragility_quotient = fragility_index / float(total_n)
    is_fragile = bool(
        fragility_index <= 2
        and (fragility_index == 0 or ltfu > fragility_index or (fragility_index == 1 and total_n >= 80))
    )
    verdict = "EVIDENTIAL_FRAGILITY_ANOMALY" if is_fragile else "REPRODUCED_CLEAN"

    return {
        "check_type": "evidential_fragility",
        "mode": "fragility_index",
        "verdict_code": verdict,
        "alpha": alpha_f,
        "table_2x2": [[a, b], [c, d]],
        "arm_totals": [n1, n2],
        "total_n": total_n,
        "lost_to_follow_up": ltfu,
        "baseline_p_fisher": round(p_fisher, 8),
        "baseline_p_chi2_uncorrected": round(p_chi2, 8),
        "fragility_index": fragility_index,
        "fragility_quotient": round(fragility_quotient, 6),
        "attrition_exceeds_fragility": bool(ltfu > fragility_index),
        "witness_flipped_table": witness_table,
        "witness_p_fisher": round(witness_p, 8),
    }


def verify_evidential_fragility(
    mode: str = "p_curve",
    **kwargs: Any,
) -> dict[str, Any]:
    """Dispatch deterministic reproducibility-crisis evidential fragility checks."""
    m = str(mode or "p_curve").strip().lower()
    if m == "p_curve":
        return _verify_p_curve(
            focal_tests=kwargs.get("focal_tests") or [],
            alpha=float(kwargs.get("alpha", 0.05)),
        )
    if m == "fragility_index":
        return _verify_fragility_index(
            table_2x2=kwargs.get("table_2x2") or [],
            lost_to_follow_up=int(kwargs.get("lost_to_follow_up", 0)),
            alpha=float(kwargs.get("alpha", 0.05)),
        )
    raise ValueError(f"Unsupported evidential_fragility mode: {mode!r}")


def extract_evidential_fragility_leads(xml_bytes_or_text: bytes | str) -> dict[str, Any]:
    """Scan JATS XML or plain text for multi-test marginal p-value clusters (0.025 <= p < 0.05)."""
    if isinstance(xml_bytes_or_text, bytes):
        try:
            root = etree.fromstring(xml_bytes_or_text, parser=etree.XMLParser(recover=True))
            # Prefer body text so references/methods boilerplate do not drown focal results
            body = root.find(".//body")
            target_node = body if body is not None else root
            full_text = " ".join(" ".join(target_node.itertext()).replace("\u2212", "-").split())
        except Exception:
            full_text = xml_bytes_or_text.decode("utf-8", errors="replace")
    else:
        full_text = " ".join(str(xml_bytes_or_text or "").replace("\u2212", "-").split())

    found: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, float, float | None, float]] = set()

    def _add(st: str, sv: float, df1: float, df2: float | None, raw_match: str) -> None:
        key = (st, round(df1, 2), round(df2, 2) if df2 is not None else None, round(sv, 4))
        if key in seen_keys:
            return
        try:
            exact_p, _, _ = _exact_stat_and_pp33(st, sv, df1=df1, df2=df2, two_sided=True, alpha=0.05)
        except Exception:
            return
        if 0.0 < exact_p < 0.05:
            seen_keys.add(key)
            found.append(
                {
                    "label": raw_match,
                    "stat_type": st,
                    "stat_value": sv,
                    "df1": df1,
                    "df2": df2,
                    "two_sided": True,
                    "exact_p": round(exact_p, 6),
                }
            )

    for m in _P_CURVE_T_RE.finditer(full_text):
        _add("t", float(m.group(2)), float(m.group(1)), None, m.group(0))
    for m in _P_CURVE_F_RE.finditer(full_text):
        _add("f", float(m.group(3)), float(m.group(1)), float(m.group(2)), m.group(0))
    for m in _P_CURVE_CHI2_RE.finditer(full_text):
        _add("chi2", float(m.group(2)), float(m.group(1)), None, m.group(0))

    marginal = [x for x in found if 0.025 <= x["exact_p"] < 0.05]
    pcurve_summary: dict[str, Any] | None = None
    flagged_count = 0
    if len(found) >= 3:
        try:
            pcurve_summary = verify_evidential_fragility(mode="p_curve", focal_tests=found[:25])
            if pcurve_summary["verdict_code"] == "EVIDENTIAL_FRAGILITY_ANOMALY":
                flagged_count += 1
        except Exception:
            pcurve_summary = None

    return {
        "significant_tests_scanned": len(found),
        "marginal_025_to_050_count": len(marginal),
        "pcurve_verdict": pcurve_summary["verdict_code"] if pcurve_summary else "INSUFFICIENT_TESTS",
        "p_left_skew": pcurve_summary["p_left_skew"] if pcurve_summary else None,
        "p_inadequate_33": pcurve_summary["p_inadequate_33"] if pcurve_summary else None,
        "marginal_sample": marginal[:12],
        "total_flagged": flagged_count,
    }
