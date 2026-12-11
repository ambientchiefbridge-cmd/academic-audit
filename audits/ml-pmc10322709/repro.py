#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic offline verification of MOESM3 Table S8, S9, S13, S14, and S15."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import numpy as np
from scipy import stats


def main() -> None:
    # 1. Table_S8 PERMANOVA identity checks
    with Path("data/Table_S8_permanova.csv").open("r", encoding="utf-8", newline="") as fh:
        rows_s8 = list(csv.DictReader(fh))

    max_ms_err = 0.0
    resid_by_group: dict[str, list[float]] = {}
    tot_ss_by_group: dict[str, list[float]] = {}
    for row in rows_s8:
        ctype = row["Cohort type"]
        df = float(row["Df"])
        ss = float(row["SumsOfSqs"])
        ms = float(row["MeanSqs"])
        fmod = float(row["F.Model"])
        r2 = float(row["R2"])
        max_ms_err = max(max_ms_err, abs((ss / df) - ms))
        resid_by_group.setdefault(ctype, []).append(ms / fmod)
        tot_ss_by_group.setdefault(ctype, []).append(ss / r2)

    max_resid_spread = max(max(vals) - min(vals) for vals in resid_by_group.values())
    max_totss_spread = max(max(vals) - min(vals) for vals in tot_ss_by_group.values())

    # 2. Table_S9 cytokine-microbe global correlations
    with Path("data/Table_S9_cytokines.csv").open("r", encoding="utf-8", newline="") as fh:
        rows_s9 = list(csv.DictReader(fh))
    tgfb = np.array([float(r["TGFb"]) for r in rows_s9], dtype=float)
    il6 = np.array([float(r["IL6"]) for r in rows_s9], dtype=float)
    lfc_mean = np.array([float(r["mean"]) for r in rows_s9], dtype=float)
    r_tgfb, p_tgfb = stats.pearsonr(tgfb, lfc_mean)
    r_il6, p_il6 = stats.pearsonr(il6, lfc_mean)

    # 3. Table_S15 dietary t-tests (df=46 -> n=48) and MMvec PC3 SVD ordination
    with Path("data/Table_S15_diet_mmvec.csv").open("r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        header_s15 = next(reader)
        rows_s15 = list(reader)

    tvals = np.array([float(r[1]) for r in rows_s15], dtype=float)
    pvals = np.array([float(r[2]) for r in rows_s15], dtype=float)
    mat_s15 = np.array([[float(x) for x in r[3:]] for r in rows_s15], dtype=float)

    recomp_p_df46 = 2.0 * stats.t.sf(np.abs(tvals), df=46)
    max_diet_p_err = float(np.max(np.abs(recomp_p_df46 - pvals)))

    u, _, _ = np.linalg.svd(mat_s15 - mat_s15.mean(axis=0), full_matrices=False)
    r_pc3, p_pc3 = stats.pearsonr(u[:, 2], tvals)

    # 4. Table_S13 and Table_S14 structural counts (published supplement inventory)
    with Path("data/Table_S13_gbm_published.csv").open("r", encoding="utf-8", newline="") as fh:
        rows_s13 = list(csv.DictReader(fh))
    s13_unique_kos = sorted({r["KO"] for r in rows_s13 if r.get("KO")})

    with Path("data/Table_S14_pathway_pairs.csv").open("r", encoding="utf-8", newline="") as fh:
        rows_s14 = list(csv.DictReader(fh))
    s14_unique_human = len({r["Human pathways"] for r in rows_s14 if r.get("Human pathways")})
    s14_unique_microbial = len({r["Microbial pathways"] for r in rows_s14 if r.get("Microbial pathways")})

    max_exact_stat_delta = float(max(max_ms_err, max_resid_spread, max_diet_p_err))

    out = {
        "declared_methods_run": {
            "max_exact_stat_delta": round(max_exact_stat_delta, 10),
            "table_s8_max_ms_err": float(max_ms_err),
            "table_s8_max_resid_ms_spread": float(max_resid_spread),
            "table_s8_max_total_ss_spread": float(max_totss_spread),
            "table_s8_age_sex_resid_ms": round(float(np.mean(resid_by_group["Age-sex matched"])), 9),
            "table_s8_sibling_resid_ms": round(float(np.mean(resid_by_group["Sibling matched"])), 9),
            "table_s9_n": len(rows_s9),
            "table_s9_r_tgfb": round(float(r_tgfb), 8),
            "table_s9_p_tgfb": float(p_tgfb),
            "table_s9_r_il6": round(float(r_il6), 8),
            "table_s9_p_il6": float(p_il6),
            "table_s15_n_compounds": len(rows_s15),
            "table_s15_n_microbes": len(header_s15) - 3,
            "table_s15_max_df46_p_err": float(max_diet_p_err),
            "table_s15_abs_r_pc3_diet": round(abs(float(r_pc3)), 8),
            "table_s15_p_pc3_diet": float(p_pc3),
            "table_s13_rows": len(rows_s13),
            "table_s13_unique_kos": s13_unique_kos,
            "table_s14_rows": len(rows_s14),
            "table_s14_unique_human_pathways": s14_unique_human,
            "table_s14_unique_microbial_pathways": s14_unique_microbial,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
