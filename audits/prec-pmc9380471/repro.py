#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic offline verification of Replogle et al. (2022) Perturb-seq CC0/CC-BY deposits."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import numpy as np


def _pair_corr(a: np.ndarray, b: np.ndarray) -> float:
    mask = (~np.isnan(a)) & (~np.isnan(b))
    return float(np.corrcoef(a[mask], b[mask])[0, 1])


def main() -> None:
    # 1. Verify raw scRNA-seq GEM-group lane counts (KD8=273, KD6=48, RD7=56)
    manifest_counts = {}
    for key, fname in [
        ("kd8_gem_groups", "data/KD8_raw_files.csv"),
        ("kd6_gem_groups", "data/KD6_raw_files.csv"),
        ("rd7_gem_groups", "data/RD7_raw_files.csv"),
    ]:
        with Path(fname).open("r", encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        manifest_counts[key] = len({r["gemgroup"] for r in rows})

    # 2. Verify strong-perturbation thresholds across all 1,973 perturbations
    with Path("data/annotated_embedding_coordinates.csv").open("r", encoding="utf-8", newline="") as fh:
        emb_rows = list(csv.DictReader(fh))

    n_perts = len(emb_rows)
    pairwise_links = n_perts * (n_perts - 1) // 2
    num_cells = [int(float(r["num_cells"])) for r in emb_rows]
    ad_degs = [int(float(r["anderson-darling de genes"])) for r in emb_rows]
    kd_pcts = [100.0 * (1.0 - float(r["fold_expr"])) for r in emb_rows if r["fold_expr"] != ""]

    # 3. Verify perturbation (64) and gene expression (38) cluster counts
    with Path("data/cluster_assignments.csv").open("r", encoding="utf-8", newline="") as fh:
        cl_rows = list(csv.DictReader(fh))

    pert_clusters = {r["cluster_id"] for r in cl_rows if r["kind"] == "perturbation" and r["cluster_id"] not in ("", "-1", "-1.0")}
    gene_clusters = {r["cluster_id"] for r in cl_rows if r["kind"] == "gene" and r["cluster_id"] not in ("", "-1", "-1.0")}

    # 4. Verify 2,319 HVGs and Integrator / C7orf26 co-clustering & correlation modules
    with Path("data/integrator_hvgs_slice.csv").open("r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        header = next(reader)
        cl_row = next(reader)
        _ = next(reader)
        hvg_rows = list(reader)

    col_genes = [c.split("_")[1] if "_" in c else c for c in header[2:]]
    col_clusters = cl_row[2:]
    hvg_mat = np.array([[float(x) if x != "" else np.nan for x in r[2:]] for r in hvg_rows], dtype=float)
    by_gene = {g: hvg_mat[:, i] for i, g in enumerate(col_genes)}
    ints_cluster_map = {g: col_clusters[i] for i, g in enumerate(col_genes)}

    ints10_13_14_corrs = {g: round(_pair_corr(by_gene["C7orf26"], by_gene[g]), 4) for g in ["INTS10", "INTS13", "INTS14"]}
    cleavage_corrs = {g: round(_pair_corr(by_gene["C7orf26"], by_gene[g]), 4) for g in ["INTS3", "INTS4", "INTS9", "INTS11"]}
    backbone_corrs = {g: round(_pair_corr(by_gene["C7orf26"], by_gene[g]), 4) for g in ["INTS1", "INTS2", "INTS5", "INTS7", "INTS8"]}

    delta = max(
        abs(manifest_counts["kd8_gem_groups"] - 273),
        abs(manifest_counts["kd6_gem_groups"] - 48),
        abs(manifest_counts["rd7_gem_groups"] - 56),
        abs(n_perts - 1973),
        abs(pairwise_links - 1945378),
        abs(len(pert_clusters) - 64),
        abs(len(gene_clusters) - 38),
        abs(len(hvg_rows) - 2319),
    )

    out = {
        "declared_methods_run": {
            "max_exact_stat_delta": float(delta),
            "gem_groups": manifest_counts,
            "n_strong_perturbations": n_perts,
            "pairwise_perturbation_links": pairwise_links,
            "min_num_cells": min(num_cells),
            "median_num_cells": float(np.median(num_cells)),
            "min_ad_degs": min(ad_degs),
            "median_ad_degs": float(np.median(ad_degs)),
            "measured_kd_count": len(kd_pcts),
            "min_kd_pct": round(min(kd_pcts), 2),
            "median_kd_pct": round(float(np.median(kd_pcts)), 2),
            "n_perturbation_clusters": len(pert_clusters),
            "n_gene_expression_clusters": len(gene_clusters),
            "n_hvgs": len(hvg_rows),
            "integrator_cluster_ids": ints_cluster_map,
            "c7orf26_vs_ints10_13_14_corrs": ints10_13_14_corrs,
            "c7orf26_vs_ints10_13_14_mean_r": round(float(np.mean(list(ints10_13_14_corrs.values()))), 4),
            "c7orf26_vs_cleavage_mean_r": round(float(np.mean(list(cleavage_corrs.values()))), 4),
            "c7orf26_vs_backbone_mean_r": round(float(np.mean(list(backbone_corrs.values()))), 4),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
