#!/usr/bin/env python3
"""Deterministic reproduction of Supplementary Figures 4f-h and 1h from SourceData.xlsx CSV extract.

For normalized RT-qPCR panels where the control group is fixed at [1, 1, 1] (zero variance),
declared_methods_run reports the non-degenerate one-sample t-test (df = 2 vs mu0 = 1.0) and
mechanism_counterfactual_run reports the degenerate unpaired two-sample Student t-test (df = 4),
which reproduces every printed p-value on page 7 of MOESM1_ESM.pdf.

License: Apache-2.0
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np
from scipy import stats


def main() -> None:
    csv_path = Path("data/supp_fig4_rtqpcr.csv")
    groups: dict[tuple[str, str], dict[str, list[float]]] = {}
    printed_p: dict[tuple[str, str], str] = {}
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            key = (row["panel"], row["target"])
            groups.setdefault(key, {}).setdefault(row["group"], []).append(float(row["value"]))
            printed_p[key] = row["printed_p"]

    summary: dict[str, dict[str, float | str]] = {}
    for (panel, target), gmap in sorted(groups.items()):
        names = list(gmap.keys())
        ctrl = np.array(gmap[names[0]], dtype=float)
        trt = np.array(gmap[names[1]], dtype=float)
        t_eq, p_df4 = stats.ttest_ind(ctrl, trt, equal_var=True)
        entry: dict[str, float | str] = {
            "panel": panel,
            "printed_p": printed_p[(panel, target)],
            "control_sd": round(float(ctrl.std(ddof=1)), 6),
            "treated_mean": round(float(trt.mean()), 6),
            "treated_sd": round(float(trt.std(ddof=1)), 6),
            "t_stat": round(float(abs(t_eq)), 6),
            "unpaired_df4_p": round(float(p_df4), 6),
        }
        if np.allclose(ctrl, 1.0):
            _, p_df2 = stats.ttest_1samp(trt, 1.0)
            _, p_log2 = stats.ttest_1samp(np.log2(trt), 0.0)
            entry["onesample_df2_p"] = round(float(p_df2), 6)
            entry["log2_onesample_df2_p"] = round(float(p_log2), 6)
        summary[f"{panel}_{target}"] = entry

    out = {
        "declared_methods_run": {
            "adam17_p": summary["4h_ADAM17"]["onesample_df2_p"],
            "psenen_p": summary["4h_PSENEN"]["onesample_df2_p"],
            "hey1_p": summary["4h_HEY1"]["onesample_df2_p"],
            "supp1h_tear_volume_p": summary["1h_tear_volume_mm"]["unpaired_df4_p"],
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "mechanism_description": "Unpaired two-sample equal-variance Student t-test (df=4) treating constant normalized [1, 1, 1] control replicates as three independent zero-variance observations",
            "adam17_p": summary["4h_ADAM17"]["unpaired_df4_p"],
            "psenen_p": summary["4h_PSENEN"]["unpaired_df4_p"],
            "hey1_p": summary["4h_HEY1"]["unpaired_df4_p"],
            "prdm1_p": summary["4f_PRDM1"]["unpaired_df4_p"],
            "s100b_p": summary["4g_S100B"]["unpaired_df4_p"],
            "hes1_p": summary["4h_HES1"]["unpaired_df4_p"],
            "nrarp_p": summary["4h_NRARP"]["unpaired_df4_p"],
        },
        "summary_by_target": summary,
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
