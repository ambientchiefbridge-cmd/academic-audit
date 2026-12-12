#!/usr/bin/env python3
"""Deterministic clean reproduction script for ml-pmc7541447 (PMC7541447)."""
import csv
import json
from pathlib import Path
import numpy as np
from scipy import stats


def _read_csv_rows(path: Path):
    with path.open("r", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return list(r)


def main():
    root = Path(".")
    decl = {}

    # 1. 10-fold CV R2 & MAE (Figure 3D / Figure 3E) + paired t-tests (Par15)
    f3_p = root / "data/fig_3de_10fold_cv.csv"
    if f3_p.is_file():
        rows = _read_csv_rows(f3_p)
        oh_on = np.array([float(r["mlp_onehot_r2_on"]) for r in rows])
        oh_off = np.array([float(r["mlp_onehot_r2_off"]) for r in rows])
        oh_oo = np.array([float(r["mlp_onehot_r2_onoff"]) for r in rows])
        hy_on = np.array([float(r["mlp_hybrid_r2_on"]) for r in rows])
        hy_off = np.array([float(r["mlp_hybrid_r2_off"]) for r in rows])
        hy_oo = np.array([float(r["mlp_hybrid_r2_onoff"]) for r in rows])
        oh_mae_oo = np.array([float(r["mlp_onehot_mae_onoff"]) for r in rows])
        hy_mae_oo = np.array([float(r["mlp_hybrid_mae_onoff"]) for r in rows])

        decl["mlp_onehot_on_r2_mean"] = round(float(oh_on.mean()), 4)
        decl["mlp_onehot_off_r2_mean"] = round(float(oh_off.mean()), 4)
        decl["mlp_onehot_onoff_r2_mean"] = round(float(oh_oo.mean()), 4)
        decl["hybrid_vs_onehot_onoff_delta_r2"] = round(float((hy_oo - oh_oo).mean()), 5)
        decl["hybrid_vs_onehot_onoff_delta_mae"] = round(float((hy_mae_oo - oh_mae_oo).mean()), 5)
        decl["hybrid_vs_onehot_r2_off_paired_p"] = round(float(stats.ttest_rel(hy_off, oh_off).pvalue), 6)
        decl["hybrid_vs_onehot_r2_on_paired_p"] = float(f"{stats.ttest_rel(hy_on, oh_on).pvalue:.4e}")

    # 2. External 168-switch validation ROC AUCs (Figure 3G)
    roc_p = root / "data/fig_3g_external168_roc.csv"
    if roc_p.is_file():
        rows = _read_csv_rows(roc_p)
        for prefix, out_key in [
            ("rat", "ext168_mlp_rational_auroc"),
            ("oh", "ext168_mlp_onehot_auroc"),
            ("hyb", "ext168_mlp_hybrid_auroc"),
        ]:
            fpr = np.array([float(r[f"{prefix}_fpr_pct"]) / 100.0 for r in rows])
            tpr = np.array([float(r[f"{prefix}_tpr_pct"]) / 100.0 for r in rows])
            order = np.argsort(fpr, kind="mergesort")
            auc = float(np.trapezoid(tpr[order], fpr[order]))
            decl[out_key] = round(auc, 4)

    # 3. QC2 origin contingency counts (Figure 2E / GEO GSE149225)
    orig_p = root / "data/fig_2e_origin_counts.csv"
    if orig_p.is_file():
        rows = _read_csv_rows(orig_p)
        by_grp = {"random": 0, "human_tf": 0, "viral": 0}
        for r in rows:
            by_grp[r["group"]] += int(r["count"])
        decl["qc2_total_switches"] = sum(by_grp.values())
        decl["qc2_viral_switches"] = by_grp["viral"]
        decl["qc2_human_tf_switches"] = by_grp["human_tf"]
        decl["qc2_random_switches"] = by_grp["random"]

    # 4. PURExpress CFPS validation (Figure 2D & Figure S5)
    cfps_p = root / "data/fig_2d_s5_cfps.csv"
    if cfps_p.is_file():
        rows = _read_csv_rows(cfps_p)
        low_r = [float(r["fig2d_ratio"]) for r in rows if r["arm"] == "Low"]
        high_r = [float(r["fig2d_ratio"]) for r in rows if r["arm"] == "High"]
        _, p_log = stats.ttest_ind(np.log10(high_r), np.log10(low_r), equal_var=True)
        decl["cfps_log10_ratio_p"] = float(f"{p_log:.4e}")

    # 5. Green et al. 20 fused-trigger correlation (Figure S1B)
    g20_p = root / "data/fig_s1_green20.csv"
    if g20_p.is_file():
        rows = _read_csv_rows(g20_p)
        gx = np.array([float(r["green_on_off"]) for r in rows])
        fy = np.array([float(r["fused_on_log10_gfp"]) for r in rows])
        decl["green20_fused_pearson_r"] = round(float(stats.pearsonr(gx, fy)[0]), 4)

    # 6. VIS4Map vs NUPACK MFE saliency overlap across 500 sequences (Figure 5B)
    f5b_p = root / "data/fig_5b_mfe_overlap.csv"
    if f5b_p.is_file():
        rows = _read_csv_rows(f5b_p)
        matched = np.array([float(r["matched_pct"]) for r in rows])
        unmatched = np.array([float(r["random_pct"]) for r in rows])
        t_5b, _ = stats.ttest_ind(matched, unmatched, equal_var=True)
        decl["vis4map_mfe_matched_mean_pct"] = round(float(matched.mean()), 2)
        decl["vis4map_mfe_random_mean_pct"] = round(float(unmatched.mean()), 2)
        decl["vis4map_mfe_t_stat"] = round(float(t_5b), 2)

    print(json.dumps({"declared_methods_run": decl}))


if __name__ == "__main__":
    main()
