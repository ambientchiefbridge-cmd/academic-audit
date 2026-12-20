#!/usr/bin/env python3
"""Deterministic, offline re-execution script for psyc-pmc8939766 (PMC8939766).

Reads the CC-BY-4.0 Data file S1 CSV exported from scitranslmed.abn8057_data_file_s1.xlsx
(sheet 'NT50 and Patient Info') and computes summary means, below-LOD proportions,
fold-change ratios, and repeated-measures sensitivity diagnostics using Python stdlib only.

License: Apache-2.0
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

CSV_PATH = Path("sources/data_file_s1_nt50.csv")
VARIANTS = ("D614G", "B.1.1.7", "B.1.351", "B.1.617.2", "B.1.1.529")
ALL_TPS = ("Pre", "Post 1st", "Post 2nd", "6mo")
POST_TPS = ("Post 1st", "Post 2nd", "6mo")


def mean(vals: list[float]) -> float:
    return sum(vals) / len(vals)


def variance(vals: list[float]) -> float:
    m = mean(vals)
    return sum((x - m) ** 2 for x in vals) / (len(vals) - 1)


def welch_t(a: list[float], b: list[float]) -> dict[str, float]:
    ma, mb = mean(a), mean(b)
    va, vb = variance(a) / len(a), variance(b) / len(b)
    se = math.sqrt(va + vb)
    t_val = (ma - mb) / se
    df = ((va + vb) ** 2) / ((va ** 2) / (len(a) - 1) + (vb ** 2) / (len(b) - 1))
    return {"t": round(t_val, 4), "df": round(df, 2)}


def main() -> None:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    n = len(rows)
    if n != 48:
        raise ValueError(f"Expected 48 participant rows, got {n}")

    # 1. Omicron Post 2nd below LOD (< 100) vs above/at LOD (>= 100)
    om_p2 = [float(r["NT50 B.1.1.529 - Post 2nd"]) for r in rows]
    om_below_100 = sum(1 for v in om_p2 if v < 100.0)
    om_at_or_above_100 = sum(1 for v in om_p2 if v >= 100.0)

    # 2. Fig. 3A Moderna vs Pfizer: all 4 time points vs 3 post-vaccination time points
    mod_rows = [r for r in rows if r["Vaccine"] == "Moderna"]
    pfz_rows = [r for r in rows if r["Vaccine"] == "Pfizer"]

    mod_all4 = [float(r[f"NT50 {v} - {tp}"]) for r in mod_rows for v in VARIANTS for tp in ALL_TPS]
    pfz_all4 = [float(r[f"NT50 {v} - {tp}"]) for r in pfz_rows for v in VARIANTS for tp in ALL_TPS]
    mod_post3 = [float(r[f"NT50 {v} - {tp}"]) for r in mod_rows for v in VARIANTS for tp in POST_TPS]
    pfz_post3 = [float(r[f"NT50 {v} - {tp}"]) for r in pfz_rows for v in VARIANTS for tp in POST_TPS]

    mod_pat = [mean([float(r[f"NT50 {v} - {tp}"]) for v in VARIANTS for tp in POST_TPS]) for r in mod_rows]
    pfz_pat = [mean([float(r[f"NT50 {v} - {tp}"]) for v in VARIANTS for tp in POST_TPS]) for r in pfz_rows]

    # 3. Variant means for Fig. 1C-G and Fig. 2B
    d614g_p1 = [float(r["NT50 D614G - Post 1st"]) for r in rows]
    d614g_p2 = [float(r["NT50 D614G - Post 2nd"]) for r in rows]
    alpha_p2 = [float(r["NT50 B.1.1.7 - Post 2nd"]) for r in rows]
    beta_p2 = [float(r["NT50 B.1.351 - Post 2nd"]) for r in rows]
    beta_6m = [float(r["NT50 B.1.351 - 6mo"]) for r in rows]
    delta_p2 = [float(r["NT50 B.1.617.2 - Post 2nd"]) for r in rows]

    p2_pos = [
        float(r[f"NT50 {v} - Post 2nd"])
        for r in rows
        if r["Became anti-N Pos"] in {"1", "2", "3"}
        for v in VARIANTS
    ]
    p2_neg = [
        float(r[f"NT50 {v} - Post 2nd"])
        for r in rows
        if r["Became anti-N Pos"] not in {"1", "2", "3"}
        for v in VARIANTS
    ]

    output = {
        "n_participants": n,
        "declared_methods_run": {
            "omicron_p2_below_lod_pct": round(100.0 * om_below_100 / n, 4),
            "omicron_p2_below_lod_count": om_below_100,
            "moderna_fig3a_mean": round(mean(mod_all4), 4),
            "pfizer_fig3a_mean": round(mean(pfz_all4), 4),
            "moderna_fig3a_n": len(mod_all4),
            "pfizer_fig3a_n": len(pfz_all4),
            "d614g_p1_mean": round(mean(d614g_p1), 4),
            "d614g_p2_mean": round(mean(d614g_p2), 4),
            "alpha_p2_mean": round(mean(alpha_p2), 4),
            "delta_p2_mean": round(mean(delta_p2), 4),
            "omicron_p2_mean": round(mean(om_p2), 4),
            "fig2b_p2_antin_neg_mean": round(mean(p2_neg), 4),
            "fig2b_p2_antin_pos_mean": round(mean(p2_pos), 4),
            "beta_p2_mean": round(mean(beta_p2), 4),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset_and_complement_inversion",
            "omicron_p2_below_lod_pct": round(100.0 * om_at_or_above_100 / n, 4),
            "omicron_p2_at_or_above_lod_count": om_at_or_above_100,
            "moderna_fig3a_mean": round(mean(mod_post3), 4),
            "pfizer_fig3a_mean": round(mean(pfz_post3), 4),
            "moderna_fig3a_n": len(mod_post3),
            "pfizer_fig3a_n": len(pfz_post3),
        },
        "diagnostics": {
            "beta_p2_sum": round(sum(beta_p2), 4),
            "beta_p2_mean_from_s1": round(mean(beta_p2), 4),
            "beta_p2_printed_fig1e": 916.0,
            "d614g_p2_to_beta_p2_ratio_s1": round(mean(d614g_p2) / mean(beta_p2), 4),
            "d614g_p2_to_beta_p2_ratio_fig1e_916": round(mean(d614g_p2) / 916.0, 4),
            "beta_p2_to_6m_ratio_s1": round(mean(beta_p2) / mean(beta_6m), 4),
            "beta_p2_to_6m_ratio_fig1e_916": round(916.0 / mean(beta_6m), 4),
            "fig2b_p2_overall_mean_s1": round((len(p2_pos) * mean(p2_pos) + len(p2_neg) * mean(p2_neg)) / 240.0, 4),
            "welch_post3_pooled_mod_vs_pfz": welch_t(mod_post3, pfz_post3),
            "welch_post3_participant_mod_vs_pfz": welch_t(mod_pat, pfz_pat),
        },
    }
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    main()
