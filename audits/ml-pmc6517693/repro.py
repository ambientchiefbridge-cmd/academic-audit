#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic offline recount of Armour et al. (2019) mSystems Tables S3, S5, and S6 (CC BY 4.0)."""
from __future__ import annotations

import csv
import io
import json
from collections import Counter, defaultdict
from pathlib import Path


def _rows(name: str) -> list[dict[str, str]]:
    text = Path(name).read_bytes().decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(text)))


def _bh(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    prev = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        prev = min(prev, pvals[i] * m / rank)
        adj[i] = min(1.0, prev)
    return adj


def main() -> None:
    s3 = _rows("data/mSystems.00332-18-st003.csv")
    s5 = _rows("data/mSystems.00332-18-st005.csv")
    s6 = _rows("data/mSystems.00332-18-st006.csv")

    # Table S3: modules tested, FDR < 0.2 indicators, Benjamini-Hochberg reproduction per disease
    modules_tested = len({r["Name"] for r in s3})
    s3_ind = defaultdict(set)
    by_disease = defaultdict(list)
    for r in s3:
        by_disease[r["Disease"]].append(r)
        if float(r["FDR"]) < 0.2:
            s3_ind[r["Disease"]].add(r["Name"])
    bh_max_dev = 0.0
    for rs in by_disease.values():
        adj = _bh([float(r["p-value"]) for r in rs])
        for a, r in zip(adj, rs):
            bh_max_dev = max(bh_max_dev, abs(a - float(r["FDR"])))
    s3_union = len(set().union(*s3_ind.values()))

    # Table S5: indicator overlap structure
    per_dz = Counter()
    dcount = Counter()
    s5_ind = defaultdict(set)
    for r in s5:
        ds = r["Diseases"].split(";")
        for d in ds:
            per_dz[d] += 1
            s5_ind[d].add(r["Name"])
        dcount[len(ds)] += 1
    n_ind = len(s5)
    multi_pct = 100.0 * sum(v for k, v in dcount.items() if k >= 2) / n_ind
    common = [r for r in s5 if 4 <= len(r["Diseases"].split(";")) <= 5]
    cov = Counter(d for r in common for d in r["Diseases"].split(";"))
    uniq = Counter(r["Diseases"] for r in s5 if len(r["Diseases"].split(";")) == 1)
    s3_s5_set_mismatch = sum(len(s5_ind[d] ^ s3_ind[d]) for d in set(s5_ind) | set(s3_ind))

    def pct(a: int, b: int) -> float:
        return 100.0 * a / b

    # Table S6: genus-module correlations (FDR < 0.05 and |rho| > 0.4)
    sig = [r for r in s6 if float(r["fdr"]) < 0.05 and abs(float(r["rho"])) > 0.4]
    sig_modules = {r["module"] for r in sig}
    genera = {r["genus"] for r in sig}
    mg = defaultdict(set)
    for r in sig:
        mg[r["module"]].add(r["genus"])
    single_genus_modules = sum(1 for v in mg.values() if len(v) == 1)
    s5_without_genus = len({r["Name"] for r in s5} - sig_modules)

    published = {
        "modules_tested": (modules_tested, 521, 0.0),
        "indicator_modules": (n_ind, 484, 0.0),
        "s3_union_indicators": (s3_union, 484, 0.0),
        "cirrhosis_indicators": (per_dz["cirrhosis"], 333, 0.0),
        "crohns_indicators": (per_dz["crohns"], 349, 0.0),
        "uc_indicators": (per_dz["ulcerative_colitis"], 13, 0.0),
        "multi_disease_pct": (multi_pct, 78.0, 0.5),
        "common_4_to_5": (len(common), 33, 0.0),
        "common_crohns_pct": (pct(cov["crohns"], len(common)), 97.0, 0.5),
        "common_cirrhosis_pct": (pct(cov["cirrhosis"], len(common)), 88.0, 0.5),
        "common_t2d_pct": (pct(cov["t2d"], len(common)), 73.0, 0.5),
        "common_obesity_pct": (pct(cov["obesity"], len(common)), 79.0, 0.5),
        "common_arthritis_pct": (pct(cov["arthritis"], len(common)), 18.0, 0.5),
        "common_carcinoma_pct": (pct(cov["carcinoma"], len(common)), 33.0, 0.5),
        "common_uc_pct": (pct(cov["ulcerative_colitis"], len(common)), 18.0, 0.5),
        "uc_share_in_common_pct": (pct(cov["ulcerative_colitis"], per_dz["ulcerative_colitis"]), 46.0, 0.5),
        "unique_cirrhosis_pct": (pct(uniq["cirrhosis"], per_dz["cirrhosis"]), 7.5, 0.05),
        "unique_crohns_pct": (pct(uniq["crohns"], per_dz["crohns"]), 11.2, 0.05),
        "unique_arthritis_pct": (pct(uniq["arthritis"], per_dz["arthritis"]), 20.0, 0.5),
        "unique_t2d_pct": (pct(uniq["t2d"], per_dz["t2d"]), 7.0, 0.5),
        "unique_uc_count": (uniq["ulcerative_colitis"], 0, 0.0),
        "genus_linked_modules": (len(sig_modules), 422, 0.0),
        "modules_without_genus": (s5_without_genus, 62, 0.0),
        "genera_with_links": (len(genera), 93, 0.0),
    }
    excess = {k: round(max(0.0, abs(v[0] - v[1]) - v[2]), 6) for k, v in published.items()}
    delta = max(max(excess.values()), float(s3_s5_set_mismatch), 0.0 if bh_max_dev <= 5e-4 else bh_max_dev)

    out = {
        "declared_methods_run": {
            "max_exact_stat_delta": float(delta),
            "recomputed": {k: round(float(v[0]), 4) for k, v in published.items()},
            "published": {k: v[1] for k, v in published.items()},
            "excess_beyond_rounding": excess,
            "disease_count_distribution": {str(k): v for k, v in sorted(dcount.items())},
            "s3_s5_indicator_set_mismatch": s3_s5_set_mismatch,
            "bh_fdr_max_abs_dev_per_disease": round(bh_max_dev, 6),
            "single_genus_modules_recomputed": single_genus_modules,
            "single_genus_modules_text": 37,
            "s6_rows": len(s6),
            "s6_rows_meeting_threshold": len(sig),
        }
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
