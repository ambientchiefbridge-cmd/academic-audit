#!/usr/bin/env python3
"""Deterministic reproduction check of Table 1 and Table 2 invariants from PMC4986313_fullText.xml."""
from __future__ import annotations

import json
import math
import xml.etree.ElementTree as ET
from pathlib import Path

DAYS_2014 = {
    "Jan": 31, "Feb": 28, "Mar": 31, "Apr": 30, "May": 31, "Jun": 30,
    "Jul": 31, "Aug": 31, "Sep": 30, "Oct": 31, "Nov": 30, "Dec": 31,
}


def _clean_num(raw: str) -> tuple[float, bool]:
    s = raw.replace("\u2212", "-").replace("\u2009", "").replace(" ", "").strip()
    sig = "**" in s
    s = s.replace("*", "")
    return float(s), sig


def _rounding_feasible(cf: float, pt: float, ad: float, rd: float) -> bool:
    """Check whether unrounded (cf_0, pt_0) within +-0.5 mL simultaneously match ad (+-0.5) and rd (+-0.05%)."""
    # Exact algebraic check over interval intersection for cf_0 in [cf-0.5, cf+0.5], pt_0 in [pt-0.5, pt+0.5]
    steps = 100
    for i in range(steps + 1):
        c = (cf - 0.5) + i * (1.0 / steps)
        # Required ad_0 from pt_0 - c in [ad-0.5, ad+0.5] and from pt_0 in [pt-0.5, pt+0.5]
        lo_ad = max(ad - 0.5, (pt - 0.5) - c)
        hi_ad = min(ad + 0.5, (pt + 0.5) - c)
        # Required ad_0 from rd in [rd-0.05, rd+0.05]
        lo_rd = c * (rd - 0.05) / 100.0
        hi_rd = c * (rd + 0.05) / 100.0
        if max(lo_ad, lo_rd) <= min(hi_ad, hi_rd) + 1e-9:
            return True
    return False


def main() -> None:
    xml_path = Path("PMC4986313_fullText.xml")
    root = ET.parse(xml_path).getroot()

    # 1. Verify Table 1 SES and INEGI region percentage sums
    tbl1 = root.find(".//table-wrap[@id='tbl1']")
    assert tbl1 is not None, "Missing tbl1"
    rows1 = [
        [" ".join(td.itertext()).strip().replace("\n", " ") for td in tr]
        for tr in tbl1.findall(".//tbody/tr")
    ]
    ses_rows = [r for r in rows1 if r and r[0] in ("Low", "Middle", "High")]
    reg_rows = [
        r for r in rows1
        if r and r[0] in ("Central north", "Central south", "Mexico City", "North east", "North west", "South")
    ]
    ses_sums = [round(sum(float(r[col]) for r in ses_rows), 2) for col in (1, 2, 3)]
    reg_sums = [round(sum(float(r[col]) for r in reg_rows), 2) for col in (1, 2, 3)]

    # 2. Verify Table 2 monthly and annual calculations
    tbl2 = root.find(".//table-wrap[@id='tbl2']")
    assert tbl2 is not None, "Missing tbl2"
    rows2 = [
        [" ".join(td.itertext()).strip().replace("\n", " ") for td in tr]
        for tr in tbl2.findall(".//tbody/tr")
    ]

    section = None
    taxed_months = []
    untaxed_months = []
    taxed_avg_rep = None
    untaxed_avg_rep = None
    for r in rows2:
        label = r[0]
        if label == "Taxed beverages":
            section = "taxed"
            continue
        if label == "Untaxed beverages":
            section = "untaxed"
            continue
        cf, _ = _clean_num(r[1])
        pt, _ = _clean_num(r[3])
        ad, sig = _clean_num(r[6])
        rd, _ = _clean_num(r[7])
        rec = {
            "month": label,
            "cf": cf,
            "pt": pt,
            "ad": ad,
            "rd": rd,
            "sig": sig,
            "feasible": _rounding_feasible(cf, pt, ad, rd),
        }
        if label == "Average over 2014":
            if section == "taxed":
                taxed_avg_rep = rec
            else:
                untaxed_avg_rep = rec
        elif label in DAYS_2014:
            if section == "taxed":
                taxed_months.append(rec)
            else:
                untaxed_months.append(rec)

    all_feasible = all(m["feasible"] for m in taxed_months + untaxed_months)
    taxed_mean_rd = sum(m["rd"] for m in taxed_months) / len(taxed_months)
    untaxed_mean_rd = sum(m["rd"] for m in untaxed_months) / len(untaxed_months)

    taxed_sig_ml_rounded = sum(m["ad"] * DAYS_2014[m["month"]] for m in taxed_months if m["sig"])
    taxed_sig_ml_unrounded = sum((m["cf"] * m["rd"] / 100.0) * DAYS_2014[m["month"]] for m in taxed_months if m["sig"])
    untaxed_sig_ml_rounded = sum(m["ad"] * DAYS_2014[m["month"]] for m in untaxed_months if m["sig"])
    untaxed_sig_ml_unrounded = sum((m["cf"] * m["rd"] / 100.0) * DAYS_2014[m["month"]] for m in untaxed_months if m["sig"])

    out = {
        "declared_methods_run": {
            "mean_taxed_rel_diff_pct": round(taxed_mean_rd, 4),
            "mean_untaxed_rel_diff_pct": round(untaxed_mean_rd, 4),
            "taxed_2014_sig_ml_rounded_sum": round(taxed_sig_ml_rounded, 1),
            "taxed_2014_sig_ml_implied_unrounded": round(taxed_sig_ml_unrounded, 1),
            "untaxed_2014_sig_ml_rounded_sum": round(untaxed_sig_ml_rounded, 1),
            "untaxed_2014_sig_ml_implied_unrounded": round(untaxed_sig_ml_unrounded, 1),
            "all_24_months_rounding_feasible": all_feasible,
            "table1_ses_sums_pct": ses_sums,
            "table1_region_sums_pct": reg_sums,
            "reported_taxed_avg_rel_diff_pct": taxed_avg_rep["rd"] if taxed_avg_rep else None,
            "reported_untaxed_avg_rel_diff_pct": untaxed_avg_rep["rd"] if untaxed_avg_rep else None,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
