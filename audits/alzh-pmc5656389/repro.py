#!/usr/bin/env python3
"""Deterministic reproduction of Extended Data Table 1 and Figure 4c / Figure 1g / Ext Data Fig 6a statistics."""
from __future__ import annotations

import json
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
from scipy import stats


def load_table1(xml_path: Path) -> dict[str, dict[str, list[float]]]:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    rows: dict[str, dict[str, list[float]]] = {}
    for tw in root.findall(".//table-wrap"):
        for tr in tw.findall(".//tr"):
            cells = [" ".join("".join(td.itertext()).split()) for td in tr]
            if len(cells) >= 4 and cells[1] and cells[1] != "Dilution Factor":
                name, c40, c42 = cells[0], cells[2], cells[3]
                v40 = [float(x) for x in c40.split(",") if x.strip()] if c40 not in ("N/A", "") else []
                v42 = [float(x) for x in c42.split(",") if x.strip()] if c42 not in ("N/A", "") else []
                rows[name] = {"v40": v40, "v42": v42}
    return rows


def main() -> None:
    rows = load_table1(Path("PMC5656389_fullText.xml"))

    # 1. Figure 4c: 1-hr VC light flicker (7-group one-way ANOVA + Tukey HSD vs 2-group subset t-test)
    vc_groups = [
        "Dark 1 hr VC",
        "Light 1 hr VC",
        "20 Hz 1 hr VC",
        "40 Hz 1 hr VC",
        "80 Hz 1 hr VC",
        "40 Hz + PTX 1 hr VC",
        "Random 1 hr VC",
    ]
    vc42 = [np.array(rows[g]["v42"], dtype=float) for g in vc_groups]
    vc40 = [np.array(rows[g]["v40"], dtype=float) for g in vc_groups]

    f42, p_anova42 = stats.f_oneway(*vc42)
    tuk42 = stats.tukey_hsd(*vc42)
    dun42 = stats.dunnett(*vc42[1:], control=vc42[0])
    _, p_ttest42 = stats.ttest_ind(vc42[0], vc42[3], equal_var=True)

    f40, p_anova40 = stats.f_oneway(*vc40)
    tuk40 = stats.tukey_hsd(*vc40)
    dun40 = stats.dunnett(*vc40[1:], control=vc40[0])
    _, p_ttest40 = stats.ttest_ind(vc40[0], vc40[3], equal_var=True)

    # 2. Constant 0.765 ratio & -0.1-shifted half-array duplication in Dark 1 hr VC & 40 Hz 1 hr VC
    d40 = np.array(rows["Dark 1 hr VC"]["v40"])
    d42 = np.array(rows["Dark 1 hr VC"]["v42"])
    f40_arr = np.array(rows["40 Hz 1 hr VC"]["v40"])
    f42_arr = np.array(rows["40 Hz 1 hr VC"]["v42"])

    r_40hz, p_r40hz = stats.pearsonr(f40_arr, f42_arr)
    ratio_40hz = f40_arr / f42_arr
    ratio_dark_first6 = d40[:6] / d42[:6]
    half_diff_dark42 = d42[:6] - d42[6:]

    pct_red_vc40 = (1.0 - f40_arr.mean() / d40.mean()) * 100.0
    pct_red_vc42 = (1.0 - f42_arr.mean() / d42.mean()) * 100.0

    # 3. APP/PS1 (Ext Data Fig 6a vs text claims 20.80% and 37.68%)
    da40, fa40 = np.array(rows["Dark APP/PS1"]["v40"]), np.array(rows["40 Hz APP/PS1"]["v40"])
    da42, fa42 = np.array(rows["Dark APP/PS1"]["v42"]), np.array(rows["40 Hz APP/PS1"]["v42"])
    app_red40 = (1.0 - fa40.mean() / da40.mean()) * 100.0
    app_red42 = (1.0 - fa42.mean() / da42.mean()) * 100.0
    _, p_app40 = stats.ttest_ind(da40, fa40, equal_var=True)
    _, p_app42 = stats.ttest_ind(da42, fa42, equal_var=True)

    out = {
        "declared_methods_run": {
            "method": "7-group one-way ANOVA + Tukey HSD (per Fig. 4c caption & Methods)",
            "total_n": int(sum(len(x) for x in vc42)),
            "anova_f_ab42": round(float(f42), 6),
            "anova_p_ab42": round(float(p_anova42), 6),
            "dark_vs_40hz_p_value": round(float(tuk42.pvalue[0, 3]), 6),
            "dunnett_p_ab42": round(float(dun42.pvalue[2]), 6),
            "tukey_p_ab40": round(float(tuk40.pvalue[0, 3]), 6),
            "dunnett_p_ab40": round(float(dun40.pvalue[2]), 6),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_arm_subset_t_test",
            "method": "2-group unpaired Student t-test dropping 5 ANOVA comparator arms (Light, 20 Hz, 80 Hz, 40 Hz+PTX, Random)",
            "subset_n": int(len(vc42[0]) + len(vc42[3])),
            "dark_vs_40hz_p_value": round(float(p_ttest42), 6),
            "ttest_p_ab40": round(float(p_ttest40), 6),
        },
        "additional_table1_diagnostics": {
            "vc_1hr_pct_reduction_ab40": round(float(pct_red_vc40), 4),
            "vc_1hr_pct_reduction_ab42": round(float(pct_red_vc42), 4),
            "vc_40hz_pearson_r_ab40_ab42": round(float(r_40hz), 8),
            "vc_40hz_ratio_range": [round(float(ratio_40hz.min()), 5), round(float(ratio_40hz.max()), 5)],
            "vc_dark_first6_ratio_range": [round(float(ratio_dark_first6.min()), 5), round(float(ratio_dark_first6.max()), 5)],
            "vc_dark_ab42_half_diff": [round(float(x), 3) for x in half_diff_dark42],
            "app_ps1_pct_reduction_ab40": round(float(app_red40), 2),
            "app_ps1_p_ab40": round(float(p_app40), 6),
            "app_ps1_pct_reduction_ab42": round(float(app_red42), 2),
            "app_ps1_p_ab42": round(float(p_app42), 6),
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
