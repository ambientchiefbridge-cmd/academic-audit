#!/usr/bin/env python3
"""Deterministic network-disabled re-extraction of Supplementary Information DOCX tables for PMC12459635."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

DOCX_NAME = "blob_s3_moesm1_docx.docx"
EXPECTED_SHA = "6162862271653c65d090cfdd46956f076395fd79bda09bd33660440730d9c7d4"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def parse_num(text: str) -> float:
    return float(text.replace(",", "").replace("*", "").strip())


def parse_ci(text: str) -> tuple[float, float]:
    parts = [p.strip() for p in text.split(",")]
    return float(parts[0]), float(parts[1])


def check_ci(beta: float, t_val: float, ci_lo: float, ci_hi: float) -> dict:
    se = abs(beta / t_val)
    exp_lo = beta - 1.96 * se
    exp_hi = beta + 1.96 * se
    gap = max(abs(ci_lo - exp_lo), abs(ci_hi - exp_hi))
    return {
        "beta": beta,
        "t": t_val,
        "se": round(se, 6),
        "reported_ci": [ci_lo, ci_hi],
        "expected_ci": [round(exp_lo, 4), round(exp_hi, 4)],
        "max_bound_gap": round(gap, 4),
        "inverted_or_outside": (ci_lo > ci_hi) or (beta < ci_lo - 1e-9) or (beta > ci_hi + 1e-9),
    }


def main() -> None:
    raw = Path(DOCX_NAME).read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    if actual_sha != EXPECTED_SHA:
        raise RuntimeError(f"DOCX SHA mismatch: {actual_sha}")

    with zipfile.ZipFile(DOCX_NAME, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))

    tables: list[list[list[str]]] = []
    for tb in root.findall(".//w:tbl", NS):
        rows = []
        for tr in tb.findall(".//w:tr", NS):
            cells = [
                " ".join("".join(t.text or "" for t in tc.findall(".//w:t", NS)).split())
                for tc in tr.findall(".//w:tc", NS)
            ]
            rows.append(cells)
        tables.append(rows)

    # 1. Table S4 (index 7): Black Carbon downwind Loc 5-10
    s4_r10 = tables[7][10]
    c_s4 = check_ci(parse_num(s4_r10[3]), parse_num(s4_r10[5]), *parse_ci(s4_r10[4]))

    # 2. Table S13 (index 16): TSP downwind (5-min)
    s13_r13 = tables[16][13]
    c_s13 = check_ci(parse_num(s13_r13[3]), parse_num(s13_r13[5]), *parse_ci(s13_r13[4]))

    # 3. Table S20 (index 23): O3 downwind (1-min)
    s20_r13 = tables[23][13]
    c_s20 = check_ci(parse_num(s20_r13[3]), parse_num(s20_r13[5]), *parse_ci(s20_r13[4]))

    # 4. Table S21 (index 24): O3 downwind (5-min)
    s21_r13 = tables[24][13]
    c_s21 = check_ci(parse_num(s21_r13[3]), parse_num(s21_r13[5]), *parse_ci(s21_r13[4]))

    # 5. Table S5 (index 8) + Table S6 (index 9) TSP sample size vs Table 4 TSP (2,035,541)
    n_s5_tsp = int(parse_num(tables[8][12][1]))
    n_s5_dw = int(parse_num(tables[8][13][1]))
    n_s5_ndw = int(parse_num(tables[8][14][1]))
    n_s6_tsp = int(parse_num(tables[9][12][1]))
    n_tab4_tsp = 2035541
    tsp_ext_gap = (n_s5_tsp + n_s6_tsp) - n_tab4_tsp
    tsp_int_gap = n_s5_tsp - (n_s5_dw + n_s5_ndw)

    # 6. Table S20 (index 23) O3 pooled N vs wind strata N
    n_s20_o3 = int(parse_num(tables[23][12][1]))
    n_s20_dw = int(parse_num(tables[23][13][1]))
    n_s20_ndw = int(parse_num(tables[23][14][1]))
    o3_gap = (n_s20_dw + n_s20_ndw) - n_s20_o3

    discrepancy_flags = [
        c_s4["max_bound_gap"] > 0.50,
        c_s13["max_bound_gap"] > 0.45,
        c_s20["inverted_or_outside"] and c_s20["max_bound_gap"] > 0.08,
        c_s21["inverted_or_outside"] and c_s21["max_bound_gap"] > 0.15,
        tsp_ext_gap == -2000 and tsp_int_gap == -2000,
        o3_gap == -36,
    ]

    result = {
        "declared_methods_run": {
            "exact_discrepancy_count": float(sum(1 for f in discrepancy_flags if f)),
            "table_count": len(tables),
            "docx_sha256": actual_sha,
            "s4_bc": c_s4,
            "s13_tsp_dw": c_s13,
            "s20_o3_dw": c_s20,
            "s21_o3_dw": c_s21,
            "s5_s6_tsp": {
                "s5_pooled": n_s5_tsp,
                "s5_strata_sum": n_s5_dw + n_s5_ndw,
                "s6_pooled": n_s6_tsp,
                "tab4_tsp": n_tab4_tsp,
                "external_gap": tsp_ext_gap,
                "internal_gap": tsp_int_gap,
            },
            "s20_o3_counts": {
                "pooled": n_s20_o3,
                "strata_sum": n_s20_dw + n_s20_ndw,
                "gap": o3_gap,
            },
        }
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
