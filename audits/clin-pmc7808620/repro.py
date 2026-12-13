#!/usr/bin/env python3
"""Deterministic reproduction witness for clin-pmc7808620 using Harvard Dataverse IPD and PMC S1 Table."""
from __future__ import annotations

from collections import defaultdict
import json
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
from scipy import stats

CELL_REF_RE = re.compile(r"^([A-Z]+)(\d+)$")
W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def _col_to_index(col_letters: str) -> int:
    idx = 0
    for ch in col_letters:
        idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
    return idx - 1


def _strip_ns(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def load_xlsx_sheet1(path: Path) -> list[dict[str, str]]:
    with zipfile.ZipFile(path, "r") as zf:
        names = set(zf.namelist())
        shared: list[str] = []
        if "xl/sharedStrings.xml" in names:
            ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in ss_root:
                if _strip_ns(si.tag) == "si":
                    shared.append("".join(si.itertext()))
        ws_root = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        rows_map: dict[int, dict[int, str]] = defaultdict(dict)
        max_col = 0
        for elem in ws_root.iter():
            if _strip_ns(elem.tag) != "c":
                continue
            ref = elem.get("r") or ""
            m = CELL_REF_RE.match(ref)
            if not m:
                continue
            c_idx = _col_to_index(m.group(1))
            r_idx = int(m.group(2))
            max_col = max(max_col, c_idx)
            t_attr = (elem.get("t") or "").strip()
            val = ""
            for child in elem:
                ct = _strip_ns(child.tag)
                if ct == "v" and child.text is not None:
                    val = child.text.strip()
                elif ct == "is":
                    val = "".join(child.itertext()).strip()
            if t_attr == "s" and val.isdigit():
                s_idx = int(val)
                val = shared[s_idx] if 0 <= s_idx < len(shared) else ""
            rows_map[r_idx][c_idx] = val
    sorted_r = sorted(rows_map)
    hdr = [rows_map[sorted_r[0]].get(c, "").strip() for c in range(max_col + 1)]
    out: list[dict[str, str]] = []
    for r_idx in sorted_r[1:]:
        row_vals = [rows_map[r_idx].get(c, "") for c in range(max_col + 1)]
        if any(v.strip() for v in row_vals):
            out.append(dict(zip(hdr, row_vals)))
    return out


def load_s1_docx_cells(path: Path) -> dict[str, str]:
    with zipfile.ZipFile(path, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    rows: list[list[str]] = []
    for tbl in root.findall(f".//{W_NS}tbl"):
        for tr in tbl.findall(f".//{W_NS}tr"):
            cells = [
                " ".join("".join(x.text or "" for x in p.findall(f".//{W_NS}t")).strip() for p in tc.findall(f".//{W_NS}p")).strip()
                for tc in tr.findall(f"{W_NS}tc")
            ]
            rows.append(cells)
    extracted: dict[str, str] = {}
    if len(rows) > 19:
        extracted["pp_header_row"] = " | ".join(rows[2])
        extracted["pp_amyloid_change_row"] = " | ".join(rows[5])
        extracted["pp_hippocampus_change_row"] = " | ".join(rows[14])
        extracted["itt_verbmem_wk52_row"] = " | ".join(rows[19])
        if len(rows[19]) > 2:
            extracted["s1_itt_control_wk52_verbmem_cell"] = rows[19][2]
    return extracted


def to_float(val: str | None) -> float | None:
    if val is None:
        return None
    s = str(val).strip()
    if s in ("", "NA", "NaN", "nan", ".", "None"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def main() -> None:
    records = load_xlsx_sheet1(Path("blob_dataverse_apex_xlsx.bin"))
    s1_cells = load_s1_docx_cells(Path("blob_pmc_s002_s1table.docx"))

    by_id: dict[str, dict[str, dict[str, str]]] = defaultdict(dict)
    for rec in records:
        by_id[str(rec["study_id"]).strip()][str(rec["timept"]).strip()] = rec

    bl_recs = [tps["BL"] for tps in by_id.values() if "BL" in tps]
    all_ages = [to_float(r.get("age")) for r in bl_recs]
    all_ages_clean = [v for v in all_ages if v is not None]

    # Elevated Amyloid ITT groups at Week 52
    ctrl_elev_wk52_vm = [
        to_float(tps.get("WK52", {}).get("VerbMemFactor"))
        for tps in by_id.values()
        if tps.get("BL", {}).get("apx_pet_elev") == "Elevated"
        and tps.get("BL", {}).get("apx_group") == "NoSupport"
    ]
    ctrl_elev_wk52_vm_clean = [v for v in ctrl_elev_wk52_vm if v is not None]

    aex_elev_wk52_vm = [
        to_float(tps.get("WK52", {}).get("VerbMemFactor"))
        for tps in by_id.values()
        if tps.get("BL", {}).get("apx_pet_elev") == "Elevated"
        and tps.get("BL", {}).get("apx_group") == "AExSupport"
    ]
    aex_elev_wk52_vm_clean = [v for v in aex_elev_wk52_vm if v is not None]

    # Control ITT Elevated Hippocampus change
    ctrl_elev_hip_chg = []
    for tps in by_id.values():
        bl = tps.get("BL", {})
        w52 = tps.get("WK52", {})
        if bl.get("apx_pet_elev") == "Elevated" and bl.get("apx_group") == "NoSupport":
            v1 = to_float(bl.get("Hippocampus_Vol_mL"))
            v2 = to_float(w52.get("Hippocampus_Vol_mL"))
            if v1 is not None and v2 is not None:
                ctrl_elev_hip_chg.append(v2 - v1)

    # Per-protocol AExSupport (>=80% prescribed minutes) counts by PET stratum
    pp_elev_aex_ids = [
        sid for sid, tps in by_id.items()
        if tps["BL"].get("apx_group") == "AExSupport"
        and tps["BL"].get("apx_pet_elev") == "Elevated"
        and (to_float(tps["BL"].get("study_total_min_pct")) or -1.0) >= 80.0
    ]
    pp_sub_aex_ids = [
        sid for sid, tps in by_id.items()
        if tps["BL"].get("apx_group") == "AExSupport"
        and tps["BL"].get("apx_pet_elev") != "Elevated"
        and (to_float(tps["BL"].get("study_total_min_pct")) or -1.0) >= 80.0
    ]

    pp_elev_amy_chg = [
        to_float(by_id[sid]["WK52"].get("amyloid_Mean6_CB")) - to_float(by_id[sid]["BL"].get("amyloid_Mean6_CB"))
        for sid in pp_elev_aex_ids
        if "WK52" in by_id[sid]
        and to_float(by_id[sid]["BL"].get("amyloid_Mean6_CB")) is not None
        and to_float(by_id[sid]["WK52"].get("amyloid_Mean6_CB")) is not None
    ]

    # OLS adjusted for sex, age, education on S1 Table Per-Protocol Elevated Global Amyloid (Ctrl vs AEx PP n=37)
    ys, xs = [], []
    for sid, tps in by_id.items():
        bl = tps["BL"]
        if bl.get("apx_pet_elev") != "Elevated":
            continue
        if bl.get("apx_group") == "AExSupport" and sid not in pp_elev_aex_ids:
            continue
        w52 = tps.get("WK52")
        if w52 is None:
            continue
        v1 = to_float(bl.get("amyloid_Mean6_CB"))
        v2 = to_float(w52.get("amyloid_Mean6_CB"))
        age = to_float(bl.get("age"))
        educ = to_float(bl.get("educ"))
        if None in (v1, v2, age, educ):
            continue
        is_aex = 1.0 if bl.get("apx_group") == "AExSupport" else 0.0
        is_fem = 1.0 if bl.get("apx_gender") == "F" else 0.0
        ys.append(v2 - v1)
        xs.append([1.0, is_aex, age, is_fem, educ])
    y_arr = np.asarray(ys, dtype=float)
    X_arr = np.asarray(xs, dtype=float)
    beta, _, _, _ = np.linalg.lstsq(X_arr, y_arr, rcond=None)
    resid = y_arr - X_arr @ beta
    n_obs, p_par = X_arr.shape
    s2 = float(resid @ resid) / (n_obs - p_par)
    cov = s2 * np.linalg.inv(X_arr.T @ X_arr)
    t_ols = beta[1] / math.sqrt(cov[1, 1])
    p_pp_elev_ols = float(2.0 * stats.t.sf(abs(t_ols), n_obs - p_par))

    # Main ITT Global Amyloid Welch t-test across full N=109 completers (35 vs 74)
    itt_ctrl_amy = []
    itt_aex_amy = []
    for tps in by_id.values():
        bl = tps["BL"]
        w52 = tps.get("WK52")
        if w52 is None:
            continue
        v1 = to_float(bl.get("amyloid_Mean6_CB"))
        v2 = to_float(w52.get("amyloid_Mean6_CB"))
        if v1 is None or v2 is None:
            continue
        if bl.get("apx_group") == "NoSupport":
            itt_ctrl_amy.append(v2 - v1)
        elif bl.get("apx_group") == "AExSupport":
            itt_aex_amy.append(v2 - v1)
    p_table2_amy_welch = float(stats.ttest_ind(itt_ctrl_amy, itt_aex_amy, equal_var=False).pvalue)

    out = {
        "declared_methods_run": {
            "randomized_n": len(bl_recs),
            "pooled_age_mean": round(float(np.mean(all_ages_clean)), 4),
            "pooled_age_sd": round(float(np.std(all_ages_clean, ddof=1)), 4),
            "table2_amyloid_welch_p": round(p_table2_amy_welch, 4),
            "s1_itt_control_wk52_verbmem_n": len(ctrl_elev_wk52_vm_clean),
            "s1_itt_control_wk52_verbmem_mean": round(float(np.mean(ctrl_elev_wk52_vm_clean)), 4),
            "s1_itt_control_wk52_verbmem_sd": round(float(np.std(ctrl_elev_wk52_vm_clean, ddof=1)), 4),
            "s1_itt_control_hippocampus_chg_mean": round(float(np.mean(ctrl_elev_hip_chg)), 4),
            "s1_pp_elevated_aex_n": len(pp_elev_aex_ids),
            "s1_pp_subthreshold_aex_n": len(pp_sub_aex_ids),
            "s1_pp_elevated_aex_amyloid_chg_mean": round(float(np.mean(pp_elev_amy_chg)), 4),
            "s1_pp_elevated_aex_amyloid_ols_p": round(p_pp_elev_ols, 4),
            "s1_docx_extracted": s1_cells,
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "evaluated_arm": "AExSupport (instead of NoSupport Control under S1 Table ITT Control column)",
            "s1_itt_control_wk52_verbmem_n": len(aex_elev_wk52_vm_clean),
            "s1_itt_control_wk52_verbmem_mean": round(float(np.mean(aex_elev_wk52_vm_clean)), 4),
            "s1_itt_control_wk52_verbmem_sd": round(float(np.std(aex_elev_wk52_vm_clean, ddof=1)), 4),
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
