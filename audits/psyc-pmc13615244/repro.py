#!/usr/bin/env python3
"""Deterministic network-disabled verification of Supplementary Information DOCX (Tables S1-S3) for PMC13615244."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

DOCX_NAME = "blob_s3_moesm1_docx.docx"
EXPECTED_SHA = "3a036207a55839f4b5c8f4daa81ffe12a5b742697594985aaafb9d107b81e5ce"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def parse_corr_matrix(rows: list[list[str]], start_row: int) -> list[list[float]]:
    mat = [[1.0 if i == j else 0.0 for j in range(9)] for i in range(9)]
    for i in range(9):
        cells = rows[start_row + i]
        for j in range(i):
            val = float(cells[2 + j].replace("−", "-"))
            mat[i][j] = val
            mat[j][i] = val
    return mat


def mat_mul(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    n = len(a)
    m = len(b[0])
    k = len(b)
    return [[sum(a[i][t] * b[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def raw_cronbach_and_sd(corr: list[list[float]], item_sds: list[float], indices: list[int]) -> tuple[float, float]:
    k = len(indices)
    d = [[item_sds[idx] if i == j else 0.0 for j, idx in enumerate(indices)] for i in range(k)]
    sub_r = [[corr[i][j] for j in indices] for i in indices]
    cov = mat_mul(mat_mul(d, sub_r), d)
    v_items = sum(cov[i][i] for i in range(k))
    v_total = sum(cov[i][j] for i in range(k) for j in range(k))
    alpha = (k / (k - 1)) * (1.0 - v_items / v_total)
    return alpha, math.sqrt(v_total)


def main() -> None:
    raw = Path(DOCX_NAME).read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    if actual_sha != EXPECTED_SHA:
        raise RuntimeError(f"DOCX SHA mismatch: {actual_sha}")

    with zipfile.ZipFile(DOCX_NAME, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))

    tables: list[list[list[str]]] = []
    for tb in root.findall(".//w:tbl", NS):
        rows = []
        for tr in tb.findall(".//w:tr", NS):
            cells = [
                " ".join("".join(t.text or "" for t in tc.findall(".//w:t", NS)).split())
                for tc in tr.findall(".//w:tc", NS)
            ]
            rows.append(cells)
        tables.append(rows)

    # Extract item means and SDs from Table S2 (index 1)
    tbl_s2 = tables[1]
    t1_sds = [float(tbl_s2[3 + i][3]) for i in range(9)]
    t2_sds = [float(tbl_s2[15 + i][3]) for i in range(9)]
    t2_means = [float(tbl_s2[15 + i][2]) for i in range(9)]
    t2_mins = [float(tbl_s2[15 + i][4]) for i in range(9)]

    # Extract 9x9 correlation matrices from Table S3 (index 2)
    tbl_s3 = tables[2]
    r_t1 = parse_corr_matrix(tbl_s3, 2)
    r_t2 = parse_corr_matrix(tbl_s3, 12)

    a_t1_tot, sd_t1_tot = raw_cronbach_and_sd(r_t1, t1_sds, list(range(9)))
    a_t1_mbk, sd_t1_mbk = raw_cronbach_and_sd(r_t1, t1_sds, list(range(4)))
    a_t1_mtb, sd_t1_mtb = raw_cronbach_and_sd(r_t1, t1_sds, list(range(4, 9)))

    a_t2_tot, sd_t2_tot = raw_cronbach_and_sd(r_t2, t2_sds, list(range(9)))
    a_t2_mbk, sd_t2_mbk = raw_cronbach_and_sd(r_t2, t2_sds, list(range(4)))
    a_t2_mtb, sd_t2_mtb = raw_cronbach_and_sd(r_t2, t2_sds, list(range(4, 9)))

    published_alphas = [
        (a_t1_tot, 0.82),
        (a_t1_mbk, 0.98),
        (a_t1_mtb, 0.59),
        (a_t2_tot, 0.84),
        (a_t2_mbk, 0.96),
        (a_t2_mtb, 0.73),
    ]
    reproduced_count = sum(1 for calc, pub in published_alphas if round(calc, 2) == pub)

    t2_mtb_sum_means = sum(t2_means[4:])
    t2_mtb_sum_mins = sum(t2_mins[4:])

    result = {
        "declared_methods_run": {
            "reproduced_alphas": float(reproduced_count),
            "table_count": len(tables),
            "docx_sha256": actual_sha,
            "t1_alphas": [round(a_t1_tot, 4), round(a_t1_mbk, 4), round(a_t1_mtb, 4)],
            "t2_alphas": [round(a_t2_tot, 4), round(a_t2_mbk, 4), round(a_t2_mtb, 4)],
            "t1_implied_sds": [round(sd_t1_tot, 4), round(sd_t1_mbk, 4), round(sd_t1_mtb, 4)],
            "t2_implied_sds": [round(sd_t2_tot, 4), round(sd_t2_mbk, 4), round(sd_t2_mtb, 4)],
            "t2_mtb_item_mean_sum": round(t2_mtb_sum_means, 2),
            "t2_mtb_item_min_sum": int(t2_mtb_sum_mins),
            "t1_table_s2_n_header": tbl_s2[1][1],
            "t2_table_s2_n_header": tbl_s2[13][1],
        }
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
