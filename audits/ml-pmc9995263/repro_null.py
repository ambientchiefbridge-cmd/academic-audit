#!/usr/bin/env python3
"""Sandboxed reproduction of null-model and CV-vs-overfit bias metrics (ml-pmc9995263).

License: Apache-2.0
Reads only local SHA-256-verified summary CSVs derived from spisakt/BWAS_comment v1.0.0
(commit aa95574503881b8874d2433e7fdcb118956e547d).
"""
from __future__ import annotations

import csv
import json
from pathlib import Path


def mean_weighted(rows: list[dict[str, str]], col: str) -> float:
    total = 0.0
    weight = 0
    for r in rows:
        w = int(r["n_boot"])
        total += float(r[col]) * w
        weight += w
    return total / weight if weight else 0.0


def main() -> None:
    null_path = Path("bwas_null_summary.csv")
    if not null_path.is_file():
        null_path = Path("data/bwas_null_summary.csv")
    hires_path = Path("bwas_hires_summary.csv")
    if not hires_path.is_file():
        hires_path = Path("data/bwas_hires_summary.csv")

    with null_path.open("r", encoding="utf-8") as fh:
        null_rows = list(csv.DictReader(fh))
    with hires_path.open("r", encoding="utf-8") as fh:
        hires_rows = list(csv.DictReader(fh))

    svr_null = [r for r in null_rows if r["model"] == "PCA_SVR" and r["connectivity"] == "netmats_pearson"]
    ridge_null = [r for r in null_rows if r["model"] == "Ridge" and r["connectivity"] == "netmats_parcor"]

    svr_cog = [
        r for r in hires_rows
        if r["model"] == "PCA_SVR" and r["connectivity"] == "netmats_pearson" and r["target"] == "CogTotalComp_AgeAdj"
    ]
    ridge_cog = [
        r for r in hires_rows
        if r["model"] == "Ridge" and r["connectivity"] == "netmats_parcor" and r["target"] == "CogTotalComp_AgeAdj"
    ]

    svr_null_cv_mean = mean_weighted(svr_null, "mean_null_cv")
    svr_null_ovf_mean = mean_weighted(svr_null, "mean_null_overfit")
    ridge_null_cv_mean = mean_weighted(ridge_null, "mean_null_cv")
    ridge_null_ovf_mean = mean_weighted(ridge_null, "mean_null_overfit")

    svr_cog_cv_bias = mean_weighted(svr_cog, "mean_r_cv") - mean_weighted(svr_cog, "mean_r_rep")
    svr_cog_ovf_bias = mean_weighted(svr_cog, "mean_r_overfit") - mean_weighted(svr_cog, "mean_r_rep")
    ridge_cog_cv_bias = mean_weighted(ridge_cog, "mean_r_cv") - mean_weighted(ridge_cog, "mean_r_rep")
    ridge_cog_ovf_bias = mean_weighted(ridge_cog, "mean_r_overfit") - mean_weighted(ridge_cog, "mean_r_rep")

    out = {
        "declared_methods_run": {
            "svr_null_cv_mean": round(svr_null_cv_mean, 6),
            "svr_null_overfit_mean": round(svr_null_ovf_mean, 6),
            "ridge_null_cv_mean": round(ridge_null_cv_mean, 6),
            "ridge_null_overfit_mean": round(ridge_null_ovf_mean, 6),
            "svr_cog_cv_minus_rep": round(svr_cog_cv_bias, 6),
            "svr_cog_overfit_minus_rep": round(svr_cog_ovf_bias, 6),
            "ridge_cog_cv_minus_rep": round(ridge_cog_cv_bias, 6),
            "ridge_cog_overfit_minus_rep": round(ridge_cog_ovf_bias, 6),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
