#!/usr/bin/env python3
"""Deterministic .xlsx ZIP XML internals and tabular microdata forensics (pure stdlib + lxml + numpy + scipy)."""
from __future__ import annotations

from collections import defaultdict
import csv
import gzip
import io
import math
import re
import struct
from typing import Any
import zipfile

from lxml import etree
import numpy as np
from scipy import stats

CELL_REF_RE = re.compile(r"^([A-Z]+)(\d+)$")
FLOAT_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")


def _col_to_index(col_letters: str) -> int:
    idx = 0
    for ch in col_letters:
        idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
    return idx - 1


def _strip_ns(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def _count_decimals(raw_str: str) -> int:
    s = raw_str.strip()
    if "e" in s.lower():
        try:
            s = f"{float(s):.12f}".rstrip("0")
        except ValueError:
            return 0
    if "." not in s:
        return 0
    frac = s.split(".", 1)[1].rstrip("0")
    return len(frac)


def parse_xlsx_sheets(xlsx_bytes: bytes) -> dict[str, list[list[str]]]:
    """Extract cell text rows per worksheet from an .xlsx archive using stdlib zipfile + lxml."""
    sheets: dict[str, list[list[str]]] = {}
    with zipfile.ZipFile(io.BytesIO(xlsx_bytes), "r") as zf:
        names = set(zf.namelist())
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in names:
            ss_root = etree.fromstring(zf.read("xl/sharedStrings.xml"), parser=etree.XMLParser(recover=True))
            for si in ss_root:
                if _strip_ns(si.tag) == "si":
                    shared_strings.append("".join(si.itertext()))

        sheet_files = sorted(n for n in names if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"))
        for sf in sheet_files:
            root = etree.fromstring(zf.read(sf), parser=etree.XMLParser(recover=True))
            rows_map: dict[int, dict[int, str]] = defaultdict(dict)
            max_col = 0
            for elem in root.iter():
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
                val_text = ""
                for child in elem:
                    ctag = _strip_ns(child.tag)
                    if ctag == "v" and child.text is not None:
                        val_text = child.text.strip()
                    elif ctag == "is":
                        val_text = "".join(child.itertext()).strip()
                if t_attr == "s" and val_text.isdigit():
                    s_idx = int(val_text)
                    val_text = shared_strings[s_idx] if 0 <= s_idx < len(shared_strings) else ""
                rows_map[r_idx][c_idx] = val_text

            matrix: list[list[str]] = []
            for r_idx in sorted(rows_map):
                row_vals = [rows_map[r_idx].get(c, "") for c in range(max_col + 1)]
                if any(x.strip() for x in row_vals):
                    matrix.append(row_vals)
            sheets[sf] = matrix
    return sheets


def parse_xlsx_named_sheets(xlsx_bytes: bytes) -> dict[str, tuple[str, list[list[str]]]]:
    """Extract cell text rows keyed by workbook tab name -> (sheet_xml_path, matrix)."""
    raw_sheets = parse_xlsx_sheets(xlsx_bytes)
    named: dict[str, tuple[str, list[list[str]]]] = {}
    with zipfile.ZipFile(io.BytesIO(xlsx_bytes), "r") as zf:
        names = set(zf.namelist())
        if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
            wb = etree.fromstring(zf.read("xl/workbook.xml"), parser=etree.XMLParser(recover=True))
            rels = etree.fromstring(zf.read("xl/_rels/workbook.xml.rels"), parser=etree.XMLParser(recover=True))
            rid_to_target: dict[str, str] = {}
            for rel in rels:
                if _strip_ns(rel.tag) == "Relationship":
                    rid = str(rel.get("Id") or "")
                    tgt = str(rel.get("Target") or "").lstrip("/")
                    if tgt and not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    if rid and tgt:
                        rid_to_target[rid] = tgt
            for elem in wb.iter():
                if _strip_ns(elem.tag) == "sheet":
                    tab_name = str(elem.get("name") or "").strip()
                    rid = ""
                    for ak, av in elem.attrib.items():
                        if _strip_ns(ak) == "id":
                            rid = str(av)
                            break
                    target = rid_to_target.get(rid, "")
                    if tab_name and target in raw_sheets:
                        named[tab_name] = (target, raw_sheets[target])
    for sf, matrix in raw_sheets.items():
        if sf not in {v[0] for v in named.values()}:
            named[sf] = (sf, matrix)
    return named


def inspect_xlsx_xml_bytes(xlsx_bytes: bytes) -> dict[str, Any]:
    """Inspect .xlsx ZIP XML internals for formula-column overrides, calcChain inversions, and precision mixtures."""
    formula_overrides: list[dict[str, Any]] = []
    precision_anomalies: list[dict[str, Any]] = []
    calc_chain_inversions: list[dict[str, Any]] = []
    sheets_scanned = 0

    with zipfile.ZipFile(io.BytesIO(xlsx_bytes), "r") as zf:
        names = set(zf.namelist())
        if "xl/calcChain.xml" in names:
            cc_root = etree.fromstring(zf.read("xl/calcChain.xml"), parser=etree.XMLParser(recover=True))
            per_sheet_col: dict[tuple[str, str], list[int]] = defaultdict(list)
            for elem in cc_root.iter():
                if _strip_ns(elem.tag) != "c":
                    continue
                ref = elem.get("r") or ""
                sid = elem.get("i") or "1"
                m = CELL_REF_RE.match(ref)
                if m:
                    per_sheet_col[(sid, m.group(1))].append(int(m.group(2)))
            for (sid, col), row_seq in per_sheet_col.items():
                if len(row_seq) < 12:
                    continue
                # Count sharp non-monotonic backward jumps in an otherwise monotonic formula fill column
                diffs = [row_seq[i + 1] - row_seq[i] for i in range(len(row_seq) - 1)]
                pos_steps = sum(1 for d in diffs if d > 0)
                neg_steps = sum(1 for d in diffs if d < 0)
                # Excel writes calcChain either strictly forward or strictly reverse on fill-down;
                # isolated single/double out-of-order jumps in a mostly monotonic column indicate manual re-entry.
                minority = min(pos_steps, neg_steps)
                majority = max(pos_steps, neg_steps)
                if majority >= 10 and 1 <= minority <= 3:
                    calc_chain_inversions.append(
                        {
                            "sheet_index": sid,
                            "column": col,
                            "formula_cells": len(row_seq),
                            "majority_direction_steps": majority,
                            "minority_inversions": minority,
                        }
                    )

        sheet_files = sorted(n for n in names if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"))
        for sf in sheet_files:
            sheets_scanned += 1
            root = etree.fromstring(zf.read(sf), parser=etree.XMLParser(recover=True))
            col_cells: dict[str, list[dict[str, Any]]] = defaultdict(list)
            for elem in root.iter():
                if _strip_ns(elem.tag) != "c":
                    continue
                ref = elem.get("r") or ""
                m = CELL_REF_RE.match(ref)
                if not m:
                    continue
                col_l, row_n = m.group(1), int(m.group(2))
                t_attr = (elem.get("t") or "").strip()
                has_f = False
                f_text = ""
                v_text = ""
                for child in elem:
                    ctag = _strip_ns(child.tag)
                    if ctag == "f":
                        has_f = True
                        f_text = (child.text or "").strip()
                    elif ctag == "v" and child.text is not None:
                        v_text = child.text.strip()
                is_num = (t_attr in ("", "n")) and bool(FLOAT_RE.match(v_text))
                col_cells[col_l].append(
                    {
                        "ref": ref,
                        "row": row_n,
                        "has_formula": has_f,
                        "formula": f_text,
                        "value": v_text,
                        "is_numeric": is_num,
                    }
                )

            for col_l, cells in col_cells.items():
                cells.sort(key=lambda x: x["row"])
                # Skip row 1 header
                data_cells = [c for c in cells if c["row"] >= 2 and (c["is_numeric"] or c["has_formula"])]
                if len(data_cells) < 10:
                    continue
                n_total = len(data_cells)
                f_cells = [c for c in data_cells if c["has_formula"]]
                non_f_cells = [c for c in data_cells if not c["has_formula"] and c["is_numeric"]]
                # 1. Formula-column interior literal override
                if len(f_cells) / n_total >= 0.85 and 1 <= len(non_f_cells) <= 3:
                    min_f_row = min(c["row"] for c in f_cells)
                    max_f_row = max(c["row"] for c in f_cells)
                    interior_overrides = [c for c in non_f_cells if min_f_row < c["row"] < max_f_row]
                    if interior_overrides:
                        formula_overrides.append(
                            {
                                "sheet": sf,
                                "column": col_l,
                                "total_data_cells": n_total,
                                "formula_cells": len(f_cells),
                                "interior_literal_overrides": [
                                    {"ref": c["ref"], "value": c["value"]} for c in interior_overrides
                                ],
                            }
                        )

                # 2. Extreme floating-point precision mixture in raw numeric columns
                num_cells = [c for c in data_cells if c["is_numeric"]]
                if len(num_cells) >= 15:
                    hi_prec = [c for c in num_cells if _count_decimals(c["value"]) >= 6]
                    lo_prec = [c for c in num_cells if _count_decimals(c["value"]) <= 1]
                    if len(hi_prec) / len(num_cells) >= 0.70 and 3 <= len(lo_prec) <= max(6, int(0.20 * len(num_cells))):
                        hi_vals = np.array([float(c["value"]) for c in hi_prec], dtype=float)
                        lo_vals = np.array([float(c["value"]) for c in lo_prec], dtype=float)
                        if float(np.std(hi_vals)) > 1e-9:
                            # Require all low-precision cells to lie on the same side of the high-precision median
                            med_hi = float(np.median(hi_vals))
                            all_above = bool(np.all(lo_vals > med_hi))
                            all_below = bool(np.all(lo_vals < med_hi))
                            if all_above or all_below:
                                precision_anomalies.append(
                                    {
                                        "sheet": sf,
                                        "column": col_l,
                                        "numeric_cells": len(num_cells),
                                        "high_precision_count": len(hi_prec),
                                        "low_precision_count": len(lo_prec),
                                        "low_precision_refs": [c["ref"] for c in lo_prec[:10]],
                                        "one_sided_direction": "above_median" if all_above else "below_median",
                                    }
                                )

    confirmed = bool(formula_overrides or precision_anomalies)
    return {
        "sheets_scanned": sheets_scanned,
        "formula_overrides": formula_overrides,
        "precision_anomalies": precision_anomalies,
        "calc_chain_inversions": calc_chain_inversions,
        "anomaly_detected": confirmed,
    }


def inspect_tabular_microdata(
    rows: list[list[str]],
    group_col: int | None = None,
    has_header: bool = True,
) -> dict[str, Any]:
    """Check tabular microdata for cloned/constant-offset rows, arm digit heaping, and single-arm correlation collapse."""
    if len(rows) < 6:
        return {
            "row_count": len(rows),
            "continuous_col_count": 0,
            "cloned_or_offset_row_pairs": [],
            "terminal_digit_heaping_divergences": [],
            "single_arm_correlation_collapses": [],
            "anomaly_detected": False,
        }

    header = rows[0] if has_header else [f"col_{i}" for i in range(len(rows[0]))]
    data_rows = rows[1:] if has_header else rows
    n_cols = max(len(r) for r in data_rows)

    # Identify continuous numeric columns (>=80% parseable float, >=6 distinct values, not strictly 1..N sequential ID)
    cont_cols: list[int] = []
    col_float_vals: dict[int, list[float | None]] = {}
    col_raw_strs: dict[int, list[str]] = {}
    for c in range(n_cols):
        if group_col is not None and c == group_col:
            continue
        parsed: list[float | None] = []
        raws: list[str] = []
        non_empty = 0
        ok = 0
        for r in data_rows:
            s = r[c].strip() if c < len(r) else ""
            raws.append(s)
            if not s or s.lower() in ("na", "nan", "null", "none", "."):
                parsed.append(None)
                continue
            non_empty += 1
            if FLOAT_RE.match(s):
                parsed.append(float(s))
                ok += 1
            else:
                parsed.append(None)
        if non_empty >= 10 and (ok / non_empty) >= 0.85:
            vals = [v for v in parsed if v is not None]
            distinct = len(set(vals))
            # Skip strictly sequential IDs (1, 2, 3, ...)
            is_seq = len(vals) >= 10 and all(abs((vals[i + 1] - vals[i]) - 1.0) < 1e-9 for i in range(min(15, len(vals) - 1)))
            if distinct >= 6 and not is_seq:
                cont_cols.append(c)
                col_float_vals[c] = parsed
                col_raw_strs[c] = raws

    # Auto-detect binary group column if not provided
    detected_group_col = group_col
    if detected_group_col is None:
        for c in range(n_cols):
            if c in cont_cols:
                continue
            cname = header[c].lower() if c < len(header) else ""
            vals = [r[c].strip() for r in data_rows if c < len(r) and r[c].strip()]
            uniq = sorted(set(vals))
            if len(uniq) == 2 and any(k in cname for k in ("arm", "group", "treat", "cond", "control", "tx")):
                counts = [vals.count(u) for u in uniq]
                if min(counts) >= 20:
                    detected_group_col = c
                    break

    # 1. Exact or constant-offset cloned participant vectors across >=5 continuous columns
    cloned_pairs: list[dict[str, Any]] = []
    if len(cont_cols) >= 5 and len(data_rows) <= 2500:
        # Build numeric vectors for complete rows over first up to 20 continuous columns
        use_cols = cont_cols[:20]
        complete_idx: list[int] = []
        vecs: list[np.ndarray] = []
        for i in range(len(data_rows)):
            vals = [col_float_vals[c][i] for c in use_cols]
            if all(v is not None for v in vals):
                complete_idx.append(i)
                vecs.append(np.array(vals, dtype=float))
        # Hash by centered vector (row - row[0]) rounded to 6 decimals -> O(N) exact/constant-offset detection!
        buckets: dict[tuple[float, ...], list[int]] = defaultdict(list)
        for pos, vec in enumerate(vecs):
            # Require non-constant row vector so all-zero rows do not trigger false clones
            if float(np.std(vec)) < 1e-6:
                continue
            key = tuple(round(float(x - vec[0]), 6) for x in vec)
            buckets[key].append(pos)
        for positions in buckets.values():
            if len(positions) >= 2:
                for a_i in range(len(positions)):
                    for b_i in range(a_i + 1, min(len(positions), a_i + 4)):
                        pa, pb = positions[a_i], positions[b_i]
                        diff = vecs[pb] - vecs[pa]
                        if float(np.std(diff)) < 1e-9:
                            cloned_pairs.append(
                                {
                                    "row_a": complete_idx[pa] + (2 if has_header else 1),
                                    "row_b": complete_idx[pb] + (2 if has_header else 1),
                                    "columns_matched": len(use_cols),
                                    "constant_offset": round(float(diff[0]), 6),
                                }
                            )
                            if len(cloned_pairs) >= 15:
                                break
                    if len(cloned_pairs) >= 15:
                        break
            if len(cloned_pairs) >= 15:
                break

    # 2. Between-arm terminal-digit heaping divergence (0/5 last-digit heaping)
    heaping_flags: list[dict[str, Any]] = []
    corr_collapses: list[dict[str, Any]] = []
    if detected_group_col is not None:
        arm_indices: dict[str, list[int]] = defaultdict(list)
        for i, r in enumerate(data_rows):
            g = r[detected_group_col].strip() if detected_group_col < len(r) else ""
            if g:
                arm_indices[g].append(i)
        valid_arms = [g for g, idxs in arm_indices.items() if len(idxs) >= 20]
        if len(valid_arms) == 2:
            arm_a, arm_b = valid_arms[0], valid_arms[1]
            idx_a, idx_b = arm_indices[arm_a], arm_indices[arm_b]
            for c in cont_cols:
                # Inspect columns with decimal places or wide integer range (>=20 distinct)
                digs_a = []
                digs_b = []
                for i in idx_a:
                    s = col_raw_strs[c][i]
                    if FLOAT_RE.match(s) and ("." in s or abs(float(s)) >= 10):
                        d_ch = re.sub(r"\D+", "", s)[-1:]
                        if d_ch:
                            digs_a.append(d_ch)
                for i in idx_b:
                    s = col_raw_strs[c][i]
                    if FLOAT_RE.match(s) and ("." in s or abs(float(s)) >= 10):
                        d_ch = re.sub(r"\D+", "", s)[-1:]
                        if d_ch:
                            digs_b.append(d_ch)
                if len(digs_a) >= 20 and len(digs_b) >= 20:
                    h_a = sum(1 for d in digs_a if d in ("0", "5"))
                    h_b = sum(1 for d in digs_b if d in ("0", "5"))
                    rate_a = h_a / len(digs_a)
                    rate_b = h_b / len(digs_b)
                    if abs(rate_a - rate_b) >= 0.25:
                        tbl = [[h_a, len(digs_a) - h_a], [h_b, len(digs_b) - h_b]]
                        _, p_val, _, _ = stats.chi2_contingency(tbl, correction=False)
                        if p_val < 0.0005:
                            heaping_flags.append(
                                {
                                    "column": header[c] if c < len(header) else f"col_{c}",
                                    "arm_a": arm_a,
                                    "arm_b": arm_b,
                                    "heaping_rate_a": round(rate_a, 4),
                                    "heaping_rate_b": round(rate_b, 4),
                                    "chi2_p_value": round(float(p_val), 8),
                                }
                            )

            # 3. Single-arm secondary-covariate correlation collapse (Fisher z test)
            if len(idx_a) >= 25 and len(idx_b) >= 25 and len(cont_cols) >= 2:
                pair_cols = cont_cols[:16]
                n_pairs = len(pair_cols) * (len(pair_cols) - 1) // 2
                for p1 in range(len(pair_cols)):
                    for p2 in range(p1 + 1, len(pair_cols)):
                        c1, c2 = pair_cols[p1], pair_cols[p2]
                        xa = [(col_float_vals[c1][i], col_float_vals[c2][i]) for i in idx_a if col_float_vals[c1][i] is not None and col_float_vals[c2][i] is not None]
                        xb = [(col_float_vals[c1][i], col_float_vals[c2][i]) for i in idx_b if col_float_vals[c1][i] is not None and col_float_vals[c2][i] is not None]
                        if len(xa) < 25 or len(xb) < 25:
                            continue
                        a1, a2 = np.array([x[0] for x in xa]), np.array([x[1] for x in xa])
                        b1, b2 = np.array([x[0] for x in xb]), np.array([x[1] for x in xb])
                        if np.std(a1) < 1e-9 or np.std(a2) < 1e-9 or np.std(b1) < 1e-9 or np.std(b2) < 1e-9:
                            continue
                        ra = float(np.corrcoef(a1, a2)[0, 1])
                        rb = float(np.corrcoef(b1, b2)[0, 1])
                        if (abs(ra) >= 0.55 and abs(rb) <= 0.10) or (abs(rb) >= 0.55 and abs(ra) <= 0.10):
                            ra_c = max(-0.999999, min(0.999999, ra))
                            rb_c = max(-0.999999, min(0.999999, rb))
                            za = math.atanh(ra_c)
                            zb = math.atanh(rb_c)
                            se_z = math.sqrt(1.0 / (len(xa) - 3) + 1.0 / (len(xb) - 3))
                            z_diff = abs(za - zb) / se_z
                            p_raw = float(2.0 * stats.norm.sf(z_diff))
                            p_bonf = min(1.0, p_raw * max(1, n_pairs))
                            if p_bonf < 0.0005:
                                corr_collapses.append(
                                    {
                                        "col_1": header[c1] if c1 < len(header) else f"col_{c1}",
                                        "col_2": header[c2] if c2 < len(header) else f"col_{c2}",
                                        "arm_a": arm_a,
                                        "r_arm_a": round(ra, 4),
                                        "n_arm_a": len(xa),
                                        "arm_b": arm_b,
                                        "r_arm_b": round(rb, 4),
                                        "n_arm_b": len(xb),
                                        "fisher_z": round(z_diff, 4),
                                        "p_bonferroni": round(p_bonf, 8),
                                    }
                                )

    confirmed = bool(cloned_pairs or heaping_flags or corr_collapses)
    return {
        "row_count": len(data_rows),
        "continuous_col_count": len(cont_cols),
        "detected_group_col": detected_group_col,
        "cloned_or_offset_row_pairs": cloned_pairs,
        "terminal_digit_heaping_divergences": heaping_flags,
        "single_arm_correlation_collapses": corr_collapses,
        "anomaly_detected": confirmed,
    }


def _extract_dta_tag(blob: bytes, tag: str) -> bytes:
    start_tok = f"<{tag}>".encode("ascii")
    end_tok = f"</{tag}>".encode("ascii")
    s = blob.find(start_tok)
    if s < 0:
        raise ValueError(f"Stata .dta missing <{tag}> section")
    s += len(start_tok)
    e = blob.find(end_tok, s)
    if e < 0:
        raise ValueError(f"Stata .dta missing </{tag}> closing tag")
    return blob[s:e]


def parse_stata_dta_bytes(dta_bytes: bytes, max_rows: int = 50000) -> list[list[str]]:
    """Pure-Python Stata .dta binary parser supporting modern formats 117/118/119 and classic 113/114/115."""
    if not dta_bytes:
        raise ValueError("Empty Stata .dta bytes")

    if dta_bytes.lstrip().startswith(b"<stata_dta>"):
        header_b = _extract_dta_tag(dta_bytes, "header")
        rel_str = _extract_dta_tag(header_b, "release").decode("ascii", errors="replace").strip()
        rel = int(rel_str) if rel_str.isdigit() else 118
        bo_str = _extract_dta_tag(header_b, "byteorder").decode("ascii", errors="replace").strip().upper()
        endian = "<" if bo_str == "LSF" else ">"
        k_raw = _extract_dta_tag(header_b, "K")
        n_raw = _extract_dta_tag(header_b, "N")
        k_vars = struct.unpack(endian + ("I" if len(k_raw) == 4 else "H"), k_raw)[0]
        n_obs = struct.unpack(endian + ("Q" if len(n_raw) == 8 else "I"), n_raw)[0]

        vtypes_b = _extract_dta_tag(dta_bytes, "variable_types")
        if len(vtypes_b) < 2 * k_vars:
            raise ValueError("Stata .dta variable_types truncated")
        vtypes = list(struct.unpack(f"{endian}{k_vars}H", vtypes_b[: 2 * k_vars]))

        vnames_b = _extract_dta_tag(dta_bytes, "varnames")
        name_stride = 129 if rel >= 118 else 33
        varnames: list[str] = []
        for idx in range(k_vars):
            chunk = vnames_b[idx * name_stride : (idx + 1) * name_stride]
            nm = chunk.split(b"\x00", 1)[0].decode("utf-8", errors="replace").strip()
            varnames.append(nm or f"var_{idx + 1}")

        data_b = _extract_dta_tag(dta_bytes, "data")
        rows: list[list[str]] = [varnames]
        offset = 0
        limit_obs = min(int(n_obs), int(max_rows))
        for _ in range(limit_obs):
            row: list[str] = []
            for vt in vtypes:
                if vt == 65530:  # byte (int8)
                    val = struct.unpack_from(endian + "b", data_b, offset)[0]
                    offset += 1
                    row.append("" if val > 100 else str(val))
                elif vt == 65529:  # int (int16)
                    val = struct.unpack_from(endian + "h", data_b, offset)[0]
                    offset += 2
                    row.append("" if val > 32740 else str(val))
                elif vt == 65528:  # long (int32)
                    val = struct.unpack_from(endian + "i", data_b, offset)[0]
                    offset += 4
                    row.append("" if val > 2147483620 else str(val))
                elif vt == 65527:  # float (float32)
                    val = struct.unpack_from(endian + "f", data_b, offset)[0]
                    offset += 4
                    row.append("" if (math.isnan(val) or math.isinf(val) or val >= 1.7014117e38) else f"{val:.8g}")
                elif vt == 65526:  # double (float64)
                    val = struct.unpack_from(endian + "d", data_b, offset)[0]
                    offset += 8
                    row.append("" if (math.isnan(val) or math.isinf(val) or val >= 8.988465674311579e307) else f"{val:.12g}")
                elif vt == 32768:  # strL 8-byte pointer
                    offset += 8
                    row.append("")
                elif 1 <= vt <= 2045:  # fixed-width str#
                    raw_s = data_b[offset : offset + vt]
                    offset += vt
                    row.append(raw_s.split(b"\x00", 1)[0].decode("utf-8", errors="replace").strip())
                else:
                    raise ValueError(f"Unsupported Stata .dta variable type code: {vt}")
            rows.append(row)
        return rows

    # Classic Stata 113 / 114 / 115 binary header
    rel = dta_bytes[0]
    if rel not in (113, 114, 115) or len(dta_bytes) < 109:
        raise ValueError(f"Unsupported Stata .dta format header byte: {rel!r}")
    endian = "<" if dta_bytes[1] == 2 else ">"
    k_vars = struct.unpack_from(endian + "H", dta_bytes, 4)[0]
    n_obs = struct.unpack_from(endian + "I", dta_bytes, 6)[0]
    pos = 109
    typlist = list(dta_bytes[pos : pos + k_vars])
    pos += k_vars
    varnames = []
    for _ in range(k_vars):
        varnames.append(dta_bytes[pos : pos + 33].split(b"\x00", 1)[0].decode("latin-1", errors="replace").strip())
        pos += 33
    pos += 2 * (k_vars + 1)  # srtlist
    fmt_width = 49 if rel >= 114 else 12
    pos += fmt_width * k_vars  # fmtlist
    pos += 33 * k_vars  # lbllist
    pos += 81 * k_vars  # variable labels
    # Skip expansion fields until (type=0, len=0)
    while pos + 5 <= len(dta_bytes):
        etype = dta_bytes[pos]
        elen = struct.unpack_from(endian + "I", dta_bytes, pos + 1)[0]
        pos += 5 + elen
        if etype == 0 and elen == 0:
            break
    rows = [varnames]
    limit_obs = min(int(n_obs), int(max_rows))
    for _ in range(limit_obs):
        row = []
        for vt in typlist:
            if vt == 251:  # byte
                val = struct.unpack_from(endian + "b", dta_bytes, pos)[0]
                pos += 1
                row.append("" if val > 100 else str(val))
            elif vt == 252:  # int
                val = struct.unpack_from(endian + "h", dta_bytes, pos)[0]
                pos += 2
                row.append("" if val > 32740 else str(val))
            elif vt == 253:  # long
                val = struct.unpack_from(endian + "i", dta_bytes, pos)[0]
                pos += 4
                row.append("" if val > 2147483620 else str(val))
            elif vt == 254:  # float
                val = struct.unpack_from(endian + "f", dta_bytes, pos)[0]
                pos += 4
                row.append("" if (math.isnan(val) or math.isinf(val) or val >= 1.7014117e38) else f"{val:.8g}")
            elif vt == 255:  # double
                val = struct.unpack_from(endian + "d", dta_bytes, pos)[0]
                pos += 8
                row.append("" if (math.isnan(val) or math.isinf(val) or val >= 8.988465674311579e307) else f"{val:.12g}")
            elif 1 <= vt <= 244:
                raw_s = dta_bytes[pos : pos + vt]
                pos += vt
                row.append(raw_s.split(b"\x00", 1)[0].decode("latin-1", errors="replace").strip())
            else:
                raise ValueError(f"Unsupported classic Stata .dta type byte: {vt}")
        rows.append(row)
    return rows


def parse_spss_sav_bytes(sav_bytes: bytes) -> list[list[str]]:
    """Pure-Python parser for standard SPSS .sav ($FL2/$FL3) binary files (uncompressed & bytecode-compressed)."""
    if len(sav_bytes) < 176 or sav_bytes[:4] not in (b"$FL2", b"$FL3"):
        raise ValueError("Not a valid SPSS .sav ($FL2/$FL3) binary file")

    layout_le = struct.unpack_from("<i", sav_bytes, 64)[0]
    layout_be = struct.unpack_from(">i", sav_bytes, 64)[0]
    if layout_le in (2, 3):
        endian = "<"
    elif layout_be in (2, 3):
        endian = ">"
    else:
        raise ValueError(f"Unrecognized SPSS .sav layout code ({layout_le}/{layout_be})")

    ncases = struct.unpack_from(endian + "i", sav_bytes, 80)[0]
    compression = struct.unpack_from(endian + "i", sav_bytes, 72)[0]
    bias = struct.unpack_from(endian + "d", sav_bytes, 88)[0]

    pos = 176
    variables: list[tuple[str, int]] = []  # (name, var_type: 0=numeric, >0=string width)
    slot_specs: list[tuple[int, int]] = []  # (var_idx, slot_kind: 0=num, >0=str_chunk)

    while pos + 4 <= len(sav_bytes):
        rec_type = struct.unpack_from(endian + "i", sav_bytes, pos)[0]
        pos += 4
        if rec_type == 2:
            if pos + 28 > len(sav_bytes):
                break
            vtype, has_label, n_missing, _print_fmt, _write_fmt = struct.unpack_from(endian + "iiiii", sav_bytes, pos)
            raw_name = sav_bytes[pos + 20 : pos + 28]
            pos += 28
            if has_label:
                lbl_len = struct.unpack_from(endian + "i", sav_bytes, pos)[0]
                pos += 4 + ((lbl_len + 3) // 4) * 4
            if n_missing != 0:
                pos += 8 * abs(n_missing)
            if vtype >= 0:
                vname = raw_name.decode("latin-1", errors="replace").strip() or f"var_{len(variables) + 1}"
                v_idx = len(variables)
                variables.append((vname, vtype))
                slot_specs.append((v_idx, vtype))
            else:
                # Continuation 8-byte string slot
                slot_specs.append((len(variables) - 1, -1))
        elif rec_type == 3:
            count = struct.unpack_from(endian + "i", sav_bytes, pos)[0]
            pos += 4
            for _ in range(max(0, count)):
                pos += 8
                slen = sav_bytes[pos]
                pos += 1 + ((slen + 7) // 8) * 8 - 1 if (slen + 1) % 8 != 0 else 1 + slen
        elif rec_type == 4:
            count = struct.unpack_from(endian + "i", sav_bytes, pos)[0]
            pos += 4 + 4 * max(0, count)
        elif rec_type == 6:
            n_lines = struct.unpack_from(endian + "i", sav_bytes, pos)[0]
            pos += 4 + 80 * max(0, n_lines)
        elif rec_type == 7:
            subtype, size, count = struct.unpack_from(endian + "iii", sav_bytes, pos)
            pos += 12
            payload = sav_bytes[pos : pos + max(0, size * count)]
            pos += max(0, size * count)
            if subtype == 13:
                # Long variable names map: SHORT=Long\t...
                long_map = {}
                for pair in payload.decode("utf-8", errors="replace").split("\t"):
                    if "=" in pair:
                        k, v = pair.split("=", 1)
                        long_map[k.strip().upper()] = v.strip()
                variables = [(long_map.get(nm.upper(), nm), vt) for nm, vt in variables]
        elif rec_type == 999:
            pos += 4  # filler 0
            break
        else:
            break

    if not variables:
        raise ValueError("SPSS .sav dictionary contained zero variables")

    rows: list[list[str]] = [[nm for nm, _ in variables]]
    n_slots = len(slot_specs)
    sysmis_thresh = -1e307

    if compression == 0:
        row_bytes = 8 * n_slots
        max_rows = ncases if ncases > 0 else (len(sav_bytes) - pos) // max(1, row_bytes)
        for _ in range(min(max_rows, 50000)):
            if pos + row_bytes > len(sav_bytes):
                break
            vals: list[str] = [""] * len(variables)
            for s_idx, (v_idx, skind) in enumerate(slot_specs):
                chunk = sav_bytes[pos + 8 * s_idx : pos + 8 * (s_idx + 1)]
                if skind == 0:
                    dval = struct.unpack(endian + "d", chunk)[0]
                    vals[v_idx] = "" if (math.isnan(dval) or math.isinf(dval) or dval <= sysmis_thresh) else f"{dval:.12g}"
                else:
                    vals[v_idx] += chunk.decode("latin-1", errors="replace")
            pos += row_bytes
            rows.append([v.strip() for v in vals])
    elif compression == 1:
        # Bytecode compression: 8 command bytes followed by payload 8-byte blocks
        cmd_queue: list[int] = []
        eof_hit = False

        def _next_code() -> int | None:
            nonlocal pos, eof_hit
            if not cmd_queue:
                if pos + 8 > len(sav_bytes):
                    eof_hit = True
                    return None
                cmd_queue.extend(sav_bytes[pos : pos + 8])
                pos += 8
            return cmd_queue.pop(0)

        while not eof_hit and len(rows) - 1 < (ncases if ncases > 0 else 50000):
            vals = [""] * len(variables)
            slot_i = 0
            while slot_i < n_slots:
                code = _next_code()
                if code is None or code == 252:
                    eof_hit = True
                    break
                if code == 0:
                    continue
                v_idx, skind = slot_specs[slot_i]
                if code == 253:
                    if pos + 8 > len(sav_bytes):
                        eof_hit = True
                        break
                    chunk = sav_bytes[pos : pos + 8]
                    pos += 8
                    if skind == 0:
                        dval = struct.unpack(endian + "d", chunk)[0]
                        vals[v_idx] = "" if (math.isnan(dval) or math.isinf(dval) or dval <= sysmis_thresh) else f"{dval:.12g}"
                    else:
                        vals[v_idx] += chunk.decode("latin-1", errors="replace")
                elif code == 254:
                    if skind != 0:
                        vals[v_idx] += "        "
                elif code == 255:
                    if skind == 0:
                        vals[v_idx] = ""
                else:
                    if skind == 0:
                        vals[v_idx] = f"{(float(code) - bias):.12g}"
                slot_i += 1
            if slot_i == n_slots:
                rows.append([v.strip() for v in vals])
    else:
        raise ValueError(f"Unsupported SPSS .sav compression mode: {compression}")
    return rows


def parse_r_rds_bytes(rds_bytes: bytes) -> list[list[str]]:
    """Pure-Python parser for R .rds XDR v2/v3 serialized data.frame files (raw or gzip-compressed)."""
    raw = gzip.decompress(rds_bytes) if rds_bytes[:2] == b"\x1f\x8b" else rds_bytes
    if len(raw) < 16 or raw[:2] != b"X\n":
        raise ValueError("Not a valid R XDR .rds file (expected 'X\\n' header)")

    pos = 2
    fmt_ver, _r_ver, _r_min = struct.unpack_from(">iii", raw, pos)
    pos += 12
    if fmt_ver == 3:
        enc_len = struct.unpack_from(">i", raw, pos)[0]
        pos += 4 + max(0, enc_len)
    elif fmt_ver != 2:
        raise ValueError(f"Unsupported R .rds format version: {fmt_ver}")

    ref_table: list[Any] = []

    def _read_i32() -> int:
        nonlocal pos
        v = struct.unpack_from(">i", raw, pos)[0]
        pos += 4
        return v

    def _read_sexp() -> tuple[Any, dict[str, Any]]:
        nonlocal pos
        flags = _read_i32()
        stype = flags & 0xFF
        has_attr = bool(flags & (1 << 9))
        has_tag = bool(flags & (1 << 10))

        if stype == 254:  # NILVALUE_SXP
            return None, {}
        if stype == 255:  # REFSXP
            ref_idx = (flags >> 8) if (flags >> 8) > 0 else _read_i32()
            val = ref_table[ref_idx - 1] if 1 <= ref_idx <= len(ref_table) else None
            return val, {}
        if stype == 1:  # SYMSXP
            pname, _ = _read_sexp()
            ref_table.append(pname)
            return pname, {}
        if stype == 9:  # CHARSXP
            length = _read_i32()
            if length < 0:
                return "", {}
            s = raw[pos : pos + length].decode("utf-8", errors="replace")
            pos += length
            return s, {}

        attrs: dict[str, Any] = {}
        if stype == 2:  # LISTSXP (attribute pairlist)
            tag_name = None
            if has_attr:
                _read_sexp()
            if has_tag:
                tag_name, _ = _read_sexp()
            car, _ = _read_sexp()
            cdr, cdr_attrs = _read_sexp()
            out_dict: dict[str, Any] = {}
            if isinstance(cdr, dict):
                out_dict.update(cdr)
            elif cdr_attrs:
                out_dict.update(cdr_attrs)
            if tag_name is not None:
                out_dict[str(tag_name)] = car
            return out_dict, out_dict

        val: Any = None
        if stype == 14:  # REALSXP
            n = _read_i32()
            arr = struct.unpack_from(f">{n}d", raw, pos)
            pos += 8 * n
            val = ["" if (math.isnan(x) or math.isinf(x)) else f"{x:.12g}" for x in arr]
        elif stype in (10, 13):  # LGLSXP / INTSXP
            n = _read_i32()
            arr = struct.unpack_from(f">{n}i", raw, pos)
            pos += 4 * n
            val = ["" if x == -2147483648 else str(x) for x in arr]
        elif stype == 16:  # STRSXP
            n = _read_i32()
            val = [str(_read_sexp()[0] or "") for _ in range(n)]
        elif stype == 19:  # VECSXP (list / data.frame)
            n = _read_i32()
            val = [_read_sexp()[0] for _ in range(n)]
        else:
            raise ValueError(f"Unsupported R .rds SEXP type: {stype}")

        if has_attr:
            a_val, _ = _read_sexp()
            if isinstance(a_val, dict):
                attrs = a_val
        return val, attrs

    obj, attrs = _read_sexp()
    if not isinstance(obj, list) or not obj or not all(isinstance(col, list) for col in obj):
        raise ValueError("R .rds object is not a tabular data.frame (VECSXP of equal-length columns)")
    col_names = attrs.get("names") if isinstance(attrs.get("names"), list) else [f"col_{i + 1}" for i in range(len(obj))]
    n_rows = min(len(col) for col in obj)
    rows: list[list[str]] = [[str(nm) for nm in col_names[: len(obj)]]]
    for r_idx in range(n_rows):
        rows.append([str(col[r_idx]) for col in obj])
    return rows


def extract_tabular_rows(raw_bytes: bytes, filename: str = "dataset.csv") -> list[list[str]]:
    """Extract tabular string rows from .dta, .sav, .rds, .xlsx, .tsv, or .csv bytes."""
    ext = ("." + filename.rsplit(".", 1)[-1].lower()) if "." in filename else ""
    if ext == ".dta" or raw_bytes.lstrip().startswith(b"<stata_dta>") or (len(raw_bytes) >= 109 and raw_bytes[0] in (113, 114, 115) and raw_bytes[1] in (1, 2)):
        return parse_stata_dta_bytes(raw_bytes)
    if ext == ".sav" or raw_bytes[:4] in (b"$FL2", b"$FL3"):
        return parse_spss_sav_bytes(raw_bytes)
    if ext == ".rds" or raw_bytes[:2] == b"X\n":
        return parse_r_rds_bytes(raw_bytes)
    if ext == ".xlsx" or raw_bytes[:2] == b"PK":
        sheets = parse_xlsx_sheets(raw_bytes)
        for sname in sorted(sheets):
            if len(sheets[sname]) >= 2:
                return sheets[sname]
        return []
    text = raw_bytes.decode("utf-8", errors="replace")
    delim = "\t" if ext == ".tsv" or (text.count("\t") > text.count(",")) else ","
    return list(csv.reader(io.StringIO(text), delimiter=delim))


def _is_linear_axis(vals: np.ndarray) -> bool:
    """Return True if column is a monotonic linear index/axis (e.g. retention volume, wavelength, time)."""
    if len(vals) < 6:
        return True
    idx = np.arange(len(vals), dtype=float)
    if float(np.std(vals)) < 1e-12:
        return True
    r_idx = float(np.corrcoef(vals, idx)[0, 1])
    if abs(r_idx) >= 0.999:
        return True
    diffs = np.diff(vals)
    mean_step = abs(float(np.mean(diffs)))
    if mean_step > 0 and float(np.std(diffs)) <= 1e-6 * max(1.0, mean_step):
        return True
    return False


def inspect_source_data_arrays(
    rows: list[list[str]],
    *,
    has_header: bool = True,
    min_rows: int = 25,
    min_distinct: int = 15,
) -> dict[str, Any]:
    """Detect verbatim column duplicates, exact affine/scalar rescalings, and rigid (X,Y) spectral translations."""
    if len(rows) < min_rows + (1 if has_header else 0):
        return {
            "row_count": len(rows),
            "verbatim_column_duplicates": [],
            "affine_column_transforms": [],
            "rigid_xy_translations": [],
            "anomaly_detected": False,
        }

    header = rows[0] if has_header else [f"col_{i}" for i in range(len(rows[0]))]
    data_rows = rows[1:] if has_header else rows
    n_cols = max(len(r) for r in data_rows)

    col_vecs: dict[int, list[float | None]] = {}
    non_axis_cols: list[int] = []
    all_num_cols: list[int] = []

    for c in range(n_cols):
        parsed: list[float | None] = []
        valid_vals: list[float] = []
        for r in data_rows:
            s = r[c].strip() if c < len(r) else ""
            if s and FLOAT_RE.match(s):
                v = float(s)
                if math.isfinite(v):
                    parsed.append(v)
                    valid_vals.append(v)
                    continue
            parsed.append(None)
        if len(valid_vals) >= min_rows and len(set(round(v, 9) for v in valid_vals)) >= min_distinct:
            arr = np.asarray(valid_vals, dtype=float)
            col_vecs[c] = parsed
            all_num_cols.append(c)
            if not _is_linear_axis(arr):
                non_axis_cols.append(c)

    def _paired(ca: int, cb: int) -> tuple[np.ndarray, np.ndarray]:
        va, vb = col_vecs[ca], col_vecs[cb]
        pa, pb = [], []
        for a, b in zip(va, vb):
            if a is not None and b is not None:
                pa.append(a)
                pb.append(b)
        return np.asarray(pa, dtype=float), np.asarray(pb, dtype=float)

    def _col_name(c: int) -> str:
        nm = header[c].strip() if c < len(header) else ""
        return nm or f"col_{c + 1}"

    verbatim_dups: list[dict[str, Any]] = []
    affine_hits: list[dict[str, Any]] = []
    for idx_i, ca in enumerate(non_axis_cols):
        for cb in non_axis_cols[idx_i + 1 :]:
            a, b = _paired(ca, cb)
            if len(a) < min_rows:
                continue
            if len(set(np.round(a, 9))) < min_distinct or len(set(np.round(b, 9))) < min_distinct:
                continue
            std_a = float(np.std(a))
            std_b = float(np.std(b))
            if std_a <= 1e-12 or std_b <= 1e-12:
                continue
            max_diff = float(np.max(np.abs(a - b)))
            if max_diff <= 1e-12:
                verbatim_dups.append(
                    {
                        "col_a": ca + 1,
                        "col_b": cb + 1,
                        "name_a": _col_name(ca),
                        "name_b": _col_name(cb),
                        "paired_rows": int(len(a)),
                        "max_abs_diff": max_diff,
                    }
                )
                continue
            r = float(np.corrcoef(a, b)[0, 1])
            if abs(r) < 0.999999:
                continue
            cov_ab = float(np.mean((a - np.mean(a)) * (b - np.mean(b))))
            var_a = float(np.var(a))
            if var_a <= 1e-18:
                continue
            scale = cov_ab / var_a
            offset = float(np.mean(b) - scale * np.mean(a))
            resid = b - (scale * a + offset)
            resid_sd = float(np.std(resid))
            if resid_sd <= 1e-6 * max(1.0, std_b):
                if abs(scale - 1.0) <= 1e-6:
                    kind = "rigid_y_offset"
                elif abs(offset) <= 1e-6 * max(1.0, std_b) and abs(scale - 1.0) > 1e-4:
                    kind = "exact_scalar_scaling"
                else:
                    kind = "affine_transform"
                affine_hits.append(
                    {
                        "col_a": ca + 1,
                        "col_b": cb + 1,
                        "name_a": _col_name(ca),
                        "name_b": _col_name(cb),
                        "kind": kind,
                        "paired_rows": int(len(a)),
                        "scale": round(scale, 9),
                        "offset": round(offset, 9),
                        "residual_sd": float(f"{resid_sd:.3e}"),
                        "pearson_r": round(r, 9),
                    }
                )

    rigid_xy: list[dict[str, Any]] = []
    non_axis_set = set(non_axis_cols)
    num_set = set(all_num_cols)
    xy_pairs = [(c, c + 1) for c in all_num_cols if (c + 1) in non_axis_set and c not in non_axis_set]
    for i, (x1_c, y1_c) in enumerate(xy_pairs):
        for x2_c, y2_c in xy_pairs[i + 1 :]:
            if x1_c not in num_set or x2_c not in num_set:
                continue
            x1, x2 = _paired(x1_c, x2_c)
            y1, y2 = _paired(y1_c, y2_c)
            n_pair = min(len(x1), len(y1))
            if n_pair < min_rows:
                continue
            x1, x2, y1, y2 = x1[:n_pair], x2[:n_pair], y1[:n_pair], y2[:n_pair]
            dx = x2 - x1
            dx_mean = float(np.mean(dx))
            if abs(dx_mean) <= 1e-6 or float(np.std(dx)) > 1e-6:
                continue
            std_y1 = float(np.std(y1))
            if std_y1 <= 1e-12:
                continue
            r_y = float(np.corrcoef(y1, y2)[0, 1])
            if abs(r_y) < 0.999999:
                continue
            scale_y = float(np.mean((y1 - np.mean(y1)) * (y2 - np.mean(y2))) / np.var(y1))
            off_y = float(np.mean(y2) - scale_y * np.mean(y1))
            res_y = float(np.std(y2 - (scale_y * y1 + off_y)))
            if res_y <= 1e-5 * max(1.0, std_y1):
                rigid_xy.append(
                    {
                        "pair_a": [_col_name(x1_c), _col_name(y1_c)],
                        "pair_b": [_col_name(x2_c), _col_name(y2_c)],
                        "paired_rows": int(n_pair),
                        "dx_shift": round(dx_mean, 9),
                        "dy_scale": round(scale_y, 9),
                        "dy_offset": round(off_y, 9),
                        "y_residual_sd": float(f"{res_y:.3e}"),
                    }
                )

    confirmed = bool(verbatim_dups or affine_hits or rigid_xy)
    return {
        "row_count": len(rows),
        "non_axis_col_count": len(non_axis_cols),
        "verbatim_column_duplicates": verbatim_dups[:15],
        "affine_column_transforms": affine_hits[:15],
        "rigid_xy_translations": rigid_xy[:15],
        "anomaly_detected": confirmed,
    }


def verify_joule_law_arrays(
    current_density: list[float],
    voltage: list[float],
    power_density: list[float],
    *,
    min_points: int = 10,
    rel_tol: float = 0.02,
) -> dict[str, Any]:
    """Verify P = J * V physical conservation (Joule's Law) across fuel-cell / electrochemical curves."""
    j = np.asarray(current_density, dtype=float)
    v = np.asarray(voltage, dtype=float)
    p = np.asarray(power_density, dtype=float)
    if not (len(j) == len(v) == len(p)):
        raise ValueError("current_density, voltage, and power_density must have equal length")
    mask = np.isfinite(j) & np.isfinite(v) & np.isfinite(p) & (np.abs(p) > 1e-12) & (np.abs(j * v) > 1e-12)
    j, v, p = j[mask], v[mask], p[mask]
    if len(j) < min_points:
        raise ValueError(f"verify_joule_law_arrays requires at least {min_points} nonzero points, got {len(j)}")

    ratios = (j * v) / p
    med = float(np.median(ratios))
    # Account for consistent power-of-10 unit factor (e.g. mW vs W -> ratio ~1000 or 0.001)
    unit_scale = 1.0
    if med > 0:
        exp10 = round(math.log10(med))
        cand = 10.0**exp10
        if abs(med / cand - 1.0) <= 0.25 and abs(exp10) >= 1:
            unit_scale = cand
    norm_ratios = ratios / unit_scale
    rel_devs = np.abs(norm_ratios - 1.0)
    max_rel_dev = float(np.max(rel_devs))
    frac_violating = float(np.mean(rel_devs > rel_tol))
    violation = max_rel_dev > rel_tol and frac_violating >= 0.20
    return {
        "check_type": "spreadsheet_forensics",
        "mode": "joule_law",
        "points_checked": int(len(norm_ratios)),
        "unit_scale": unit_scale,
        "median_jv_over_p": round(float(np.median(norm_ratios)), 6),
        "min_jv_over_p": round(float(np.min(norm_ratios)), 6),
        "max_jv_over_p": round(float(np.max(norm_ratios)), 6),
        "max_rel_deviation": round(max_rel_dev, 6),
        "fraction_violating_tol": round(frac_violating, 5),
        "feasible": not violation,
        "verdict_code": "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY" if violation else "REPRODUCED_CLEAN",
    }


def verify_spreadsheet_forensics(
    raw_bytes: bytes,
    filename: str = "dataset.xlsx",
    group_col: int | None = None,
    has_header: bool = True,
    sheet_name: str | None = None,
    mode: str = "full",
    current_density: list[float] | None = None,
    voltage: list[float] | None = None,
    power_density: list[float] | None = None,
) -> dict[str, Any]:
    """Deterministic verifier for .xlsx XML tamper signals, tabular microdata, and Source Data spectral/array anomalies."""
    m = str(mode or "full").strip().lower()
    if m == "joule_law":
        if current_density is None or voltage is None or power_density is None:
            raise ValueError("mode='joule_law' requires current_density, voltage, and power_density arrays")
        return verify_joule_law_arrays(current_density, voltage, power_density)

    ext = ("." + filename.rsplit(".", 1)[-1].lower()) if "." in filename else ""
    xml_report: dict[str, Any] | None = None
    micro_reports: list[dict[str, Any]] = []
    source_array_reports: list[dict[str, Any]] = []
    detected_format = "csv"

    def _matches_sheet_filter(tab_nm: str, xml_path: str) -> bool:
        if not sheet_name:
            return True
        want = str(sheet_name).strip().lower()
        return want in (tab_nm.lower(), xml_path.lower())

    if ext == ".dta" or raw_bytes.lstrip().startswith(b"<stata_dta>") or (len(raw_bytes) >= 109 and raw_bytes[0] in (113, 114, 115) and raw_bytes[1] in (1, 2)):
        detected_format = "stata_dta"
        rows = parse_stata_dta_bytes(raw_bytes)
        if m in ("full", "microdata"):
            rep = inspect_tabular_microdata(rows, group_col=group_col, has_header=True)
            rep["sheet"] = "stata_dta"
            micro_reports.append(rep)
        if m in ("full", "source_data_arrays"):
            srep = inspect_source_data_arrays(rows, has_header=True)
            srep["sheet"] = "stata_dta"
            source_array_reports.append(srep)
    elif ext == ".sav" or raw_bytes[:4] in (b"$FL2", b"$FL3"):
        detected_format = "spss_sav"
        rows = parse_spss_sav_bytes(raw_bytes)
        if m in ("full", "microdata"):
            rep = inspect_tabular_microdata(rows, group_col=group_col, has_header=True)
            rep["sheet"] = "spss_sav"
            micro_reports.append(rep)
        if m in ("full", "source_data_arrays"):
            srep = inspect_source_data_arrays(rows, has_header=True)
            srep["sheet"] = "spss_sav"
            source_array_reports.append(srep)
    elif ext == ".rds" or raw_bytes[:2] == b"X\n":
        detected_format = "r_rds"
        rows = parse_r_rds_bytes(raw_bytes)
        if m in ("full", "microdata"):
            rep = inspect_tabular_microdata(rows, group_col=group_col, has_header=True)
            rep["sheet"] = "r_rds"
            micro_reports.append(rep)
        if m in ("full", "source_data_arrays"):
            srep = inspect_source_data_arrays(rows, has_header=True)
            srep["sheet"] = "r_rds"
            source_array_reports.append(srep)
    elif ext == ".xlsx" or raw_bytes[:2] == b"PK":
        detected_format = "xlsx"
        try:
            if m == "full":
                xml_report = inspect_xlsx_xml_bytes(raw_bytes)
            named_sheets = parse_xlsx_named_sheets(raw_bytes)
            for tab_nm, (sf_path, rows) in named_sheets.items():
                if not _matches_sheet_filter(tab_nm, sf_path):
                    continue
                if m in ("full", "microdata") and len(rows) >= 6:
                    rep = inspect_tabular_microdata(rows, group_col=group_col, has_header=has_header)
                    rep["sheet"] = sf_path
                    rep["sheet_name"] = tab_nm
                    micro_reports.append(rep)
                if m in ("full", "source_data_arrays") and len(rows) >= 25:
                    srep = inspect_source_data_arrays(rows, has_header=has_header)
                    srep["sheet"] = sf_path
                    srep["sheet_name"] = tab_nm
                    source_array_reports.append(srep)
        except zipfile.BadZipFile as exc:
            raise ValueError(f"Invalid .xlsx archive: {exc}") from exc
    else:
        detected_format = "tsv" if ext == ".tsv" else "csv"
        text = raw_bytes.decode("utf-8", errors="replace")
        delim = "\t" if ext == ".tsv" or (text.count("\t") > text.count(",")) else ","
        rows = list(csv.reader(io.StringIO(text), delimiter=delim))
        if m in ("full", "microdata"):
            micro_reports.append(inspect_tabular_microdata(rows, group_col=group_col, has_header=has_header))
        if m in ("full", "source_data_arrays"):
            source_array_reports.append(inspect_source_data_arrays(rows, has_header=has_header))

    xml_anom = bool(xml_report and xml_report.get("anomaly_detected"))
    micro_anom = any(bool(r.get("anomaly_detected")) for r in micro_reports)
    array_anom = any(bool(r.get("anomaly_detected")) for r in source_array_reports)
    confirmed = xml_anom or micro_anom or array_anom

    return {
        "check_type": "spreadsheet_forensics",
        "mode": m,
        "filename": filename,
        "detected_format": detected_format,
        "xlsx_xml_report": xml_report,
        "microdata_reports": micro_reports,
        "source_array_reports": source_array_reports,
        "feasible": not confirmed,
        "verdict_code": "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }
