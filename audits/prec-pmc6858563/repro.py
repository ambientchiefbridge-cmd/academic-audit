#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Sandboxed re-execution verification of GSE124720 RNA-seq TPM trajectories for PMC6858563."""
from __future__ import annotations

import gzip
import json
import math
from pathlib import Path


def _locate_dataset() -> Path:
    here = Path(__file__).resolve().parent
    candidates = [
        Path("data/GSE124720_RNA_seq_TPMs.txt.gz"),
        here / "data/GSE124720_RNA_seq_TPMs.txt.gz",
        Path("GSE124720_RNA_seq_TPMs.txt.gz"),
    ]
    for cand in candidates:
        if cand.is_file():
            return cand
    raise FileNotFoundError("Could not locate data/GSE124720_RNA_seq_TPMs.txt.gz")


def main() -> None:
    gz_path = _locate_dataset()
    targets = {
        "ENSG00000028310": "BRD9",
        "ENSG00000166033": "HTRA1",
        "ENSG00000176953": "NFATC2IP",
        "ENSG00000099381": "SETD1A",
        "ENSG00000063169": "BICRA",
        "ENSG00000112624": "BICRAL",
        "ENSG00000127616": "SMARCA4",
        "ENSG00000173473": "SMARCC1",
        "ENSG00000115524": "SF3B1",
        "ENSG00000075624": "ACTB",
        "ENSG00000111640": "GAPDH",
    }

    extracted: dict[str, dict[str, float]] = {}
    all_rows: list[tuple[str, list[float]]] = []
    with gzip.open(gz_path, "rt", encoding="utf-8") as fh:
        header = fh.readline().rstrip("\n").split("\t")
        sample_cols = header[1:]
        col_idx = {name: i for i, name in enumerate(sample_cols)}
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            gid = parts[0]
            vals = [float(x) for x in parts[1:]]
            all_rows.append((gid, vals))
            if gid in targets:
                extracted[targets[gid]] = dict(zip(sample_cols, vals))

    brd9 = extracted["BRD9"]
    htra1 = extracted["HTRA1"]
    k562_brd9_mut_mean = 0.5 * (brd9["K562.SF3B1_K700E_rep1"] + brd9["K562.SF3B1_K700E_rep2"])

    checks = {
        "k562_brd9_reduced": k562_brd9_mut_mean < brd9["K562.WT"],
        "mel270_brd9_reduced": brd9["MEL270.SF3B1_K700E"] < brd9["MEL270.SF3B1_WT"],
        "mel270_htra1_reduced_by_sf3b1_mut": htra1["MEL270.SF3B1_K700E"] < htra1["MEL270.SF3B1_WT"],
        "mel270_htra1_reduced_by_dbrd9": htra1["MEL270.dBRD9"] < htra1["MEL270.DMSO"],
    }
    verified_frac = sum(1 for ok in checks.values() if ok) / len(checks)

    ranks_by_threshold: dict[str, dict[str, int]] = {}
    for thresh in (2.0, 5.0, 10.0):
        down: list[tuple[float, str]] = []
        for gid, vals in all_rows:
            wt = vals[col_idx["MEL270.SF3B1_WT"]]
            mut = vals[col_idx["MEL270.SF3B1_K700E"]]
            dmso = vals[col_idx["MEL270.DMSO"]]
            dbrd = vals[col_idx["MEL270.dBRD9"]]
            if wt >= thresh and dmso >= thresh and mut < wt and dbrd < dmso:
                l2 = math.log2((mut + 0.1) / (wt + 0.1)) + math.log2((dbrd + 0.1) / (dmso + 0.1))
                down.append((l2, gid))
        down.sort()
        htra1_rank = next(i + 1 for i, (_, gid) in enumerate(down) if gid == "ENSG00000166033")
        ranks_by_threshold[str(thresh)] = {
            "htra1_rank": htra1_rank,
            "shared_down_count": len(down),
        }

    result = {
        "declared_methods_run": {
            "core_rnaseq_predictions_verified_fraction": verified_frac,
            "gene_rows_parsed": len(all_rows),
            "sample_columns": len(sample_cols),
            "k562_brd9_wt_tpm": brd9["K562.WT"],
            "k562_brd9_k700e_mean_tpm": round(k562_brd9_mut_mean, 4),
            "mel270_brd9_wt_tpm": brd9["MEL270.SF3B1_WT"],
            "mel270_brd9_k700e_tpm": brd9["MEL270.SF3B1_K700E"],
            "mel270_htra1_wt_tpm": htra1["MEL270.SF3B1_WT"],
            "mel270_htra1_k700e_tpm": htra1["MEL270.SF3B1_K700E"],
            "mel270_htra1_dmso_tpm": htra1["MEL270.DMSO"],
            "mel270_htra1_dbrd9_tpm": htra1["MEL270.dBRD9"],
            "htra1_rank_tpm10": ranks_by_threshold["10.0"]["htra1_rank"],
            "directional_checks": checks,
            "ranks_by_threshold": ranks_by_threshold,
            "target_tpms": extracted,
        }
    }
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
