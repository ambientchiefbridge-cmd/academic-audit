#!/usr/bin/env python3
"""Summary-level arithmetic and pooling verification for VITAL-HF (PMC13050095 / NCT05602454)."""
import json
import math


def main() -> None:
    n_all = 178
    n_uc = 88
    n_di = 90

    # 1. Table 1 Loop diuretics conservation break
    loop_uc = 59
    loop_di = 45
    loop_all_printed = 108
    loop_sum = loop_uc + loop_di
    loop_sum_pct = round(100.0 * loop_sum / n_all, 2)

    # 2. Table 1 Hydralazine/nitrates pooled percentage
    hydral_all = 10
    hydral_pct_exact = round(100.0 * hydral_all / n_all, 4)

    # 3. Results baseline quadruple-therapy text check ("Seventy-seven (15.2%)")
    quad_77_pct = round(100.0 * 77 / n_all, 2)
    quad_27_pct = round(100.0 * 27 / n_all, 2)

    # 4. Baseline eGFR < 60 missing-lab denominator consistency (Discussion reports 25.1%)
    egfr_all = 43
    egfr_n171_pct = round(100.0 * egfr_all / 171, 2)

    # 5. Pooled baseline KCMO and HFC means and within+between pooled SDs
    kcmo_pooled_mean = round((n_uc * 23.6 + n_di * 24.9) / n_all, 4)
    kcmo_ss = (
        (n_uc - 1) * (15.7 ** 2)
        + (n_di - 1) * (12.5 ** 2)
        + n_uc * ((23.6 - kcmo_pooled_mean) ** 2)
        + n_di * ((24.9 - kcmo_pooled_mean) ** 2)
    )
    kcmo_pooled_sd = round(math.sqrt(kcmo_ss / (n_all - 1)), 4)

    hfc_pooled_mean = round((n_uc * 4.8 + n_di * 5.2) / n_all, 4)

    # 6. Supplemental Table S2 Win Ratio reconstruction from component win/loss shares
    wins_pct = 1.7 + 8.1 + 43.6
    losses_pct = 2.2 + 5.3 + 24.8
    win_ratio_calc = round(wins_pct / losses_pct, 4)

    payload = {
        "declared_methods_run": {
            "pooled_kcmo_mean": kcmo_pooled_mean,
            "pooled_kcmo_sd": kcmo_pooled_sd,
            "pooled_hfc_mean": hfc_pooled_mean,
            "loop_diuretic_arm_sum": loop_sum,
            "hydralazine_all_pct_exact": hydral_pct_exact,
            "win_ratio_recomputed": win_ratio_calc,
        },
        "mechanism_counterfactual_run": {
            "loop_diuretics_printed_all": loop_all_printed,
            "loop_diuretics_arm_sum": loop_sum,
            "loop_diuretics_gap_n": loop_all_printed - loop_sum,
            "loop_diuretics_sum_pct": loop_sum_pct,
            "hydralazine_printed_pct": 5.3,
            "hydralazine_exact_pct": hydral_pct_exact,
            "quad_if_77_of_178_pct": quad_77_pct,
            "quad_if_27_of_178_pct": quad_27_pct,
            "egfr_if_43_of_171_pct": egfr_n171_pct,
            "abstract_lsm_diff_ci_upper": 1.34,
            "results_lsm_diff_ci_upper": 1.4,
            "table2_di_lsm": 2.1,
            "results_di_lsm": 2.0,
            "fig3_di_bracket_change": 2.2,
            "table2_di_raw_change": 2.0,
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
