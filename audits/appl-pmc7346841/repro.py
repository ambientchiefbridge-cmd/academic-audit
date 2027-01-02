"""Reproduce the two US percentages in section 3 and both columns of Table 1.

Run with Python 3.10+ and the three files in data/. All calculations are offline.
Only declared_methods_run supplies targets to the Academic Audit verifier.
"""
import csv
import hashlib
import io
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

DATA = Path(__file__).resolve().parent / "data"
SHA256 = {
    "national_M2018_dl.xlsx": "9af8b7777512348439a6b20ba4d6543504cbe3d180594402a3a3432d9d5c40a2",
    "blscodes.csv": "bcfacfdcbb45ebe8261a98e0e87426c05f50aa5c0298a80cf18bc1acd03e67d4",
    "manual.csv": "d45c65f7da526116d59d67b862c0b37ba69af1ad6d490c7147cfbdce96a5739d",
}


def source(name):
    raw = (DATA / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256[name]:
        raise ValueError(f"Unexpected data version for {name}")
    return raw


def scores(name, key, field):
    # The title for SOC 53-1040 has a space before its opening quote.
    data = io.StringIO(source(name).decode("utf-8-sig"), newline="")
    out = {}
    for row in csv.DictReader(data, skipinitialspace=True):
        k, value = row[key], Fraction(row[field])
        if k in out or not (0 <= value <= 1):
            raise ValueError(f"Invalid record in {name} for {k}")
        out[k] = value
    return out


def oes():
    """Read the published workbook directly. Code plus row level identifies a row."""
    jobs, titles, hourly, annual, broad = {}, {}, {}, {}, {}
    with ZipFile(io.BytesIO(source("national_M2018_dl.xlsx"))) as book:
        texts = ET.fromstring(book.read("xl/sharedStrings.xml"))
        labels = ["".join(el.itertext()) for el in texts]
        rows = ET.fromstring(book.read("xl/worksheets/sheet1.xml")).find("{*}sheetData")
    for row in rows:
        rec = {}
        for cell in row:
            col = cell.get("r").rstrip("0123456789")
            val = cell.findtext("{*}v")
            if val is not None:
                rec[col] = labels[int(val)] if cell.get("t") == "s" else val
        if rec.get("C") not in ("broad", "detailed"):
            continue
        k = rec["A"]
        target = jobs if rec["C"] == "detailed" else broad
        if k in target:
            raise ValueError(f"Duplicate BLS row at this level for {k}")
        target[k] = int(rec["D"])
        if target is jobs:
            titles[k] = rec["B"]
            if rec["F"] != "*":
                hourly[k] = Fraction("100" if rec["F"] == "#" else rec["F"])
            if rec["G"] != "*":
                annual[k] = Fraction(rec["G"])
    if (len(jobs), len(broad), len(hourly), len(annual)) != (808, 455, 749, 804):
        raise ValueError("Unexpected OES levels or wage availability")
    if jobs.keys() != hourly.keys() | annual.keys():
        raise ValueError("Annual-only sensitivity requires annual pay for every missing hourly rate")
    return jobs, titles, hourly, annual, broad


def weighted(measure, weights, prefix=0):
    """Use exact rational arithmetic through the last aggregation."""
    numer, denom = defaultdict(Fraction), defaultdict(int)
    for k, w in weights.items():
        group = k[:prefix]
        numer[group] += w * measure[k]
        denom[group] += w
    return {g: numer[g] / denominator for g, denominator in denom.items()}


def fill_scores(jobs, titles, raw):
    # headline_numbers.do, lines 49-59. The numerator sums known products,
    # while the denominator includes every job within the four-digit group.
    gaps = jobs.keys() - raw.keys()
    if len(gaps) != 46 or raw.keys() - jobs.keys() != {"45-3011", "45-3021"}:
        raise ValueError("Different score-to-employment match")
    for k in gaps:
        if not ((k.endswith(("9", "90")) or k == "11-1031")
                and any(s in titles[k] for s in ("All Other", "Miscellaneous", "Legislators"))):
            raise ValueError(f"Unmatched occupation outside the published code rule: {k}")
    group = weighted({k: raw.get(k, 0) for k in jobs}, jobs, 5)
    return {k: raw[k] if k in raw else group[k[:5]] for k in jobs}


def table_one(score, jobs, broad, hand):
    # compare_methods.do, lines 38-57. The hyphen counts as one character.
    five = weighted(score, jobs, 6)
    broad_jobs = {k[:6]: v for k, v in broad.items()}
    if len(broad_jobs) != len(broad) or five.keys() != broad_jobs.keys():
        raise ValueError("Mismatched five-digit occupation groups")
    onet = weighted(five, broad_jobs, 2)
    manual = weighted(hand, broad, 2)
    if len(onet) != 22 or onet.keys() != manual.keys():
        raise ValueError("Mismatched major groups")
    return {f"table1_{soc}_{name}": val for name, series in (("onet", onet), ("manual", manual))
            for soc, val in series.items()}


def calculate():
    jobs, titles, hourly, annual, broad = oes()
    raw = scores("blscodes.csv", "OCC_CODE", "teleworkable")
    hand = scores("manual.csv", "BroadGroupCode", "Teleworkable")
    score = fill_scores(jobs, titles, raw)

    # headline_numbers.do, lines 64-82. A common number of hours cancels.
    pay = {k: jobs[k] * hourly[k] for k in hourly}
    jobs_pct = 100 * weighted(score, jobs)[""]
    wage_pct = 100 * weighted(score, pay)[""]
    results = {"jobs_pct": jobs_pct, "wage_pct": wage_pct}
    results.update(table_one(score, jobs, broad, hand))

    # Additional diagnostics do not enter the scored comparisons.
    no_rate = {k: n for k, n in jobs.items() if k not in hourly}
    has_rate = {k: jobs[k] for k in hourly}
    if set(has_rate) & set(no_rate) or sum(has_rate.values()) + sum(no_rate.values()) != sum(jobs.values()):
        raise ValueError("Inconsistent employment partition")
    augmented = dict(pay)
    augmented.update({k: n * annual[k] / 2080 for k, n in no_rate.items()})
    alternative = 100 * weighted(score, augmented)[""]
    all_annual = {k: jobs[k] * annual[k] for k in annual}
    common = hourly.keys() & annual.keys()
    sector25 = sum(jobs[k] * score[k] for k in jobs if k.startswith("25-"))
    return {
        "declared_methods_run": {k: float(v) for k, v in results.items()},
        "coverage": {
            "occupation_codes": len(jobs),
            "jobs": sum(jobs.values()),
            "jobs_numerator": float(sum(jobs[k] * score[k] for k in jobs)),
            "hourly_codes": len(hourly),
            "hourly_jobs": sum(has_rate.values()),
            "hourly_pay_numerator": float(sum(pay[k] * score[k] for k in pay)),
            "hourly_pay_denominator": float(sum(pay.values())),
            "codes_without_hourly": sorted(no_rate),
            "jobs_without_hourly": sum(no_rate.values()),
            "jobs_without_hourly_pct": 100 * sum(no_rate.values()) / sum(jobs.values()),
            "feasible_jobs_pct_without_rate": float(100 * weighted(score, no_rate)[""]),
            "feasible_jobs_pct_with_rate": float(100 * weighted(score, has_rate)[""]),
            "imputed_score_count": len(jobs.keys() - raw.keys()),
            "jobs_in_soc25": sum(n for k, n in jobs.items() if k.startswith("25-")),
        },
        "sensitivity_only": {
            "assumed_hours_for_missing_rates": 2080,
            "hourly_plus_annual_over_2080_pct": float(alternative),
            "change_pp": float(alternative - wage_pct),
            "annual_available_codes": len(annual),
            "annual_available_pct": float(100 * weighted(score, all_annual)[""]),
            "common_codes": len(common),
            "common_hourly_pct": float(100 * weighted(score, {k: pay[k] for k in common})[""]),
            "common_annual_pct": float(100 * weighted(score, {k: all_annual[k] for k in common})[""]),
            "jobs_drop_if_soc25_zero_pp": float(100 * sector25 / sum(jobs.values())),
        },
    }


if __name__ == "__main__":
    print(json.dumps(calculate(), sort_keys=True, allow_nan=False))
