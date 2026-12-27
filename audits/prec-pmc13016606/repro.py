#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic pure-stdlib re-execution script for PMC13016606 (eLife 94963).

Reads SHA-256-pinned eLife Excel source-data workbooks from the working directory
inside the network-disabled forensic sandbox and recomputes summary statistics,
switching counts, ROI duplicate counts, and D1/D2 sensitivity checks.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import re
import zipfile
import xml.etree.ElementTree as ET

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}


def _col_index(cell_ref: str) -> int:
    letters = "".join(ch for ch in cell_ref if ch.isalpha())
    idx = 0
    for ch in letters:
        idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
    return idx - 1


def _load_xlsx_sheets(path: Path) -> dict[str, dict[tuple[int, int], object]]:
    """Parse cached cell values from an .xlsx archive using only the Python stdlib."""
    out: dict[str, dict[tuple[int, int], object]] = {}
    with zipfile.ZipFile(path, "r") as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot.findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t")))

        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target: dict[str, str] = {}
        for rel in rels_root:
            rid = rel.attrib.get("Id", "")
            tgt = rel.attrib.get("Target", "").lstrip("/")
            if not tgt.startswith("xl/"):
                tgt = f"xl/{tgt}"
            rid_to_target[rid] = tgt

        for sh in wb_root.findall(".//m:sheets/m:sheet", NS):
            name = sh.attrib["name"]
            rid = sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
            target = rid_to_target.get(rid, "")
            if not target or target not in zf.namelist():
                continue
            ws_root = ET.fromstring(zf.read(target))
            cells: dict[tuple[int, int], object] = {}
            for row_el in ws_root.findall(".//m:sheetData/m:row", NS):
                r_idx = int(row_el.attrib.get("r", "0"))
                for c_el in row_el.findall("m:c", NS):
                    ref = c_el.attrib.get("r", "")
                    if not ref:
                        continue
                    c_idx = _col_index(ref) + 1
                    ctype = c_el.attrib.get("t", "")
                    v_el = c_el.find("m:v", NS)
                    if v_el is None or v_el.text is None:
                        continue
                    raw = v_el.text
                    if ctype == "s":
                        cells[(r_idx, c_idx)] = shared[int(raw)]
                    elif ctype == "str":
                        cells[(r_idx, c_idx)] = raw
                    elif ctype == "b":
                        cells[(r_idx, c_idx)] = raw == "1"
                    else:
                        try:
                            cells[(r_idx, c_idx)] = float(raw)
                        except ValueError:
                            cells[(r_idx, c_idx)] = raw
            out[name] = cells
    return out


def _col_nums(cells: dict[tuple[int, int], object], r_start: int, r_end: int, col: int) -> list[float]:
    vals: list[float] = []
    for r in range(r_start, r_end + 1):
        v = cells.get((r, col))
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            vals.append(float(v))
    return vals


def _stats(vals: list[float]) -> dict[str, float]:
    n = len(vals)
    mean = sum(vals) / n
    var = sum((x - mean) ** 2 for x in vals) / (n - 1)
    sd = math.sqrt(var)
    return {
        "n": n,
        "mean": round(mean, 6),
        "sd": round(sd, 6),
        "sem": round(sd / math.sqrt(n), 6),
    }


def _extract_rois(cells: dict[tuple[int, int], object], marker_col: int, area_col: int, tot_col: int, corr_col: int) -> tuple[list[float], int]:
    max_r = max((r for r, _ in cells), default=0)
    vals: list[float] = []
    seen: set[tuple[object, object, object, object]] = set()
    dup_count = 0
    for r in range(1, max_r + 1):
        if cells.get((r, marker_col)) == "Small":
            sig = (
                cells.get((r, area_col)),
                cells.get((r, tot_col)),
                cells.get((r + 1, area_col)),
                cells.get((r + 1, tot_col)),
            )
            if sig in seen:
                dup_count += 1
            else:
                seen.add(sig)
            v = cells.get((r, corr_col))
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                vals.append(float(v))
    return vals, dup_count


def main() -> None:
    s1 = _load_xlsx_sheets(Path("blob_supp_fig1.xlsx"))
    s2 = _load_xlsx_sheets(Path("blob_supp_fig2.xlsx"))
    s3 = _load_xlsx_sheets(Path("blob_supp_fig3.xlsx"))
    s3s2 = _load_xlsx_sheets(Path("blob_supp_fig3s2.xlsx"))

    dhc_sum = s1["DHC Summary"]
    dhc_rt = _stats(_col_nums(dhc_sum, 2, 101, 2))
    dhc_vel = _stats(_col_nums(dhc_sum, 2, 101, 3))
    dhc_rl = _stats(_col_nums(dhc_sum, 2, 101, 4))

    sw_sheet = s1["DHC directional switching"]
    max_sw = max((r for r, _ in sw_sheet), default=0)
    sw_vals = [str(sw_sheet.get((r, 8), "")).strip() for r in range(2, max_sw + 1) if sw_sheet.get((r, 8)) is not None]
    sw_maybe = sum(1 for v in sw_vals if v.lower() != "no")

    p50_sum = s2["p50 Summary"]
    p50_rt = _stats(_col_nums(p50_sum, 2, 45, 2))
    p50_vel = _stats(_col_nums(p50_sum, 2, 45, 3))
    p50_rl = _stats(_col_nums(p50_sum, 2, 45, 4))

    d2_k, d2_k_dup = _extract_rois(s3["D2 K560"], 5, 6, 7, 9)
    d2_d, d2_d_dup = _extract_rois(s3["D2 DHC"], 5, 6, 7, 9)
    d2_p, d2_p_dup = _extract_rois(s3["D2 p50"], 5, 6, 7, 9)

    d1_k, d1_k_dup = _extract_rois(s3["D1 K560"], 5, 6, 7, 9)
    d1_d, d1_d_dup = _extract_rois(s3["D1 DHC"], 5, 6, 7, 9)
    d1_p, d1_p_dup = _extract_rois(s3["D1 p50"], 5, 6, 7, 9)

    s2_sum = s3s2["Summary"]
    s2_k = _stats(_col_nums(s2_sum, 3, 102, 2))
    s2_d = _stats(_col_nums(s2_sum, 3, 102, 3))
    s2_p = _stats(_col_nums(s2_sum, 3, 102, 4))

    out = {
        "declared_methods_run": {
            "dhc_velocity_mean": dhc_vel["mean"],
            "dhc_velocity_sem": dhc_vel["sem"],
            "dhc_velocity_n": dhc_vel["n"],
            "dhc_run_length_mean": dhc_rl["mean"],
            "dhc_run_length_n": dhc_rl["n"],
            "dhc_run_time_mean": dhc_rt["mean"],
            "dhc_run_time_n": dhc_rt["n"],
            "p50_velocity_mean": p50_vel["mean"],
            "p50_velocity_sem": p50_vel["sem"],
            "p50_velocity_n": p50_vel["n"],
            "p50_run_length_mean": p50_rl["mean"],
            "p50_run_length_n": p50_rl["n"],
            "p50_run_time_mean": p50_rt["mean"],
            "p50_run_time_n": p50_rt["n"],
            "switching_events": sw_maybe,
            "switching_total": len(sw_vals),
            "switching_pct": round(100.0 * sw_maybe / len(sw_vals), 4),
            "fig3g_k560": _stats(d2_k),
            "fig3g_dhc": _stats(d2_d),
            "fig3g_p50": _stats(d2_p),
            "fig3g_exact_roi_duplicates": {"d2_k560": d2_k_dup, "d2_dhc": d2_d_dup, "d2_p50": d2_p_dup},
            "fig3_d1_omitted_counts": {"d1_k560": len(d1_k), "d1_dhc": len(d1_d), "d1_p50": len(d1_p), "d1_k560_dup": d1_k_dup},
            "fig3s2_k560_n": s2_k["n"],
            "fig3s2_dhc_n": s2_d["n"],
            "fig3s2_p50_n": s2_p["n"],
        }
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
