#!/usr/bin/env python3
# Copyright 2026 academic-audit contributors
# SPDX-License-Identifier: Apache-2.0
"""Sandboxed deterministic re-execution for appl-pmc6151128 (GSE111529 EdgeR RNA-Seq)."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import numpy as np
from scipy import stats


def _analyze_edger_csv(path: Path, prefix: str) -> dict[str, float | int]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        hdr = next(reader)
        rows = list(reader)

    col_idx = {name: i for i, name in enumerate(hdr)}
    p_gf = np.array([float(r[col_idx[f"PValue_WT_SCI_BDNF_NT3Gel_{prefix}_vs_WT_SCI_{prefix}"]]) for r in rows])
    p_em = np.array([float(r[col_idx[f"PValue_WT_SCI_EmGel_{prefix}_vs_WT_SCI_{prefix}"]]) for r in rows])
    p_evg = np.array([float(r[col_idx[f"PValue_WT_SCI_EmGel_{prefix}_vs_WT_SCI_BDNF_NT3Gel_{prefix}"]]) for r in rows])

    f_gf = np.array([float(r[col_idx[f"FDR_WT_SCI_BDNF_NT3Gel_{prefix}_vs_WT_SCI_{prefix}"]]) for r in rows])
    f_em = np.array([float(r[col_idx[f"FDR_WT_SCI_EmGel_{prefix}_vs_WT_SCI_{prefix}"]]) for r in rows])
    f_evg = np.array([float(r[col_idx[f"FDR_WT_SCI_EmGel_{prefix}_vs_WT_SCI_BDNF_NT3Gel_{prefix}"]]) for r in rows])
    lfc_gf = np.array([float(r[col_idx[f"logFC_WT_SCI_BDNF_NT3Gel_{prefix}_vs_WT_SCI_{prefix}"]]) for r in rows])

    bh_gf = stats.false_discovery_control(p_gf, method="bh")
    bh_em = stats.false_discovery_control(p_em, method="bh")
    bh_evg = stats.false_discovery_control(p_evg, method="bh")
    max_bh_diff = float(max(np.max(np.abs(bh_gf - f_gf)), np.max(np.abs(bh_em - f_em)), np.max(np.abs(bh_evg - f_evg))))

    deg_gf_only = (f_gf < 0.1) & ~(f_em < 0.1)
    raw_cols = [i for i, c in enumerate(hdr) if c.startswith("X")]
    raw_mat = np.array([[float(r[i]) for i in raw_cols] for r in rows])
    ge5_violations = int(np.sum(np.sum(raw_mat >= 5, axis=1) < 2))

    return {
        "n_genes": len(rows),
        "n_samples": len(raw_cols),
        "max_bh_fdr_diff": round(max_bh_diff, 10),
        "low_count_filter_violations": ge5_violations,
        "deg_gf_all_fdr_lt_0_1": int(np.sum(f_gf < 0.1)),
        "deg_em_all_fdr_lt_0_1": int(np.sum(f_em < 0.1)),
        "deg_gf_excluding_em": int(np.sum(deg_gf_only)),
        "deg_gf_excluding_em_up": int(np.sum(deg_gf_only & (lfc_gf > 0))),
        "deg_gf_excluding_em_down": int(np.sum(deg_gf_only & (lfc_gf < 0))),
    }


def _find_data_file(name: str) -> Path:
    for cand in (Path(name), Path("data") / Path(name).name):
        if cand.is_file():
            return cand
    raise FileNotFoundError(name)


def main() -> None:
    ha_stats = _analyze_edger_csv(_find_data_file("data/gse111529_edger_ha.csv"), "HA")
    ft_stats = _analyze_edger_csv(_find_data_file("data/gse111529_edger_ft.csv"), "FT")

    samples_path = _find_data_file("data/gse111529_samples.csv")
    with samples_path.open("r", encoding="utf-8", newline="") as fh:
        srows = list(csv.DictReader(fh))

    result = {
        "declared_methods_run": {
            "ha_deg_gf_excluding_em": ha_stats["deg_gf_excluding_em"],
            "ft_deg_gf_excluding_em": ft_stats["deg_gf_excluding_em"],
            "ha_n_genes": ha_stats["n_genes"],
            "ft_n_genes": ft_stats["n_genes"],
            "ha_max_bh_fdr_diff": ha_stats["max_bh_fdr_diff"],
            "ft_max_bh_fdr_diff": ft_stats["max_bh_fdr_diff"],
            "ha_low_count_violations": ha_stats["low_count_filter_violations"],
            "ft_low_count_violations": ft_stats["low_count_filter_violations"],
            "total_gsm_samples": len(srows),
            "ha": ha_stats,
            "ft": ft_stats,
        }
    }
    print(json.dumps(result))


if __name__ == "__main__":
    main()
