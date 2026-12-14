#!/usr/bin/env python3
"""Offline deterministic verification script for ml-pmc12461088 (Peterson et al., 2025)."""
from __future__ import annotations

import json
import math


def _norm_cdf(x: float) -> float:
    return 0.5 * math.erfc(-x / math.sqrt(2.0))


def _t_two_tailed_p(stat: float, df: int) -> float:
    """Two-tailed Student t p-value via numerical Simpson integration on (0, pi/2)."""
    # Exact identity: P(|T_df| >= t) = I_{df/(df+t^2)}(df/2, 1/2)
    # Using beta integral substitution sin^2(theta) = df/(df+t^2) is smooth & accurate cleanly in stdlib.
    x = abs(float(stat))
    if x == 0.0:
        return 1.0
    # Compute log B(df/2, 0.5)
    log_b = math.lgamma(df / 2.0) + math.lgamma(0.5) - math.lgamma((df + 1.0) / 2.0)
    # Integrate f(u) = (1 / sqrt(1 - u^2))? Better: substitute u = dt: integrate (1 + y^2/df)^(-(df+1)/2) from 0 to x
    # Tail probability for x >= 3: integrate z = 1/y from 0 to 1/x so integrand is smooth near 0
    if x > 1.5:
        n = 4000
        a, b = 0.0, 1.0 / x
        h = (b - a) / n
        total = 0.0
        for i in range(n + 1):
            z = a + i * h
            if z == 0.0:
                val = 0.0
            else:
                val = math.exp(-((df + 1.0) / 2.0) * math.log1p(1.0 / (df * z * z))) / (z * z)
            w = 1.0 if i in (0, n) else (4.0 if i % 2 == 1 else 2.0)
            total += w * val
        integral_tail = (h / 3.0) * total
        coeff = math.exp(math.lgamma((df + 1.0) / 2.0) - math.lgamma(df / 2.0)) / math.sqrt(df * math.pi)
        return min(1.0, max(0.0, 2.0 * coeff * integral_tail))
    n = 2000
    h = x / n
    total = 0.0
    for i in range(n + 1):
        y = i * h
        val = math.exp(-((df + 1.0) / 2.0) * math.log1p((y * y) / df))
        w = 1.0 if i in (0, n) else (4.0 if i % 2 == 1 else 2.0)
        total += w * val
    cdf_half = (math.exp(math.lgamma((df + 1.0) / 2.0) - math.lgamma(df / 2.0)) / math.sqrt(df * math.pi)) * (h / 3.0) * total
    return max(0.0, 1.0 - 2.0 * cdf_half)


def simulate_ba_network_counts(n_modules: int = 5, nodes_per_mod: int = 20, k: int = 4, ratio_out: float | None = None) -> dict[str, float]:
    """Exact Barabasi-Albert hierarchical modular network edge-count conservation (Methods 2.3)."""
    if ratio_out is None:
        ratio_out = (1.0 / (n_modules - 1)) / 4.0
    n_nodes = n_modules * nodes_per_mod
    # Initial clique of k nodes + (nodes_per_mod - k) nodes adding k edges each inside module
    undirected_per_mod = (k * (k - 1)) // 2 + (nodes_per_mod - k) * k
    directed_intra = 2 * n_modules * undirected_per_mod
    intra_slots = n_modules * nodes_per_mod * (nodes_per_mod - 1)
    extra_slots = n_nodes * (n_nodes - 1) - intra_slots
    density_within = directed_intra / intra_slots
    target_extra_density = density_within * ratio_out
    # BANet adds 2 directed edges per cross-module attachment until ratio >= target
    directed_extra = 0
    while (directed_extra / extra_slots) < target_extra_density:
        directed_extra += 2
    directed_total = directed_intra + directed_extra
    total_slots = n_nodes * (n_nodes - 1)
    return {
        "ba_directed_edge_count": directed_total,
        "ba_bidirectional_edge_count": directed_total // 2,
        "directed_intra_edges": directed_intra,
        "directed_extra_edges": directed_extra,
        "overall_density_pct": round(100.0 * directed_total / total_slots, 2),
        "intra_density_pct": round(100.0 * directed_intra / intra_slots, 2),
        "extra_density_pct": round(100.0 * directed_extra / extra_slots, 2),
    }


def meng_z(r1: float, r2: float, r12: float, n: int) -> tuple[float, float]:
    z1 = math.atanh(r1)
    z2 = math.atanh(r2)
    rm2 = 0.5 * (r1 * r1 + r2 * r2)
    f = min(1.0, (1.0 - r12) / (2.0 * (1.0 - rm2)))
    h = (1.0 - f * rm2) / (1.0 - rm2)
    z = (z1 - z2) * math.sqrt((n - 3) / (2.0 * (1.0 - r12) * h))
    p = min(1.0, 2.0 * _norm_cdf(-abs(z)))
    return z, p


def simulate_predict_indiv_diffs_folds(n_subjs: int = 236, k_folds: int = 10) -> dict[str, object]:
    """Reproduce empiricalAnalyses.ipynb Cell 42 cumulative kFoldsSubjs mask without array reset."""
    mask = [[False] * n_subjs for _ in range(k_folds)]
    per_floor = n_subjs // k_folds
    rem = n_subjs % k_folds
    s1 = 0
    for k in range(k_folds):
        s2 = s1 + per_floor + (1 if k < rem else 0)
        for j in range(s1, s2):
            mask[k][j] = True
        s1 = s2
    per_float = n_subjs / k_folds
    s1 = 0
    for k in range(k_folds):
        s2 = int(round((k + 1) * per_float))
        for j in range(s1, s2):
            mask[k][j] = True
        s1 = s2
    k = 0
    for s in range(n_subjs):
        mask[k][s] = True
        k += 1
        if k >= k_folds:
            k = 0
    test_sizes = [sum(1 for x in row if x) for row in mask]
    train_sizes = [n_subjs - t for t in test_sizes]
    appearances = [sum(1 for row in mask if row[s]) for s in range(n_subjs)]
    hist = {c: sum(1 for a in appearances if a == c) for c in sorted(set(appearances))}
    return {
        "train_fold_min": min(train_sizes),
        "train_fold_max": max(train_sizes),
        "test_fold_min": min(test_sizes),
        "test_fold_max": max(test_sizes),
        "subject_test_appearances_hist": hist,
    }


def main() -> None:
    ba = simulate_ba_network_counts()
    # Meng (1992) sensitivity for Table 1 Row 5 (r_partial=0.572 vs r_glasso=0.543; implied r12~0.943)
    z_n236, p_n236 = meng_z(0.572, 0.543, 0.943, 236)
    z_n64620, p_n64620 = meng_z(0.572, 0.543, 0.943, 64620)
    ts1_r9_p = _t_two_tailed_p(4.03, 531)
    folds = simulate_predict_indiv_diffs_folds(236, 10)
    # Fisher-z difference identity check: Table 1 row 2 group SF (0.250 vs 0.543) & Table 2 row 5 indiv (0.384 vs 0.808)
    delta_t1_r2_group = round(math.tanh(math.atanh(0.250) - math.atanh(0.543)), 3)
    delta_t2_r5_indiv = round(math.tanh(math.atanh(0.384) - math.atanh(0.808)), 3)

    out = {
        "declared_methods_run": {
            "ba_directed_edge_count": ba["ba_directed_edge_count"],
            "ba_density_pct": ba["overall_density_pct"],
            "ba_intra_density_pct": ba["intra_density_pct"],
            "ba_extra_density_pct": ba["extra_density_pct"],
            "table1_r2_group_sf_fisher_delta": delta_t1_r2_group,
            "table2_r5_indiv_fisher_delta": delta_t2_r5_indiv,
            "table_s1_r9_t531_403_exact_p": round(ts1_r9_p, 7),
            "meng_z_t1_r5_at_n236": round(z_n236, 2),
            "meng_p_t1_r5_at_n236": round(p_n236, 4),
            "meng_z_t1_r5_at_n64620": round(z_n64620, 2),
            "predict_indiv_diffs_train_min": folds["train_fold_min"],
            "predict_indiv_diffs_train_max": folds["train_fold_max"],
            "predict_indiv_diffs_test_appearances": folds["subject_test_appearances_hist"],
        }
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
