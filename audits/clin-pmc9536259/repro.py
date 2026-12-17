#!/usr/bin/env python3
"""Network-isolated verification of Table 1 and supplemental Excel tables S5-S7 for PMC9536259."""
from __future__ import annotations

import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile
from scipy import stats

_NS = {
    "s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}

TABLE1 = {
    "STAT1": (0.59, 0.59, 0.43, 0.36, 0.26, 0.44, 0.48, 0.21),
    "STAT2": (0.55, 0.57, 0.60, 0.37, 0.04, 0.22, -0.01, 0.23),
    "STAT3": (0.26, 0.27, 0.13, -0.38, 0.07, 0.50, 0.24, 0.38),
    "STAT4": (0.16, -0.02, 0.15, 0.12, 0.26, 0.18, 0.14, -0.09),
    "STAT5A": (0.06, 0.13, 0.05, -0.06, 0.08, 0.21, -0.08, 0.19),
    "STAT5B": (-0.02, 0.31, 0.22, -0.08, 0.33, 0.02, -0.23, 0.09),
    "STAT6": (0.01, 0.26, 0.36, 0.08, 0.02, 0.07, 0.19, 0.15),
    "JAK1": (-0.14, -0.06, -0.29, -0.30, -0.10, -0.24, 0.06, -0.14),
    "JAK2": (0.10, 0.41, 0.13, 0.15, 0.14, 0.08, -0.17, -0.27),
    "JAK3": (0.35, 0.50, 0.54, 0.34, 0.48, 0.38, 0.34, 0.37),
    "TYK2": (0.26, 0.06, 0.08, 0.41, 0.47, -0.01, 0.19, 0.22),
    "CDKN1A": (0.19, 0.51, -0.30, -0.34, 0.05, 0.14, -0.03, 0.18),
    "CDKN1B": (0.07, 0.30, 0.26, 0.14, -0.05, 0.13, 0.09, -0.08),
    "CDKN2A": (0.31, 0.40, 0.52, 0.18, 0.21, 0.38, -0.08, 0.19),
    "CDKN2B": (0.54, 0.45, 0.32, 0.13, 0.02, 0.06, -0.17, 0.47),
    "TP53": (0.54, 0.42, 0.58, 0.46, 0.45, 0.25, 0.24, 0.24),
    "TP63": (0.04, 0.36, 0.26, 0.27, -0.28, 0.31, 0.16, 0.11),
    "TGFB1": (0.41, 0.38, 0.36, 0.53, 0.34, 0.42, 0.50, 0.44),
    "TGFB2": (-0.11, 0.05, -0.46, -0.13, None, None, 0.04, -0.09),
    "TGFB3": (0.68, 0.38, 0.48, -0.13, None, 0.05, 0.13, -0.06),
    "TGFBR1": (0.47, 0.48, 0.17, 0.14, 0.09, 0.42, 0.03, 0.31),
    "TGFBR2": (0.62, 0.40, 0.36, 0.50, -0.15, 0.11, 0.21, 0.15),
}

COL_SHEETS = [
    "Fibroblast 1&9",
    "Fibroblast 6&7",
    "Pericytes",
    "Endothelial cells",
    "NK cells",
    "T cells",
    "Macrophages",
    "Dendritic cells",
]


def _col_to_idx(col_ref: str) -> int:
    idx = 0
    for ch in col_ref:
        if ch.isalpha():
            idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
        else:
            break
    return idx - 1


def _read_xlsx(
    path: Path,
    sheet_filter: set[str] | None = None,
    min_row: int = 1,
    max_row: int | None = None,
    max_col: int = 16,
) -> dict[str, list[list[object]]]:
    t_tag = f"{{{_NS['s']}}}t"
    v_tag = f"{{{_NS['s']}}}v"
    is_tag = f"{{{_NS['s']}}}is"
    r_id_attr = f"{{{_NS['r']}}}id"

    with zipfile.ZipFile(path, "r") as zf:
        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target: dict[str, str] = {}
        for rel in rels_root:
            rid = rel.attrib.get("Id", "")
            target = rel.attrib.get("Target", "").lstrip("/")
            if target and not target.startswith("xl/"):
                target = f"xl/{target}"
            rid_to_target[rid] = target

        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sst = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sst.findall("s:si", _NS):
                shared_strings.append("".join(t.text or "" for t in si.iter(t_tag)))

        sheets: dict[str, list[list[object]]] = {}
        for sheet_el in wb_root.findall(".//s:sheet", _NS):
            name = sheet_el.attrib["name"]
            if sheet_filter is not None and name not in sheet_filter:
                continue
            ws_path = rid_to_target[sheet_el.attrib[r_id_attr]]
            ws_root = ET.fromstring(zf.read(ws_path))
            sheet_data = ws_root.find("s:sheetData", _NS)
            rows_out: list[list[object]] = []
            if sheet_data is None:
                sheets[name] = rows_out
                continue
            cur_r = 0
            for row_el in sheet_data.findall("s:row", _NS):
                rnum = int(row_el.attrib["r"]) if "r" in row_el.attrib else (cur_r + 1)
                cur_r = rnum
                if rnum < min_row:
                    continue
                if max_row is not None and rnum > max_row:
                    break
                row_vals: list[object] = [None] * max_col
                cur_c = -1
                for c_el in row_el.findall("s:c", _NS):
                    ref = c_el.attrib.get("r", "")
                    cidx = _col_to_idx(ref) if ref else (cur_c + 1)
                    cur_c = cidx
                    if cidx < 0 or cidx >= max_col:
                        continue
                    ctype = c_el.attrib.get("t", "")
                    val: object = None
                    if ctype == "inlineStr":
                        is_el = c_el.find(is_tag)
                        if is_el is not None:
                            val = "".join(t.text or "" for t in is_el.iter(t_tag))
                    else:
                        v_el = c_el.find(v_tag)
                        if v_el is not None and v_el.text is not None:
                            raw_v = v_el.text
                            if ctype == "s":
                                val = shared_strings[int(raw_v)]
                            elif ctype in ("str", "e"):
                                val = raw_v
                            elif ctype == "b":
                                val = raw_v == "1"
                            else:
                                try:
                                    fv = float(raw_v)
                                    if fv.is_integer() and "." not in raw_v and "e" not in raw_v.lower():
                                        val = int(raw_v)
                                    else:
                                        val = fv
                                except ValueError:
                                    val = raw_v
                    row_vals[cidx] = val
                rows_out.append(row_vals)
            sheets[name] = rows_out
    return sheets


def main() -> None:
    wb5 = _read_xlsx(Path("blob_s3_table_s5.xlsx"), min_row=2, max_col=4)
    wb6 = _read_xlsx(Path("blob_s3_table_s6.xlsx"), sheet_filter={"Macrophages", "DC", "Tcells"}, min_row=2, max_col=3)
    wb7 = _read_xlsx(Path("blob_s3_table_s7.xlsx"), min_row=4, max_row=42, max_col=12)

    target_genes = set(TABLE1) | {
        "HPGD", "HPGDS", "VIRMA", "BAX", "BAK1", "IFITM3", "FCGR1A", "LAP3",
        "ISG15", "STAT3", "CIITA", "PSMB9", "PSME2", "TNFSF10", "PSMD8",
    }

    s5_data: dict[str, dict[str, tuple[float, float | None, object]]] = {}
    s5_tot_rows = 0
    s5_date_serial_rows = 0
    s5_num_errs = 0
    s5_neg_numeric = 0
    sheet_dfs: dict[str, float] = {}

    for sh, rows in wb5.items():
        gmap: dict[str, tuple[float, float | None, object]] = {}
        dfs = []
        for row in rows:
            g, r_val, t_val, p_val = row[0], row[1], row[2], row[3]
            if not g or not isinstance(r_val, (int, float)) or isinstance(r_val, bool):
                continue
            s5_tot_rows += 1
            if not isinstance(g, str):
                s5_date_serial_rows += 1
            if p_val == "#NUM!":
                s5_num_errs += 1
            elif r_val < 0 and isinstance(p_val, (int, float)) and not isinstance(p_val, bool):
                s5_neg_numeric += 1
            if len(dfs) < 15 and isinstance(t_val, (int, float)) and not isinstance(t_val, bool) and abs(r_val) > 0.25:
                dfs.append(round((t_val * t_val) * (1.0 - r_val * r_val) / (r_val * r_val), 4))
            if isinstance(g, str):
                gs = g.strip()
                if (gs in target_genes or sh == "Macrophages") and gs not in gmap:
                    t_num = float(t_val) if isinstance(t_val, (int, float)) and not isinstance(t_val, bool) else None
                    gmap[gs] = (float(r_val), t_num, p_val)
        s5_data[sh] = gmap
        sheet_dfs[sh] = round(sum(dfs) / len(dfs), 1) if dfs else 0.0

    # Verify all 176 cells of Table 1 against Table S5
    matched = 0
    for gene, row_vals in TABLE1.items():
        for idx, sh in enumerate(COL_SHEETS):
            rep = row_vals[idx]
            entry = s5_data[sh].get(gene)
            actual = entry[0] if entry else None
            if rep is None and actual is None:
                matched += 1
            elif rep is not None and actual is not None and abs(round(actual, 2) - rep) <= 0.0051:
                matched += 1

    # Read Macrophages, DC, Tcells in Table S6
    s6_data: dict[str, dict[str, tuple[float, float | None]]] = {}
    for sh in ("Macrophages", "DC", "Tcells"):
        d: dict[str, tuple[float, float | None]] = {}
        for row in wb6[sh]:
            g, delta, p_val = row[0], row[1], row[2]
            if g and isinstance(g, str) and isinstance(delta, (int, float)) and not isinstance(delta, bool):
                gs = g.strip()
                if gs not in d:
                    p_num = float(p_val) if isinstance(p_val, (int, float)) and not isinstance(p_val, bool) else None
                    d[gs] = (float(delta), p_num)
        s6_data[sh] = d

    # Count baseline r>0 (p<0.05) and post-tofacitinib delta<0 (p<0.05) in Macrophages
    mac_pos_neg = []
    for gs, (r5, _t5, p5) in s5_data["Macrophages"].items():
        if r5 > 0 and isinstance(p5, (int, float)) and not isinstance(p5, bool) and p5 < 0.05 and gs in s6_data["Macrophages"]:
            delta6, p6 = s6_data["Macrophages"][gs]
            if delta6 < 0 and p6 is not None and p6 < 0.05:
                mac_pos_neg.append(gs)

    # Audit Table S7 (s210.xlsx)
    ws7_rows = next(iter(wb7.values()))
    s7_rows = [r for r in ws7_rows if any(x is not None for x in r)]
    s7_sfrp2_genes = [r[0].strip() for r in s7_rows if r[0] and isinstance(r[0], str) and not r[0].startswith("*")]
    hpgd_row = next(r for r in s7_rows if r[4] == "HPGD")
    virma_row = next(r for r in s7_rows if len(r) > 10 and r[8] == "VIRMA")

    virma_r = float(virma_row[9])
    virma_t = virma_r * math.sqrt(35.0 / (1.0 - virma_r * virma_r))
    virma_p_exact = float(stats.t.sf(abs(virma_t), 35) * 2.0)

    hpgd_s5 = s5_data["Fibroblast 6&7"]["HPGD"]
    hpgd_t = float(hpgd_s5[0]) * math.sqrt(35.0 / (1.0 - hpgd_s5[0] ** 2))
    hpgd_p_exact = float(stats.t.sf(abs(hpgd_t), 35) * 2.0)
    hpgds_s5 = s5_data["Fibroblast 6&7"]["HPGDS"]

    out = {
        "declared_methods_run": {
            "table1_matched_cells": matched,
            "s5_total_gene_rows": s5_tot_rows,
            "s5_date_serial_gene_rows": s5_date_serial_rows,
            "s5_num_error_rows": s5_num_errs,
            "s5_negative_r_numeric_p_rows": s5_neg_numeric,
            "s5_macrophage_df": sheet_dfs["Macrophages"],
            "s5_nk_df": sheet_dfs["NK cells"],
            "s5_fibroblast19_df": sheet_dfs["Fibroblast 1&9"],
            "mac_baseline_pos_post_neg_overlap": len(mac_pos_neg),
            "mac_ifitm3_s5_r": round(s5_data["Macrophages"]["IFITM3"][0], 6),
            "mac_ifitm3_s6_delta": round(s6_data["Macrophages"]["IFITM3"][0], 6),
            "mac_ifitm3_s6_p": round(s6_data["Macrophages"]["IFITM3"][1], 6),
            "mac_fcgr1a_s6_delta": round(s6_data["Macrophages"]["FCGR1A"][0], 6),
            "mac_fcgr1a_s6_p": round(s6_data["Macrophages"]["FCGR1A"][1], 6),
            "mac_lap3_s6_delta": round(s6_data["Macrophages"]["LAP3"][0], 6),
            "mac_lap3_s6_p": round(s6_data["Macrophages"]["LAP3"][1], 6),
            "mac_bax_s5_p": round(float(s5_data["Macrophages"]["BAX"][2]), 6),
            "mac_bak1_s5_p": round(float(s5_data["Macrophages"]["BAK1"][2]), 6),
            "dc_isg15_s6_delta": round(s6_data["DC"]["ISG15"][0], 6),
            "dc_isg15_s6_p": round(s6_data["DC"]["ISG15"][1], 6),
            "tcell_stat3_s6_delta": round(s6_data["Tcells"]["STAT3"][0], 6),
            "tcell_stat3_s6_p": round(s6_data["Tcells"]["STAT3"][1], 6),
            "s7_sfrp2_gene_count": len(s7_sfrp2_genes),
            "s7_virma_reported_p": float(virma_row[10]),
            "s7_virma_exact_p_df35": round(virma_p_exact, 6),
            "s7_hpgd_reported_r": float(hpgd_row[5]),
            "s5_f67_hpgds_r": round(hpgds_s5[0], 7),
            "s5_f67_hpgd_r": round(hpgd_s5[0], 7),
            "s5_f67_hpgd_exact_p": round(hpgd_p_exact, 6),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
