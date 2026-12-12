#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic verification witness for PMC5894968 (Abramowitz et al., PLoS ONE 2018)."""
from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

from scipy import stats


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def _read_csv(name: str) -> list[dict[str, str]]:
    p = DATA / name
    if not p.is_file():
        return []
    with p.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _lead_num(text: str) -> float | None:
    m = re.match(r"^\s*([+-]?\d+(?:\.\d+)?)", text.strip())
    return float(m.group(1)) if m else None


def main() -> None:
    t1_rows = _read_csv("table1_baseline.csv")
    t2_rows = _read_csv("table2_mortality_hr.csv")
    s2_rows = _read_csv("s2_table_sensitivity_hr.csv")
    s1_rows = _read_csv("s1_appendix_mediation.csv")

    declared: dict[str, float | int] = {}

    if t1_rows:
        w_pres = [23.2, 35.1, 27.7]
        w_low = [12.0, 2.0, 0.08]
        diffs = []
        for r in t1_rows:
            if r["characteristic"] == "Proportion (%)":
                continue
            ov_p = _lead_num(r["overall_preserved"])
            ov_l = _lead_num(r["overall_low"])
            sp = [_lead_num(r[c]) for c in ("bmi18_25_preserved", "bmi25_30_preserved", "bmi30_40_preserved")]
            sl = [_lead_num(r[c]) for c in ("bmi18_25_low", "bmi25_30_low", "bmi30_40_low")]
            if ov_p is not None and all(x is not None for x in sp):
                est_p = sum(w * float(x) for w, x in zip(w_pres, sp)) / sum(w_pres)
                diffs.append(abs(ov_p - est_p))
                if r["characteristic"] == "Age (years)":
                    declared["t1_pooled_preserved_age"] = round(est_p, 4)
            if ov_l is not None and all(x is not None for x in sl):
                est_l = sum(w * float(x) for w, x in zip(w_low, sl)) / sum(w_low)
                diffs.append(abs(ov_l - est_l))
                if r["characteristic"] == "Age (years)":
                    declared["t1_pooled_low_age"] = round(est_l, 4)
        declared["t1_weighted_max_abs_diff"] = round(max(diffs), 4) if diffs else 0.0

    if t2_rows:
        n_total = 0
        hr_anomalies = 0
        bold_mismatches = 0
        for idx, r in enumerate(t2_rows):
            if idx % 2 == 0:
                m_n = re.search(r"n\s*=\s*([\d,]+)", r["bmi_category"])
                if m_n:
                    n_total += int(m_n.group(1).replace(",", ""))
            for col_hr, col_b in (("overall_hr_95ci", None), ("hr_vs_ref", "bold_vs_ref"), ("hr_within_bmi", "bold_within_bmi")):
                m_ci = re.match(r"^\s*(\d+\.\d+)\s*\(\s*(\d+\.\d+)\s*-\s*(\d+\.\d+)\s*\)\s*$", r[col_hr])
                if m_ci:
                    est, lo, hi = float(m_ci.group(1)), float(m_ci.group(2)), float(m_ci.group(3))
                    if not (lo <= est <= hi):
                        hr_anomalies += 1
                    se_log = (math.log(hi) - math.log(lo)) / (2.0 * 1.96)
                    exp_lo = math.exp(math.log(est) - 1.96 * se_log)
                    exp_hi = math.exp(math.log(est) + 1.96 * se_log)
                    if abs(exp_lo - lo) > 0.02 or abs(exp_hi - hi) > 0.02:
                        hr_anomalies += 1
                    if col_b:
                        is_bold = r[col_b] == "1"
                        sig_ci = lo > 1.0 or hi < 1.0
                        if is_bold != sig_ci:
                            bold_mismatches += 1
        declared["cohort_total_reconstructed"] = float(n_total)
        declared["t2_hr_log_anomalies"] = hr_anomalies
        declared["t2_bold_significance_mismatches"] = bold_mismatches

    if s2_rows:
        s2_ci_anomalies = 0
        age_sum = 0
        chron_age_sum = 0
        for r in s2_rows:
            s_lbl = r["analysis_stratum"]
            if s_lbl.startswith("Age <60 (") or s_lbl.startswith("Age ≥60 ("):
                m_n = re.search(r"n=([\d,]+)", s_lbl)
                if m_n:
                    age_sum += int(m_n.group(1).replace(",", ""))
            if s_lbl.startswith("Age <60, excluding") or s_lbl.startswith("Age ≥60, excluding"):
                m_n = re.search(r"n=([\d,]+)", s_lbl)
                if m_n:
                    chron_age_sum += int(m_n.group(1).replace(",", ""))
            for col in ("bmi_18_5_22", "bmi_22_25", "bmi_25_30", "bmi_30_35", "bmi_35_40", "asmi_per_1_kg_m2", "wc_per_10_cm"):
                m_ci = re.match(r"^\s*(\d+\.\d+)\s*\(\s*(\d+\.\d+)\s*-\s*(\d+\.\d+)\s*\)\s*$", r[col])
                if m_ci:
                    est, lo, hi = float(m_ci.group(1)), float(m_ci.group(2)), float(m_ci.group(3))
                    if not (lo <= est <= hi):
                        s2_ci_anomalies += 1
        declared["s2_age_subgroup_sum"] = age_sum
        declared["s2_chronic_age_subgroup_sum"] = chron_age_sum
        declared["s2_hr_ci_anomalies"] = s2_ci_anomalies

    if s1_rows:
        grouped: dict[tuple[str, str, str], dict[str, float]] = {}
        p_flips = 0
        for r in s1_rows:
            key = (r["model_family"], r["subgroup"], r["bmi_category"])
            grouped.setdefault(key, {})[r["effect_metric"]] = float(r["estimate"])
            est, lo, hi = float(r["estimate"]), float(r["ci_low"]), float(r["ci_high"])
            se = (hi - lo) / (2.0 * 1.96)
            p_raw = r["p_value"].strip()
            if se > 0 and re.match(r"^0?\.\d+$", p_raw):
                p_comp = float(2.0 * stats.norm.sf(abs(est) / se))
                if (p_comp < 0.045 and float(p_raw) >= 0.055) or (p_comp >= 0.055 and float(p_raw) < 0.045):
                    p_flips += 1
        needed = ("Controlled direct effect", "Interaction in absence of mediator", "Mediated interaction", "Pure indirect effect", "Total effect")
        te_diffs = []
        for g in grouped.values():
            if all(k in g for k in needed):
                te_diffs.append(abs(sum(g[k] for k in needed[:4]) - g["Total effect"]))
        low_bm1 = grouped.get(("low_muscle_mass_mediator", "Full cohort (n=11,687)", "18.5-<22"), {})
        if all(k in low_bm1 for k in needed[:4]):
            declared["s1_mediation_te_low_bm1"] = round(sum(low_bm1[k] for k in needed[:4]), 2)
        declared["s1_te_decomposition_max_diff"] = round(max(te_diffs), 4) if te_diffs else 0.0
        declared["s1_nhst_decision_flips"] = p_flips

    print(json.dumps({"declared_methods_run": declared}, indent=2))


if __name__ == "__main__":
    main()
