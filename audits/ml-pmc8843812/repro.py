#!/usr/bin/env python3
"""Deterministic summation check across Fig. 3 boundary and gene partitions for ml-pmc8843812 (Apache-2.0)."""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path


def main() -> None:
    data_path = Path(__file__).resolve().parent / "data" / "fig3_partitions.csv"
    grouped: dict[str, dict[str, int]] = defaultdict(lambda: {"reported_total": 0, "actual_sum": 0})
    with data_path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            panel = row["panel"]
            grouped[panel]["reported_total"] = int(row["reported_total"])
            grouped[panel]["actual_sum"] += int(row["count"])

    deltas = {
        panel: vals["actual_sum"] - vals["reported_total"]
        for panel, vals in grouped.items()
    }
    right_abs_discrepancy = float(abs(deltas["Fig3g_right"]))
    other_max_abs = float(max(abs(v) for k, v in deltas.items() if k != "Fig3g_right"))

    payload = {
        "declared_methods_run": {
            "fig3g_right_reported_n": grouped["Fig3g_right"]["reported_total"],
            "fig3g_right_actual_sum": grouped["Fig3g_right"]["actual_sum"],
            "fig3g_right_abs_discrepancy": right_abs_discrepancy,
            "fig3g_left_delta": deltas["Fig3g_left"],
            "fig3b_delta": deltas["Fig3b"],
            "fig3i_day2_delta": deltas["Fig3i_day2"],
            "fig3i_day30_delta": deltas["Fig3i_day30"],
            "clean_panels_max_abs_delta": other_max_abs,
        },
        "mechanism_counterfactual_run": {
            "panel_deltas": deltas,
            "ctcf_share_reported_pct": round(100.0 * grouped["Fig3g_right"]["reported_total"] / grouped["Fig3g_left"]["reported_total"], 2),
            "ctcf_share_actual_pct": round(100.0 * grouped["Fig3g_right"]["actual_sum"] / grouped["Fig3g_left"]["reported_total"], 2),
        },
    }
    print(json.dumps(payload))


if __name__ == "__main__":
    main()
