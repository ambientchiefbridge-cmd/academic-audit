#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic sandbox verification of MOESM3_ESM.xlsx extract for ml-pmc7759466.

Primary mechanism check (Supplementary Table 20):
- Declared pipeline: count unique (CHROM, POS, REF, ALT) ClinVar P/LP variants
  with MAF > 0.05 in at least one HC-WGS population -> 41 unique variants
  (15.65% of 262; 12 unique variants annotated Uncommon or RARE in gnomAD).
- Counterfactual mechanism: count un-deduplicated rows concatenated across six
  per-population blocks (Npathogenic = {55, 66, 74, 77, 78, 85}) -> 54 rows
  (20.61% of 262; 13 row-level Uncommon/RARE entries because HBB 11:5248232 T>A
  appears twice).

Secondary deterministic checks computed from the same pinned JSON extract:
- Supplementary Table 7: Known (62) vs Novel (45) CLR selection gene counts.
- Supplementary Table 17: Pairwise HDV partition conservation (20/21 exact; MAL-BSZ delta=-9).
- Supplementary Table 18: 1,000-iteration Wilcoxon signed-rank minimum p-value floor.
- Supplementary Table 10: SMYD3 raw iHS values > 2.65 count.
- Supplementary Table 21: HBB/HLA-B*5701 frequencies and AFR == ACB-ASW duplication.
"""
from __future__ import annotations

import json
import math
from pathlib import Path


def normal_sf(z: float) -> float:
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def main() -> None:
    data_path = Path("data/moesm3_extract.json")
    payload = json.loads(data_path.read_text(encoding="utf-8"))

    # --- Supplementary Table 20: unique vs raw row count ---
    rows = payload["supp_t20_rows"]
    total_rows = len(rows)
    seen = {}
    for r in rows:
        key = (r["chrom"], r["pos"], r["ref"], r["alt"])
        seen.setdefault(key, []).append(r)

    unique_variants = len(seen)
    duplicated_variants = sum(1 for v in seen.values() if len(v) > 1)
    pop_blocks = sorted({r["n_pathogenic_pop"] for r in rows})

    row_non_common = sum(
        1 for r in rows if "uncommon" in r["gnomad"].lower() or "rare" in r["gnomad"].lower()
    )
    unique_non_common = sum(
        1
        for vs in seen.values()
        if any("uncommon" in r["gnomad"].lower() or "rare" in r["gnomad"].lower() for r in vs)
    )

    # --- Supplementary Table 7: Known vs Novel gene counts ---
    t7 = payload["supp_t7"]

    # --- Supplementary Table 17: partition conservation ---
    t17 = payload["supp_t17"]
    t17_mismatches = []
    for pair, all_val in t17["all"].items():
        part_sum = (
            t17["without_mhc_hbb"][pair]
            + t17["mhc_only"][pair]
            + t17["hbb_only"][pair]
        )
        if all_val != part_sum:
            t17_mismatches.append(
                {"pair": pair, "all": all_val, "part_sum": part_sum, "delta": all_val - part_sum}
            )

    # --- Supplementary Table 18: Wilcoxon N=1000 asymptotic floor ---
    n_perm = int(payload["supp_t18_meta"]["permutation_iterations_stated"])
    mu_w = n_perm * (n_perm + 1) / 4.0
    sigma_w = math.sqrt(n_perm * (n_perm + 1) * (2 * n_perm + 1) / 24.0)
    z_max = mu_w / sigma_w
    # Compute log10(p_one) stably via normal tail bound: erfc(x) ~ exp(-x^2) / (sqrt(pi)*x)
    log10_p_one_floor = (-(z_max * z_max) / 2.0 - math.log(math.sqrt(2.0 * math.pi) * z_max)) / math.log(10.0)

    # --- Supplementary Table 10: SMYD3 threshold check ---
    smyd3 = payload["supp_t10_smyd3"]
    c_gt_26 = sum(1 for x in smyd3["ihs_values"] if abs(x) > 2.6)
    c_gt_265 = sum(1 for x in smyd3["ihs_values"] if abs(x) > 2.65)
    n_smyd3 = len(smyd3["ihs_values"])

    # --- Supplementary Table 21: AFR == ACB-ASW check ---
    t21 = payload["supp_t21_selected"]
    afr_eq_acb_asw = t21.get("AFR") == t21.get("ACB-ASW")

    result = {
        "declared_methods_run": {
            "unique_variant_count": unique_variants,
            "pct_of_262": round(100.0 * unique_variants / 262.0, 2),
            "unique_gnomad_non_common": unique_non_common,
            "unique_gnomad_non_common_pct": round(100.0 * unique_non_common / 262.0, 2),
            "duplicated_variant_keys": duplicated_variants,
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset_row_concatenation",
            "unique_variant_count": total_rows,
            "pct_of_262": round(100.0 * total_rows / 262.0, 2),
            "row_gnomad_non_common": row_non_common,
            "row_gnomad_non_common_pct": round(100.0 * row_non_common / 262.0, 2),
            "population_block_sizes": pop_blocks,
        },
        "secondary_checks": {
            "supp_t7_known_count": t7["known_count"],
            "supp_t7_novel_count": t7["novel_count"],
            "supp_t7_novel_pct": round(100.0 * t7["novel_count"] / (t7["known_count"] + t7["novel_count"]), 2),
            "supp_t17_exact_pairs": len(t17["all"]) - len(t17_mismatches),
            "supp_t17_mismatches": t17_mismatches,
            "supp_t18_wilcoxon_n": n_perm,
            "supp_t18_wilcoxon_z_max": round(z_max, 4),
            "supp_t18_wilcoxon_log10_p_one_floor": round(log10_p_one_floor, 2),
            "supp_t10_smyd3_gt_26": f"{c_gt_26}/{n_smyd3} ({100.0 * c_gt_26 / n_smyd3:.2f}%)",
            "supp_t10_smyd3_gt_265": f"{c_gt_265}/{n_smyd3} ({100.0 * c_gt_265 / n_smyd3:.2f}%)",
            "supp_t21_afr_equals_acb_asw": afr_eq_acb_asw,
            "supp_t21_hbs_brn": t21["BRN"][1],
            "supp_t21_hbs_ssg": t21["SSG"][1],
            "supp_t21_hbs_ubs": t21["UBS"][1],
            "supp_t21_hla_bsz": t21["BSZ"][0],
        },
    }
    print(json.dumps(result))


if __name__ == "__main__":
    main()
