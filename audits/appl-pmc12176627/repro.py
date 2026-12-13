# SPDX-License-Identifier: Apache-2.0
"""Deterministic re-execution of the 2093-2097 global calorie damage slope (Fig. 3d).

Reads the Zenodo/GitLab Fig. 3d CSV projection dataset (`2095_calorie_loss_flipped-True.csv`),
applies the Supplementary Information section G.1 filter excluding incomplete ACCESS1-0 RCP 8.5
rows and missing surrogate_GFDL-ESM2G_06 RCP 4.5 rows, and fits the no-intercept OLS regression
of global calorie production loss (kcal) on global mean surface temperature anomaly (delta GMST).
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path


def _locate_csv() -> Path:
    candidates = [
        Path("2095_calorie_loss_flipped-True.csv"),
        Path("data/2095_calorie_loss_flipped-True.csv"),
    ]
    for cand in candidates:
        if cand.is_file():
            return cand
    raise FileNotFoundError("Could not locate 2095_calorie_loss_flipped-True.csv")


def main() -> None:
    csv_path = _locate_csv()
    xs: list[float] = []
    ys: list[float] = []
    dropped_access = 0
    dropped_missing = 0

    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            if row["rcp"] == "rcp85" and row["gcm"] == "ACCESS1-0":
                dropped_access += 1
                continue
            d_raw = (row["damages"] or "").strip()
            a_raw = (row["anomaly"] or "").strip()
            if not d_raw or not a_raw:
                dropped_missing += 1
                continue
            xs.append(float(a_raw))
            ys.append(float(d_raw))

    n = len(xs)
    if n < 2:
        raise ValueError(f"Expected >= 2 observations, got {n}")

    sxx = sum(x * x for x in xs)
    sxy = sum(x * y for x, y in zip(xs, ys))
    beta = sxy / sxx
    rss = sum((y - beta * x) ** 2 for x, y in zip(xs, ys))
    df = n - 1
    se = math.sqrt((rss / df) / sxx)
    t_stat = beta / se
    z_95 = 1.959963984540054
    ci_low = beta - z_95 * se
    ci_high = beta + z_95 * se

    out = {
        "declared_methods_run": {
            "slope_1e14_kcal": round(beta / 1e14, 6),
            "se_1e14_kcal": round(se / 1e14, 6),
            "ci95_low_1e14": round(ci_low / 1e14, 6),
            "ci95_high_1e14": round(ci_high / 1e14, 6),
            "t_stat": round(t_stat, 4),
            "df_resid": df,
            "n_obs": n,
            "dropped_access1_rcp85": dropped_access,
            "dropped_missing": dropped_missing,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
