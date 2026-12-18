#!/usr/bin/env python3
"""Deterministic re-execution witness for Fig. 3 (Table S4.xlsx) under declared t-tests vs actual nonparametric tests."""
from __future__ import annotations

import json
import re
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile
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


def extract_pair_blocks(row_dict: dict[int, float | str]) -> tuple[list[float], list[float], float]:
    max_c = max(row_dict)
    cols = [row_dict.get(c) for c in range(1, max_c + 1)]
    start = 1 if isinstance(cols[0], str) else 0
    vals = cols[start:]
    rep = float(vals[-1])
    vals_data = vals[:-1]
    sep = vals_data.index(None)
    g1 = [float(x) for x in vals_data[:sep] if isinstance(x, (int, float))]
    rest = vals_data[sep + 1 :]
    if None in rest:
        rest = rest[: rest.index(None)]
    g2 = [float(x) for x in rest if isinstance(x, (int, float))]
    return g1, g2, rep


def main() -> None:
    rows = read_sheet_rows(XLSX_PATH, "Fig. 3")
    g1_3b_ifng, g2_3b_ifng, rep_3b_ifng = extract_pair_blocks(rows[10])
    t_stat, p_pair_t = stats.ttest_rel(g1_3b_ifng, g2_3b_ifng)
    w_stat, p_wil_exact = stats.wilcoxon(g1_3b_ifng, g2_3b_ifng, method="exact")

    all_fig3_diagnostics = {}
    spec_rows = [
        ("Fig3A_Vac_RBD_B", 4, True),
        ("Fig3B_Vac_CD8_TNF", 9, True),
        ("Fig3B_Vac_CD8_IFNg", 10, True),
        ("Fig3C_Vac_CD4_TNF", 15, True),
        ("Fig3C_Vac_CD4_IFNg", 16, True),
        ("Fig3D_Conv_RBD_B", 21, True),
        ("Fig3E_Conv_CD8_TNF", 26, False),
        ("Fig3E_Conv_CD8_IFNg", 27, False),
        ("Fig3F_Conv_CD4_TNF", 32, False),
        ("Fig3F_Conv_CD4_IFNg", 33, False),
    ]
    for label, r_idx, is_paired in spec_rows:
        a, b, r_p = extract_pair_blocks(rows[r_idx])
        _, pt = stats.ttest_rel(a, b) if is_paired else stats.ttest_ind(a, b, equal_var=True)
        _, pnp = stats.wilcoxon(a, b, method="exact") if is_paired else stats.mannwhitneyu(a, b, method="exact")
        all_fig3_diagnostics[label] = {
            "n_per_arm": len(a),
            "reported_p": r_p,
            "declared_ttest_p": round(float(pt), 6),
            "exact_nonparam_p": round(float(pnp), 6),
        }

    out = {
        "declared_methods_run": {
            "panel": "Fig. 3B Vaccinated Spike-specific CD8+ T cells IFN-gamma",
            "test": "paired_t_test_two_sided",
            "n_pairs": len(g1_3b_ifng),
            "df": len(g1_3b_ifng) - 1,
            "t_statistic": round(float(t_stat), 6),
            "p_value": round(float(p_pair_t), 6),
            "significant_at_0_05": bool(p_pair_t < 0.05),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_nonparametric_test_switch",
            "test": "wilcoxon_signed_rank_exact_two_sided",
            "n_pairs": len(g1_3b_ifng),
            "wilcoxon_w": float(w_stat),
            "p_value": round(float(p_wil_exact), 6),
            "significant_at_0_05": bool(p_wil_exact < 0.05),
        },
        "published_cell_p": rep_3b_ifng,
        "all_fig3_diagnostics": all_fig3_diagnostics,
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
