#!/usr/bin/env python3
"""Deterministic re-execution witness for Fig. S1F Plasma RBD-specific IgM source swap & Welch's t-test switch."""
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


def fisher_lsd_pairs(groups: list[list[float]]) -> dict[str, float]:
    k = len(groups)
    df_w = sum(len(g) for g in groups) - k
    ms_w = sum(float(np.sum((np.array(g) - np.mean(g)) ** 2)) for g in groups) / df_w
    out: dict[str, float] = {}
    for i in range(k):
        for j in range(i + 1, k):
            diff = abs(float(np.mean(groups[i]) - np.mean(groups[j])))
            se = math.sqrt(ms_w * (1.0 / len(groups[i]) + 1.0 / len(groups[j])))
            out[f"{i}v{j}"] = float(2.0 * stats.t.sf(diff / se, df_w))
    return out


def main() -> None:
    s1_rows = read_sheet_rows(XLSX_PATH, "Fig. S1")
    f1_rows = read_sheet_rows(XLSX_PATH, "Fig. 1")

    ud_rbd_igm = [float(s1_rows[103][c]) for c in range(1, 6)]
    vac_rbd_igm = [float(s1_rows[103][c]) for c in range(7, 24)]
    conv_s1f_table_rbd = [float(s1_rows[103][c]) for c in range(25, 34)]
    rep_103 = [s1_rows[103][c] for c in (35, 36, 37)]

    # Verify cross-assay duplicates in Table S4 Fig. S1F
    conv_f1b_rbd_igg = [float(f1_rows[8][c]) for c in range(25, 34)]
    conv_s1e_rbd_igm_true = [float(s1_rows[89][c]) for c in range(26, 35)]
    conv_s1e_s1_igm_true = [float(s1_rows[80][c]) for c in range(26, 35)]
    conv_s1f_s1_table = [float(s1_rows[99][c]) for c in range(25, 34)]

    # Declared one-way ANOVA Fisher LSD on Table S4 row 103 as archived
    lsd_table = fisher_lsd_pairs([ud_rbd_igm, vac_rbd_igm, conv_s1f_table_rbd])
    _, welch_table_1v2 = stats.ttest_ind(vac_rbd_igm, conv_s1f_table_rbd, equal_var=False)

    # Counterfactual: true S1E r089 RBD-IgM Convalescent series + undisclosed Welch t-test
    lsd_true = fisher_lsd_pairs([ud_rbd_igm, vac_rbd_igm, conv_s1e_rbd_igm_true])
    _, welch_true_0v1 = stats.ttest_ind(ud_rbd_igm, vac_rbd_igm, equal_var=False)
    _, welch_true_0v2 = stats.ttest_ind(ud_rbd_igm, conv_s1e_rbd_igm_true, equal_var=False)
    _, welch_true_1v2 = stats.ttest_ind(vac_rbd_igm, conv_s1e_rbd_igm_true, equal_var=False)

    out = {
        "declared_methods_run": {
            "panel": "Fig. S1F Plasma RBD-specific IgM (Table S4 row 103)",
            "comparison": "Vaccinated vs Convalescent",
            "test": "one_way_anova_fisher_lsd_on_archived_r103",
            "p_value": round(lsd_table["1v2"], 6),
            "welch_on_archived_r103_1v2": round(float(welch_table_1v2), 6),
            "ud_vs_vac_lsd_p": round(lsd_table["0v1"], 6),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_series_substitution_and_welch_switch",
            "comparison": "Vaccinated vs Convalescent",
            "test": "welch_t_test_with_true_s1e_r089_convalescents",
            "p_value": round(float(welch_true_1v2), 6),
            "ud_vs_vac_welch_p": round(float(welch_true_0v1), 6),
            "ud_vs_conv_welch_p": round(float(welch_true_0v2), 6),
            "ud_vs_vac_lsd_true_p": round(lsd_true["0v1"], 6),
        },
        "published_r103_p_values": rep_103,
        "cascade_diagnostics": {
            "r103_conv_equals_fig1b_r008_rbd_igg": (conv_s1f_table_rbd == conv_f1b_rbd_igg),
            "r099_s1_igm_conv_equals_r089_rbd_igm": (conv_s1f_s1_table == conv_s1e_rbd_igm_true),
            "r099_s1_igm_true_r080_lsd_0v1": round(fisher_lsd_pairs([[float(s1_rows[99][c]) for c in range(1, 6)], [float(s1_rows[99][c]) for c in range(7, 24)], conv_s1e_s1_igm_true])["0v1"], 6),
        },
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
