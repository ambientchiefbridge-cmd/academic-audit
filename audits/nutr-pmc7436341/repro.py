#!/usr/bin/env python3
"""Offline deterministic verification script for nutr-pmc7436341 (PMC7436341)."""
from __future__ import annotations

import math


def main() -> None:
    print("=== 1. Supplemental Table 1 (cruc054946.ww.pdf p. 2) vs Tables 1 & 2 ===")
    t2_full_deaths, t2_early_deaths, t2_pre_deaths = 45338, 17671, 8618
    st1_no_full, st1_yes_full = 24776, 23640
    st1_full_sum = st1_no_full + st1_yes_full
    print(f"  Full-term deaths: ST1 {st1_no_full:,} + {st1_yes_full:,} = {st1_full_sum:,} vs Table 2 {t2_full_deaths:,} (diff={st1_full_sum - t2_full_deaths:+,})")
    assert st1_full_sum > t2_full_deaths

    t1_pe_full_n = 61312
    t1_pe_all_n = 1030 + 6999 + 14165 + 35705 + 61312 + 4101
    st1_yes_full_rate = 137.3 / 100000.0
    implied_py_yes_full = st1_yes_full / st1_yes_full_rate
    max_py_full = t1_pe_full_n * 44
    max_deaths_full = max_py_full * st1_yes_full_rate
    print(f"  PE=Yes Full-term n={t1_pe_full_n:,} (all lengths n={t1_pe_all_n:,})")
    print(f"  Implied PY={implied_py_yes_full / 1e6:.2f}M ({implied_py_yes_full / t1_pe_full_n:.1f} yr/woman) vs 44-yr max {max_py_full / 1e6:.2f}M")
    print(f"  Max deaths at 137.3/100k py={max_deaths_full:.1f} vs printed {st1_yes_full:,} ({st1_yes_full / max_deaths_full:.2f}x ceiling)")
    print(f"  ST1 Preterm rates: No=248.9, Yes=255.3 vs Table 2 overall Preterm=206.5 (below both strata)")

    print("\n=== 2. Supplemental Table 2 control (cruc054946.ww.pdf p. 3) ===")
    print(f"  Full-term:  33,912 + 5,304 = {33912 + 5304:,} <= {t2_full_deaths:,}")
    print(f"  Early-term: 13,292 + 1,620 = {13292 + 1620:,} <= {t2_early_deaths:,}")
    print(f"  Preterm:     6,531 + 1,015 = {6531 + 1015:,} <= {t2_pre_deaths:,}")
    assert 33912 + 5304 <= t2_full_deaths
    assert 13292 + 1620 <= t2_early_deaths
    assert 6531 + 1015 <= t2_pre_deaths

    print("\n=== 3. Table 3 co-sibling subset (<10 yr) vs Table 2 full cohort ===")
    pairs = [
        ("Preterm (<10 yr)", 849, 940),
        ("Early term (<10 yr)", 1532, 1694),
        ("Full term (<10 yr)", 3832, 3047),
        ("Preterm (10-19 yr)", 1536, 1402),
        ("Early term (10-19 yr)", 3015, 2812),
        ("Full term (10-19 yr)", 7026, 4926),
        ("Preterm (20-44 yr)", 6233, 2676),
        ("Early term (20-44 yr)", 13124, 5571),
        ("Full term (20-44 yr)", 34480, 11765),
    ]
    for label, n2, n3 in pairs:
        flag = " [EXCEEDS 100%]" if n3 > n2 else ""
        print(f"  {label:22s}: Table3={n3:6,d} / Table2={n2:6,d} = {n3 / n2 * 100:6.2f}%{flag}")

    print("\n=== 4. Table 1 arithmetic checks ===")
    ext_parity = [1726, 3074, 2500, 1128, 678]
    print(f"  ExtPre Final parity sum: {ext_parity} = {sum(ext_parity)} vs header 9,107 (diff={sum(ext_parity) - 9107:+d})")
    assert sum(ext_parity) == 9106
    print(f"  LatePre Other/unknown: 139 / 140,262 = {139 / 140262 * 100:.4f}% (printed 1.0%)")
    print(f"  FullTerm Depression:   54,434 / 1,353,288 = {54434 / 1353288 * 100:.4f}% (printed 5.0%)")

    print("\n=== 5. Table 2 & Table 4 total death sums ===")
    t2_0_44 = 8618 + 17671 + 45338 + 4908
    t4_causes = 10753 + 37371 + 2704 + 900 + 24807
    assert t2_0_44 == 76535 and t4_causes == 76535
    print(f"  Table 2 0-44 sum = {t2_0_44:,}, Table 4 sum (excl. nested breast cancer) = {t4_causes:,}")

    print("\n=== 6. Table 2 primary HR log-scale midpoints ===")
    for lbl, hr, lo, hi in [
        ("T2 0-44 Preterm", 1.41, 1.38, 1.45),
        ("T2 0-44 Early term", 1.11, 1.09, 1.13),
        ("T2 0-44 ExtPre", 1.70, 1.54, 1.89),
        ("T3 0-44 Preterm", 1.39, 1.30, 1.48),
    ]:
        print(f"  {lbl:20s}: reported={hr:.2f}, sqrt(lo*hi)={math.sqrt(lo * hi):.4f}")

    print("\n=== 7. Table 2 AF checks ===")
    print(f"  ExtPre 0-44: RD/Rate = 84.1 / 227.0 = {84.1 / 227.0 * 100:.2f}% (printed 37.8%)")
    print(f"  LatePre <10: RD/Rate = 20.1 / 50.2 = {20.1 / 50.2 * 100:.2f}% (printed 41.3%)")


if __name__ == "__main__":
    main()
