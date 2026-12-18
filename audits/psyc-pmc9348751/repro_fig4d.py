#!/usr/bin/env python3
"""Deterministic positive control verification for Fig. 4D BAL RBD-specific IgG in Table S4.xlsx."""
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


def main() -> None:
    rows = read_sheet_rows(XLSX_PATH, "Fig. 4")
    r24 = rows[24]
    max_c = max(r24)
    groups: list[list[float]] = []
    cur: list[float] = []
    for c in range(1, max_c + 1):
        if len(groups) >= 5:
            break
        v = r24.get(c)
        if isinstance(v, (int, float)):
            cur.append(float(v))
        elif cur:
            groups.append(cur)
            cur = []
    if len(groups) < 5 and cur:
        groups.append(cur)

    k = len(groups)
    df_w = sum(len(g) for g in groups) - k
    ms_w = sum(float(np.sum((np.array(g) - np.mean(g)) ** 2)) for g in groups) / df_w
    diff = abs(float(np.mean(groups[3]) - np.mean(groups[4])))
    se = math.sqrt(ms_w * (1.0 / len(groups[3]) + 1.0 / len(groups[4])))
    p_lsd = float(2.0 * stats.t.sf(diff / se, df_w))
    rep = float(r24[max_c])

    out = {
        "declared_methods_run": {
            "panel": "Fig. 4D BAL RBD-specific IgG",
            "comparison": "mRNA*2 + S-trimer/cGAMP (i.n.) vs mRNA*2 + Ad5-S (i.n.)",
            "test": "one_way_anova_fisher_lsd",
            "group_ns": [len(g) for g in groups],
            "df_within": df_w,
            "p_value": round(p_lsd, 6),
        },
        "published_cell_p": rep,
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
