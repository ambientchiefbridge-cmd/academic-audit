#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Offline stoichiometry, Student t-test, sequencing table, and Tween 20 dilution checks for PMC6692514."""
from __future__ import annotations

import json
import math


def student_two_sample_t(m1: float, s1: float, n1: int, m2: float, s2: float, n2: int) -> tuple[float, int]:
    """Compute equal-variance Student t statistic and degrees of freedom from summary moments."""
    df = n1 + n2 - 2
    sp2 = (((n1 - 1) * (s1 ** 2)) + ((n2 - 1) * (s2 ** 2))) / df
    se = math.sqrt(sp2 * ((1.0 / n1) + (1.0 / n2)))
    return (m1 - m2) / se, df


def two_sided_t_p_df6(t_val: float) -> float:
    """Exact closed-form two-sided Student t p-value for df = 6."""
    c = 6.0 / (6.0 + (t_val ** 2))
    s = math.sqrt(1.0 - c)
    return 1.0 - s * (1.0 + 0.5 * c + 0.375 * (c ** 2))


def two_sided_t_p_df2(t_val: float) -> float:
    """Exact closed-form two-sided Student t p-value for df = 2."""
    c = 2.0 / (2.0 + (t_val ** 2))
    return 1.0 - math.sqrt(1.0 - c)


def rev_comp(seq: str) -> str:
    """Return uppercase reverse complement of a DNA oligomer."""
    return seq.translate(str.maketrans("ACGTacgt", "TGCAtgca"))[::-1].upper()


def main() -> int:
    # 1. Defined medium stoichiometry: 30 mM C3 carbon source, 5 mM Na-glutamate (5C, 1N), 0.5 mM proline (5C, 1N)
    c_exact = (30.0 * 3.0) + (5.0 * 5.0) + (0.5 * 5.0)
    n_low = 5.0 + 0.5
    n_high = n_low + 20.0
    cn_gly = c_exact / n_low
    cn_pyr_nh4_exact = c_exact / n_high
    cn_pyr_nh4_trunc = 117.0 / n_high

    # 2. EA-IRMS cellular C/N comparisons (16 tubes -> 2 pools -> 2 aliquots each = 4 samples/condition)
    t_nh4_n4, df_n4 = student_two_sample_t(6.95, 0.85, 4, 5.02, 0.31, 4)
    p_nh4_n4 = two_sided_t_p_df6(t_nh4_n4)
    t_no_n4, _ = student_two_sample_t(6.95, 0.85, 4, 5.23, 0.38, 4)
    p_no_n4 = two_sided_t_p_df6(t_no_n4)

    # Sensitivity check treating the 2 pooled pellets per condition as biological n = 2
    t_nh4_n2, df_n2 = student_two_sample_t(6.95, 0.85, 2, 5.02, 0.31, 2)
    p_nh4_n2 = two_sided_t_p_df2(t_nh4_n2)
    t_no_n2, _ = student_two_sample_t(6.95, 0.85, 2, 5.23, 0.38, 2)
    p_no_n2 = two_sided_t_p_df2(t_no_n2)

    # 3. Aggregate sonication Tween 20 wash dilution: 4.5 ml of 6% Tween 20 + 0.5 ml Tween 20 in 5 ml final
    tween_calc_pct = ((4.5 * 0.06) + 0.5) / 5.0 * 100.0
    cfu_tween_pct = 0.1 / 5.0 * 100.0

    # 4. Table 1 nontransposon ORF counts
    pass40_rows = [
        ("MSMEG_1808", "Glu39Val"),
        ("MSMEG_2148", "Ser534fs"),
        ("MSMEG_5061", "Ser249Pro"),
        ("MSMEG_5808", "Arg117Cys"),
        ("MSMEG_6397", "Ser21Pro"),
        ("MSMEG_6430", "Thr371Lys"),
        ("MSMEG_6821", "Gln2017Arg"),
    ]
    pass60_rows = [
        ("MSMEG_0639", "Lys12fs"),
        ("MSMEG_0640", "Phe96Leu"),
        ("MSMEG_2148", "Pro380Arg"),
        ("MSMEG_2148", "Ser534fs"),
        ("MSMEG_3677", "Val320Val"),
        ("MSMEG_4217", "Glu107Gly"),
        ("MSMEG_5061", "Glu225fs"),
        ("MSMEG_5395", "Arg627Cys"),
        ("MSMEG_6497", "His43Gln"),
    ]

    # 5. Table S1 Gibson primer overlap check
    opp_5r = "GATCTCTAGATGATTCCCCTTGATTTCCAA"
    opp_gentf = "GCATCCAAGTTTGGAAATCAAGGGGAATCATCTAGAGATCCTAAATACATTCAAATATGT"
    opp_3f = "GATCGCGGCCGCTCAGGGGTAAGGCTGGAACG"
    opp_gentr = "GCAGAACCCGTTCCAGCCTTACCCCTGAGCGGCCGCGATCTTAGGTGGCGGTACTTGGGT"
    primer_overlaps_ok = (rev_comp(opp_5r) in opp_gentf) and (rev_comp(opp_3f) in opp_gentr)

    out = {
        "declared_methods_run": {
            "medium_c_exact_mm": c_exact,
            "medium_n_low_mm": n_low,
            "medium_n_high_mm": n_high,
            "medium_cn_glycerol": round(cn_gly, 4),
            "medium_cn_pyruvate_nh4_exact": round(cn_pyr_nh4_exact, 4),
            "medium_cn_pyruvate_nh4_from_117": round(cn_pyr_nh4_trunc, 4),
            "pyr_nh4_student_t_n4": round(t_nh4_n4, 4),
            "pyr_nh4_student_p_n4": round(p_nh4_n4, 6),
            "pyr_only_student_t_n4": round(t_no_n4, 4),
            "pyr_only_student_p_n4": round(p_no_n4, 6),
            "tween_calc_pct": round(tween_calc_pct, 2),
            "cfu_tween_pct": round(cfu_tween_pct, 2),
            "pass40_orf_count": len(pass40_rows),
            "pass60_orf_row_count": len(pass60_rows),
            "pass60_unique_gene_count": len({g for g, _ in pass60_rows}),
            "primer_overlaps_ok": primer_overlaps_ok,
        },
        "sensitivity_n2_pools": {
            "df": df_n2,
            "pyr_nh4_t": round(t_nh4_n2, 4),
            "pyr_nh4_p": round(p_nh4_n2, 5),
            "pyr_only_t": round(t_no_n2, 4),
            "pyr_only_p": round(p_no_n2, 5),
        },
        "tween_mismatch": {
            "results_pct": 24.8,
            "methods_stated_final_pct": 28.5,
            "methods_recipe_implied_pct": round(tween_calc_pct, 2),
        },
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
