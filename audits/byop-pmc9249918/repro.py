#!/usr/bin/env python3
"""Deterministic reproduction and cross-consistency script for PMC9249918 / Urban_Albedo_RF."""
from __future__ import annotations

from collections import defaultdict
import csv
import json
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

CELL_REF_RE = re.compile(r"^([A-Z]+)(\d+)$")


def _col_to_index(col_letters: str) -> int:
    idx = 0
    for ch in col_letters:
        idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
    return idx - 1


def _strip_ns(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def parse_xlsx_named_sheets(xlsx_path: Path) -> dict[str, list[list[str]]]:
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        names = set(zf.namelist())
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in names:
            ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in ss_root:
                if _strip_ns(si.tag) == "si":
                    shared_strings.append("".join(si.itertext()))

        raw_sheets: dict[str, list[list[str]]] = {}
        for sf in sorted(n for n in names if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")):
            root = ET.fromstring(zf.read(sf))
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
            raw_sheets[sf] = matrix

        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target: dict[str, str] = {}
        for rel in rels:
            if _strip_ns(rel.tag) == "Relationship":
                rid = str(rel.get("Id") or "")
                tgt = str(rel.get("Target") or "").lstrip("/")
                if tgt and not tgt.startswith("xl/"):
                    tgt = "xl/" + tgt
                if rid and tgt:
                    rid_to_target[rid] = tgt
        named: dict[str, list[list[str]]] = {}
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
                    named[tab_name] = raw_sheets[target]
        return named


def main() -> None:
    cwd = Path(".")
    xlsx_path = cwd / "blob_gh_source_data_xlsx.xlsx"
    kernel_path = cwd / "blob_gh_kernel_26_50.csv"
    lulc_path = cwd / "blob_gh_lulc_ssp1_2050.csv"

    sheets = parse_xlsx_named_sheets(xlsx_path)
    f3 = sheets["Figure3"]
    fig3_map = {(r[0], r[1]): (float(r[3]), float(r[4]), float(r[5])) for r in f3[1:]}

    ssp2_50_m, ssp2_50_u, ssp2_50_l = fig3_map[("SSP2", "50")]
    ssp1_100_m, ssp1_100_u, ssp1_100_l = fig3_map[("SSP1", "100")]
    ssp5_100_m, ssp5_100_u, ssp5_100_l = fig3_map[("SSP5", "100")]

    # Eq. (8): GWP [kg CO2-eq] = RF / (k_CO2 * y_CO2), k_CO2 = 1.76e-15 W/m2/kg, y_CO2 = 0.52
    eq8_gt_per_wm2 = 1.0 / (1.76e-15 * 0.52) / 1e12
    gwp_ssp2_50 = ssp2_50_m * eq8_gt_per_wm2
    gwp_ssp5_100 = ssp5_100_m * eq8_gt_per_wm2

    # Supplementary Table 5 lognormal ECS product: T = (RF/1000) * ECS / 3.7
    ecs_mu, ecs_sd = 1.057983, 0.2850598
    rf_ssp2_50_mu, rf_ssp2_50_sd = 0.2652347, 0.199721
    t_mu_50 = rf_ssp2_50_mu + ecs_mu - math.log(3700.0)
    t_sd_50 = math.hypot(rf_ssp2_50_sd, ecs_sd)
    t_mean_ssp2_50 = math.exp(t_mu_50 + 0.5 * t_sd_50 ** 2)

    rf_ssp2_100_mu, rf_ssp2_100_sd = 0.5995654, 0.2296652
    t_mu_100 = rf_ssp2_100_mu + ecs_mu - math.log(3700.0)
    t_sd_100 = math.hypot(rf_ssp2_100_sd, ecs_sd)
    t_mean_ssp2_100 = math.exp(t_mu_100 + 0.5 * t_sd_100 ** 2)

    # Verify Kernel/Kernal_26_50.csv & LULC/ssp1_2050_mosaic_m.csv grid IDs and values
    with kernel_path.open("r", encoding="utf-8") as fh:
        k_rows = list(csv.DictReader(fh))
    k_ids = {int(r["Id"]) for r in k_rows}
    k_vals = [float(r[f"k26_50_{m}"]) for r in k_rows for m in range(1, 13)]

    with lulc_path.open("r", encoding="utf-8") as fh:
        l_rows = list(csv.DictReader(fh))
    l_ids = {int(r["ID"]) for r in l_rows}
    urban_km2 = sum(float(r["VALUE_13"]) for r in l_rows) / 1e6

    payload = {
        "declared_methods_run": {
            "ssp2_2050_rf_m": round(ssp2_50_m, 9),
            "ssp2_2050_rf_l": round(ssp2_50_l, 9),
            "ssp2_2050_rf_u": round(ssp2_50_u, 9),
            "ssp1_2100_rf_l_exact": round(ssp1_100_l, 9),
            "ssp1_2100_rf_l_rounded_5d": round(ssp1_100_l, 5),
            "eq8_gt_per_wm2": round(eq8_gt_per_wm2, 4),
            "gwp_ssp2_2050_eq8_gt": round(gwp_ssp2_50, 4),
            "gwp_ssp5_2100_eq8_gt": round(gwp_ssp5_100, 4),
            "t_mean_ssp2_2050_c": round(t_mean_ssp2_50, 6),
            "t_mean_ssp2_2100_c": round(t_mean_ssp2_100, 6),
            "kernel_row_count": len(k_rows),
            "lulc_row_count": len(l_rows),
            "grid_id_exact_match": k_ids == l_ids,
            "kernel_min": round(min(k_vals), 6),
            "kernel_max": round(max(k_vals), 6),
            "kernel_mean": round(sum(k_vals) / len(k_vals), 6),
            "ssp1_2050_urban_km2": round(urban_km2, 1),
        }
    }
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
