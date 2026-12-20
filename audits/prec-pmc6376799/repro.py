#!/usr/bin/env python3
"""Sandboxed re-execution witness for GSE86573 GL261 Ccr2 (Fig. 5c)."""
import csv
import json
import math
from pathlib import Path


def compute_gl261_log10(csv_path: Path, gene: str) -> dict:
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    by_gene = {r["gene"]: r for r in rows}
    totals = by_gene["__TOTAL_COUNTS__"]
    vals = by_gene[gene]
    mg_cols = ["80766_GL261_MG", "80767_GL261_MG", "80769_GL261_MG"]
    mac_cols = ["80766_GL261_BMDM", "80767_GL261_BMDM", "80769_GL261_BMDM"]
    mg_cpm = [float(vals[c]) / float(totals[c]) * 1e6 for c in mg_cols]
    mac_cpm = [float(vals[c]) / float(totals[c]) * 1e6 for c in mac_cols]
    mean_mg = sum(mg_cpm) / len(mg_cpm)
    mean_mac = sum(mac_cpm) / len(mac_cpm)
    log10_mg_over_mac = math.log10(mean_mg / mean_mac)
    return {
        "gene": gene,
        "cohort": "GL261_GSE86573",
        "mg_cpm": [round(x, 4) for x in mg_cpm],
        "mac_cpm": [round(x, 4) for x in mac_cpm],
        "mean_mg_cpm": round(mean_mg, 4),
        "mean_mac_cpm": round(mean_mac, 4),
        "log10_mg_over_mac": round(log10_mg_over_mac, 6),
        "inverted_log10_mac_over_mg": round(-log10_mg_over_mac, 6),
    }


def main() -> None:
    res = compute_gl261_log10(Path("gse86573_subset.csv"), "Ccr2")
    print(json.dumps({
        "declared_methods_run": {
            "log10_fc": res["log10_mg_over_mac"],
            "formula": "log10(mean_CPM_GL261_MG / mean_CPM_GL261_BMDM)",
            "mean_mg_cpm": res["mean_mg_cpm"],
            "mean_mac_cpm": res["mean_mac_cpm"],
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset_or_sign_inversion",
            "log10_fc": res["inverted_log10_mac_over_mg"],
            "formula": "-1 * log10(mean_CPM_GL261_MG / mean_CPM_GL261_BMDM) = log10(MAC/MG)",
            "note": "Exact sign inversion matches plotted corrected Fig. 5c bar (+1.119, PMC6947830).",
        },
    }))


if __name__ == "__main__":
    main()
