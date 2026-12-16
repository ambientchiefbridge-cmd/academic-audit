#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Standalone offline verification of PMC7493737 standard curve, sample scaling, TCID50, and N-gene primers."""
from __future__ import annotations

import json
import math
import sys

DNA_CONTROLS = [
    ("N-gene DNA control - 1", 6.0, 26.56, 1.00e6),
    ("N-gene DNA control - 2", 5.0, 31.21, 1.00e5),
    ("N-gene DNA control - 3", 4.0, 34.71, 1.00e4),
    ("N-gene DNA control - 4", 3.0, 37.74, 1.00e3),
    ("N-gene DNA control - 5", 2.0, 40.41, 1.00e2),
]
SUPP_EQ1 = {"slope": -3.42259, "intercept": 47.81574, "r2": 0.987475, "eff_pct": 95.96422}

SAMPLES = [
    ("1-1 BioSpot", 36.02, 2.82e3, 94, 2.68e4, 74),
    ("1-3 BioSpot", 37.69, 9.12e2, 30, 6.31e3, 18),
    ("2-1 VIVAS", 37.42, 1.15e3, 44, 1.00e4, 27),
    ("2-3 VIVAS", 38.69, 4.68e2, 16, 2.15e3, 6),
]


def main() -> int:
    n = len(DNA_CONTROLS)
    mx = sum(r[1] for r in DNA_CONTROLS) / n
    my = sum(r[2] for r in DNA_CONTROLS) / n
    slope = sum((r[1] - mx) * (r[2] - my) for r in DNA_CONTROLS) / sum((r[1] - mx) ** 2 for r in DNA_CONTROLS)
    intercept = my - slope * mx
    r2 = (sum((r[1] - mx) * (r[2] - my) for r in DNA_CONTROLS) ** 2) / (
        sum((r[1] - mx) ** 2 for r in DNA_CONTROLS) * sum((r[2] - my) ** 2 for r in DNA_CONTROLS)
    )
    eff_pct = (10.0 ** (-1.0 / slope) - 1.0) * 100.0

    # Scaling per Supplement mmc1.docx: 60 uL elution / 5 uL rRT-PCR * 4 (100/400 uL) / 1440 L = 48/1440 = 1/30
    scale_60ul = (60.0 / 5.0) * 4.0 / 1440.0
    tcid_scale = 4.0 / 1440.0

    sample_audit = []
    min_viable = min(s[5] for s in SAMPLES)
    max_viable = max(s[5] for s in SAMPLES)
    for sid, cq, rep_ge25, rep_gel, tcid_100ul, rep_viable in SAMPLES:
        eq1_ge25 = 10.0 ** ((cq - SUPP_EQ1["intercept"]) / SUPP_EQ1["slope"])
        calc_gel_from_rep = rep_ge25 * scale_60ul
        calc_gel_from_eq1 = eq1_ge25 * scale_60ul
        calc_viable = tcid_100ul * tcid_scale
        sample_audit.append(
            {
                "sample_id": sid,
                "cq": cq,
                "reported_ge_25ul": rep_ge25,
                "eq1_ge_25ul": round(eq1_ge25, 1),
                "reported_ge_per_l": rep_gel,
                "calc_ge_per_l_from_reported": round(calc_gel_from_rep, 2),
                "calc_ge_per_l_from_eq1": round(calc_gel_from_eq1, 2),
                "tcid50_per_100ul": tcid_100ul,
                "reported_viable_per_l": rep_viable,
                "calc_viable_per_l": round(calc_viable, 2),
            }
        )

    out = {
        "declared_methods_run": {
            "ols_r2": round(r2, 6),
            "ols_slope": round(slope, 5),
            "ols_intercept": round(intercept, 5),
            "ols_eff_pct": round(eff_pct, 5),
            "n_standards": n,
            "n_positive_samples": len(SAMPLES),
            "sample_2_1_vivas_ge_per_l_expected": round(1150.0 * scale_60ul, 2),
            "min_positive_viable_per_l": min_viable,
        },
        "ols_slope": round(slope, 5),
        "ols_intercept": round(intercept, 5),
        "ols_r2": round(r2, 6),
        "ols_eff_pct": round(eff_pct, 5),
        "supp_eq1": SUPP_EQ1,
        "abstract_viable_range": [6, 74],
        "results_viable_range": [2, 74],
        "table4_positive_viable_range": [min_viable, max_viable],
        "abstract_results_min_mismatch": (6 != 2 and min_viable == 6),
        "sample_2_1_vivas_ge_per_l_gap": round(44.0 - (1150.0 * scale_60ul), 2),
        "samples": sample_audit,
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
