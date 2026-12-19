#!/usr/bin/env python3
"""Deterministic stdlib reproduction witness for PMC10830423 Source Data Excel files."""
from __future__ import annotations

import hashlib
import json
import math
import statistics
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

EXPECTED_SHA256 = {
    "blob_supp_moesm8_xlsx.xlsx": "b110fcb3837a673ad33f4bb17aa9319c86161a10f5a3e0df41863e3d61c5aae4",
    "blob_supp_moesm9_xlsx.xlsx": "ea107e09c77d4e06628bc7685bfef0059aa07357cc975081570b00d76ad468fb",
    "blob_supp_moesm10_xlsx.xlsx": "85219436d9c880542673890928f9a135b99229197c7837c00e014bffc83aaa79",
    "blob_supp_moesm13_xlsx.xlsx": "d11d4aabe549c861515f96c9a23b7a54693eaaac2d00cc9bed339c379a178af6",
}

NS = {
    "s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_blob(filename: str) -> Path:
    for base in (Path("."), Path(__file__).resolve().parent):
        cand = base / filename
        if cand.is_file():
            return cand
    raise FileNotFoundError(f"Missing required Source Data file: {filename}")


def read_xlsx_sheet(path: Path, sheet_name: str) -> dict[int, dict[str, str]]:
    with zipfile.ZipFile(path, "r") as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot.findall("s:si", NS):
                shared.append("".join(t.text or "" for t in si.findall(".//s:t", NS)))
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_map = {el.attrib["Id"]: el.attrib["Target"] for el in rels}
        target = None
        for sh in wb.findall(".//s:sheet", NS):
            if sh.attrib.get("name") == sheet_name:
                rid = sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
                raw_t = rid_map[rid].lstrip("/")
                target = raw_t if raw_t.startswith("xl/") else f"xl/{raw_t}"
                break
        if target is None:
            raise KeyError(f"Sheet {sheet_name!r} not found in {path.name}")
        ws = ET.fromstring(zf.read(target))
        rows: dict[int, dict[str, str]] = {}
        for row in ws.findall(".//s:sheetData/s:row", NS):
            ridx = int(row.attrib["r"])
            cell_map: dict[str, str] = {}
            for cell in row.findall("s:c", NS):
                ref = cell.attrib.get("r", "")
                col = "".join(ch for ch in ref if ch.isalpha())
                ctype = cell.attrib.get("t", "")
                val = cell.find("s:v", NS)
                if val is None or val.text is None:
                    continue
                if ctype == "s":
                    cell_map[col] = shared[int(val.text)]
                elif ctype == "inlineStr":
                    cell_map[col] = "".join(t.text or "" for t in cell.findall(".//s:t", NS))
                else:
                    cell_map[col] = val.text
            if cell_map:
                rows[ridx] = cell_map
        return rows


def _betacf(a: float, b: float, x: float) -> float:
    max_iter = 200
    eps = 3.0e-12
    fpmin = 1.0e-30
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def betainc_reg(a: float, b: float, x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def f_pvalue_two_sided(f_stat: float, dfn: int, dfd: int) -> float:
    return betainc_reg(dfd / 2.0, dfn / 2.0, dfd / (dfd + dfn * f_stat))


def t_pvalue_two_sided(t_stat: float, df: float) -> float:
    return betainc_reg(df / 2.0, 0.5, df / (df + t_stat * t_stat))


def ols_slope_ftest(xs: list[float], ys: list[float]) -> dict[str, float | int]:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    syy = sum((y - my) ** 2 for y in ys)
    slope = sxy / sxx
    r2 = (sxy * sxy) / (sxx * syy)
    dfd = n - 2
    f_stat = r2 * dfd / (1.0 - r2)
    p_val = f_pvalue_two_sided(f_stat, 1, dfd)
    return {
        "n": n,
        "dfn": 1,
        "dfd": dfd,
        "slope": round(slope, 8),
        "r2": round(r2, 6),
        "f_stat": round(f_stat, 6),
        "p_value": round(p_val, 6),
    }


def main() -> None:
    resolved: dict[str, Path] = {}
    verified_hashes: dict[str, str] = {}
    for fname, expected in EXPECTED_SHA256.items():
        path = resolve_blob(fname)
        actual = sha256_file(path)
        if actual != expected:
            raise ValueError(f"SHA-256 mismatch for {fname}: {actual} != {expected}")
        resolved[fname] = path
        verified_hashes[fname] = actual

    # Primary finding: Extended Data Fig. 3e (MOESM13, sheet 'Fig S3e')
    s3e = read_xlsx_sheet(resolved["blob_supp_moesm13_xlsx.xlsx"], "Fig S3e")
    xs_vapb: list[float] = []
    ys_vapb: list[float] = []
    xs_cs: list[float] = []
    ys_cs: list[float] = []
    missing_cs_rows: list[int] = []
    for r in sorted(s3e):
        if r < 3:
            continue
        row = s3e[r]
        if "B" in row and "C" in row:
            xs_vapb.append(float(row["B"]))
            ys_vapb.append(float(row["C"]))
        if "B" in row and "D" in row:
            xs_cs.append(float(row["B"]))
            ys_cs.append(float(row["D"]))
        elif "B" in row:
            missing_cs_rows.append(r)

    vapb_fit = ols_slope_ftest(xs_vapb, ys_vapb)
    vapb_cs_fit = ols_slope_ftest(xs_cs, ys_cs)

    # Positive control 1: Fig. 2d dwell time median (MOESM8, sheet 'Fig 2d')
    f2d = read_xlsx_sheet(resolved["blob_supp_moesm8_xlsx.xlsx"], "Fig 2d")
    f2d_vals = [float(f2d[r]["A"]) for r in sorted(f2d) if r >= 2 and "A" in f2d[r]]
    f2d_med_ms = round(statistics.median(f2d_vals) * 1000.0, 4)

    # Positive control 2: Fig. 4g dwell time medians (MOESM10, sheet 'Fig4f')
    f4f = read_xlsx_sheet(resolved["blob_supp_moesm10_xlsx.xlsx"], "Fig4f")
    wt_vals = [float(f4f[r]["A"]) for r in sorted(f4f) if r >= 2 and "A" in f4f[r]]
    p56s_vals = [float(f4f[r]["B"]) for r in sorted(f4f) if r >= 2 and "B" in f4f[r]]
    wt_med_ms = round(statistics.median(wt_vals) * 1000.0, 4)
    p56s_med_s = round(statistics.median(p56s_vals), 6)

    # Positive control 3: Fig. 3f MitoEnrichment Coefficient log10 Dunnett's T3 (MOESM9)
    f3f = read_xlsx_sheet(resolved["blob_supp_moesm9_xlsx.xlsx"], "Fig 3f")
    me_ctrl = [math.log10(float(f3f[r]["K"])) for r in sorted(f3f) if r >= 5 and "K" in f3f[r] and float(f3f[r]["K"]) > 0.0]
    me_ptpip = [math.log10(float(f3f[r]["M"])) for r in sorted(f3f) if r >= 5 and "M" in f3f[r] and float(f3f[r]["M"]) > 0.0]
    v1 = statistics.variance(me_ctrl)
    v2 = statistics.variance(me_ptpip)
    n1 = len(me_ctrl)
    n2 = len(me_ptpip)
    t_stat = abs(statistics.mean(me_ctrl) - statistics.mean(me_ptpip)) / math.sqrt(v1 / n1 + v2 / n2)
    df_w = ((v1 / n1 + v2 / n2) ** 2) / (((v1 / n1) ** 2) / (n1 - 1) + ((v2 / n2) ** 2) / (n2 - 1))
    p_raw = t_pvalue_two_sided(t_stat, df_w)
    p_sidak3 = 1.0 - (1.0 - p_raw) ** 3

    out = {
        "verified_sha256": verified_hashes,
        "declared_methods_run": {
            "vapb_at_cs_p": vapb_cs_fit["p_value"],
            "vapb_at_cs_n": vapb_cs_fit["n"],
            "vapb_at_cs_dfd": vapb_cs_fit["dfd"],
            "vapb_at_cs_f": vapb_cs_fit["f_stat"],
            "vapb_at_cs_slope": vapb_cs_fit["slope"],
            "vapb_at_cs_r2": vapb_cs_fit["r2"],
            "vapb_at_cs_missing_rows": missing_cs_rows,
            "vapb_p": vapb_fit["p_value"],
            "vapb_n": vapb_fit["n"],
            "vapb_dfd": vapb_fit["dfd"],
            "vapb_f": vapb_fit["f_stat"],
            "vapb_slope": vapb_fit["slope"],
            "vapb_r2": vapb_fit["r2"],
            "fig2d_n": len(f2d_vals),
            "fig2d_median_ms": f2d_med_ms,
            "fig4g_wt_n": len(wt_vals),
            "fig4g_wt_median_ms": wt_med_ms,
            "fig4g_p56s_n": len(p56s_vals),
            "fig4g_p56s_median_s": p56s_med_s,
            "fig3f_me_n_ctrl": n1,
            "fig3f_me_n_ptpip51": n2,
            "fig3f_me_t": round(t_stat, 6),
            "fig3f_me_df": round(df_w, 4),
            "fig3f_me_p_raw": round(p_raw, 8),
            "fig3f_me_p_sidak": round(p_sidak3, 6),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "description": "Caption swaps series labels: assigning the n=24 VAPB regression (dFd=22, p=0.031607) to 'VAPB at ERMCS' reproduces the caption text p=0.0316 and dFd=22.",
            "vapb_at_cs_p": vapb_fit["p_value"],
            "vapb_at_cs_n": vapb_fit["n"],
            "vapb_at_cs_dfd": vapb_fit["dfd"],
            "vapb_p": vapb_cs_fit["p_value"],
            "vapb_dfd": vapb_cs_fit["dfd"],
        },
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
