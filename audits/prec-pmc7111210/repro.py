#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic offline reproduction of GEO RNA-seq metadata and NF-kB gene expression (GSE141546, GSE142774)."""
from __future__ import annotations

import gzip
import json
import math
import statistics
from pathlib import Path


def _read_gz_lines(path: Path) -> list[str]:
    return gzip.decompress(path.read_bytes()).decode("utf-8", errors="replace").splitlines()


def _wilcoxon_two_sided_exact(diffs: list[float]) -> float:
    nonzero = [abs(d) for d in diffs if abs(d) > 0.0]
    n = len(nonzero)
    if n == 0:
        return 1.0
    order = sorted(range(n), key=lambda i: nonzero[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i + 1
        while j < n and nonzero[order[j]] == nonzero[order[i]]:
            j += 1
        avg_rank = 0.5 * ((i + 1) + j)
        for k in range(i, j):
            ranks[order[k]] = avg_rank
        i = j
    pos_diffs = [d for d in diffs if abs(d) > 0.0]
    w_pos = sum(ranks[idx] for idx, d in enumerate(pos_diffs) if d > 0.0)
    total_rank_sum = n * (n + 1) / 2.0
    w_obs = min(w_pos, total_rank_sum - w_pos)
    extreme = 0
    total = 1 << n
    for mask in range(total):
        s = sum(ranks[idx] for idx in range(n) if (mask >> idx) & 1)
        if min(s, total_rank_sum - s) <= w_obs + 1e-12:
            extreme += 1
    return min(1.0, extreme / total)


def _analyze_gse141546_matrix(gz_path: Path, tissue_tag: str) -> dict[str, object]:
    lines = [ln for ln in _read_gz_lines(gz_path) if ln.strip()]
    hdr = lines[0].split("\t")
    subs = ["RFk16", "RNp16", "RLu16", "RDl16", "RKn16", "RDm16"]
    pre_idx = {s: next(i for i, c in enumerate(hdr) if s in c and "preLRA" in c) for s in subs}
    post_idx = {s: next(i for i, c in enumerate(hdr) if s in c and "preLRA" not in c) for s in subs}

    targets = {"NFKB2", "RELB", "BIRC3", "NFKBIA", "NFKB1", "RELA", "MAP3K14", "BIRC2"}
    by_gene: dict[str, list[str]] = {}
    for ln in lines[1:]:
        parts = ln.split("\t")
        g = parts[0].strip()
        if g in targets:
            by_gene[g] = parts

    gene_stats: dict[str, dict[str, object]] = {}
    for g in ["NFKB2", "RELB", "BIRC3", "NFKBIA", "NFKB1", "RELA"]:
        parts = by_gene[g]
        pre_vals = [float(parts[pre_idx[s]]) for s in subs]
        post_vals = [float(parts[post_idx[s]]) for s in subs]
        l2_diffs = [math.log2(b + 1.0) - math.log2(a + 1.0) for a, b in zip(pre_vals, post_vals)]
        up_count = sum(1 for a, b in zip(pre_vals, post_vals) if b > a)
        w_p = _wilcoxon_two_sided_exact(l2_diffs)
        gene_stats[g] = {
            "mean_pre_normcount": round(statistics.mean(pre_vals), 2),
            "mean_post_normcount": round(statistics.mean(post_vals), 2),
            "mean_paired_log2fc": round(statistics.mean(l2_diffs), 4),
            "up_subjects": up_count,
            "n_pairs": len(subs),
            "exact_wilcoxon_p": round(w_p, 5),
        }

    return {
        "tissue": tissue_tag,
        "gene_rows": len(lines) - 1,
        "sample_columns": len(hdr) - 1,
        "paired_subjects": subs,
        "genes": gene_stats,
    }


def main() -> None:
    # 1. Verify GSE141546 series matrix (24 samples: 6 RMs x 2 tissues x 2 timepoints)
    sm46 = _read_gz_lines(Path("data/GSE141546_series_matrix.txt.gz"))
    titles46: list[str] = []
    for ln in sm46:
        if ln.startswith("!Sample_title\t"):
            titles46 = [tok.strip('"') for tok in ln.split("\t")[1:]]
            break

    dose3_rms = sorted({t.split("-")[1] for t in titles46 if "dose3" in t})
    dose10_rms = sorted({t.split("-")[1] for t in titles46 if "dose10" in t})
    all_rms = sorted({t.split("-")[1] for t in titles46 if "-" in t})

    # 2. Verify GSE141546 normalized count matrices (LNCD4 and pCD4)
    lncd4 = _analyze_gse141546_matrix(Path("data/GSE141546_LNCD4_normcounts.txt.gz"), "LNCD4")
    pcd4 = _analyze_gse141546_matrix(Path("data/GSE141546_pCD4_normcounts.txt.gz"), "pCD4")

    # 3. Verify GSE142774 series matrix (72 samples: 4 human donors x 3 treatments x 3 times x 2 tech reps)
    sm74 = _read_gz_lines(Path("data/GSE142774_series_matrix.txt.gz"))
    titles74: list[str] = []
    for ln in sm74:
        if ln.startswith("!Sample_title\t"):
            titles74 = [tok.strip('"') for tok in ln.split("\t")[1:]]
            break
    donors74 = sorted({t.split(",")[0].strip() for t in titles74})
    treats74 = sorted({t.split(",")[2].strip() for t in titles74 if len(t.split(",")) >= 3})

    ncnfkb_both_up = all(
        lncd4["genes"][g]["up_subjects"] == 6 and pcd4["genes"][g]["up_subjects"] == 6
        for g in ("NFKB2", "RELB", "BIRC3")
    )

    result = {
        "declared_methods_run": {
            "rm_paired_subject_count": len(all_rms),
            "gse141546_total_gsm": len(titles46),
            "dose3_subjects": dose3_rms,
            "dose10_subjects": dose10_rms,
            "dose3_count": len(dose3_rms),
            "dose10_count": len(dose10_rms),
            "lncd4_summary": lncd4,
            "pcd4_summary": pcd4,
            "ncnfkb_core_genes_6_of_6_up_both_tissues": ncnfkb_both_up,
            "gse142774_total_gsm": len(titles74),
            "gse142774_donor_count": len(donors74),
            "gse142774_donors": donors74,
            "gse142774_treatments": treats74,
        }
    }
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
