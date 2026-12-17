#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic summary verification script for PMC5384438 (Sheahan & Barrett, 2017)."""
from __future__ import annotations

import json
import math
from statistics import NormalDist


def main() -> None:
    norm = NormalDist()

    # Table 1: LSMS-ISA overall and main-season cultivation sample totals and unweighted country means
    t1_all_hh = [3969, 12271, 3968, 5000, 3924, 2716]
    t1_all_rural = [98.9, 84.4, 61.2, 59.0, 69.1, 83.5]
    t1_sub_hh = [2852, 10086, 2208, 2939, 2372, 2108]
    t1_sub_pct = [86.6, 83.2, 77.9, 49.9, 66.6, 73.8]
    t1_sub_rural = [99.7, 93.5, 93.8, 84.6, 85.9, 93.7]
    t1_plots = [23051, 18598, 6109, 5546, 4794, 4289]

    assert sum(t1_all_hh) == 31848
    assert round(sum(t1_all_rural) / 6, 1) == 76.0
    assert sum(t1_sub_hh) == 22565
    assert round(sum(t1_sub_pct) / 6, 1) == 73.0
    assert round(sum(t1_sub_rural) / 6, 1) == 91.9
    assert sum(t1_plots) == 62387

    # Table 2: Inorganic fertilizer unweighted cross-country column means
    t2_cols = {
        "fao_n": ([10.4, 23.1, 0.3, 2.0, 4.4, 0.7], 6.8),
        "fao_p": ([10.8, 4.5, 0.1, 0.3, 0.6, 0.3], 2.8),
        "fao_k": ([0.0, 4.3, 0.1, 0.3, 0.7, 0.3], 1.0),
        "fao_nut": ([21.2, 31.9, 0.5, 2.6, 5.7, 1.3], 10.5),
        "pct_using": ([55.5, 77.3, 17.0, 41.4, 16.9, 3.2], 35.2),
        "all_tot": ([45.0, 146.0, 4.5, 128.2, 16.2, 1.2], 56.9),
        "all_nut": ([25.2, 56.3, 1.7, 64.3, 7.7, 0.7], 26.0),
        "usr_tot": ([81.0, 188.8, 26.3, 310.1, 95.6, 37.5], 123.2),
        "usr_n": ([23.0, 53.1, 7.6, 93.9, 32.0, 11.5], 36.9),
        "usr_p": ([22.5, 19.4, 2.6, 30.8, 7.0, 8.3], 15.1),
        "usr_k_4": ([0.4, 30.8, 6.6, 1.0], 9.7),
        "usr_nut": ([45.5, 72.8, 10.3, 155.5, 45.6, 20.7], 58.4),
    }
    for key, (vals, target) in t2_cols.items():
        mean_val = sum(vals) / len(vals)
        assert abs(mean_val - target) <= 0.05 + 1e-9, f"{key}: {mean_val} vs {target}"

    # Table 3 & Table 4 unweighted country means
    t3_pct = [30.5, 3.0, 7.8, 33.0, 12.5, 10.7]
    assert round((sum(t3_pct) / 6) + 1e-9, 1) == 16.3
    t4_land = [163087, 4090, 136383, 274681, 239493, 174972]
    t4_pct_land = [1.3, 0.2, 1.4, 2.5, 1.8, 3.5]
    t4_pct_hh = [8.7, 0.4, 6.9, 4.1, 3.6, 3.9]
    assert round(sum(t4_land) / 6) == 165451
    assert round(sum(t4_pct_land) / 6, 1) == 1.8
    assert round(sum(t4_pct_hh) / 6, 1) == 4.6

    # Table 5 interval bounds for reported country averages including Malawi (<0.1%)
    own_4 = [0.3, 1.6, 2.2, 0.2]
    rent_3 = [0.2, 3.0, 0.5]
    own_5_bounds = [sum(own_4) / 5.0, (sum(own_4) + 0.1) / 5.0]
    rent_4_bounds = [sum(rent_3) / 4.0, (sum(rent_3) + 0.1) / 4.0]
    equip_own = [73.6, 0.8, 77.5, 9.4, 16.4, 13.6]
    equip_rent = [1.1, 13.6, 19.1, 15.1]
    tract_cnt = [707, 6286, 449688, 170250, 11574]
    assert round(sum(tract_cnt) / 5) == 127701
    assert round(sum(equip_own) / 6, 1) == 31.9
    assert round(sum(equip_rent) / 4, 1) == 12.2

    # Table 7 Shapley partition and normal z-statistics across 14 continuous predictors
    shapley_groups = {
        "biophysical": [0.99, 7.98, 2.40, 1.23, 11.30],
        "socioeconomic": [2.55, 0.27, 0.63, 0.18],
        "farm_characteristics": [1.02, 1.49, 2.09, 11.85],
        "market_accessibility": [8.23, 1.06, 0.45, 0.89],
        "country_dummies": [45.40],
    }
    group_totals = {k: round(sum(v), 2) for k, v in shapley_groups.items()}
    shapley_total_pct = round(sum(group_totals.values()), 2)

    t7_predictors = [
        ("precipitation", 0.0000356, 0.000012, 0.01, "<"),
        ("elevation", 0.000346, 0.00000962, 0.01, "<"),
        ("max_evi", -0.05217, 0.0562836, 0.10, ">"),
        ("female_head", -0.02466, 0.0067751, 0.01, "<"),
        ("hh_size", 0.012796, 0.0011004, 0.01, "<"),
        ("dep_ratio", -0.00387, 0.0033838, 0.10, ">"),
        ("land_ha", -0.00052, 0.0013721, 0.10, ">"),
        ("num_crops", 0.024381, 0.0017476, 0.01, "<"),
        ("cash_crop", 0.043524, 0.0065025, 0.01, "<"),
        ("maize_produced", -0.10684, 0.0079161, 0.01, "<"),
        ("dist_market", -0.00044, 0.0000889, 0.01, "<"),
        ("dist_road", -0.00048, 0.0001854, 0.05, "<"),
        ("fert_price", 0.000092, 0.0003704, 0.10, ">"),
        ("grain_price", 0.50949, 0.0736567, 0.01, "<"),
    ]
    road_p_at_000475 = 2.0 * (1.0 - norm.cdf(abs(-0.000475 / 0.0001854)))
    all_t7_pass = True
    for name, beta, se, thresh, op in t7_predictors:
        z = abs(beta) / se
        p_val = 2.0 * (1.0 - norm.cdf(z))
        if name == "dist_road":
            assert road_p_at_000475 >= 0.01 and p_val < 0.05
        elif op == "<":
            assert p_val < thresh, f"{name}: {p_val} >= {thresh}"
        else:
            assert p_val > thresh, f"{name}: {p_val} <= {thresh}"

    payload = {
        "declared_methods_run": {
            "shapley_total_pct": shapley_total_pct,
            "group_totals": group_totals,
            "table1_all_hh": sum(t1_all_hh),
            "table1_sub_hh": sum(t1_sub_hh),
            "table1_plots": sum(t1_plots),
            "table5_own_5country_bounds": own_5_bounds,
            "table5_rent_4country_bounds": rent_4_bounds,
            "all_14_table7_continuous_predictors_consistent": all_t7_pass,
        }
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
