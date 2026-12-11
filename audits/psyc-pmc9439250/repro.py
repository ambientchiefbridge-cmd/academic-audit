#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic offline verification of PMC9439250 published tables and SEM summaries."""
from __future__ import annotations

import csv
from decimal import Decimal, ROUND_HALF_UP
import json
import math
from pathlib import Path
import numpy as np
from scipy import stats
from scipy.optimize import brentq


def _round2(val: float) -> float:
    return float(Decimal(str(val)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def main() -> None:
    n_total = 2587

    # 1. Table 1 categorical partitions, percentages, and exact vaccine acceptance moments
    with Path("data/table1_summary.csv").open("r", encoding="utf-8", newline="") as fh:
        t1_rows = list(csv.DictReader(fh))

    by_var: dict[str, list[dict[str, str]]] = {}
    for row in t1_rows:
        by_var.setdefault(row["variable"], []).append(row)

    max_pct_err = 0.0
    var_totals: dict[str, int] = {}
    for var_name, rows in by_var.items():
        var_totals[var_name] = sum(int(r["count"]) for r in rows)
        for r in rows:
            cnt = int(r["count"])
            rep_pct = float(r["reported_pct"])
            comp_pct = _round2((100.0 * cnt) / n_total)
            max_pct_err = max(max_pct_err, abs(comp_pct - rep_pct))

    vacc_rows = [r for r in by_var["vaccine_acceptance"] if r["likert_score"] != "NA"]
    vacc_scores = np.array([int(r["likert_score"]) for r in vacc_rows], dtype=float)
    vacc_counts = np.array([int(r["count"]) for r in vacc_rows], dtype=float)
    exact_vacc_mean = float(np.sum(vacc_scores * vacc_counts) / n_total)
    exact_vacc_var = float(np.sum(vacc_counts * ((vacc_scores - exact_vacc_mean) ** 2)) / (n_total - 1))
    exact_vacc_sd = math.sqrt(exact_vacc_var)

    # Pooled acceptance percentages claimed in Abstract / Results
    accept_n = sum(int(r["count"]) for r in vacc_rows if int(r["likert_score"]) in (4, 5))
    hesitant_n = sum(int(r["count"]) for r in vacc_rows if int(r["likert_score"]) in (1, 2))
    unsure_n = sum(int(r["count"]) for r in vacc_rows if int(r["likert_score"]) == 3)

    # 2. Table 2 moments, correlation matrix positive definiteness, NHST p-values, and unadjusted OLS/SEM paths
    with Path("data/table2_corr.csv").open("r", encoding="utf-8", newline="") as fh:
        t2_rows = list(csv.DictReader(fh))

    r_mat = np.array(
        [[float(r["r_acc"]), float(r["r_hl"]), float(r["r_att"]), float(r["r_se"])] for r in t2_rows],
        dtype=float,
    )
    eigvals = [round(float(v), 6) for v in np.linalg.eigvalsh(r_mat)]
    # Reorder [HL=1, Att=2, SE=3] -> Acc=0
    idx_pred = [1, 2, 3]
    unadj_betas = np.linalg.solve(r_mat[np.ix_(idx_pred, idx_pred)], r_mat[idx_pred, 0])

    max_corr_p = 0.0
    for i in range(4):
        for j in range(i + 1, 4):
            r_val = float(r_mat[i, j])
            t_val = r_val * math.sqrt((n_total - 2) / (1.0 - r_val * r_val))
            p_val = float(2.0 * stats.t.sf(abs(t_val), df=n_total - 2))
            max_corr_p = max(max_corr_p, p_val)

    # 3. S1 Table item means summed by construct vs Table 2 reported means
    with Path("data/s1_items.csv").open("r", encoding="utf-8", newline="") as fh:
        s1_rows = list(csv.DictReader(fh))

    item_sums: dict[str, float] = {}
    for r in s1_rows:
        item_sums[r["construct"]] = item_sums.get(r["construct"], 0.0) + float(r["reported_mean"])

    # 4. Table 3 and Fig 3 standardized path product/sum identities + RMSEA consistency
    with Path("data/table3_mediation.csv").open("r", encoding="utf-8", newline="") as fh:
        t3_rows = {r["effect"]: r for r in csv.DictReader(fh)}

    ind_att = float(t3_rows["indirect_attitude"]["fig3_a"]) * float(t3_rows["indirect_attitude"]["fig3_b"])
    ind_se = float(t3_rows["indirect_self_efficacy"]["fig3_a"]) * float(t3_rows["indirect_self_efficacy"]["fig3_b"])
    ind_sum = ind_att + ind_se
    direct_eff = float(t3_rows["direct_effect"]["reported_beta"])
    tot_eff = ind_sum + direct_eff
    indirect_share_pct = 100.0 * float(t3_rows["indirect_total"]["reported_beta"]) / float(t3_rows["total_effect"]["reported_beta"])

    ratio_chi2_df = 2.913
    rmsea_from_ratio = math.sqrt((ratio_chi2_df - 1.0) / (n_total - 1))
    ncp_lo9 = brentq(lambda lam: stats.ncx2.cdf(ratio_chi2_df * 9, 9, lam) - 0.95, 0.0, 200.0)
    ncp_hi9 = brentq(lambda lam: stats.ncx2.cdf(ratio_chi2_df * 9, 9, lam) - 0.05, 0.0, 200.0)
    rmsea_ci_df9 = [round(math.sqrt(ncp_lo9 / (9 * (n_total - 1))), 4), round(math.sqrt(ncp_hi9 / (9 * (n_total - 1))), 4)]

    vacc_mean_delta = abs(_round2(exact_vacc_mean) - float(t2_rows[0]["reported_mean"]))
    vacc_sd_delta = abs(_round2(exact_vacc_sd) - float(t2_rows[0]["reported_sd"]))
    indirect_delta = abs(round(ind_sum, 3) - float(t3_rows["indirect_total"]["reported_beta"]))
    total_delta = abs(round(tot_eff, 3) - float(t3_rows["total_effect"]["reported_beta"]))
    share_delta = abs(_round2(indirect_share_pct) - 60.22)
    rmsea_delta = abs(round(rmsea_from_ratio, 3) - 0.027)

    max_exact_stat_delta = float(max(max_pct_err, vacc_mean_delta, vacc_sd_delta, indirect_delta, total_delta, share_delta, rmsea_delta))

    out = {
        "declared_methods_run": {
            "max_exact_stat_delta": round(max_exact_stat_delta, 10),
            "table1_variable_totals": var_totals,
            "table1_max_pct_delta": round(max_pct_err, 6),
            "vaccine_accept_pct": _round2(100.0 * accept_n / n_total),
            "vaccine_hesitant_pct": _round2(100.0 * hesitant_n / n_total),
            "vaccine_unsure_pct": _round2(100.0 * unsure_n / n_total),
            "exact_vacc_mean_from_t1": round(exact_vacc_mean, 6),
            "exact_vacc_sd_from_t1": round(exact_vacc_sd, 6),
            "table2_corr_eigvals": eigvals,
            "table2_max_corr_exact_p": round(max_corr_p, 8),
            "unadjusted_sem_betas_from_t2": [round(float(x), 4) for x in unadj_betas],
            "s1_item_mean_sums": {k: round(v, 4) for k, v in item_sums.items()},
            "fig3_indirect_attitude_unrounded": round(ind_att, 6),
            "fig3_indirect_self_efficacy_unrounded": round(ind_se, 6),
            "fig3_indirect_total_unrounded": round(ind_sum, 6),
            "fig3_total_unrounded": round(tot_eff, 6),
            "indirect_share_pct": _round2(indirect_share_pct),
            "rmsea_from_chi2_df_2_913": round(rmsea_from_ratio, 6),
            "rmsea_90ci_at_df9": rmsea_ci_df9,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
