#!/usr/bin/env python3
"""Standalone verification script for nutr-pmc8626467 (PMC8626467, 10.1038/s41467-021-27079-w)."""
from __future__ import annotations

import math
from decimal import Decimal, ROUND_HALF_EVEN, ROUND_HALF_UP

from scipy import stats


def check_tp53_double_hit_grim() -> None:
    """Prove 49.5% cannot arise from any integer count of 74 double-hit TP53 tumors."""
    n = 74
    target = Decimal("0.495")
    hits = []
    for k in range(n + 1):
        val = Decimal(k) / Decimal(n)
        for mode in (ROUND_HALF_UP, ROUND_HALF_EVEN):
            if val.quantize(Decimal("0.001"), rounding=mode) == target:
                hits.append(k)
    assert not hits, f"Unexpected GRIM match: {hits}"
    print(f"TP53 double-hit GRIM FAIL (confirmed): 36/74={100*36/74:.3f}%, 37/74={100*37/74:.3f}% (no k hits 49.5%)")

    # Verify Fig S30 Fisher tests and BH FDR
    p_ds = stats.fisher_exact([[65, 9], [23, 22]]).pvalue
    p_di = stats.fisher_exact([[65, 9], [13, 15]]).pvalue
    p_si = stats.fisher_exact([[23, 22], [13, 15]]).pvalue
    bh_second = sorted([p_ds, p_di, p_si])[1] * 3 / 2
    assert abs(p_ds - 2.34e-5) < 1e-7
    assert abs(p_di - 3.39e-5) < 1e-7
    assert abs(p_si - 0.811) < 1e-3
    assert abs(bh_second - 5.08e-5) < 1e-7
    print(f"Fig S30 PASS: D-vs-S={p_ds:.3e}, D-vs-I={p_di:.3e}, S-vs-I={p_si:.3e}, BH={bh_second:.3e}")

    # Check OR=1.04 sensitivity for m in {36, 37} across (65 WGD, 9 noWGD)
    ors = []
    for m in (36, 37):
        for a in range(m - 9, m + 1):
            b, c, d = m - a, 65 - a, 9 - (m - a)
            if min(a, b, c, d) > 0:
                orr = (a * d) / (b * c)
                if 0.6 <= orr <= 1.5:
                    ors.append((m, a, b, c, d, round(orr, 3)))
    print(f"TP53 OR=1.04 check (n=74, m in 36..37): nearest splits = {ors}")


def check_rnaseq_overlap_and_table_s1() -> None:
    """Verify Table S1 subtype sums and MOESM6 (46) vs main text (49) mismatch."""
    assert 40 + 16 + 40 + 1 == 97
    assert 0 + 10 + 19 + 1 == 30
    assert 15 + 13 + 17 + 1 == 46
    assert 23 + 11 + 7 + 6 + 2 == 49  # MOESM7 PAM50 Nigerian_WGS_with_RNA-seq
    assert 49 != 46
    print("Table S1 sums PASS (97, 30, 46); MOESM6 RNA-seq mismatch confirmed (46 vs 49)")


def check_14q_loh_subtype_wording() -> None:
    """Cross-check Results 43.8% vs 33.3% (P=0.358) against Table S1 HER2+ and SupplFig1 HR-/HER2+."""
    # Table S1 / Fig4_CHORD HER2+ (non-NA)
    ng_her2_pct = 100.0 * 40 / 96
    wh_her2_pct = 100.0 * 15 / 45
    p_her2 = stats.fisher_exact([[40, 56], [15, 30]]).pvalue
    # 14q LOH counts implied by 0.58 vs 0.07, 8.6-fold, P=7e-4
    loh_ng = 23 / 40
    loh_wh = 1 / 15
    p_loh = stats.fisher_exact([[23, 17], [1, 14]]).pvalue
    # SupplFig1_SubtypeDist HR-/HER2+ specifically (non-NA)
    ng_hrn_pct = 100.0 * 24 / 94
    wh_hrn_pct = 100.0 * 2 / 44
    p_hrn = stats.fisher_exact([[24, 70], [2, 42]]).pvalue
    print(
        f"14q LOH HER2+ check: NG 40/96={ng_her2_pct:.2f}% (text: 43.8%), WH 15/45={wh_her2_pct:.2f}% (text: 33.3%), "
        f"Fisher P={p_her2:.4f} (text: 0.358); 14q LOH 23/40={loh_ng:.3f} vs 1/15={loh_wh:.3f} ({loh_ng/loh_wh:.2f}x, P={p_loh:.5f})"
    )
    print(f"HR-/HER2+ check (SupplFig1): NG 24/94={ng_hrn_pct:.2f}% vs WH 2/44={wh_hrn_pct:.2f}%, Fisher P={p_hrn:.5f}")


def check_or_ci_and_source_data_summaries() -> None:
    """Verify log-ratio midpoint for reported OR/CI pairs and kataegis/HRD summaries."""
    for label, est, lo, hi in [
        ("TP53 ER- enrichment", 3.8, 1.9, 7.8),
        ("GATA3 vs TP53 excl", 0.065, 0.012, 0.24),
    ]:
        gm = math.sqrt(lo * hi)
        print(f"OR/CI [{label}]: OR={est}, CI=({lo}, {hi}), geo_mid={gm:.4f}")
    assert abs(100.0 * 111 / 173 - 64.2) < 0.05
    assert abs(100.0 * 4 / 111 - 3.6) < 0.05
    assert abs(100.0 * 59 / 173 - 34.1) < 0.2
    assert abs(100.0 * 34 / 51 - 66.7) < 0.1
    assert abs(100.0 * 23 / 33 - 69.7) < 0.1
    assert abs(100.0 * 30 / 32 - 93.8) < 0.1
    assert abs(100.0 * 21 / 25 - 84.0) < 0.1
    # HIPPO trend with ancestry weights (0, 0.79, 1.00)
    xs = [0.0] * 46 + [0.79] * 30 + [1.0] * 97
    ys = [1] * 7 + [0] * 39 + [1] * 8 + [0] * 22 + [1] * 53 + [0] * 44
    pbar = sum(ys) / len(ys)
    xbar = sum(xs) / len(xs)
    z = sum((x - xbar) * (y - pbar) for x, y in zip(xs, ys)) / math.sqrt(pbar * (1 - pbar) * sum((x - xbar) ** 2 for x in xs))
    p_hippo = float(2 * stats.norm.sf(abs(z)))
    print(f"Source Data summaries PASS; HIPPO ancestry-weighted trend P={p_hippo:.3e} (text: 1.7e-5)")


def main() -> None:
    check_tp53_double_hit_grim()
    check_rnaseq_overlap_and_table_s1()
    check_14q_loh_subtype_wording()
    check_or_ci_and_source_data_summaries()
    print("ALL CHECKS COMPLETE.")


if __name__ == "__main__":
    main()
