#!/usr/bin/env python3
"""Deterministic verifier for mmc7.xlsx (Table S8) and Benjamini-Hochberg FDR in mmc3/mmc4/mmc6."""
from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

EXPECTED = {
    "blob_supp_mmc7_xlsx.xlsx": "d905a4dcdec7c212cc6b513819bb3b8684f7bbd648cdc3517fe1f1261e3e20dc",
    "blob_supp_mmc3_xlsx.xlsx": "4d51b8b2cbb30815388bd7411fe1cc76ce97a4a3f8e4871129c9ed8bde32990e",
    "blob_supp_mmc4_xlsx.xlsx": "c392e3f823c39b454f01a6a15649ddeef62bd9b95d8cc8e9375e99bf0dac0aa6",
    "blob_supp_mmc6_xlsx.xlsx": "cf7f1f6c35e8db7e006065b62d733b5e80deca4e745370e8aa97b247745fb836",
}

NS_MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def _col_idx(ref: str) -> int:
    letters = "".join(ch for ch in ref if ch.isalpha()).upper()
    idx = 0
    for ch in letters:
        idx = idx * 26 + (ord(ch) - 64)
    return max(0, idx - 1)


def read_first_sheet(xlsx_bytes: bytes) -> list[list[str]]:
    with zipfile.ZipFile(io.BytesIO(xlsx_bytes), "r") as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot.findall(f"{NS_MAIN}si"):
                shared.append("".join(t.text or "" for t in si.iter(f"{NS_MAIN}t")))
        sheet_names = sorted(n for n in zf.namelist() if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n))
        root = ET.fromstring(zf.read(sheet_names[0]))
    rows_out: list[list[str]] = []
    for row in root.iter(f"{NS_MAIN}row"):
        cells: dict[int, str] = {}
        for c in row.findall(f"{NS_MAIN}c"):
            ci = _col_idx(c.attrib.get("r") or "A1")
            ctype = c.attrib.get("t") or ""
            v_el = c.find(f"{NS_MAIN}v")
            is_el = c.find(f"{NS_MAIN}is")
            if ctype == "s" and v_el is not None and (v_el.text or "").isdigit():
                val = shared[int(v_el.text)]
            elif ctype == "inlineStr" and is_el is not None:
                val = "".join(t.text or "" for t in is_el.iter(f"{NS_MAIN}t"))
            elif v_el is not None and v_el.text is not None:
                val = v_el.text
            else:
                val = ""
            cells[ci] = val
        if cells:
            width = max(cells.keys()) + 1
            rows_out.append([cells.get(i, "") for i in range(width)])
    return rows_out


def verify_bh(rows: list[list[str]]) -> tuple[int, int]:
    parsed: list[tuple[float, float]] = []
    for r in rows[1:]:
        if len(r) >= 4 and r[2].strip() and r[3].strip():
            try:
                parsed.append((float(r[2]), float(r[3])))
            except ValueError:
                continue
    n = len(parsed)
    order = sorted(range(n), key=lambda i: parsed[i][0])
    last = 1.0
    bh = [0.0] * n
    for i in reversed(range(n)):
        j = order[i]
        last = min(1.0, min(last, n * parsed[j][0] / (i + 1)))
        bh[j] = last
    mismatches = 0
    for (_, ap), calc in zip(parsed, bh):
        rel = abs(calc - ap) / max(ap, 1e-50)
        if abs(calc - ap) > 0.005 and rel > 0.05:
            mismatches += 1
    return n, mismatches


def main() -> None:
    base = Path(__file__).resolve().parent
    raw_map: dict[str, bytes] = {}
    for fname, exp_sha in EXPECTED.items():
        data = (base / fname).read_bytes()
        act_sha = hashlib.sha256(data).hexdigest()
        if act_sha != exp_sha:
            raise RuntimeError(f"SHA-256 mismatch for {fname}: {act_sha}")
        raw_map[fname] = data

    rows7 = read_first_sheet(raw_map["blob_supp_mmc7_xlsx.xlsx"])[1:]
    max_gap = 0.0
    top20_y = 0
    for r in rows7:
        a_wo = float(r[3])
        a_w = float(r[4])
        rep = float(r[5])
        calc = 100.0 * (a_wo - a_w) / a_w
        max_gap = max(max_gap, abs(calc - rep))
        if r[9].strip().upper() == "Y":
            top20_y += 1

    bh_summary = {}
    total_bh_tests = 0
    total_bh_mism = 0
    for key in ("blob_supp_mmc3_xlsx.xlsx", "blob_supp_mmc4_xlsx.xlsx", "blob_supp_mmc6_xlsx.xlsx"):
        n_t, n_m = verify_bh(read_first_sheet(raw_map[key]))
        bh_summary[key] = {"n": n_t, "mismatches": n_m}
        total_bh_tests += n_t
        total_bh_mism += n_m

    out = {
        "declared_methods_run": {
            "mmc7_rows": len(rows7),
            "mmc7_max_formula_gap": max_gap,
            "top20_ic50_count": top20_y,
            "bh_total_tests": total_bh_tests,
            "bh_total_mismatches": total_bh_mism,
            "bh_by_file": bh_summary,
        }
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
