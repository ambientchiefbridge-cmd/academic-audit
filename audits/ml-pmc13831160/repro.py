#!/usr/bin/env python3
"""Offline deterministic verification script for ml-pmc13831160 (PMC13831160).

Checks published arithmetic, main-text vs. DataSheet1.pdf discrepancies,
Figure 2/5/6 averages, Table 1 completeness, Table S2 sensitivity, and
summary statistics extracted from ErfanMowlaei/ssSTICI commit
5af2a16d1559e886223b1e7d7a536b2543398341.
"""
from __future__ import annotations


def main() -> None:
    print("=== 1. Simulated permutation DR change: main text vs DataSheet1.pdf p. 1 ===")
    claimed_bound_pct = 5.0
    supp_ni_drop_pct = 2.1
    supp_dr_drop_pct = 17.7
    print(f"Main text bound: <{claimed_bound_pct:.1f}%")
    print(f"DataSheet1.pdf p. 1: NI drop = {supp_ni_drop_pct:.1f}%, DR drop = {supp_dr_drop_pct:.1f}%")
    print(f"Gap above bound: >= {supp_dr_drop_pct - claimed_bound_pct:.1f} pp ({supp_dr_drop_pct / claimed_bound_pct:.2f}x)")
    assert supp_dr_drop_pct > claimed_bound_pct

    print("\n=== 2. Table 1 completeness (N = 5,000 cells x 500 sites = 2,500,000) ===")
    total_sim = 5000 * 500
    table1 = [
        ("0.0000", 2375078, 95.0, 90.2),
        ("0.7000", 2288585, 91.5, 91.6),
        ("0.9000", 2153712, 86.1, 93.4),
        ("0.9500", 1907604, 76.3, 97.2),
        ("0.9900", 1676209, 67.0, 98.2),
        ("0.9990", 1343293, 53.7, 98.9),
        ("0.9999", 990442, 39.6, 99.3),
    ]
    for tbp, pred_calls, rep_comp, rep_acc in table1:
        comp = pred_calls / total_sim * 100.0
        assert abs(comp - rep_comp) <= 0.05, (tbp, comp, rep_comp)
        print(f"  TBP={tbp}: {pred_calls:,} / {total_sim:,} = {comp:.4f}% (reported {rep_comp:.1f}%, acc {rep_acc:.1f}%)")

    print("\n=== 3. Sparsity reduction vs '>50% in every alignment' ===")
    datasets = [
        ("Simulated", 95.0, 33.0),
        ("OC", 86.0, 54.4),
        ("TNBC", 92.0, 61.9),
    ]
    for name, before, after in datasets:
        abs_drop = before - after
        rel_drop = abs_drop / before * 100.0
        print(f"  {name:9s}: {before:.1f}% -> {after:.1f}% | abs=-{abs_drop:.1f} pp | rel=-{rel_drop:.2f}%")

    print("\n=== 4. OC.fasta reconciliation (commit 5af2a16d1559e886223b1e7d7a536b2543398341) ===")
    # OC.fasta sha256: 68763609a7a434032e7f1b66a370c02886b8062a8bf1f2fac8106599e63fa725
    # 1,843 sequences (1,827 CopyKAT-matched + 1 normal + 15 unassigned) x 2,970 sites
    oc_all_total = 1843 * 2970
    oc_all_missing = 4709422
    oc_imputed = 1732685
    print(f"  OC.fasta initial sparsity: {oc_all_missing / oc_all_total * 100:.4f}% (reported 86.0%)")
    print(f"  OC.fasta after -{oc_imputed:,}: {(oc_all_missing - oc_imputed) / oc_all_total * 100:.4f}% (reported 54.4%)")
    assert round(oc_all_missing / oc_all_total * 100.0, 1) == 86.0
    assert round((oc_all_missing - oc_imputed) / oc_all_total * 100.0, 1) == 54.4

    print("\n=== 5. Simulated observed error rate (commit 5af2a16d1559e886223b1e7d7a536b2543398341) ===")
    # input_alignments/Simulated.fasta sha256: 24c8fb8a62b20f547e3e41f678f69de2b8a2dc2d19297e9fc5cc923816f108f9
    # demo_data/REFERENCE-Tall5G7snv_1000_1_True_Clone_ATGC.fasta sha256: 4e51e821584aa7cf66c295bf028bab3d9e85bc8b55c0abe4b96c81ec1d9272d7
    wt_obs, wt_fp = 90376, 783
    mut_obs, mut_fn = 34546, 6959
    obs_total = wt_obs + mut_obs
    err_total = wt_fp + mut_fn
    assert obs_total == 124922
    assert 2500000 - obs_total == 2375078
    print(f"  WT observed:  {wt_obs:,} ({wt_obs / obs_total * 100:.2f}%), FP={wt_fp:,} ({wt_fp / wt_obs * 100:.4f}%)")
    print(f"  MUT observed: {mut_obs:,} ({mut_obs / obs_total * 100:.2f}%), FN={mut_fn:,} ({mut_fn / mut_obs * 100:.4f}%)")
    print(f"  Overall observed error: {err_total:,} / {obs_total:,} = {err_total / obs_total * 100:.4f}% (claimed 21%)")
    print(f"  Overall observed accuracy: {(obs_total - err_total) / obs_total * 100:.4f}% (matches Figure S1A)")

    print("\n=== 6. Cell-count sums ===")
    oc_parts = [1058, 769]
    tnbc_parts = [1309, 750, 104, 400, 449, 413]
    assert sum(oc_parts) == 1827
    assert sum(tnbc_parts) == 3425
    print(f"  OC: {oc_parts} -> {sum(oc_parts)}")
    print(f"  TNBC: {tnbc_parts} -> {sum(tnbc_parts)}")

    print("\n=== 7. Figure 2, 5, and 6 caption averages ===")
    oc_w = oc_parts
    tnbc_w = tnbc_parts
    series = [
        ("Fig5D_DR_CellPhy", [1.09, 1.30], 1.17, oc_w),
        ("Fig5D_DR_ssSTICI", [3.12, 3.33], 3.23, oc_w),
        ("Fig6H_DR_Raw", [1.10, 0.99, 1.01, 1.02, 1.02, 1.12], 1.06, tnbc_w),
        ("Fig6H_DR_BEAM", [0.96, 1.55, 1.23, 1.41, 0.90, 0.97], 1.17, tnbc_w),
        ("Fig6H_DR_ssSTICI", [1.72, 1.24, 1.16, 2.30, 1.34, 2.11], 1.64, tnbc_w),
    ]
    for label, vals, rep, w in series:
        um = sum(vals) / len(vals)
        wm = sum(v * n for v, n in zip(vals, w)) / sum(w)
        print(f"  {label:18s}: unweighted={um:.4f}, weighted={wm:.4f}, reported={rep:.2f}")

    print("\n=== 8. Table S2 (3-fold CV) vs unaltered simulated baseline ===")
    ni_folds = [0.80, 0.81, 0.81]
    dr_folds = [2.71, 3.15, 3.14]
    print(f"  NI mean={sum(ni_folds) / 3:.4f} vs 0.85 ({(sum(ni_folds) / 3 - 0.85) / 0.85 * 100:.2f}%)")
    print(f"  DR mean={sum(dr_folds) / 3:.4f} vs 4.96 ({(sum(dr_folds) / 3 - 4.96) / 4.96 * 100:.2f}%)")


if __name__ == "__main__":
    main()
