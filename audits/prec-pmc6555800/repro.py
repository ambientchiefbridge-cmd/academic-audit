#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic re-execution witness for PMC6555800 (Yuan et al., Nat Commun 2019)."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Iterable

import numpy as np
from scipy import stats


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def _sig_key(val: float) -> str:
    """Canonical 7-significant-digit string matching MOESM4 Excel double storage."""
    return f"{float(val):.6g}"


def _read_dict_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _oneway_lsd_p(groups: list[list[float]], i: int, j: int) -> tuple[float, float, float]:
    """Return (F_stat, p_anova, p_lsd) for equal-variance one-way ANOVA + Fisher LSD."""
    f_stat, p_anova = stats.f_oneway(*groups)
    k = len(groups)
    df_w = sum(len(g) for g in groups) - k
    ms_w = sum(sum((x - float(np.mean(g))) ** 2 for x in g) for g in groups) / df_w
    se = math.sqrt(ms_w * (1.0 / len(groups[i]) + 1.0 / len(groups[j])))
    t_lsd = abs(float(np.mean(groups[i])) - float(np.mean(groups[j]))) / se
    p_lsd = float(2.0 * stats.t.sf(t_lsd, df_w))
    return float(f_stat), float(p_anova), p_lsd


def _load_qpcr_cols(filename: str) -> dict[str, list[float]]:
    rows = _read_dict_rows(DATA / filename)
    cols = [c for c in rows[0].keys() if c != "replicate"]
    return {c: [float(r[c]) for r in rows] for c in cols}


def main() -> None:
    # 1. Reconstruct 166-patient baseline cohort mean/SD age & sex ratio (Table 1 + ST1 + ST2)
    cohort_rows = _read_dict_rows(DATA / "cohort_166_patients.csv")
    ages = [int(r["age"]) for r in cohort_rows]
    sexes = [r["sex"].strip() for r in cohort_rows]
    sle_mean_age = float(np.mean(ages))
    sle_sd_age = float(np.std(ages, ddof=1))
    female_n = sum(1 for s in sexes if s == "F")
    male_n = sum(1 for s in sexes if s == "M")

    # 2. Load Fig 2a (PBMC qPCR) and Fig 5a/b/c/e/h (UC-MSC qPCR) from MOESM4 CSV extracts
    r2a = _read_dict_rows(DATA / "fig2a_flt3l_mrna.csv")
    fig2a_hc = [float(r["relative_flt3l"]) for r in r2a if r["group"] == "HC"]
    fig2a_sle = [float(r["relative_flt3l"]) for r in r2a if r["group"] == "SLE"]
    fig2a_keys = {_sig_key(v) for v in (fig2a_hc + fig2a_sle)}

    f5a = _load_qpcr_cols("fig5a_flt3l_mrna.csv")
    f5b = _load_qpcr_cols("fig5b_flt3l_mrna.csv")
    f5c = _load_qpcr_cols("fig5c_flt3l_mrna.csv")
    f5e = _load_qpcr_cols("fig5e_flt3l_mrna.csv")
    f5h = _load_qpcr_cols("fig5h_flt3l_mrna.csv")

    # Fig 5e cross-panel leakage check against Fig 2a (independent cohort: IDs 81-87 vs 26-37)
    f5e_all = f5e["MSCs + SLE PBMCs"] + f5e["MSCs + SLE PBMCs + anti IFN-γ"]
    f5e_leaked = sum(1 for v in f5e_all if _sig_key(v) in fig2a_keys)
    f5e_unique_total = len(f5e_all) - f5e_leaked
    f5e_unique_per_arm = f5e_unique_total / 2.0

    # Fig 5h AG490 inhibitor arms cross-panel leakage check against Fig 5b and Fig 5c
    # Exclude only untreated MSCs baseline if legitimate shared control, though Fig 5h even uses Patients 89-95
    f5bc_treatment_keys = {
        _sig_key(v)
        for v in (
            f5b["MSCs + SLE PBMCs"]
            + f5b["MSCs + HC PBMCs"]
            + f5c["MSCs + SLE serum"]
            + f5c["MSCs + HC serum"]
        )
    }
    f5h_ifng_ag490 = f5h["MSCs + IFN-γ + AG490"]
    f5h_sle_ag490 = f5h["MSCs + SLE PBMCs + AG490"]
    f5h_ifng_leaked = sum(1 for v in f5h_ifng_ag490 if _sig_key(v) in f5bc_treatment_keys)
    f5h_sle_leaked = sum(1 for v in f5h_sle_ag490 if _sig_key(v) in f5bc_treatment_keys)
    f5h_ag490_unique_per_arm = ((len(f5h_ifng_ag490) - f5h_ifng_leaked) + (len(f5h_sle_ag490) - f5h_sle_leaked)) / 2.0

    # Fig 5c internal overlap with Fig 5a/b untreated MSCs baseline and Fig 5b co-cultures
    f5a_ctrl_keys = {_sig_key(v) for v in f5a["MSCs"]}
    f5c_hc_serum_ctrl_dups = sum(1 for v in f5c["MSCs + HC serum"] if _sig_key(v) in f5a_ctrl_keys)

    # 3. Statistical checks on Fig 5e, Fig 5b, Fig 5h, Fig 3u
    t5e_ind, p5e_ind = stats.ttest_ind(f5e["MSCs + SLE PBMCs"], f5e["MSCs + SLE PBMCs + anti IFN-γ"])
    t5e_pair, p5e_pair = stats.ttest_rel(f5e["MSCs + SLE PBMCs"], f5e["MSCs + SLE PBMCs + anti IFN-γ"])

    f5b_groups = [f5b["MSCs"], f5b["MSCs + SLE PBMCs"], f5b["MSCs + HC PBMCs"]]
    f5b_stat, p5b_anova, p5b_lsd = _oneway_lsd_p(f5b_groups, 0, 1)
    p5b_tukey = float(stats.tukey_hsd(*f5b_groups).pvalue[0, 1])
    _, p5b_t_ind = stats.ttest_ind(f5b_groups[0], f5b_groups[1])

    r3u = [r for r in _read_dict_rows(DATA / "fig3u_costim_mfi.csv") if r["marker"] == "CD86"]
    cd86_groups = [
        [float(r["SLE_PBMCs_No_act"]) for r in r3u],
        [float(r["SLE_PBMCs_LPS"]) for r in r3u],
        [float(r["SLE_PBMCs_MSCs_LPS"]) for r in r3u],
    ]
    f3u_stat, p3u_anova, p3u_cd86_lsd_noact_msc = _oneway_lsd_p(cd86_groups, 0, 2)

    payload = {
        "declared_methods_run": {
            "sle_cohort_n": len(cohort_rows),
            "sle_cohort_mean_age": round(sle_mean_age, 6),
            "sle_cohort_sd_age": round(sle_sd_age, 6),
            "sle_female_count": female_n,
            "sle_male_count": male_n,
            "independent_replicates_per_arm": round(f5e_unique_per_arm, 4),
            "fig5e_leaked_from_fig2a": f5e_leaked,
            "fig5h_ag490_unique_per_arm": round(f5h_ag490_unique_per_arm, 4),
            "fig5h_ifng_ag490_leaked_from_5c": f5h_ifng_leaked,
            "fig5h_sle_pbmc_ag490_leaked_from_5b": f5h_sle_leaked,
            "fig5c_hc_serum_matching_untreated_msc": f5c_hc_serum_ctrl_dups,
            "fig5b_anova_f": round(f5b_stat, 6),
            "fig5b_anova_p": round(p5b_anova, 6),
            "fig5b_tukey_p": round(p5b_tukey, 6),
            "fig5b_t_ind_p": round(float(p5b_t_ind), 6),
            "fig3u_cd86_anova_f": round(f3u_stat, 6),
            "fig3u_cd86_lsd_noact_vs_msc_p": round(p3u_cd86_lsd_noact_msc, 6),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "data_leakage",
            "independent_replicates_per_arm": float(len(f5e["MSCs + SLE PBMCs"])),
            "fig5h_ag490_unique_per_arm": float(len(f5h_ifng_ag490)),
            "fig5e_t_ind_p": round(float(p5e_ind), 6),
            "fig5e_t_pair_p": round(float(p5e_pair), 6),
            "fig5b_unprotected_lsd_p": round(p5b_lsd, 6),
            "fig5e_col1_mean_ddct": round(float(np.mean([-math.log2(v) for v in f5e["MSCs + SLE PBMCs"]])), 6),
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
