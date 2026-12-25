#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic offline verification of Piray et al. (2019, PMC6581260) archived .mat summaries.

Reproduces published summary metrics from payampiray/piray_etal_2019_ploscb
(commit cb65338bd3fe39c9dc6b32c58f03d2f01063d131) and quantifies exact floating-point
simulation duplication produced by rng('shuffle') calls inside sim_sim_H.m (line 4).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io
import scipy.stats as stats


def _analyze_sim_mat(path: Path) -> dict[str, Any]:
    mat = scipy.io.loadmat(path, squeeze_me=True, struct_as_record=False)
    sim = mat["sim"]
    lap = mat["lap"]
    hier = mat["hier"]
    hbi = mat["hbi"]

    xmsim = np.asarray(sim.xmsim, dtype=float)
    sesim = np.asarray(sim.sesim, dtype=float)
    dfsim = np.asarray(sim.dfsim, dtype=float)
    xmlap = np.asarray(lap.xmlap, dtype=float)
    selap = np.asarray(lap.selap, dtype=float)
    xmhier = np.asarray(hier.xmhier, dtype=float)
    sehier = np.asarray(hier.sehier, dtype=float)
    fhier = np.asarray(hier.Fhier, dtype=float)
    ahbi = np.asarray(hbi.ahbi, dtype=float)
    sehbi = np.asarray(hbi.sehbi, dtype=float)
    nbar = np.asarray(hbi.Nbar, dtype=float)
    bor = np.asarray(hbi.bor, dtype=float)

    n_total = int(len(xmsim))
    full_matrix = np.column_stack(
        [xmsim, sesim, xmlap, selap, xmhier, sehier, fhier, ahbi, sehbi, nbar, bor]
    )
    sim_pairs = np.column_stack([xmsim, sesim])
    _, first_idx, sim_counts = np.unique(sim_pairs, axis=0, return_index=True, return_counts=True)
    first_idx = np.sort(first_idx)
    uniq_full_count = int(len(np.unique(full_matrix, axis=0)))
    n_unique = int(len(first_idx))
    n_dups = n_total - n_unique

    # Two-sided t-test p-values at alpha = 0.05 (matching sim_stat_H3.m lines 29-42)
    psim_2s = 2.0 * stats.t.cdf(-np.abs(xmsim / sesim), dfsim)
    phbi_2s = 2.0 * stats.t.cdf(-np.abs(ahbi / sehbi), nbar + 1.0)

    # One-sided CDF p-values used in uniformity plots (sim_stat_H2.m & sim_stat_H3.m)
    psim_1s = stats.t.cdf(xmsim / sesim, dfsim)
    phbi_1s = stats.t.cdf(ahbi / sehbi, nbar + 1.0)

    def _rate_block(mask: np.ndarray) -> dict[str, Any]:
        m = int(len(mask))
        k_sim = int(np.sum(psim_2s[mask] < 0.05))
        k_hbi = int(np.sum(phbi_2s[mask] < 0.05))
        ci_sim = stats.binomtest(k_sim, m).proportion_ci(confidence_level=0.95)
        ci_hbi = stats.binomtest(k_hbi, m).proportion_ci(confidence_level=0.95)
        ks_sim = stats.kstest(psim_1s[mask], "uniform")
        ks_hbi = stats.kstest(phbi_1s[mask], "uniform")
        return {
            "n": m,
            "bench_k": k_sim,
            "bench_fpr": round(k_sim / m, 6),
            "bench_ci95": [round(float(ci_sim.low), 6), round(float(ci_sim.high), 6)],
            "hbi_k": k_hbi,
            "hbi_fpr": round(k_hbi / m, 6),
            "hbi_ci95": [round(float(ci_hbi.low), 6), round(float(ci_hbi.high), 6)],
            "hbi_minus_bench": round((k_hbi - k_sim) / m, 6),
            "ks_sim_d": round(float(ks_sim.statistic), 6),
            "ks_sim_p": float(ks_sim.pvalue),
            "ks_hbi_d": round(float(ks_hbi.statistic), 6),
            "ks_hbi_p": float(ks_hbi.pvalue),
        }

    # Check 50-worker stride waves (2 halves of 1000 rows = 20 waves x 50 jobs each)
    unique_half1_streams = None
    unique_half2_streams = None
    if n_total == 2000:
        w = xmsim.reshape(40, 50)
        unique_half1_streams = int(len({tuple(w[:20, j]) for j in range(50)}))
        unique_half2_streams = int(len({tuple(w[20:, j]) for j in range(50)}))

    return {
        "file": path.name,
        "n_total": n_total,
        "n_unique_sim_pairs": n_unique,
        "n_unique_full_11col": uniq_full_count,
        "n_duplicate_rows": n_dups,
        "duplicate_fraction": round(n_dups / n_total, 6),
        "max_multiplicity": int(sim_counts.max()),
        "half1_unique_streams_of_50": unique_half1_streams,
        "half2_unique_streams_of_50": unique_half2_streams,
        "all_rows": _rate_block(np.arange(n_total)),
        "unique_rows": _rate_block(first_idx),
    }


def main() -> None:
    data_dir = Path("data")
    if not data_dir.is_dir():
        data_dir = Path(".")

    h3_20 = _analyze_sim_mat(data_dir / "sim_H3_brl20_skew_neg050.mat")
    h3_50 = _analyze_sim_mat(data_dir / "sim_H3_brl50_skew_neg050.mat")
    h2_s1 = _analyze_sim_mat(data_dir / "sim_H2_brl_null.mat")
    h2_s2 = _analyze_sim_mat(data_dir / "sim_H2_brl2_null.mat")

    emp1 = scipy.io.loadmat(data_dir / "emp_1_sum.mat", squeeze_me=True, struct_as_record=False)
    emp2 = scipy.io.loadmat(data_dir / "emp_2_sum.mat", squeeze_me=True, struct_as_record=False)
    emp1_p = float(emp1["p"])
    emp2_p = float(emp2["p"])

    out = {
        "declared_methods_run": {
            "description": (
                "Counts strictly unique simulated datasets and computes FPRs on "
                "independent Monte Carlo draws alongside unmodified empirical summary p-values."
            ),
            "fig12_n20_unique_sim_count": h3_20["n_unique_sim_pairs"],
            "fig12_n50_unique_sim_count": h3_50["n_unique_sim_pairs"],
            "fig11_s1_unique_sim_count": h2_s1["n_unique_sim_pairs"],
            "fig11_s2_unique_sim_count": h2_s2["n_unique_sim_pairs"],
            "fig12_n20_raw_benchmark_fpr": h3_20["all_rows"]["bench_fpr"],
            "fig12_n20_raw_hbi_fpr": h3_20["all_rows"]["hbi_fpr"],
            "fig12_n50_raw_benchmark_fpr": h3_50["all_rows"]["bench_fpr"],
            "fig12_n50_raw_hbi_fpr": h3_50["all_rows"]["hbi_fpr"],
            "fig12_n20_unique_benchmark_fpr": h3_20["unique_rows"]["bench_fpr"],
            "fig12_n20_unique_hbi_fpr": h3_20["unique_rows"]["hbi_fpr"],
            "fig12_n50_unique_benchmark_fpr": h3_50["unique_rows"]["bench_fpr"],
            "fig12_n50_unique_hbi_fpr": h3_50["unique_rows"]["hbi_fpr"],
            "emp1_wilcoxon_p": round(emp1_p, 6),
            "emp2_perm_p_clamped": round(emp2_p, 6),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "description": (
                "Retains exact duplicate rows generated when parallel cluster jobs "
                "invoke rng('shuffle') in sim_sim_H.m line 4 within the same wall-clock second."
            ),
            "fig12_n20_unique_sim_count": h3_20["n_total"],
            "fig12_n50_unique_sim_count": h3_50["n_total"],
            "fig11_s1_unique_sim_count": h2_s1["n_total"],
            "fig11_s2_unique_sim_count": h2_s2["n_total"],
            "fig12_n20_benchmark_fpr_all_rows": h3_20["all_rows"]["bench_fpr"],
            "fig12_n20_hbi_fpr_all_rows": h3_20["all_rows"]["hbi_fpr"],
        },
        "diagnostics": {
            "fig12_n20": h3_20,
            "fig12_n50": h3_50,
            "fig11_s1": h2_s1,
            "fig11_s2": h2_s2,
            "emp1_pxp": [float(x) for x in np.asarray(emp1["pxp"]).ravel()],
            "emp1_nbar": [float(x) for x in np.asarray(emp1["Nbar"]).ravel()],
            "emp2_pd_pxp": [float(x) for x in np.asarray(emp2["pxp"][0]).ravel()],
            "emp2_pd_nbar": [float(x) for x in np.asarray(emp2["Nbar"][0]).ravel()],
            "emp2_ctrl_pxp": [float(x) for x in np.asarray(emp2["pxp"][1]).ravel()],
            "emp2_ctrl_nbar": [float(x) for x in np.asarray(emp2["Nbar"][1]).ravel()],
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
