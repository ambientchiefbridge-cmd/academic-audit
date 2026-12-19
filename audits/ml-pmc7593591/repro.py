#!/usr/bin/env python3
"""Offline deterministic verification of phyloFlash (PMC7593591) summary tables and counts."""
from __future__ import annotations

from decimal import Decimal
import json

TABLE_S1 = [
    ("100bp", "BBmap", "Identity > 50%", 4349, 19473, 23822, "0.817", "0.963", 2.35),
    ("100bp", "BBmap", "Identity > 60%", 3516, 19420, 22936, "0.847", "0.961", 2.40),
    ("100bp", "BBmap", "Identity > 70%", 1747, 19021, 20768, "0.916", "0.941", 2.75),
    ("100bp", "SortMeRNA", "E-value < 10-5", 4126, 19245, 23371, "0.823", "0.952", 11.78),
    ("100bp", "SortMeRNA", "E-value < 10-7", 3222, 19143, 22365, "0.856", "0.947", 9.40),
    ("100bp", "SortMeRNA", "E-value < 10-9", 2392, 19035, 21427, "0.888", "0.942", 9.02),
    ("150bp", "BBmap", "Identity > 50%", 2093, 13246, 15339, "0.864", "0.958", 1.38),
    ("150bp", "BBmap", "Identity > 60%", 1489, 13183, 14672, "0.899", "0.953", 1.38),
    ("150bp", "BBmap", "Identity > 70%", 650, 12868, 13518, "0.952", "0.931", 1.43),
    ("150bp", "SortMeRNA", "E-value < 10-5", 4902, 13368, 18270, "0.732", "0.967", 13.70),
    ("150bp", "SortMeRNA", "E-value < 10-7", 3809, 13331, 17140, "0.778", "0.964", 13.40),
    ("150bp", "SortMeRNA", "E-value < 10-9", 2990, 13288, 16278, "0.816", "0.961", 13.40),
]

TABLE_S2_MEANS = [0.882, 0.869, 0.859, 0.895, 0.881, 0.870, 0.906, 0.888, 0.878]

SHEET_A_SSU_COUNTS = [2, 4, 1, 1, 7, 1, 1, 4, 1, 3]
SHEET_B_GROUP_COUNTS = {"B_clarus": 1, "B_eggerthii": 4, "Bacteroides_sp": 2, "B_stercoris": 18}
SHEET_C_GENOMES = 16
SHEET_C_SPECIES = 10
SHEET_C_UNRELATED_SSU = {"GCA_003458755.1": 3, "GCA_003435895.1": 1}


def main() -> None:
    max_sel_err = Decimal("0")
    d_bounds = {}
    for prof in ("100bp", "150bp"):
        lo_max, hi_min = 0.0, 1e9
        for row in (r for r in TABLE_S1 if r[0] == prof):
            _, _, _, non_ssu, ssu, tot, sel_s, sens_s, _ = row
            assert non_ssu + ssu == tot
            sel_err = abs((Decimal(ssu) / Decimal(tot)) - Decimal(sel_s))
            assert sel_err <= Decimal("0.0005")
            if sel_err > max_sel_err:
                max_sel_err = sel_err
            sens = float(sens_s)
            lo_max = max(lo_max, ssu / (sens + 0.0005))
            hi_min = min(hi_min, ssu / (sens - 0.0005))
        assert lo_max <= hi_min
        d_bounds[prof] = [round(lo_max, 2), round(hi_min, 2)]

    t100_ratios = [round(s / b, 2) for s, b in zip([11.78, 9.40, 9.02], [2.35, 2.40, 2.75])]
    t150_ratios = [round(s / b, 2) for s, b in zip([13.70, 13.40, 13.40], [1.38, 1.38, 1.43])]

    err315856_read_drop_pct = round(100.0 * (32937 - 17227) / 32937, 2)
    err315856_redundancy_drop_pct = round(100.0 * (0.0748 - 0.0151) / 0.0748, 2)

    assert len(SHEET_A_SSU_COUNTS) == 10 and sum(SHEET_A_SSU_COUNTS) == 25
    assert sum(SHEET_B_GROUP_COUNTS.values()) == 25 and len(SHEET_B_GROUP_COUNTS) == 4
    assert SHEET_C_GENOMES == 16 and SHEET_C_SPECIES == 10
    assert sum(SHEET_C_UNRELATED_SSU.values()) == 4

    paracatenula_unfiltered_sum = round(79.5 + 17.8, 1)
    paracatenula_filtered_sum = round(75.5 + 1.5 + 9.6 + 3.2 + 5.0, 1)
    assert paracatenula_unfiltered_sum == 97.3
    assert paracatenula_filtered_sum == 94.8

    result = {
        "declared_methods_run": {
            "table_s1_rows_exact": len(TABLE_S1),
            "table_s1_max_selectivity_rounding_diff": float(round(max_sel_err, 6)),
            "table_s1_true_ssu_denominator_bounds": d_bounds,
            "timing_ratio_100bp_sortmerna_over_bbmap": t100_ratios,
            "timing_ratio_150bp_sortmerna_over_bbmap": t150_ratios,
            "table_s2_rows_checked": len(TABLE_S2_MEANS),
            "table_s2_mean_ratio_low": min(TABLE_S2_MEANS),
            "table_s2_mean_ratio_high": max(TABLE_S2_MEANS),
            "tara_libraries_nonzero_plus_zero": 81 + 4,
            "err315856_read_drop_pct": err315856_read_drop_pct,
            "err315856_redundancy_drop_pct": err315856_redundancy_drop_pct,
            "paracatenula_unfiltered_pct_sum": paracatenula_unfiltered_sum,
            "paracatenula_filtered_pct_sum": paracatenula_filtered_sum,
            "minor_notes": {
                "s3_15_species_word_vs_six": "Methods s3.15 writes seven; s2.5, Fig. 6, Sheet E, and Data Set S2 use six",
                "s3_8_tara_subset_vs_sheet_d": "Methods s3.8 writes 10; Sheet D column 3 marks 12 rows with +",
                "sd002_crassitunicatus_accession": "Data Set S2 lists SRR5413717; Sheet E and Fig. 6 list SRR5414324",
                "sd002_commented_read2_flag": "Commented line 22 repeats -read2 $READF instead of $READR",
            },
        }
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
