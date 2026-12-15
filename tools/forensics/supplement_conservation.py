#!/usr/bin/env python3
"""Deterministic supplement vs. main-text conservation and covariate sign-flip suppression verifier."""
from __future__ import annotations

import csv
import io
import math
import re
from typing import Any
import zipfile

from lxml import etree
import numpy as np
from scipy import stats

from forensics.source_anchor import extract_pdf_pages_text
from forensics.spreadsheet_forensics import parse_xlsx_sheets

N_PATTERN_RE = re.compile(r"\b(?:n|N)\s*=\s*([0-9,]{2,7})\b")


def extract_supplement_text_and_tables(raw_bytes: bytes, filename: str) -> dict[str, Any]:
    """Extract plain text, embedded tables, and sample-size mentions from .pdf, .docx, .xlsx, .csv, or .tsv."""
    ext = ("." + filename.rsplit(".", 1)[-1].lower()) if "." in filename else ""
    text_chunks: list[str] = []
    tables: list[list[list[str]]] = []

    if ext == ".pdf" or raw_bytes[:5] == b"%PDF-":
        pages = extract_pdf_pages_text(raw_bytes)
        text_chunks.extend(pages)
    elif ext == ".docx":
        try:
            with zipfile.ZipFile(io.BytesIO(raw_bytes), "r") as zf:
                if "word/document.xml" in zf.namelist():
                    root = etree.fromstring(zf.read("word/document.xml"), parser=etree.XMLParser(recover=True))
                    text_chunks.append(" ".join(root.itertext()))
                    for tbl in root.iter():
                        if tbl.tag.endswith("}tbl") or tbl.tag == "tbl":
                            rows_out: list[list[str]] = []
                            for tr in tbl:
                                if tr.tag.endswith("}tr") or tr.tag == "tr":
                                    row_cells = [
                                        " ".join(tc.itertext()).strip()
                                        for tc in tr
                                        if tc.tag.endswith("}tc") or tc.tag == "tc"
                                    ]
                                    if any(row_cells):
                                        rows_out.append(row_cells)
                            if rows_out:
                                tables.append(rows_out)
        except zipfile.BadZipFile:
            pass
    elif ext == ".xlsx":
        try:
            sheets = parse_xlsx_sheets(raw_bytes)
            for rows in sheets.values():
                if rows:
                    tables.append(rows)
                    text_chunks.append(" ".join(" ".join(r) for r in rows[:200]))
        except zipfile.BadZipFile:
            pass
    elif ext in (".csv", ".tsv", ".txt"):
        txt = raw_bytes.decode("utf-8", errors="replace")
        text_chunks.append(txt[:200000])
        if ext in (".csv", ".tsv"):
            delim = "\t" if ext == ".tsv" else ","
            rows = list(csv.reader(io.StringIO(txt), delimiter=delim))
            if rows:
                tables.append(rows[:500])

    full_text = " ".join(" ".join(text_chunks).split())
    n_mentions: list[int] = []
    for m in N_PATTERN_RE.finditer(full_text):
        try:
            val = int(m.group(1).replace(",", ""))
            if 5 <= val <= 5_000_000:
                n_mentions.append(val)
        except ValueError:
            continue

    return {
        "filename": filename,
        "ext": ext,
        "text_length": len(full_text),
        "table_count": len(tables),
        "tables": tables[:20],
        "n_mentions": sorted(set(n_mentions)),
        "text_preview": full_text[:1500],
        "full_text": full_text,
    }


def verify_denominator_conservation(
    main_text_n: int,
    supplement_subgroup_ns: list[int],
    declared_missing_or_excluded: int = 0,
    subgroup_labels: list[str] | None = None,
    partition_confirmed: bool = True,
) -> dict[str, Any]:
    """Verify whether mutually exclusive supplemental subgroup/site/arm counts conserve main-text analyzed N."""
    if not partition_confirmed:
        raise ValueError("Subgroups do not form a verified partition")
    if int(main_text_n) <= 0 or not supplement_subgroup_ns:
        raise ValueError("main_text_n must be positive and supplement_subgroup_ns non-empty")
    sub_vals = [int(x) for x in supplement_subgroup_ns]
    if any(x < 0 for x in sub_vals):
        raise ValueError("Subgroup counts must be non-negative")

    sub_sum = sum(sub_vals)
    expected_total = int(main_text_n) + int(declared_missing_or_excluded)
    discrepancy = sub_sum - int(main_text_n)
    discrepancy_after_declared = sub_sum - expected_total
    # Also check whether supplement sum equals main_text_n - declared_missing_or_excluded (missing omitted from subgroups)
    discrepancy_minus_declared = sub_sum - (int(main_text_n) - int(declared_missing_or_excluded))
    min_abs_gap = min(abs(discrepancy), abs(discrepancy_after_declared), abs(discrepancy_minus_declared))
    confirmed = bool(partition_confirmed) and (min_abs_gap > 0)

    return {
        "check_type": "supplement_conservation",
        "mode": "denominator_conservation",
        "main_text_n": int(main_text_n),
        "supplement_subgroup_ns": sub_vals,
        "subgroup_labels": subgroup_labels or [f"subgroup_{i + 1}" for i in range(len(sub_vals))],
        "supplement_sum": sub_sum,
        "declared_missing_or_excluded": int(declared_missing_or_excluded),
        "discrepancy_raw": discrepancy,
        "min_unexplained_gap": min_abs_gap,
        "feasible": not confirmed,
        "verdict_code": "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_covariate_suppression_bounds(
    r_xy: float,
    beta_x_adj: float,
    n: int,
    reported_r2_total: float | None = None,
    max_abs_r_xz: float = 0.99,
    r2_tol: float = 0.015,
    disclosed_suppression_in_text: bool = False,
    flag_undisclosed_sign_flip: bool = False,
) -> dict[str, Any]:
    """Check 3-variable algebraic feasibility of a bivariate-to-adjusted covariate sign-flip or suppression jump."""
    rxy = float(r_xy)
    bx = float(beta_x_adj)
    if abs(rxy) > 1.0:
        raise ValueError("r_xy must lie in [-1, 1]")
    if int(n) < 10:
        raise ValueError("n must be >= 10")

    # Search grid over r_xz in [-max_abs_r_xz, max_abs_r_xz] excluding 0:
    # From beta_x = (r_xy - r_xz * r_zy) / (1 - r_xz^2), solve for implied r_zy:
    # r_zy = (r_xy - beta_x * (1 - r_xz^2)) / r_xz
    # Then check 3x3 PSD: det(R) = 1 + 2*r_xy*r_xz*r_zy - r_xy^2 - r_xz^2 - r_zy^2 >= 0
    # and R^2_total = (r_xy^2 + r_zy^2 - 2*r_xy*r_xz*r_zy) / (1 - r_xz^2) <= reported_r2_total + r2_tol.
    grid = np.linspace(-abs(max_abs_r_xz), abs(max_abs_r_xz), 4001)
    feasible_points = 0
    min_r2_required = 10.0
    min_collinearity_required = 1.0

    for rxz in grid:
        if abs(rxz) < 1e-4:
            if abs(bx - rxy) <= 1e-4:
                feasible_points += 1
                min_r2_required = min(min_r2_required, rxy * rxy)
                min_collinearity_required = 0.0
            continue
        rzy = (rxy - bx * (1.0 - rxz * rxz)) / rxz
        if abs(rzy) >= 1.0:
            continue
        det3 = 1.0 + 2.0 * rxy * rxz * rzy - rxy * rxy - rxz * rxz - rzy * rzy
        if det3 < -1e-9:
            continue
        r2_tot = (rxy * rxy + rzy * rzy - 2.0 * rxy * rxz * rzy) / (1.0 - rxz * rxz)
        if r2_tot > 1.0 + 1e-7:
            continue
        min_r2_required = min(min_r2_required, r2_tot)
        min_collinearity_required = min(min_collinearity_required, abs(rxz))
        if reported_r2_total is None or r2_tot <= float(reported_r2_total) + r2_tol:
            feasible_points += 1

    algebraically_impossible = feasible_points == 0
    sign_flipped = (rxy * bx < 0.0) and (abs(bx) >= 0.15)
    # Approximate bivariate p-value
    if abs(rxy) >= 0.999999:
        p_unadj = 0.0
    else:
        t_u = abs(rxy) * math.sqrt((int(n) - 2) / max(1e-12, 1.0 - rxy * rxy))
        p_unadj = float(2.0 * stats.t.sf(t_u, int(n) - 2))

    undisclosed_flip_flag = bool(flag_undisclosed_sign_flip and sign_flipped and (not disclosed_suppression_in_text))
    confirmed = algebraically_impossible or undisclosed_flip_flag

    return {
        "check_type": "supplement_conservation",
        "mode": "covariate_suppression_bounds",
        "r_xy": round(rxy, 6),
        "p_unadjusted_approx": round(p_unadj, 6),
        "beta_x_adjusted": round(bx, 6),
        "reported_r2_total": reported_r2_total,
        "min_r2_required_by_algebra": round(min_r2_required, 6) if min_r2_required <= 1.0 else None,
        "min_collinearity_r_xz_required": round(min_collinearity_required, 6) if min_collinearity_required < 1.0 else None,
        "algebraically_impossible": algebraically_impossible,
        "sign_flipped": sign_flipped,
        "disclosed_suppression_in_text": disclosed_suppression_in_text,
        "feasible": not confirmed,
        "verdict_code": "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_supplement_conservation(mode: str = "denominator_conservation", **params: Any) -> dict[str, Any]:
    """Unified dispatcher for supplement_conservation kernel checks."""
    m = str(mode or "denominator_conservation").strip().lower()
    if m == "denominator_conservation":
        return verify_denominator_conservation(**params)
    if m == "covariate_suppression_bounds":
        return verify_covariate_suppression_bounds(**params)
    raise ValueError(f"Unsupported supplement_conservation mode: {mode!r}")
