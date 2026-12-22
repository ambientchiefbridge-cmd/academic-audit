#!/usr/bin/env python3
"""Network-free verification script for ml-pmc12725706 Table 1 CSA Wilcoxon p-values.

License: Apache-2.0
Reads the pinned Apache-2.0 upstream dataset data/Cross_section_area.xlsx using only
Python standard library modules (zipfile + xml.etree.ElementTree + math) and computes
exact means, sample standard deviations (ddof=1), and two-sided Wilcoxon rank-sum
normal-approximation z and p values matching scipy.stats.ranksums identically.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def read_xlsx_sheet(path: Path, sheet_name: str) -> tuple[list[str], list[list[object]]]:
    with zipfile.ZipFile(path, "r") as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot.findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.findall(".//m:t", NS)))

        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
        rid_attr = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
        target = None
        for sh in wb.findall(".//m:sheet", NS):
            if sh.attrib.get("name") == sheet_name:
                target = rel_map[sh.attrib[rid_attr]]
                break
        if target is None:
            raise ValueError(f"Sheet {sheet_name!r} not found in {path}")
        if not target.startswith("xl/"):
            target = "xl/" + target.lstrip("/")

        root = ET.fromstring(zf.read(target))
        rows: list[list[object]] = []
        for row in root.findall(".//m:sheetData/m:row", NS):
            vals: dict[int, object] = {}
            for cell in row.findall("m:c", NS):
                ref = cell.attrib.get("r", "A1")
                m = re.match(r"([A-Z]+)", ref)
                col_letters = m.group(1) if m else "A"
                idx = 0
                for ch in col_letters:
                    idx = idx * 26 + (ord(ch) - ord("A") + 1)
                idx -= 1
                ctype = cell.attrib.get("t", "")
                v = cell.find("m:v", NS)
                if v is None or v.text is None:
                    vals[idx] = None
                elif ctype == "s":
                    vals[idx] = shared[int(v.text)]
                else:
                    try:
                        vals[idx] = float(v.text)
                    except ValueError:
                        vals[idx] = v.text
            if vals:
                width = max(vals.keys()) + 1
                rows.append([vals.get(i) for i in range(width)])

    header = [str(x) if x is not None else "" for x in rows[0]]
    while header and not header[-1]:
        header.pop()
    ncols = len(header)
    data = [r[:ncols] + [None] * max(0, ncols - len(r)) for r in rows[1:]]
    data = [r for r in data if r and r[0] is not None]
    return header, data


def mean_and_sample_sd(values: list[float]) -> tuple[float, float]:
    n = len(values)
    mu = sum(values) / n
    var = sum((x - mu) ** 2 for x in values) / (n - 1)
    return mu, math.sqrt(var)


def ranksums_exact(x: list[float], y: list[float]) -> tuple[float, float]:
    """Two-sided Wilcoxon rank-sum normal approximation (identical to scipy.stats.ranksums)."""
    n1, n2 = len(x), len(y)
    combined = [(val, 0) for val in x] + [(val, 1) for val in y]
    combined.sort(key=lambda item: item[0])
    ranks = [0.0] * len(combined)
    i = 0
    while i < len(combined):
        j = i
        while j + 1 < len(combined) and combined[j + 1][0] == combined[i][0]:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[k] = avg_rank
        i = j + 1
    r1 = sum(ranks[k] for k in range(len(combined)) if combined[k][1] == 0)
    expected = n1 * (n1 + n2 + 1) / 2.0
    variance = n1 * n2 * (n1 + n2 + 1) / 12.0
    z = (r1 - expected) / math.sqrt(variance)
    p = math.erfc(abs(z) / math.sqrt(2.0))
    return z, p


def trunc2(val: float) -> float:
    return math.floor(val * 100.0) / 100.0


def main() -> None:
    xlsx_path = Path("data/Cross_section_area.xlsx")
    raw_bytes = xlsx_path.read_bytes()
    sha256_hex = hashlib.sha256(raw_bytes).hexdigest()

    header, uninjured = read_xlsx_sheet(xlsx_path, "Uninjured")
    _, injured = read_xlsx_sheet(xlsx_path, "Injured")

    col_idx = {name: idx for idx, name in enumerate(header)}
    published_table1_p = {
        "HM_CSA": 0.1317,
        "QM_CSA": 0.9480,
        "A_H:Q": 0.4056,
    }
    stats_by_col: dict[str, dict[str, object]] = {}
    for col in ("A_H:Q", "QM_CSA", "HM_CSA"):
        u_vals = [float(r[col_idx[col]]) for r in uninjured]
        i_vals = [float(r[col_idx[col]]) for r in injured]
        u_mu, u_sd = mean_and_sample_sd(u_vals)
        i_mu, i_sd = mean_and_sample_sd(i_vals)
        z_stat, p_val = ranksums_exact(u_vals, i_vals)
        stats_by_col[col] = {
            "n_uninjured": len(u_vals),
            "n_injured": len(i_vals),
            "uninjured_mean": round(u_mu, 6),
            "uninjured_sd": round(u_sd, 6),
            "uninjured_mean_trunc2": trunc2(u_mu),
            "uninjured_sd_trunc2": trunc2(u_sd),
            "injured_mean": round(i_mu, 6),
            "injured_sd": round(i_sd, 6),
            "injured_mean_trunc2": trunc2(i_mu),
            "injured_sd_trunc2": trunc2(i_sd),
            "ranksums_z": round(z_stat, 6),
            "ranksums_p": round(p_val, 6),
            "published_table1_p": published_table1_p[col],
        }

    output = {
        "dataset_file": "data/Cross_section_area.xlsx",
        "dataset_sha256": sha256_hex,
        "excel_column_order": header,
        "table1_row_order": ["HM_CSA", "QM_CSA", "A_H:Q"],
        "stats_by_column": stats_by_col,
        "declared_methods_run": {
            "description": "Literal Wilcoxon rank-sum test on HM_CSA column matching Table 1 row label CSA HM",
            "variable": "HM_CSA",
            "n_uninjured": stats_by_col["HM_CSA"]["n_uninjured"],
            "n_injured": stats_by_col["HM_CSA"]["n_injured"],
            "z_stat": stats_by_col["HM_CSA"]["ranksums_z"],
            "csa_hm_wilcoxon_p": stats_by_col["HM_CSA"]["ranksums_p"],
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "column_row_transposition",
            "description": "Wilcoxon rank-sum test on A_H:Q column (Excel column index 1) pasted into Table 1 row CSA HM while HM_CSA (index 3) is pasted into AH:Q",
            "variable": "A_H:Q",
            "n_uninjured": stats_by_col["A_H:Q"]["n_uninjured"],
            "n_injured": stats_by_col["A_H:Q"]["n_injured"],
            "z_stat": stats_by_col["A_H:Q"]["ranksums_z"],
            "csa_hm_wilcoxon_p": stats_by_col["A_H:Q"]["ranksums_p"],
        },
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
