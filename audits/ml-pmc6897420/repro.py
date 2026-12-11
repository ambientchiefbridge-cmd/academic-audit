#!/usr/bin/env python3
"""Verify deposited CC-BY-4.0 FSNetwork-TTW weight table (target-type-based-weights.csv) offline."""
import csv
import json
from pathlib import Path

WEEK_AHEAD_TARGETS = ("1 wk ahead", "2 wk ahead", "3 wk ahead", "4 wk ahead")
SEASONAL_TARGETS = ("Season onset", "Season peak week", "Season peak percentage")


def main() -> None:
    csv_path = Path("data/target-type-based-weights.csv")
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    by_season_target: dict[tuple[str, str], dict[str, float]] = {}
    for row in rows:
        key = (row["season"], row["target"])
        by_season_target.setdefault(key, {})[row["component_model_id"]] = float(row["weight"])

    seasons = sorted({s for s, _ in by_season_target})
    max_simplex_err = max(abs(sum(weights.values()) - 1.0) for weights in by_season_target.values())

    max_invariance_err = 0.0
    for season in seasons:
        wk_ref = by_season_target[(season, WEEK_AHEAD_TARGETS[0])]
        for tgt in WEEK_AHEAD_TARGETS[1:]:
            for model, weight in wk_ref.items():
                max_invariance_err = max(max_invariance_err, abs(weight - by_season_target[(season, tgt)][model]))
        se_ref = by_season_target[(season, SEASONAL_TARGETS[0])]
        for tgt in SEASONAL_TARGETS[1:]:
            for model, weight in se_ref.items():
                max_invariance_err = max(max_invariance_err, abs(weight - by_season_target[(season, tgt)][model]))

    wk_1718 = by_season_target[("2017/2018", "1 wk ahead")]
    se_1718 = by_season_target[("2017/2018", "Season onset")]

    active_wk = sorted(m for m, w in wk_1718.items() if w >= 0.001)
    active_se = sorted(m for m, w in se_1718.items() if w >= 0.001)
    active_union = sorted(set(active_wk) | set(active_se))

    top_wk_model, top_wk_weight = max(wk_1718.items(), key=lambda kv: kv[1])
    top_se_model, top_se_weight = max(se_1718.items(), key=lambda kv: kv[1])
    top6_se_weights = sorted(se_1718.values(), reverse=True)[:6]
    top6_se_sum = sum(top6_se_weights)
    top6_se_min = min(top6_se_weights)

    delphi_stat_wk = wk_1718["Delphi-Stat"]
    delphi_stat_se = se_1718["Delphi-Stat"]

    max_abs_delta = float(
        max(
            abs(len(rows) - 1176),
            abs(len(by_season_target) - 56),
            abs(len(active_wk) - 8),
            abs(len(active_se) - 6),
            abs(len(active_union) - 11),
            abs(round(top_wk_weight, 2) - 0.42),
            abs(round(top_se_weight, 2) - 0.26),
            0.0 if (max_simplex_err < 1e-6 and max_invariance_err < 1e-12) else 1.0,
            0.0 if (top6_se_sum > 0.999 and round(top6_se_min, 2) >= 0.11) else 1.0,
        )
    )

    out = {
        "declared_methods_run": {
            "total_rows": len(rows),
            "season_count": len(seasons),
            "simplex_count": len(by_season_target),
            "max_simplex_err": max_simplex_err,
            "max_target_type_invariance_err": max_invariance_err,
            "week_ahead_active_count": len(active_wk),
            "top_week_ahead_model": top_wk_model,
            "top_week_ahead_weight_round2": round(top_wk_weight, 2),
            "seasonal_active_count": len(active_se),
            "top_seasonal_model": top_se_model,
            "top_seasonal_weight_round2": round(top_se_weight, 2),
            "top6_seasonal_weight_sum": round(top6_se_sum, 6),
            "top6_seasonal_min_weight": round(top6_se_min, 4),
            "unique_active_component_count": len(active_union),
            "delphi_stat_max_weight": max(delphi_stat_wk, delphi_stat_se),
            "max_abs_delta": max_abs_delta,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
