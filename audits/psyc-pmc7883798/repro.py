#!/usr/bin/env python3
"""Deterministic verification of worked factor-loading and correlation-matrix arithmetic in PMC7883798."""
from __future__ import annotations

import json
import math


def main() -> None:
    # Paragraph 1: 20-item full correlation matrix size (20 x 20) vs unique off-diagonal pairs
    n_items = 20
    full_matrix_entries = n_items * n_items
    unique_offdiag_pairs = n_items * (n_items - 1) // 2

    # Paragraph 5: Four items with printed Factor 1 loadings [0.86, 0.75, 0.66, 0.58]
    loadings = [0.86, 0.75, 0.66, 0.58]
    printed_item_pcts = [74, 56, 43, 33]
    printed_eigenvalue = 2.1
    printed_prop_var = 0.52

    exact_sq = [round(x * x, 6) for x in loadings]
    exact_pcts = [round(v * 100.0, 2) for v in exact_sq]
    item_pct_abs_deltas = [round(abs(ep - pp), 2) for ep, pp in zip(exact_pcts, printed_item_pcts)]

    exact_eigenvalue = sum(x * x for x in loadings)
    printed_pct_sum_eigenvalue = sum(p / 100.0 for p in printed_item_pcts)
    prop_from_exact_eigenvalue = exact_eigenvalue / len(loadings)
    prop_from_printed_eigenvalue = printed_eigenvalue / len(loadings)

    # Sensitivity check: unrounded latent loadings that round to [0.86, 0.75, 0.66, 0.58] at 2 decimals
    latent_loadings = [0.8602, 0.7483, 0.6588, 0.5787]
    latent_rounded_2dec = [round(x, 2) for x in latent_loadings]
    latent_sq_pcts_rounded = [round(x * x * 100.0) for x in latent_loadings]
    latent_eigenvalue = sum(x * x for x in latent_loadings)
    latent_prop = latent_eigenvalue / len(latent_loadings)

    declared_run = {
        "matrix_entries_20x20": full_matrix_entries,
        "unique_offdiag_pairs_20": unique_offdiag_pairs,
        "exact_squared_loadings": exact_sq,
        "exact_variance_pct": exact_pcts,
        "item_pct_abs_deltas": item_pct_abs_deltas,
        "max_item_pct_delta": max(item_pct_abs_deltas),
        "exact_eigenvalue": round(exact_eigenvalue, 4),
        "printed_pct_sum_eigenvalue": round(printed_pct_sum_eigenvalue, 2),
        "rounded_eigenvalue_1dec": round(exact_eigenvalue, 1),
        "prop_from_exact_eigenvalue": round(prop_from_exact_eigenvalue, 6),
        "prop_from_printed_eigenvalue": round(prop_from_printed_eigenvalue, 4),
        "rounded_prop_2dec": round(prop_from_exact_eigenvalue, 2),
        "max_eigenvalue_and_prop_delta": round(
            max(
                abs(round(exact_eigenvalue, 1) - printed_eigenvalue),
                abs(round(prop_from_exact_eigenvalue, 2) - printed_prop_var),
                abs(exact_eigenvalue - printed_eigenvalue),
                abs(prop_from_exact_eigenvalue - printed_prop_var),
            ),
            6,
        ),
        "latent_loadings_2dec_match": latent_rounded_2dec == loadings,
        "latent_sq_pcts_match": latent_sq_pcts_rounded == printed_item_pcts,
        "latent_eigenvalue_1dec": round(latent_eigenvalue, 1),
        "latent_prop_2dec": round(latent_prop, 2),
    }

    payload = {
        "declared_methods_run": declared_run,
        "mechanism_counterfactual_run": {
            "matrix_entries_20x20": full_matrix_entries,
            "max_eigenvalue_and_prop_delta": round(
                max(
                    abs(round(latent_eigenvalue, 1) - printed_eigenvalue),
                    abs(round(latent_prop, 2) - printed_prop_var),
                    abs(latent_prop - printed_prop_var),
                ),
                6,
            ),
            "note": "Unrounded latent loadings consistent with 2-decimal display reconcile every integer percentage, eigenvalue (2.1), and proportion of variance (0.52).",
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
