#!/usr/bin/env python3
"""Offline deterministic verification of evoke / evoke+ (PMC11708093) sample size and power calculation."""
from __future__ import annotations

import json
import math
from scipy import stats


def main() -> None:
    n_total = 1840
    n_arm = n_total // 2
    delta = 0.44
    placebo_decline = 2.2
    sd = 2.6
    alpha_one_sided = 0.025

    rel_diff = delta / placebo_decline
    assert abs(rel_diff - 0.20) < 1e-12

    z_crit = float(stats.norm.ppf(1.0 - alpha_one_sided))
    se_diff = sd * math.sqrt(2.0 / n_arm)
    z_eff = delta / se_diff
    power_no_dropout = float(stats.norm.cdf(z_eff - z_crit))

    dropout_sensitivity = {}
    for pct in (0, 10, 15, 20, 25):
        n_eval = round(n_arm * (1.0 - pct / 100.0))
        se_d = sd * math.sqrt(2.0 / n_eval)
        dropout_sensitivity[f"{pct}pct"] = {
            "evaluable_per_arm": n_eval,
            "power": round(float(stats.norm.cdf(delta / se_d - z_crit)), 4),
        }

    out = {
        "declared_methods_run": {
            "n_total_per_trial": n_total,
            "n_per_arm": n_arm,
            "assumed_delta_cdr_sb": delta,
            "assumed_placebo_change": placebo_decline,
            "relative_reduction": round(rel_diff, 4),
            "assumed_sd": sd,
            "one_sided_alpha": alpha_one_sided,
            "z_critical": round(z_crit, 4),
            "se_difference": round(se_diff, 5),
            "z_effect": round(z_eff, 4),
            "power_pct": round(100.0 * power_no_dropout, 2),
            "dropout_sensitivity": dropout_sensitivity,
            "combined_two_trial_enrollment": 1840 * 2,
            "moesm1_unique_countries": 40,
        }
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
