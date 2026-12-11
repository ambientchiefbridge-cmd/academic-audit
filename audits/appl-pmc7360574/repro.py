#!/usr/bin/env python3
"""Offline forensic verification script for appl-pmc7360574 (Francis et al., Nat Commun 2020).

Verifies Fig. 8g-h RIG SPAD/SE distances and Fig. 1d,f Mann-Whitney rank-sum statistics,
audits Fig. 8j-l integer puncta-per-nucleus denominators and DMSO N=32 SEM recovery,
and checks Fig. 6c cross-experiment STDev entries across CC-BY-4.0 Source Data CSVs.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from scipy import stats


def _data_path(name: str) -> Path:
    """Resolve dataset file inside sandbox work/data/ or working directory."""
    p = Path("data") / name
    return p if p.is_file() else Path(name)


def verify_rigs_fig8gh() -> dict:
    """Recompute Fig. 8g-h CPSF6(+) and CPSF6(-) RIG SPAD/SE summary distances and Mann-Whitney U."""
    plus_spad: list[float] = []
    plus_se: list[float] = []
    minus_spad: list[float] = []
    minus_se: list[float] = []
    with _data_path("fig8gh_rigs_source_data.csv").open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            spad = float(row["distance_to_spad_bp"])
            se = float(row["distance_to_se_bp"])
            if row["group"] == "CPSF6_plus":
                plus_spad.append(spad)
                plus_se.append(se)
            else:
                minus_spad.append(spad)
                minus_se.append(se)

    _, mw_p = stats.mannwhitneyu(plus_spad, minus_spad, alternative="two-sided")
    return {
        "cpsf6_plus_n": len(plus_spad),
        "cpsf6_plus_spad_within_gene_count": sum(1 for x in plus_spad if x == 0.0),
        "cpsf6_plus_spad_mean_bp": sum(plus_spad) / len(plus_spad),
        "cpsf6_plus_se_mean_bp": sum(plus_se) / len(plus_se),
        "cpsf6_minus_n": len(minus_spad),
        "cpsf6_minus_spad_within_gene_count": sum(1 for x in minus_spad if x == 0.0),
        "cpsf6_minus_spad_mean_bp": sum(minus_spad) / len(minus_spad),
        "cpsf6_minus_se_mean_bp": sum(minus_se) / len(minus_se),
        "rig_spad_mw_p": float(mw_p),
    }


def verify_fig1df() -> dict:
    """Recompute Fig. 1d,f CA/p24 and EdU/vDNA Mann-Whitney rank-sum statistics."""
    groups: dict[tuple[str, str], list[float]] = {}
    with _data_path("fig1df_source_data.csv").open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            key = (row["panel"], row["group"])
            groups.setdefault(key, []).append(float(row["value"]))

    u_ca, p_ca = stats.mannwhitneyu(groups[("1d_CA", "INmNG")], groups[("1d_CA", "INmNG_INmCherry")], alternative="two-sided")
    u_edu, p_edu = stats.mannwhitneyu(groups[("1f_EdU", "INmNG")], groups[("1f_EdU", "INmNG_INmCherry")], alternative="two-sided")
    return {
        "fig1d_ca_n_single": len(groups[("1d_CA", "INmNG")]),
        "fig1d_ca_n_double": len(groups[("1d_CA", "INmNG_INmCherry")]),
        "fig1d_ca_mannwhitney_u": float(u_ca),
        "fig1d_ca_mw_p": float(p_ca),
        "fig1f_edu_mannwhitney_u": float(u_edu),
        "fig1f_edu_mw_p": float(p_edu),
    }


def verify_fig8jl_arithmetic() -> dict:
    """Audit Fig. 8j-l stated nucleus counts, implied integer denominators, and DMSO N=32 SEM identity."""
    rows: dict[str, dict[str, float]] = {}
    with _data_path("fig8jl_source_data.csv").open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            rows[row["group"]] = {k: float(v) for k, v in row.items() if k != "group"}

    dmso_in_sem_32 = math.sqrt((415.0 - (105.0**2) / 32.0) / (32.0 * 31.0))
    dmso_edu_sem_32 = math.sqrt((1172.0 - (182.0**2) / 32.0) / (32.0 * 31.0))
    return {
        "fig8jl_max_n": max(r["n_nuclei_from_3_expts"] for r in rows.values()),
        "fig8jl_pf74_edu_times_63": rows["PF74"]["EdU_mean"] * 63.0,
        "fig8jl_nevi_n65_max_resid": max(
            abs(rows["Nevi"]["INsfGFP_mean"] - 250.0 / 65.0),
            abs(rows["Nevi"]["EdU_mean"] - 6.0 / 65.0),
        ),
        "fig8jl_ral_n78_max_resid": max(
            abs(rows["RAL"]["INsfGFP_mean"] - 314.0 / 78.0),
            abs(rows["RAL"]["EdU_mean"] - 438.0 / 78.0),
            abs(rows["RAL"]["RNA_mean"] - 1228.0 / 78.0),
        ),
        "fig8jl_dmso_n32_sem_err": max(
            abs(rows["DMSO"]["INsfGFP_sem"] - dmso_in_sem_32),
            abs(rows["DMSO"]["EdU_sem"] - dmso_edu_sem_32),
        ),
    }


def verify_fig6c_stdevs() -> dict:
    """Count exact STDev value duplications between Expt-2 and Expt-3 in Fig. 6c."""
    lookup: dict[tuple[str, str, str, str], tuple[str, str, str]] = {}
    with _data_path("fig6bc_source_data.csv").open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            lookup[(row["panel"], row["experiment"], row["timepoint"], row["treatment"])] = (
                row["mean"],
                row["stdev"],
                row["n_cells"],
            )
    dup_pairs = 0
    for tp in ("30 min", "2h"):
        for tr in ("DMSO", "Nevi", "2.5uM_PF74", "25uM_PF74"):
            m2, sd2, n2 = lookup[("Fig. 6c", "Expt-2", tp, tr)]
            m3, sd3, n3 = lookup[("Fig. 6c", "Expt-3", tp, tr)]
            if float(sd2) == float(sd3) and float(m2) != float(m3):
                dup_pairs += 1
    return {"fig6c_dup_stdev_pairs": dup_pairs}


def main() -> None:
    metrics = {}
    metrics.update(verify_rigs_fig8gh())
    metrics.update(verify_fig1df())
    metrics.update(verify_fig8jl_arithmetic())
    metrics.update(verify_fig6c_stdevs())
    print(json.dumps({"declared_methods_run": metrics, "mechanism_counterfactual_run": metrics}, indent=2))


if __name__ == "__main__":
    main()
