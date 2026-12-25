#!/usr/bin/env python3
"""Deterministic reproduction script for ml-pmc6544023 (Eng et al., Nature 2019).

Licensed under Apache-2.0. Reads only compact summary CSVs derived from the
pinned GitHub archive CaiGroup/seqFISH-PLUS at commit
ee6c416006fe09262526eb364c6f66edd35adc88.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
import statistics


def _analyze_cortex(path: Path) -> tuple[dict, dict]:
    cortex_tx: list[int] = []
    cortex_gn: list[int] = []
    fov04_tx: list[int] = []
    fov04_gn: list[int] = []
    zip_cortex_tx: list[int] = []
    zip_cortex_gn: list[int] = []
    region_counts: dict[str, int] = {}
    fov_counts: dict[str, int] = {}

    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            reg = row["region"]
            fov = row["fov"]
            tx = int(row["total_transcripts"])
            gn = int(row["detected_genes"])
            ztx = int(row["zip_transcripts"])
            zgn = int(row["zip_detected_genes"])

            region_counts[reg] = region_counts.get(reg, 0) + 1
            fov_counts[fov] = fov_counts.get(fov, 0) + 1

            if reg == "Cortex":
                cortex_tx.append(tx)
                cortex_gn.append(gn)
                zip_cortex_tx.append(ztx)
                zip_cortex_gn.append(zgn)
            if int(fov) < 5:
                fov04_tx.append(tx)
                fov04_gn.append(gn)

    mean_tx = statistics.fmean(cortex_tx)
    sd_tx = statistics.stdev(cortex_tx)
    mean_gn = statistics.fmean(cortex_gn)
    sd_gn = statistics.stdev(cortex_gn)

    declared = {
        "cortex_n": len(cortex_tx),
        "cortex_total_transcripts_sum": sum(cortex_tx),
        "cortex_mean_transcripts": round(mean_tx, 6),
        "cortex_sd_transcripts": round(sd_tx, 6),
        "cortex_mean_genes": round(mean_gn, 6),
        "cortex_sd_genes": round(sd_gn, 6),
        "fov_0_4_n": len(fov04_tx),
        "fov_0_4_mean_transcripts": round(statistics.fmean(fov04_tx), 6),
        "fov_0_4_sd_transcripts": round(statistics.stdev(fov04_tx), 6),
        "fov_0_4_mean_genes": round(statistics.fmean(fov04_gn), 6),
        "fov_0_4_sd_genes": round(statistics.stdev(fov04_gn), 6),
        "zip_cortex_mean_transcripts": round(statistics.fmean(zip_cortex_tx), 6),
        "zip_cortex_sd_transcripts": round(statistics.stdev(zip_cortex_tx), 6),
        "region_counts": region_counts,
        "fov_counts": fov_counts,
    }
    counterfactual = {
        "mechanism_type": "digit_transcription_offset",
        "offset_applied": -200.0,
        "note": (
            "Replacing the hundreds digit 8 with 6 in the computed Cortex mean "
            "(5815.417939 -> 5615.417939) reproduces published 5615 within 0.42, "
            "while sd_tx (3307.10), mean_genes (3338.43), and sd_genes (1489.31) "
            "already match the published integers identically."
        ),
        "cortex_mean_transcripts": round(mean_tx - 200.0, 6),
        "implied_total_transcript_deficit": round(sum(cortex_tx) - 5615 * len(cortex_tx), 2),
    }
    return declared, counterfactual


def _analyze_nih3t3(path: Path) -> dict:
    tx_10000: list[int] = []
    tx_10001: list[int] = []
    hes1_vals: list[int] = []
    gn_10000: list[int] = []

    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            tx_10000.append(int(row["total_transcripts_10000"]))
            tx_10001.append(int(row["total_transcripts_10001"]))
            hes1_vals.append(int(row["hes1_col10001"]))
            gn_10000.append(int(row["detected_genes_10000"]))

    return {
        "nih3t3_n_rows": len(tx_10000),
        "nih3t3_mean_transcripts_10000": round(statistics.fmean(tx_10000), 6),
        "nih3t3_sd_transcripts_10000": round(statistics.stdev(tx_10000), 6),
        "nih3t3_mean_transcripts_10001": round(statistics.fmean(tx_10001), 6),
        "nih3t3_sd_transcripts_10001": round(statistics.stdev(tx_10001), 6),
        "nih3t3_hes1_mean": round(statistics.fmean(hes1_vals), 6),
        "nih3t3_hes1_min": min(hes1_vals),
        "nih3t3_hes1_max": max(hes1_vals),
        "nih3t3_mean_genes_10000": round(statistics.fmean(gn_10000), 6),
    }


def main() -> None:
    declared: dict = {}
    counterfactual: dict = {}

    cortex_path = Path("data/cortex_svz_cell_summary.csv")
    if cortex_path.is_file():
        c_decl, c_cf = _analyze_cortex(cortex_path)
        declared.update(c_decl)
        counterfactual.update(c_cf)

    nih_path = Path("data/nih3t3_cell_summary.csv")
    if nih_path.is_file():
        declared.update(_analyze_nih3t3(nih_path))

    out: dict = {"declared_methods_run": declared}
    if counterfactual:
        out["mechanism_counterfactual_run"] = counterfactual
    print(json.dumps(out))


if __name__ == "__main__":
    main()
