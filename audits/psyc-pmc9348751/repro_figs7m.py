#!/usr/bin/env python3
"""Deterministic re-execution witness for Fig. S7M cloned/row-shifted p-values and Fig. S7C duplicate arm."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile
import numpy as np
from scipy import stats

XLSX_PATH = Path("blob_supp_table_s4.xlsx")
CELL_REF_RE = re.compile(r"^([A-Z]+)(\d+)$")


def _col_idx(letters: str) -> int:
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n


def read_sheet_rows(xlsx_path: Path, target_sheet: str) -> dict[int, dict[int, float | str]]:
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot.findall(".//{*}si"):
                shared.append("".join(t.text or "" for t in si.findall(".//{*}t")))
        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {r.attrib["Id"]: r.attrib["Target"].lstrip("/") for r in rels_root.findall(".//{*}Relationship")}
        sheet_target = None
        for sh in wb_root.findall(".//{*}sheet"):
            if sh.attrib.get("name") == target_sheet:
                rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "r:id"), "")
                tgt = rel_map[rid]
                sheet_target = tgt if tgt.startswith("xl/") else f"xl/{tgt}"
                break
        if not sheet_target:
            raise KeyError(f"Sheet {target_sheet!r} not found")
        ws_root = ET.fromstring(zf.read(sheet_target))
        rows: dict[int, dict[int, float | str]] = {}
        for cell in ws_root.findall(".//{*}c"):
            ref = cell.attrib.get("r", "")
            m = CELL_REF_RE.match(ref)
            if not m:
                continue
            c = _col_idx(m.group(1))
            r = int(m.group(2))
            ctype = cell.attrib.get("t", "")
            if ctype == "s":
                v_el = cell.find("{*}v")
                if v_el is not None and v_el.text is not None:
                    rows.setdefault(r, {})[c] = shared[int(v_el.text)]
            elif ctype == "inlineStr":
                t_el = cell.find(".//{*}t")
                if t_el is not None:
                    rows.setdefault(r, {})[c] = t_el.text or ""
            else:
                v_el = cell.find("{*}v")
                if v_el is not None and v_el.text is not None:
                    raw = v_el.text.strip()
                    if ctype == "str":
                        rows.setdefault(r, {})[c] = raw
                    else:
                        try:
                            rows.setdefault(r, {})[c] = float(raw)
                        except ValueError:
                            rows.setdefault(r, {})[c] = raw
        return rows


def extract_3arms(row_dict: dict[int, float | str], has_label: bool = True) -> tuple[list[list[float]], list[float]]:
    start_c = 2 if has_label else 1
    groups: list[list[float]] = []
    cur: list[float] = []
    p_cols_start = max(row_dict) - 2
    for c in range(start_c, p_cols_start):
        v = row_dict.get(c)
        if isinstance(v, (int, float)):
            cur.append(float(v))
        elif cur:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    rep = [float(row_dict[c]) for c in (p_cols_start, p_cols_start + 1, p_cols_start + 2)]
    return groups, rep


def fisher_lsd(groups: list[list[float]]) -> list[float]:
    df_w = sum(len(g) for g in groups) - len(groups)
    ms_w = sum(float(np.sum((np.array(g) - np.mean(g)) ** 2)) for g in groups) / df_w
    out: list[float] = []
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            diff = abs(float(np.mean(groups[i]) - np.mean(groups[j])))
            se = math.sqrt(ms_w * (1.0 / len(groups[i]) + 1.0 / len(groups[j])))
            out.append(float(2.0 * stats.t.sf(diff / se, df_w)))
    return out


def main() -> None:
    rows = read_sheet_rows(XLSX_PATH, "Fig. S7")

    g_cd8_tnf, rep_cd8_tnf = extract_3arms(rows[106], has_label=True)
    g_cd4_tnf, rep_cd4_tnf = extract_3arms(rows[111], has_label=True)
    g_cd4_ifng, rep_cd4_ifng = extract_3arms(rows[112], has_label=True)
    g_s7c_iga, rep_s7c_iga = extract_3arms(rows[22], has_label=False)

    lsd_cd8_tnf = fisher_lsd(g_cd8_tnf)
    lsd_cd4_tnf = fisher_lsd(g_cd4_tnf)
    lsd_cd4_ifng = fisher_lsd(g_cd4_ifng)
    lsd_s7c_iga = fisher_lsd(g_s7c_iga)

    out = {
        "declared_methods_run": {
            "panel": "Fig. S7M Spleen CD4+ T cells TNF (row 111)",
            "comparison": "PBS vs Ad5-S (i.n.)",
            "test": "one_way_anova_fisher_lsd_on_row_111",
            "p_value": round(lsd_cd4_tnf[0], 6),
            "all_lsd_r111": [round(x, 6) for x in lsd_cd4_tnf],
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_row_copy_paste_from_adjacent_panel",
            "source_panel": "Fig. S7M Spleen CD8+ T cells TNF (row 106)",
            "test": "one_way_anova_fisher_lsd_on_row_106",
            "p_value": round(lsd_cd8_tnf[0], 6),
            "all_lsd_r106": [round(x, 6) for x in lsd_cd8_tnf],
        },
        "published_r111_p_values": rep_cd4_tnf,
        "cascade_diagnostics": {
            "r112_published_p": rep_cd4_ifng,
            "r112_true_fisher_lsd": [round(x, 6) for x in lsd_cd4_ifng],
            "r112_copied_r111_lsd_cols_2_3": (round(lsd_cd4_tnf[1], 4) == rep_cd4_ifng[1] and round(lsd_cd4_tnf[2], 4) == rep_cd4_ifng[2]),
            "r022_s7c_ad5_equals_rna_ad5": (g_s7c_iga[1] == g_s7c_iga[2]),
            "r022_s7c_lsd_pbs_vs_rna_ad5": round(lsd_s7c_iga[1], 6),
            "r022_s7c_lsd_ad5_vs_rna_ad5": round(lsd_s7c_iga[2], 6),
            "r022_s7c_published_p": rep_s7c_iga,
        },
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
