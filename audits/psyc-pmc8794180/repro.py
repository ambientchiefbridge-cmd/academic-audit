#!/usr/bin/env python3
"""Standalone sandboxed reproduction of Al Thani et al. (2022), PMC8794180 (DOI 10.1371/journal.pone.0263306)."""
from __future__ import annotations

import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile
import numpy as np

CELL_RE = re.compile(r"^([A-Z]+)(\d+)$")


def col_idx(letters: str) -> int:
    val = 0
    for ch in letters:
        val = val * 26 + (ord(ch.upper()) - ord("A") + 1)
    return val - 1


def load_xlsx_rows(xlsx_path: Path) -> tuple[list[str], list[list[str]]]:
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot:
                if si.tag.split("}", 1)[-1] == "si":
                    shared.append("".join(si.itertext()))
        sxml = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        rows_map: dict[int, dict[int, str]] = {}
        max_col = 0
        for elem in sxml.iter():
            if elem.tag.split("}", 1)[-1] != "c":
                continue
            m = CELL_RE.match(elem.attrib.get("r", ""))
            if not m:
                continue
            c = col_idx(m.group(1))
            r = int(m.group(2))
            max_col = max(max_col, c)
            t_attr = elem.attrib.get("t", "")
            val = ""
            for ch in elem:
                ctag = ch.tag.split("}", 1)[-1]
                if ctag == "v" and ch.text is not None:
                    val = ch.text.strip()
                elif ctag == "is":
                    val = "".join(ch.itertext()).strip()
            if t_attr == "s" and val.isdigit():
                val = shared[int(val)]
            rows_map.setdefault(r, {})[c] = val
    matrix = [[rows_map[r].get(c, "") for c in range(max_col + 1)] for r in sorted(rows_map)]
    return matrix[0], matrix[1:]


def fit_ols(y: np.ndarray, cols_list: list[np.ndarray]) -> tuple[np.ndarray, float]:
    X = np.column_stack([np.ones(len(y))] + cols_list)
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    sse = float(np.sum((y - X @ beta) ** 2))
    sst = float(np.sum((y - np.mean(y)) ** 2))
    return beta, 1.0 - (sse / sst)


def build_design_matrix(cols: dict[str, list], idx: list[int], predictors: list[str]) -> tuple[np.ndarray, list[np.ndarray], list[str]]:
    y = np.array([cols["SE_score"][i] for i in idx], dtype=float)
    arrays: list[np.ndarray] = []
    names: list[str] = []
    for p in predictors:
        if p == "uses_ecig":
            arrays.append(np.array([1.0 if cols["uses_ecig"][i] == 1.0 else 0.0 for i in idx], dtype=float))
            names.append("uses_ecig")
        elif p == "quit_attempts_cat":
            arrays.append(np.array([1.0 if cols["quit_attempts_cat"][i] >= 1.0 else 0.0 for i in idx], dtype=float))
            names.append("quit_attempts_cat")
        elif p == "smoking_ban":
            arrays.append(np.array([1.0 if cols["smoking_ban"][i] == 2.0 else 0.0 for i in idx], dtype=float))
            arrays.append(np.array([1.0 if cols["smoking_ban"][i] == 3.0 else 0.0 for i in idx], dtype=float))
            names.extend(["smoking_ban_some", "smoking_ban_complete"])
        else:
            arrays.append(np.array([cols[p][i] for i in idx], dtype=float))
            names.append(p)
    return y, arrays, names


def main() -> None:
    xlsx_path = Path("blob_s1_data.xlsx")
    hdr, raw_rows = load_xlsx_rows(xlsx_path)
    cols: dict[str, list] = {h: [] for h in hdr}
    for r in raw_rows:
        for i, h in enumerate(hdr):
            val = r[i].strip() if i < len(r) else ""
            if val == "":
                cols[h].append(None)
            elif h == "nationality":
                cols[h].append(val)
            else:
                cols[h].append(float(val))

    predictors = [
        "age",
        "educ_college",
        "fager_score",
        "CESD_score",
        "coping_score",
        "smoking_followback_avg",
        "uses_ecig",
        "quit_attempts_cat",
        "smoking_ban",
    ]

    def complete_idx(req_preds: list[str]) -> list[int]:
        out = []
        for i in range(len(raw_rows)):
            if cols["SE_score"][i] is None:
                continue
            if any(cols[p][i] is None for p in req_preds):
                continue
            if "uses_ecig" in req_preds and cols["uses_ecig"][i] == 3.0:
                continue
            out.append(i)
        return out

    idx_full = complete_idx(predictors)
    y_full, X_full_list, names_full = build_design_matrix(cols, idx_full, predictors)
    beta_full, r2_full = fit_ols(y_full, X_full_list)
    bmap = dict(zip(["intercept"] + names_full, [float(v) for v in beta_full]))

    # Fixed n=194 drop-one R2 share (%) per literal Methods description
    fixed_dr2_pct: dict[str, float] = {}
    # Cross-sample drop-one R2 share (%) when dropping predictor without fixing n=194
    unrestricted_dr2_pct: dict[str, float] = {}
    unrestricted_n: dict[str, int] = {}
    for drop_p in predictors:
        rem = [p for p in predictors if p != drop_p]
        y_f, x_f, _ = build_design_matrix(cols, idx_full, rem)
        _, r2_fixed = fit_ols(y_f, x_f)
        fixed_dr2_pct[drop_p] = round(100.0 * (r2_full - r2_fixed) / r2_full, 4)

        idx_rem = complete_idx(rem)
        y_u, x_u, _ = build_design_matrix(cols, idx_rem, rem)
        _, r2_unres = fit_ols(y_u, x_u)
        unrestricted_dr2_pct[drop_p] = round(100.0 * (r2_full - r2_unres) / r2_full, 4)
        unrestricted_n[drop_p] = len(idx_rem)

    jordanian_n = sum(1 for v in cols["nationality"] if v == "Jordanian")
    not_married_n = sum(1 for v in cols["current_married"] if v == 0.0)
    age_over_60_n = sum(1 for v in cols["age"] if v is not None and v > 60.0)

    out = {
        "declared_methods_run": {
            "n": len(idx_full),
            "r2_full": round(r2_full, 6),
            "delta_r2_pct": fixed_dr2_pct["coping_score"],
            "cigs_beta": round(bmap["smoking_followback_avg"], 4),
            "quit_attempt_beta": round(bmap["quit_attempts_cat"], 4),
            "complete_ban_beta": round(bmap["smoking_ban_complete"], 4),
            "fixed_n194_delta_r2_pct": fixed_dr2_pct,
            "jordanian_pct": round(100.0 * jordanian_n / len(raw_rows), 2),
            "not_married_n": not_married_n,
            "age_over_60_n": age_over_60_n,
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "n_reduced_coping": unrestricted_n["coping_score"],
            "delta_r2_pct": unrestricted_dr2_pct["coping_score"],
            "unrestricted_delta_r2_pct": unrestricted_dr2_pct,
            "unrestricted_n": unrestricted_n,
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
