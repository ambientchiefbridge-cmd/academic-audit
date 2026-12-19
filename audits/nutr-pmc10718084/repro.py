#!/usr/bin/env python3
"""Standalone arithmetic verification for nutr-pmc10718084 (PMC10718084, 10.1289/ehp13174)."""
from __future__ import annotations

import math

import numpy as np
from scipy import stats


def check_table1_subcohort() -> None:
    """Verify Table 1 subcohort totals and sex sums."""
    sub_all, sub_w, sub_m = 999, 499, 500
    assert sub_w + sub_m == sub_all, f"Subcohort sex sum mismatch: {sub_w}+{sub_m} != {sub_all}"
    # Key prose percentages in Results > Study Population
    age_ge65 = 321 + 303 + 134 + 34
    assert age_ge65 == 792 and round(100.0 * age_ge65 / sub_all) == 79
    college_plus = 252 + 196
    assert college_plus == 448 and round(100.0 * college_plus / sub_all) == 45
    never_smoked = 457
    assert round(100.0 * never_smoked / sub_all) == 46
    nondrinker = 378
    assert round(100.0 * nondrinker / sub_all) == 38
    non_hisp_white = 981
    assert round(100.0 * non_hisp_white / sub_all) == 98
    print(f"Table 1 PASS: {sub_w} + {sub_m} = {sub_all}; age>=65={age_ge65} ({100*age_ge65/sub_all:.2f}%), college+={college_plus} ({100*college_plus/sub_all:.2f}%)")


def check_table2_totals_and_impossibilities() -> None:
    """Verify Table 2 primary-site totals and three subcohort subset impossibilities."""
    # Six primary cancer sites (Table 2, total cohort)
    primary_sites = [158, 401, 786, 1610, 172, 635]
    assert sum(primary_sites) == 3762, f"Primary sites sum {sum(primary_sites)} != 3762"
    sub_primary = [4, 9, 11, 58, 7, 16]
    assert sum(sub_primary) == 105
    print(f"Table 2 primary sites PASS: {primary_sites} -> sum={sum(primary_sites)}, subcohort sum={sum(sub_primary)}")

    # Impossibility 1 & 2: Pancreas-all vs Non-islet (Methods and Table S1 confirm strict subset)
    pan_all_tot = {"all": 172, "women": 81, "men": 91}
    pan_non_tot = {"all": 167, "women": 78, "men": 89}
    pan_all_sub = {"all": 7, "women": 2, "men": 5}
    pan_non_sub = {"all": 1, "women": 1, "men": 0}

    excl_tot = {k: pan_all_tot[k] - pan_non_tot[k] for k in pan_all_tot}
    excl_sub = {k: pan_all_sub[k] - pan_non_sub[k] for k in pan_all_sub}
    nonsub_non = {k: pan_non_tot[k] - pan_non_sub[k] for k in pan_all_tot}
    nonsub_all = {k: pan_all_tot[k] - pan_all_sub[k] for k in pan_all_tot}

    assert excl_tot == {"all": 5, "women": 3, "men": 2}
    assert excl_sub == {"all": 6, "women": 1, "men": 5}
    assert excl_sub["all"] > excl_tot["all"], "Expected total excluded impossibility"
    assert excl_sub["men"] > excl_tot["men"], "Expected male excluded impossibility"
    assert excl_sub["women"] <= excl_tot["women"], "Women alone is feasible"
    assert nonsub_non["all"] == 166 > 165 == nonsub_all["all"]
    assert nonsub_non["men"] == 89 > 86 == nonsub_all["men"]
    print(
        f"Pancreas IMPOSSIBLE: cohort excluded={excl_tot}, subcohort implied excluded={excl_sub}; "
        f"gaps all={excl_sub['all']-excl_tot['all']}, men={excl_sub['men']-excl_tot['men']}"
    )

    # Counterfactual: if subcohort row 9 (1, 1, 0) printed excluded cases instead of included cases
    cf_incl_sub = {k: pan_all_sub[k] - pan_non_sub[k] for k in pan_all_sub}
    cf_excl_sub = dict(pan_non_sub)
    assert cf_incl_sub == {"all": 6, "women": 1, "men": 5}
    assert all(cf_excl_sub[k] <= excl_tot[k] for k in excl_tot)
    print(f"Pancreas counterfactual (excluded printed in row 9): included={cf_incl_sub}, excluded={cf_excl_sub} <= {excl_tot}")

    # Impossibility 3: Women subcohort TCC-BK vs TCC-B vs Kidney-all / RCC
    # Table S1 ICD-O codes: TCC-B/TCC-BK = 8120, 8122, 8130; RCC = 8010, 8260, 8310, 8312, 8317, 8318, 8323 (disjoint)
    kid_all_tot, rcc_tot = {"all": 158, "women": 66, "men": 92}, {"all": 109, "women": 43, "men": 66}
    kid_all_sub, rcc_sub = {"all": 4, "women": 3, "men": 1}, {"all": 3, "women": 3, "men": 0}
    tccb_tot, tccbk_tot = {"all": 390, "women": 80, "men": 310}, {"all": 437, "women": 102, "men": 335}
    tccb_sub, tccbk_sub = {"all": 9, "women": 5, "men": 4}, {"all": 10, "women": 6, "men": 4}

    kid_tcc_tot = {k: tccbk_tot[k] - tccb_tot[k] for k in kid_all_tot}
    non_rcc_kid_tot = {k: kid_all_tot[k] - rcc_tot[k] for k in kid_all_tot}
    assert all(kid_tcc_tot[k] <= non_rcc_kid_tot[k] for k in kid_all_tot)

    kid_tcc_sub = {k: tccbk_sub[k] - tccb_sub[k] for k in kid_all_sub}
    non_rcc_kid_sub = {k: kid_all_sub[k] - rcc_sub[k] for k in kid_all_sub}
    assert kid_tcc_sub == {"all": 1, "women": 1, "men": 0}
    assert non_rcc_kid_sub == {"all": 1, "women": 0, "men": 1}
    assert kid_tcc_sub["women"] > non_rcc_kid_sub["women"]
    print(
        f"TCC-BK women IMPOSSIBLE: total cohort kidney TCC={kid_tcc_tot} <= non-RCC kidney={non_rcc_kid_tot}; "
        f"subcohort kidney TCC={kid_tcc_sub} vs non-RCC kidney={non_rcc_kid_sub} (gap women={kid_tcc_sub['women']-non_rcc_kid_sub['women']})"
    )

    # Counterfactual: sex transposition in subcohort row 5 (6, 4 -> 5, 5)
    assert {"women": 5 - 5, "men": 5 - 4} == {"women": 0, "men": 1}
    print("TCC-BK counterfactual: row 5 subcohort (5 W, 5 M) yields kidney TCC (0 W, 1 M) == non-RCC kidney (0 W, 1 M)")


def check_log_ratio_ci_and_p(label: str, r: float, lo: float, hi: float, p_rep: float) -> None:
    """Verify log-scale CI symmetry and Wald p consistency within 2-decimal HR and 3-decimal p rounding boxes."""
    z_crit = float(stats.norm.ppf(0.975))
    h = 0.005
    r_lo, r_hi = math.log(r - h), math.log(r + h)
    m_lo = 0.5 * (math.log(lo - h) + math.log(hi - h))
    m_hi = 0.5 * (math.log(lo + h) + math.log(hi + h))
    assert r_hi >= m_lo and m_hi >= r_lo, f"{label}: log midpoint outside rounding box"
    mid = math.sqrt(lo * hi)
    se = (math.log(hi) - math.log(lo)) / (2.0 * z_crit)
    z_wald = abs(math.log(r)) / se
    p_wald = float(2.0 * stats.norm.sf(z_wald))
    # Exact rounding-box bounds for p_wald over [r-h, r+h] x [lo-h, lo+h] x [hi-h, hi+h]
    se_min = (math.log(hi - h) - math.log(lo + h)) / (2.0 * z_crit)
    se_max = (math.log(hi + h) - math.log(lo - h)) / (2.0 * z_crit)
    abs_log_min = 0.0 if (r - h <= 1.0 <= r + h) else min(abs(math.log(r - h)), abs(math.log(r + h)))
    abs_log_max = max(abs(math.log(r - h)), abs(math.log(r + h)))
    p_min = float(2.0 * stats.norm.sf(abs_log_max / se_min))
    p_max = float(2.0 * stats.norm.sf(abs_log_min / se_max))
    assert p_min - 0.0005 <= p_rep <= p_max + 0.0005, (
        f"{label}: reported p={p_rep} outside rounding box [{p_min:.5f}, {p_max:.5f}]"
    )
    print(f"HR/CI PASS [{label}]: HR={r:.2f} ({lo:.2f}, {hi:.2f}), geo_mid={mid:.3f}, wald_p={p_wald:.5f} in [{p_min:.5f}, {p_max:.5f}], rep_p={p_rep:.3f}")


def check_table_s7_psd() -> None:
    """Verify Table S7 Spearman correlation matrices are positive semi-definite."""
    mats = {
        "Both": np.array([
            [1.000, 0.172, 0.207, 0.512, 0.291],
            [0.172, 1.000, 0.432, 0.488, 0.431],
            [0.207, 0.432, 1.000, 0.481, 0.552],
            [0.512, 0.488, 0.481, 1.000, 0.671],
            [0.291, 0.431, 0.552, 0.671, 1.000],
        ]),
        "Females": np.array([
            [1.000, 0.160, 0.225, 0.543, 0.311],
            [0.160, 1.000, 0.399, 0.459, 0.403],
            [0.225, 0.399, 1.000, 0.483, 0.542],
            [0.543, 0.459, 0.483, 1.000, 0.699],
            [0.311, 0.403, 0.542, 0.699, 1.000],
        ]),
        "Males": np.array([
            [1.000, 0.166, 0.191, 0.470, 0.269],
            [0.166, 1.000, 0.476, 0.517, 0.462],
            [0.191, 0.476, 1.000, 0.484, 0.564],
            [0.470, 0.517, 0.484, 1.000, 0.642],
            [0.269, 0.462, 0.564, 0.642, 1.000],
        ]),
    }
    for name, mat in mats.items():
        eig_min = float(np.linalg.eigvalsh(mat).min())
        assert eig_min > 0.0, f"Table S7 {name} non-PSD: {eig_min}"
        print(f"Table S7 PSD PASS [{name}]: min_eig={eig_min:.4f}")


def check_table_s4_pfbs_rounding() -> None:
    """Confirm Table S4 PFBS ICC/CV values lie within printed rounding of variance components."""
    # Printed: mean=0.044, vw=0.003, vb=3.02e-13, ve=0.0004, CV_i=0.473, ICC=0.857
    vw_print, ve_print, mean_print = 0.003, 0.0004, 0.044
    icc_raw = vw_print / (vw_print + 3.02e-13 + ve_print)
    cv_raw = math.sqrt(ve_print) / mean_print
    # Candidate unrounded values inside [0.0025, 0.0035), [0.00035, 0.00045), [0.0435, 0.0445)
    vw_u, ve_u, mean_u = 0.00257, 0.000429, 0.0438
    icc_u = vw_u / (vw_u + 3.02e-13 + ve_u)
    cv_u = math.sqrt(ve_u) / mean_u
    assert round(icc_u, 3) == 0.857 and round(cv_u, 3) == 0.473
    print(f"Table S4 PFBS rounding PASS: raw=({icc_raw:.3f}, {cv_raw:.3f}), feasible unrounded=({icc_u:.3f}, {cv_u:.3f})")


def check_table_s5_and_s11() -> None:
    """Verify Table S5 detection percentages and Table S11 case-to-parameter ratios."""
    s5 = [
        ("PFBS Both", 64, 999, 6.4),
        ("PFBS Female", 24, 499, 4.8),
        ("PFBS Male", 40, 500, 8.0),
        ("PFHpA Both", 819, 999, 82.0),
        ("PFHpA Female", 393, 499, 78.8),
        ("PFHpA Male", 426, 500, 85.2),
        ("PFHxS Both", 997, 999, 99.8),
        ("PFNA Both", 997, 999, 99.8),
        ("PFOA Both", 987, 999, 98.8),
        ("PFOA Female", 494, 499, 99.0),
        ("PFOA Male", 493, 500, 98.6),
        ("PFOS Both", 997, 999, 99.8),
    ]
    for label, det, denom, pct in s5:
        assert abs(100.0 * det / denom - pct) <= 0.06, f"Table S5 mismatch {label}"
    s11_cases = [
        (156, 65, 91), (107, 42, 65), (396, 82, 314), (385, 80, 305),
        (432, 102, 330), (171, 81, 90), (626, 281, 345), (80, 32, 48),
        (540, 245, 295), (483, 216, 267), (123, 55, 68), (140, 66, 74), (99, 43, 56),
    ]
    for both, w, m in s11_cases:
        assert w + m == both, f"Table S11 sex sum {w}+{m} != {both}"
    print(f"Table S5 ({len(s5)} rows) and Table S11 ({len(s11_cases)} rows) PASS")


def main() -> None:
    check_table1_subcohort()
    check_table2_totals_and_impossibilities()
    body_hrs = [
        ("Kidney female PFOA cont", 1.33, 0.97, 1.83, 0.076),
        ("Kidney male PFNA cont", 1.20, 0.95, 1.52, 0.124),
        ("Pancreas male PFOA cont", 0.71, 0.52, 0.96, 0.025),
        ("Heme female PFOS cont", 0.79, 0.66, 0.95, 0.013),
        ("Pancreas male PFOA collapsed", 0.76, 0.56, 1.02, 0.067),
        ("RCC female PFOA primary", 1.54, 1.05, 2.26, 0.027),
        ("RCC female PFOA collapsed", 1.40, 0.99, 1.98, 0.055),
        ("CLL/SLL male PFHxS primary", 1.34, 1.02, 1.75, 0.033),
        ("MYELO female PFNA cont", 0.62, 0.39, 0.98, 0.043),
        ("MYELO female PFOA cont", 0.60, 0.39, 0.90, 0.013),
        ("MM female PFOS cont", 0.69, 0.49, 0.98, 0.036),
    ]
    for row in body_hrs:
        check_log_ratio_ci_and_p(*row)
    check_table_s7_psd()
    check_table_s4_pfbs_rounding()
    check_table_s5_and_s11()
    print("ALL CHECKS COMPLETE.")


if __name__ == "__main__":
    main()
