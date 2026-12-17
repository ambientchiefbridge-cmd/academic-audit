#!/usr/bin/env python3
"""Deterministic verification of Wilcoxon invariants, survey proportions, and Table 2 vs Results consistency."""
from __future__ import annotations

import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path


def quantile_linear(sorted_vals: list[float], q: float) -> float:
    """Compute linear-interpolated sample quantile matching numpy default percentile."""
    n = len(sorted_vals)
    pos = q * (n - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    frac = pos - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def wilcoxon_exact_two_sided_all_pos(non_zero_n: int) -> float:
    """Exact two-sided Wilcoxon signed-rank probability when all non-zero pairs share sign."""
    return 2.0 / (2.0 ** non_zero_n)


def main() -> None:
    xml_root = ET.parse(Path("PMC13558137_fullText.xml")).getroot()
    xml_txt = " ".join(" ".join(xml_root.itertext()).split())

    # Extract Table 1 screening medians
    m_scr = re.search(r"Screening for eating disorders\s+([0-9.]+)\s+\[[^\]]+\]\s+([0-9.]+)\s+\[[^\]]+\]\s+\+([0-9.]+)", xml_txt)
    if not m_scr:
        raise RuntimeError("Missing Table 1 screening comfort row in JATS XML")
    pre_scr, post_scr, hl_scr = float(m_scr.group(1)), float(m_scr.group(2)), float(m_scr.group(3))

    # Extract Table 2 row 2 positive-screening cells and Results section 3.3 follow-up median
    m_t2_pos = re.search(r"Screened Positive/Diagnosed\s*\(\s*n\s*=\s*11\s*\)\s*([0-9]+)%\s*\[[^\]]+\]\s*([0-9]+)%\s*\[[^\]]+\]\s*\+([0-9]+)\s*pp", xml_txt)
    m_res_pos = re.search(r"median remained at\s*([0-9]+)%\s*in both the baseline", xml_txt)
    if not (m_t2_pos and m_res_pos):
        raise RuntimeError("Missing Table 2 row 2 or Results median sentence in JATS XML")

    t2_pre_pct = int(m_t2_pos.group(1))
    t2_post_pct = int(m_t2_pos.group(2))
    t2_chg_pp = int(m_t2_pos.group(3))
    res_pos_med_pct = int(m_res_pos.group(1))

    # Extract sample-flow counts from Results 3.1
    m_flow = re.search(
        r"Of\s*(\d+)\s*physicians enrolled.*?(\d+)\s*\(71\.4%\).*?(\d+)\s*\(20\.0%\).*?(\d+)\s*\(65\.7%\).*?(\d+)\s*participants were included.*?only the baseline survey\s*\(\s*n\s*=\s*(\d+)\).*?only the follow-up survey\s*\(\s*n\s*=\s*(\d+)\)",
        xml_txt,
    )
    if not m_flow:
        raise RuntimeError("Missing Results 3.1 participant counts")
    enrolled = int(m_flow.group(1))
    s1_n, s2_n, s3_n = int(m_flow.group(2)), int(m_flow.group(3)), int(m_flow.group(4))
    paired_n, s1_only, s3_only = int(m_flow.group(5)), int(m_flow.group(6)), int(m_flow.group(7))

    # Verify reported completion, trigger, and tool-adoption percentages to exact integer counts
    prop_checks = [
        (s1_n, enrolled, 71.4, 1),
        (s2_n, enrolled, 20.0, 1),
        (s3_n, enrolled, 65.7, 1),
        (24, s1_n, 96, 0),
        (23, s1_n, 92, 0),
        (21, s1_n, 84, 0),
        (18, s1_n, 72, 0),
        (10, s1_n, 40, 0),
        (15, s3_n, 65, 0),
        (20, s3_n, 87, 0),
    ]
    pct_mismatches = sum(
        1 for num, den, rep, dec in prop_checks if round(100.0 * num / den, dec) != rep
    )

    # Constructive witness for Table 1 Row 3 (Pre Med=2.0 [2,4], Post Med=7.0 [4,7], HL=+3.0)
    pre_w = sorted([4.0, 4.0, 4.0, 4.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 4.0])
    post_w = sorted([7.0, 7.0, 7.0, 7.0, 7.0, 7.0, 5.0, 4.0, 4.0, 4.0, 3.0])
    diffs = [3.0, 3.0, 3.0, 3.0, 5.0, 5.0, 3.0, 2.0, 2.0, 2.0, -1.0]
    walsh = sorted(0.5 * (diffs[i] + diffs[j]) for i in range(11) for j in range(i, 11))
    witness_hl = walsh[len(walsh) // 2]

    out = {
        "declared_methods_run": {
            "table1_screening_median_diff": post_scr - pre_scr,
            "table1_screening_hl_reported": hl_scr,
            "table1_binge_witness_q1": quantile_linear(pre_w, 0.25),
            "table1_binge_witness_pre_med": quantile_linear(pre_w, 0.50),
            "table1_binge_witness_post_med": quantile_linear(post_w, 0.50),
            "table1_binge_witness_hl": witness_hl,
            "wilcoxon_n11_exact_p": round(wilcoxon_exact_two_sided_all_pos(11), 4),
            "wilcoxon_n9_exact_p": round(wilcoxon_exact_two_sided_all_pos(9), 4),
            "wilcoxon_n5_exact_p": round(wilcoxon_exact_two_sided_all_pos(5), 4),
            "proportion_mismatches": pct_mismatches,
            "table2_pos_printed_post_pct": t2_post_pct,
            "results_pos_median_pct": res_pos_med_pct,
            "table2_pos_text_delta_pp": t2_post_pct - res_pos_med_pct,
            "table2_row2_internal_change_gap_pp": (t2_post_pct - t2_pre_pct) - t2_chg_pp,
            "implied_both_from_s1": s1_n - s1_only,
            "implied_both_from_s3": s3_n - s3_only,
            "paired_plus_disclosed_exclusion_n": paired_n + 1,
            "unexplained_overlap_gap_n": (s1_n - s1_only) - (paired_n + 1),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
