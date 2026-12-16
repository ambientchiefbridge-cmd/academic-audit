#!/usr/bin/env python3
"""Summary re-execution witness for nutr-pmc10198034 (PMC10198034).

Verifies Table 1 demographics, all 29 Round 1 and 27 Round 2 Delphi percentages
from MOESM1_ESM.docx, Table 2 grade totals (6 U, 18 A, 3 B), pooled
two-proportion z-tests, and Baratta et al. [42] log-CI asymmetry vs upstream.
"""
import json
import math

N_PANEL = 52
# Table 1 percentages -> counts (N = 52)
TABLE1_GROUPS = {
    "participant_type": ([27, 54, 10, 10], [14, 28, 5, 5]),
    "age_group": ([8, 87, 6], [4, 45, 3]),
    "gender": ([17, 83], [9, 43]),
    "region": ([42, 13, 2, 35, 2, 6], [22, 7, 1, 18, 1, 3]),
}

# MOESM1_ESM Supplementary Table 1 (29 statements: Agree%, Somewhat agree%)
R1_PCTS = [
    (90, 8), (90, 8), (69, 27), (54, 40), (69, 25), (75, 23), (69, 25), (69, 25), (62, 31),
    (73, 21), (73, 21), (56, 31), (62, 25),
    (92, 8), (52, 38), (58, 37), (58, 35),
    (44, 33), (65, 33), (65, 25), (63, 21),
    (96, 4), (94, 6), (50, 40), (69, 31), (67, 29), (29, 38), (65, 25), (65, 33),
]

# MOESM1_ESM Supplementary Table 2 (27 statements: Agree%, Somewhat agree%) & Table 2 grades
R2_PCTS_AND_GRADES = [
    (94, 4, "A"), (90, 8, "A"), (75, 21, "A"), (62, 27, "B"), (58, 29, "B"), (81, 17, "A"), (56, 40, "A"), (71, 25, "A"),
    (65, 29, "A"), (75, 25, "U"), (56, 37, "A"), (62, 31, "A"),
    (94, 4, "A"), (58, 38, "A"), (62, 35, "A"), (60, 35, "A"),
    (48, 37, "B"), (77, 19, "A"), (65, 31, "A"),
    (98, 2, "U"), (96, 4, "U"), (67, 27, "A"), (81, 19, "U"), (81, 19, "U"), (65, 27, "A"), (81, 17, "A"), (79, 21, "U"),
]


def norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def exact_52_rates(rows):
    ag_rates, asw_rates = [], []
    non_exact = 0
    k_ag_sum, k_asw_sum = 0, 0
    for a, sa in rows:
        ka = round(a * N_PANEL / 100.0)
        ksa = round(sa * N_PANEL / 100.0)
        if round(100.0 * ka / N_PANEL) != a or round(100.0 * ksa / N_PANEL) != sa:
            non_exact += 1
        ag_rates.append(100.0 * ka / N_PANEL)
        asw_rates.append(100.0 * (ka + ksa) / N_PANEL)
        k_ag_sum += ka
        k_asw_sum += ka + ksa
    return ag_rates, asw_rates, k_ag_sum, k_asw_sum, non_exact


def pooled_prop_p(k1, n1, k2, n2):
    p = (k1 + k2) / (n1 + n2)
    se = math.sqrt(p * (1.0 - p) * (1.0 / n1 + 1.0 / n2))
    z = (k1 / n1 - k2 / n2) / se
    return 2.0 * (1.0 - norm_cdf(abs(z)))


def log_ci_check(est, lo, hi):
    geom = math.sqrt(lo * hi)
    se_log = (math.log(hi) - math.log(lo)) / (2.0 * 1.95996398454)
    z = abs(math.log(est) - 0.5 * (math.log(lo) + math.log(hi))) / se_log
    return round(geom, 4), round(z, 4)


def main():
    t1_max_diff = 0.0
    for printed, counts in TABLE1_GROUPS.values():
        assert sum(counts) == N_PANEL
        for p, c in zip(printed, counts):
            t1_max_diff = max(t1_max_diff, abs(p - round(100.0 * c / N_PANEL)))

    r1_ag, r1_asw, r1_k_ag, r1_k_asw, r1_non = exact_52_rates(R1_PCTS)
    r2_pairs = [(a, sa) for a, sa, _ in R2_PCTS_AND_GRADES]
    r2_ag, r2_asw, r2_k_ag, r2_k_asw, r2_non = exact_52_rates(r2_pairs)

    n1 = len(R1_PCTS) * N_PANEL
    n2 = len(r2_pairs) * N_PANEL
    grade_counts = {"U": 0, "A": 0, "B": 0}
    grade_mismatches = 0
    for (a, sa, g) in R2_PCTS_AND_GRADES:
        tot = a + sa
        expected_g = "U" if tot == 100 else ("A" if tot >= 90 else "B")
        if expected_g != g:
            grade_mismatches += 1
        grade_counts[g] += 1

    baratta_paper_geom, baratta_paper_z = log_ci_check(4.02, 1.06, 5.74)
    baratta_up_geom, baratta_up_z = log_ci_check(4.02, 1.21, 13.38)

    out = {
        "declared_methods_run": {
            "table1_n52_max_round_diff": t1_max_diff,
            "r1_agree_mean_pct": round(sum(r1_ag) / len(r1_ag), 4),
            "r2_agree_mean_pct": round(sum(r2_ag) / len(r2_ag), 4),
            "r1_asa_mean_pct": round(sum(r1_asw) / len(r1_asw), 4),
            "r2_asa_mean_pct": round(sum(r2_asw) / len(r2_asw), 4),
            "pooled_agree_p": round(pooled_prop_p(r1_k_ag, n1, r2_k_ag, n2), 6),
            "pooled_asa_p": round(pooled_prop_p(r1_k_asw, n1, r2_k_asw, n2), 6),
            "non_exact_52_cells": r1_non + r2_non,
            "grade_mismatches": grade_mismatches,
            "grade_counts": grade_counts,
            "baratta_printed_geom": baratta_paper_geom,
            "baratta_printed_asymmetry_z": baratta_paper_z,
            "baratta_upstream_geom": baratta_up_geom,
            "baratta_upstream_asymmetry_z": baratta_up_z,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
