#!/usr/bin/env python3
"""Sandboxed reproduction of BWAS power, Prep, and publication-bias thresholds (ml-pmc9995263).

License: Apache-2.0
Reads only local SHA-256-verified summary CSVs derived from spisakt/BWAS_comment v1.0.0
(commit aa95574503881b8874d2433e7fdcb118956e547d).
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

TARGETS = [
    "age",
    "CogTotalComp_AgeAdj",
    "PMAT24_A_CR",
    "Flanker_AgeAdj",
    "CardSort_AgeAdj",
    "PicSeq_AgeAdj",
]


def first_n_at_least(rows: list[dict[str, str]], key: str, threshold: float) -> int | None:
    for r in sorted(rows, key=lambda x: int(x["n"])):
        val = r[key]
        if val != "" and float(val) >= threshold:
            return int(r["n"])
    return None


def first_n_rel_inf_under(rows: list[dict[str, str]], upper: float) -> int | None:
    for r in sorted(rows, key=lambda x: int(x["n"])):
        val = r["rel_inf_disc"]
        if val != "":
            fv = float(val)
            if 0.0 < fv < upper:
                return int(r["n"])
    return None


def main() -> None:
    hires_path = Path("bwas_hires_summary.csv")
    if not hires_path.is_file():
        hires_path = Path("data/bwas_hires_summary.csv")
    with hires_path.open("r", encoding="utf-8") as fh:
        all_rows = list(csv.DictReader(fh))

    summary: dict[str, dict[str, dict[str, int | None]]] = {}
    for model, feat in [("PCA_SVR", "netmats_pearson"), ("Ridge", "netmats_parcor")]:
        key = f"{model}_{feat}"
        summary[key] = {}
        for target in TARGETS:
            sub = [r for r in all_rows if r["model"] == model and r["connectivity"] == feat and r["target"] == target]
            summary[key][target] = {
                "n_pow80_thr": first_n_at_least(sub, "power_pct", 80.0),
                "n_pow80_p_cv": first_n_at_least(sub, "power_p_cv_pct", 80.0),
                "n_prep80": first_n_at_least(sub, "prep_pct", 80.0),
                "n_inf_lt_10pct": first_n_rel_inf_under(sub, 0.10),
            }

    svr = summary["PCA_SVR_netmats_pearson"]
    ridge = summary["Ridge_netmats_parcor"]

    svr_pow_lt_500 = sum(1 for v in svr.values() if v["n_pow80_thr"] is not None and v["n_pow80_thr"] < 500)
    svr_prep_lt_500 = sum(1 for v in svr.values() if v["n_prep80"] is not None and v["n_prep80"] < 500)
    svr_inf_lt_500 = sum(1 for v in svr.values() if v["n_inf_lt_10pct"] is not None and v["n_inf_lt_10pct"] < 500)
    ridge_pow_lt_500 = sum(1 for v in ridge.values() if v["n_pow80_thr"] is not None and v["n_pow80_thr"] < 500)
    ridge_prep_lt_500 = sum(1 for v in ridge.values() if v["n_prep80"] is not None and v["n_prep80"] < 500)
    ridge_inf_lt_500 = sum(1 for v in ridge.values() if v["n_inf_lt_10pct"] is not None and v["n_inf_lt_10pct"] < 500)

    out = {
        "declared_methods_run": {
            "ridge_pow80_under_500_count": ridge_pow_lt_500,
            "ridge_prep80_under_500_count": ridge_prep_lt_500,
            "ridge_inf_lt10_under_500_count": ridge_inf_lt_500,
            "svr_pow80_under_500_count": svr_pow_lt_500,
            "svr_prep80_under_500_count": svr_prep_lt_500,
            "svr_inf_lt10_under_500_count": svr_inf_lt_500,
            "flanker_ridge_prep80_n": ridge["Flanker_AgeAdj"]["n_prep80"],
            "flanker_ridge_pow80_n": ridge["Flanker_AgeAdj"]["n_pow80_thr"],
            "cog_ridge_pow80_p_cv_n": ridge["CogTotalComp_AgeAdj"]["n_pow80_p_cv"],
            "cog_ridge_prep80_n": ridge["CogTotalComp_AgeAdj"]["n_prep80"],
            "per_target": summary,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
