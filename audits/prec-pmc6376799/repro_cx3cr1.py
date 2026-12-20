#!/usr/bin/env python3
"""Sandboxed clean positive-control re-execution witness for GSE86573 GL261 Cx3cr1 (Fig. 5c)."""
import csv
import json
import math
from pathlib import Path


def main() -> None:
    with Path("gse86573_subset.csv").open("r", encoding="utf-8", newline="") as fh:
        by_gene = {r["gene"]: r for r in csv.DictReader(fh)}
    totals = by_gene["__TOTAL_COUNTS__"]
    vals = by_gene["Cx3cr1"]
    mg_cols = ["80766_GL261_MG", "80767_GL261_MG", "80769_GL261_MG"]
    mac_cols = ["80766_GL261_BMDM", "80767_GL261_BMDM", "80769_GL261_BMDM"]
    mean_mg = sum(float(vals[c]) / float(totals[c]) * 1e6 for c in mg_cols) / len(mg_cols)
    mean_mac = sum(float(vals[c]) / float(totals[c]) * 1e6 for c in mac_cols) / len(mac_cols)
    val = math.log10(mean_mg / mean_mac)
    print(json.dumps({
        "declared_methods_run": {
            "log10_fc": round(val, 6),
            "formula": "log10(mean_CPM_GL261_MG / mean_CPM_GL261_BMDM)",
            "mean_mg_cpm": round(mean_mg, 4),
            "mean_mac_cpm": round(mean_mac, 4),
        }
    }))


if __name__ == "__main__":
    main()
