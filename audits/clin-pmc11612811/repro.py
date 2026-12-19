#!/usr/bin/env python3
"""Offline deterministic verification of clin-pmc11612811 (DOI 10.1016/j.ijcha.2024.101548).

Compares the reported Fig. 1 forest-plot values against:
  1) Stata meta esize (events, TOTAL) mis-specification for ln(OR)
  2) Corrected 2x2 Odds Ratio (events, TOTAL - events)
  3) Corrected 2x2 Risk Ratio (binomial variance)
  4) Primary-trial adjusted Cox Hazard Ratio inverse-variance pooling
  5) Baseline age pooled mean and ANOVA within+between SD conservation
"""
from __future__ import annotations

import json
import math
from scipy import stats

Z95 = 1.959963984540054

PANELS = {
    "first_hf_hosp": [
        ("FIDELIO-DKD", 23, 195, 41, 241),
        ("FIGARO-DKD", 29, 290, 42, 281),
    ],
    "cv_composite": [
        ("FIDELIO-DKD", 46, 195, 71, 241),
        ("FIGARO-DKD", 65, 290, 80, 281),
    ],
    "hyperkalemia_safety_set": [
        ("FIDELIO-DKD", 38, 195, 19, 241),
        ("FIGARO-DKD", 24, 289, 13, 281),
    ],
    "hyperkalemia_paper_n290": [
        ("FIDELIO-DKD", 38, 195, 19, 241),
        ("FIGARO-DKD", 24, 290, 13, 281),
    ],
}

COX_HRS = {
    "first_hf_hosp": [(0.65, 0.39, 1.09), (0.70, 0.43, 1.15)],
    "cv_composite": [(0.72, 0.49, 1.05), (0.84, 0.60, 1.19)],
}


def pool_dl(studies: list[tuple[str, int, int, int, int]], mode: str) -> dict[str, object]:
    ys, vs = [], []
    per_study = {}
    for name, e1, n1, e0, n0 in studies:
        if mode == "events_over_total_lnor":
            y = math.log((e1 * n0) / (n1 * e0))
            v = 1 / e1 + 1 / n1 + 1 / e0 + 1 / n0
        elif mode == "true_or":
            b, d = n1 - e1, n0 - e0
            y = math.log((e1 * d) / (b * e0))
            v = 1 / e1 + 1 / b + 1 / e0 + 1 / d
        elif mode == "true_rr":
            y = math.log((e1 / n1) / (e0 / n0))
            v = 1 / e1 - 1 / n1 + 1 / e0 - 1 / n0
        else:
            raise ValueError(mode)
        se = math.sqrt(v)
        ys.append(y)
        vs.append(v)
        per_study[name] = {
            "est": round(math.exp(y), 4),
            "ci": [round(math.exp(y - Z95 * se), 4), round(math.exp(y + Z95 * se), 4)],
        }
    w_fe = [1 / v for v in vs]
    sw = sum(w_fe)
    fe = sum(w * y for w, y in zip(w_fe, ys)) / sw
    q = sum(w * (y - fe) ** 2 for w, y in zip(w_fe, ys))
    c = sw - sum(w ** 2 for w in w_fe) / sw
    tau2 = max(0.0, (q - (len(ys) - 1)) / c)
    i2 = max(0.0, (q - (len(ys) - 1)) / q * 100.0) if q > 0 else 0.0
    w_re = [1 / (v + tau2) for v in vs]
    swr = sum(w_re)
    theta = sum(w * y for w, y in zip(w_re, ys)) / swr
    se_p = math.sqrt(1 / swr)
    z = theta / se_p
    p = float(2.0 * stats.norm.sf(abs(z)))
    pq = float(stats.chi2.sf(q, len(ys) - 1))
    return {
        "per_study": per_study,
        "weights_pct": [round(100.0 * w / swr, 2) for w in w_re],
        "pooled": round(math.exp(theta), 4),
        "ci_low": round(math.exp(theta - Z95 * se_p), 4),
        "ci_high": round(math.exp(theta + Z95 * se_p), 4),
        "z": round(z, 2),
        "p": round(p, 5),
        "q": round(q, 2),
        "p_q": round(pq, 2),
        "i2_pct": round(i2, 2),
    }


def pool_hrs(hrs: list[tuple[float, float, float]]) -> dict[str, float]:
    ys = [math.log(h) for h, _, _ in hrs]
    vs = [((math.log(hi) - math.log(lo)) / (2.0 * Z95)) ** 2 for _, lo, hi in hrs]
    w = [1 / v for v in vs]
    sw = sum(w)
    theta = sum(wi * yi for wi, yi in zip(w, ys)) / sw
    se = math.sqrt(1 / sw)
    z = theta / se
    p = float(2.0 * stats.norm.sf(abs(z)))
    return {
        "pooled_hr": round(math.exp(theta), 4),
        "ci_low": round(math.exp(theta - Z95 * se), 4),
        "ci_high": round(math.exp(theta + Z95 * se), 4),
        "z": round(z, 3),
        "p": round(p, 5),
    }


def pooled_age_stats() -> dict[str, float]:
    groups = [(436, 66.30, 8.63), (290, 64.89, 8.95), (281, 66.32, 8.75)]
    tot_n = sum(n for n, _, _ in groups)
    tot_m = sum(n * m for n, m, _ in groups) / tot_n
    ss_w = sum((n - 1) * sd ** 2 for n, _, sd in groups)
    ss_b = sum(n * (m - tot_m) ** 2 for n, m, _ in groups)
    tot_sd = math.sqrt((ss_w + ss_b) / (tot_n - 1))
    return {"total_n": tot_n, "pooled_mean": round(tot_m, 3), "pooled_sd": round(tot_sd, 3)}


def main() -> None:
    out = {
        "panels": {
            name: {
                mode: pool_dl(rows, mode)
                for mode in ("events_over_total_lnor", "true_or", "true_rr")
            }
            for name, rows in PANELS.items()
        },
        "cox_hr_sensitivity": {k: pool_hrs(v) for k, v in COX_HRS.items()},
        "baseline_age_recomputed": pooled_age_stats(),
        "baseline_proportions": {
            "male_pct": round(100.0 * (280 + 182 + 168) / 1007, 2),
            "hypertension_pct": round(100.0 * (427 + 270 + 247) / 1007, 2),
            "median_followup_years": [2.6, 3.4],
        },
    }
    # Assert exact reproduction of printed Fig. 1 pooled ORs under events/TOTAL bug
    assert out["panels"]["first_hf_hosp"]["events_over_total_lnor"]["pooled"] == 0.6801
    assert out["panels"]["cv_composite"]["events_over_total_lnor"]["pooled"] == 0.7931
    assert out["panels"]["hyperkalemia_paper_n290"]["events_over_total_lnor"]["pooled"] == 2.1631
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
