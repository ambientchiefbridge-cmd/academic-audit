#!/usr/bin/env python3
"""Deterministic reproduction script for PMC9910268 agriculture and streamflow checks."""
from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np


def _locate(name: str) -> Path:
    for cand in (Path(name), Path("data") / name):
        if cand.is_file():
            return cand
    raise FileNotFoundError(f"Dataset not found: {name}")


def _ols_anomaly(pts: list[tuple[int, float]], exclude_2021: bool) -> dict[str, float]:
    pts_sorted = sorted(pts)
    yrs = np.array([p[0] for p in pts_sorted], dtype=float)
    vals = np.array([p[1] for p in pts_sorted], dtype=float)
    fit_mask = (yrs < 2021) if exclude_2021 else np.ones(len(yrs), dtype=bool)
    slope, intercept = np.polyfit(yrs[fit_mask], vals[fit_mask], 1)
    pred = slope * yrs + intercept
    detrend = vals - pred
    sd_pre = float(np.std(detrend[yrs < 2021], ddof=1))
    i21 = int(np.where(yrs == 2021)[0][0])
    pct_diff = float((vals[i21] - pred[i21]) / pred[i21] * 100.0)
    sigma = float(detrend[i21] / sd_pre)
    return {
        "actual_2021": round(float(vals[i21]), 6),
        "pred_2021": round(float(pred[i21]), 6),
        "pct_loss": round(-pct_diff, 4),
        "sigma": round(sigma, 4),
    }


def analyze_field_crops() -> tuple[dict[str, float], dict[str, float]]:
    excl_bc = {"Wheat, durum", "Wheat, winter remaining", "Wheat, all", "Tame hay"}
    series: dict[str, list[tuple[int, float]]] = defaultdict(list)
    with _locate("bcab_fieldcrops.csv").open("r", encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["GEO"] == "British Columbia" and r["Type of crop"] not in excl_bc:
                v = r["VALUE"].strip()
                if v:
                    series[r["Type of crop"]].append((int(r["REF_DATE"]), float(v) / 1000.0))

    decl: dict[str, float] = {}
    cf: dict[str, float] = {"mechanism_type": "undeclared_subset"}  # type: ignore[assignment]
    mapping = {
        "Wheat, spring": "bc_spring_wheat",
        "Barley": "bc_barley",
        "Canola (rapeseed)": "bc_canola",
        "Oats": "bc_oats",
    }
    for crop, prefix in mapping.items():
        d_res = _ols_anomaly(series[crop], exclude_2021=True)
        c_res = _ols_anomaly(series[crop], exclude_2021=False)
        decl[f"{prefix}_pct_loss"] = d_res["pct_loss"]
        decl[f"{prefix}_sigma"] = d_res["sigma"]
        cf[f"{prefix}_pct_loss"] = c_res["pct_loss"]
        cf[f"{prefix}_sigma"] = c_res["sigma"]
    return decl, cf


def analyze_vegetables() -> dict[str, dict[str, float]]:
    out_excl = {
        "Fresh cucumbers and fresh gherkins (all varieties)", "Total fresh vegetables",
        "Other fresh fine herbs ", "Other fresh melons ", "Fresh sweet potatoes ",
        "Fresh eggplants (except Chinese eggplants) ", "Fresh watermelons ",
        "Other fresh vegetables", "Fresh dry onions ", "Fresh parsnips ",
        "Fresh rhubarb ", "Fresh asparagus ", "Fresh carrots ",
        "Fresh green and wax beans ", "Fresh celery ",
        "Fresh French shallots and green onions ", "Fresh leeks ", "Fresh beets ",
        "Fresh broccoli ", "Fresh cauliflowers ", "Fresh garlic ",
        "Fresh parsley ", "Fresh peppers ", "Fresh rutabagas and turnips ",
        "Fresh cabbage ",
    }
    piv: dict[tuple[int, str], dict[str, float]] = defaultdict(dict)
    with _locate("bc_veg.csv").open("r", encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            comm = re.sub(r"\[.*?\]", "", r["Commodity"])
            if comm in out_excl:
                continue
            v = r["VALUE"].strip()
            if v:
                piv[(int(r["REF_DATE"]), comm)][r["Estimates"]] = float(v)

    y1_planted: dict[str, list[tuple[int, float]]] = defaultdict(list)
    y2_harvested: dict[str, list[tuple[int, float]]] = defaultdict(list)
    for (yr, comm), d in piv.items():
        tp = d.get("Total production (metric tonnes)")
        ap = d.get("Area planted (hectares)")
        ah = d.get("Area harvested (hectares)")
        if tp is not None and ap and ap > 0:
            y1_planted[comm.strip()].append((yr, tp / ap))
        if tp is not None and ah and ah > 0:
            y2_harvested[comm.strip()].append((yr, tp / ah))

    summary: dict[str, dict[str, float]] = {}
    for comm in sorted(y1_planted):
        summary[comm] = {
            "y1_planted_pre2021_sigma": _ols_anomaly(y1_planted[comm], exclude_2021=True)["sigma"],
            "y1_planted_incl2021_sigma": _ols_anomaly(y1_planted[comm], exclude_2021=False)["sigma"],
            "y2_harvested_incl2021_sigma": _ols_anomaly(y2_harvested[comm], exclude_2021=False)["sigma"],
        }
    return summary


def analyze_elk_streamflow() -> dict[str, float]:
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    n_days_per_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    date_inds = np.arange(120, 274)  # May 1 (day 120) through Oct 1 (day 273)

    with _locate("08NK002_hist.csv").open("r", encoding="utf-8-sig", newline="") as fh:
        lines = [ln for ln in fh if ln.strip()][1:]
    by_yr: dict[int, list[dict[str, str]]] = defaultdict(list)
    for r in csv.DictReader(lines):
        yr = int(r["YEAR"])
        if yr >= 1979:
            by_yr[yr].append(r)

    year_start, year_end = 1979, max(by_yr)
    flow_mat = np.full((year_end - year_start + 1, 365), np.nan)
    for yi, yr in enumerate(range(year_start, year_end + 1)):
        if yr in by_yr:
            rows_y = by_yr[yr]
            for mi, m in enumerate(months):
                s0 = sum(n_days_per_month[:mi])
                vals = [float(r[m]) if r[m].strip() else np.nan for r in rows_y[: n_days_per_month[mi]]]
                flow_mat[yi, s0 : s0 + len(vals)] = vals
    med = np.nanmedian(flow_mat[:, date_inds], axis=0)

    with _locate("08NK002_2021.csv").open("r", encoding="utf-8-sig", newline="") as fh:
        all_lines = fh.readlines()
    hdr_idx = next(i for i, ln in enumerate(all_lines) if ln.startswith("Date"))
    reader = csv.DictReader(all_lines[hdr_idx:])
    by_date: dict[str, list[float]] = defaultdict(list)
    dt_col = reader.fieldnames[0]
    for r in reader:
        v = r["Value (m3/s)"].strip()
        if v:
            by_date[r[dt_col][:10]].append(float(v))

    daily = np.array(
        [
            float(np.nanmean(by_date[(datetime(2021, 5, 1) + timedelta(days=d)).strftime("%Y-%m-%d")]))
            if by_date[(datetime(2021, 5, 1) + timedelta(days=d)).strftime("%Y-%m-%d")]
            else np.nan
            for d in range(len(date_inds))
        ]
    )
    code_75_135 = float(np.sum(daily[75:135]) / np.sum(med[75:135]) * 100.0)
    true_aug = float(np.sum(daily[92:123]) / np.sum(med[92:123]) * 100.0)
    return {
        "elk_08NK002_code_75_135_pct": round(code_75_135, 4),
        "elk_08NK002_true_august_92_123_pct": round(true_aug, 4),
        "elk_08NK002_diff_pp": round(code_75_135 - true_aug, 4),
    }


def main() -> None:
    decl, cf = analyze_field_crops()
    veg = analyze_vegetables()
    out: dict[str, object] = {
        "declared_methods_run": decl,
        "mechanism_counterfactual_run": cf,
        "bc_vegetables_summary": veg,
    }
    if (Path("08NK002_hist.csv").is_file() or (Path("data") / "08NK002_hist.csv").is_file()) and (
        Path("08NK002_2021.csv").is_file() or (Path("data") / "08NK002_2021.csv").is_file()
    ):
        out["elk_streamflow_august_check"] = analyze_elk_streamflow()
    print(json.dumps(out))


if __name__ == "__main__":
    main()
