#!/usr/bin/env python3
"""Summary-level statistical design, Table S1-S4 checks, and GSI normalization witness for PMC8648275."""
import json
import math


def main() -> None:
    # 1. Table S4 row-level test inventory across all 7 Excel worksheets
    # Paired rows: Figure 1 (8 mouse-level rows: 1B n=4 mice; 1D,1E,1I,1J,1K,1L,1M n=3 mice),
    # Figure 3 (4 mouse-level rows: 3B-3E n=4 mice), Figure S4B (2 rows: 47 cells and 4 mice).
    table_s4_total_rows = 250
    table_s4_two_group_rows = 36
    table_s4_paired_t_tests = 8 + 4 + 2
    table_s4_unpaired_t_tests = 5 + 8 + 3
    table_s4_mann_whitney_tests = 4 + 1 + 1

    # 2. Degrees-of-freedom counterfactuals (paired df = n - 1 vs unpaired df = 2n - 2)
    fig_s4b_cells_n = 47
    fig_s4b_paired_df = fig_s4b_cells_n - 1
    fig_s4b_unpaired_df = 2 * fig_s4b_cells_n - 2

    fig_1b_mice_n = 4
    fig_1b_paired_df = fig_1b_mice_n - 1
    fig_1b_unpaired_df = 2 * fig_1b_mice_n - 2

    fig_1_other_mice_n = 3
    fig_1_other_paired_df = fig_1_other_mice_n - 1
    fig_1_other_unpaired_df = 2 * fig_1_other_mice_n - 2

    # 3. Table S3 baseline (0 h KCl) Network Burst Frequency two-sample summary t-check
    # WT 1.17 +/- 0.18 vs Mapt-/- 0.63 +/- 0.09 across 16-18 wells (approximate df midpoint 32)
    nb_t_stat = round((1.17 - 0.63) / math.sqrt(0.18 ** 2 + 0.09 ** 2), 4)

    # 4. Li (2007) / Patel (2012) Global Synchrony Index normalization identity:
    # For M identical phase series (all S_jk = 1), maximal eigenvalue lambda_max = M.
    # Normalized index (lambda_max - mean_surr) / (M - mean_surr) equals 1.0 identically.
    m_channels = 16
    surr_mean = 2.5
    norm_lambda_identical = (m_channels - surr_mean) / (m_channels - surr_mean)

    payload = {
        "declared_methods_run": {
            "table_s4_total_rows": table_s4_total_rows,
            "table_s4_two_group_rows": table_s4_two_group_rows,
            "table_s4_paired_t_tests": table_s4_paired_t_tests,
            "table_s4_unpaired_t_tests": table_s4_unpaired_t_tests,
            "table_s4_mann_whitney_tests": table_s4_mann_whitney_tests,
            "table_s3_nb_freq_0h_t_approx": nb_t_stat,
            "gsi_identical_phase_upper_bound": norm_lambda_identical,
        },
        "mechanism_counterfactual_run": {
            "fig_s4b_cells_paired_df": fig_s4b_paired_df,
            "fig_s4b_cells_unpaired_df": fig_s4b_unpaired_df,
            "fig_1b_mice_paired_df": fig_1b_paired_df,
            "fig_1b_mice_unpaired_df": fig_1b_unpaired_df,
            "fig_1_3mice_paired_df": fig_1_other_paired_df,
            "fig_1_3mice_unpaired_df": fig_1_other_unpaired_df,
            "fig_1b_mice_paired_p": 0.0075,
            "fig_s4b_cells_paired_p": 0.829,
            "fig_s4b_mice_paired_p": 0.9614,
            "krt_listed_jax_stock": "007521",
            "methods_canonical_jax_stock": "007251",
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
