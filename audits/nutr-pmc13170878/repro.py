#!/usr/bin/env python3
"""Deterministic stdlib reproduction witness for PMC13170878 raw canine radiograph CSVs."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import statistics
from pathlib import Path

EXPECTED_SHA256 = {
    "blob_supp_s001_csv.csv": "c07b691e04bf0ccc92b7c4a07abdd9ccac4d8c6693e450c14924eb709fa53a8e",
    "blob_supp_s002_r.R": "49bdf9e84b39deb3c345cf3213ec677c56d8aeef7a527d1812821143d1317f9c",
    "blob_supp_s003_csv.csv": "a67e2614321de4596db906e675c3a22826a9db31cbbcc90bcbaf9ff38358e8ef",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_blob(filename: str) -> Path:
    for base in (Path("."), Path(__file__).resolve().parent):
        cand = base / filename
        if cand.is_file():
            return cand
    raise FileNotFoundError(f"Missing required supplement file: {filename}")


def parse_float(val: str | None) -> float | None:
    s = (val or "").strip()
    if s in ("", "NA", "na", "0"):
        return None
    return float(s)


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx = statistics.mean(xs)
    my = statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy)


def _rank_avg_ties(vals: list[float]) -> list[float]:
    n = len(vals)
    order = sorted(range(n), key=lambda i: vals[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1
    return ranks


def spearman_rho(xs: list[float], ys: list[float]) -> float:
    return pearson_r(_rank_avg_ties(xs), _rank_avg_ties(ys))


def main() -> None:
    verified: dict[str, str] = {}
    paths: dict[str, Path] = {}
    for fname, exp in EXPECTED_SHA256.items():
        p = resolve_blob(fname)
        act = sha256_file(p)
        if act != exp:
            raise ValueError(f"SHA-256 mismatch for {fname}: {act} != {exp}")
        verified[fname] = act
        paths[fname] = p

    # S1 Table: breed counts
    s1_rows = list(csv.DictReader(io.StringIO(paths["blob_supp_s001_csv.csv"].read_text(encoding="utf-8-sig"))))
    s1_breed_rows = len(s1_rows)
    s1_total_dogs = sum(int(r["Count"]) for r in s1_rows)

    # S1 File: raw measurements (1,058 dogs)
    rows = list(csv.DictReader(io.StringIO(paths["blob_supp_s003_csv.csv"].read_text(encoding="utf-8-sig"))))
    unique_breeds = len({r["Breed"].strip() for r in rows})

    vhs_pairs: list[tuple[float, float]] = []
    vlas_pairs: list[tuple[float, float, str]] = []
    for r in rows:
        vm = parse_float(r["VHS.M"])
        vr = parse_float(r["VHS.Rad"])
        if vm is not None and vr is not None:
            vhs_pairs.append((vm, vr))
        lm = parse_float(r["VLAS.M"])
        lr = parse_float(r["VLAS.Rad"])
        if lm is not None and lr is not None:
            vlas_pairs.append((lm, lr, r["Breed"].strip()))

    vhs_m = [p[0] for p in vhs_pairs]
    vhs_r = [p[1] for p in vhs_pairs]
    vhs_diff = [m - a for m, a in vhs_pairs]
    vhs_bias = statistics.mean(vhs_diff)
    vhs_sd = statistics.stdev(vhs_diff)
    vhs_pearson = pearson_r(vhs_m, vhs_r)
    vhs_spearman = spearman_rho(vhs_m, vhs_r)

    vlas_m = [p[0] for p in vlas_pairs]
    vlas_r = [p[1] for p in vlas_pairs]
    vlas_diff = [m - a for m, a, _ in vlas_pairs]
    vlas_bias = statistics.mean(vlas_diff)
    vlas_sd = statistics.stdev(vlas_diff)
    vlas_se = vlas_sd / math.sqrt(len(vlas_diff))
    vlas_loa_lo = vlas_bias - 1.96 * vlas_sd
    vlas_loa_hi = vlas_bias + 1.96 * vlas_sd
    vlas_pearson = pearson_r(vlas_m, vlas_r)
    vlas_spearman = spearman_rho(vlas_m, vlas_r)

    ckcs_diff = [m - a for m, a, b in vlas_pairs if b == "Cavalier King Charles Spaniel"]
    non_ckcs_diff = [m - a for m, a, b in vlas_pairs if b != "Cavalier King Charles Spaniel"]
    ckcs_bias = statistics.mean(ckcs_diff)
    non_ckcs_bias = statistics.mean(non_ckcs_diff)

    out = {
        "verified_sha256": verified,
        "declared_methods_run": {
            "s1_breed_rows": s1_breed_rows,
            "s1_total_dogs": s1_total_dogs,
            "s3_unique_breeds": unique_breeds,
            "vhs_n": len(vhs_pairs),
            "vhs_pearson_r": round(vhs_pearson, 5),
            "vhs_spearman_rho": round(vhs_spearman, 5),
            "vhs_bias": round(vhs_bias, 5),
            "vhs_sd": round(vhs_sd, 5),
            "vlas_n": len(vlas_pairs),
            "vlas_pearson_r": round(vlas_pearson, 5),
            "vlas_spearman_rho": round(vlas_spearman, 5),
            "vlas_bias": round(vlas_bias, 5),
            "vlas_sd": round(vlas_sd, 5),
            "vlas_se": round(vlas_se, 5),
            "vlas_loa_low": round(vlas_loa_lo, 4),
            "vlas_loa_high": round(vlas_loa_hi, 4),
            "vlas_ckcs_n": len(ckcs_diff),
            "vlas_ckcs_bias": round(ckcs_bias, 5),
            "vlas_non_ckcs_n": len(non_ckcs_diff),
            "vlas_non_ckcs_bias": round(non_ckcs_bias, 5),
            "vlas_ckcs_minus_non_ckcs_bias": round(ckcs_bias - non_ckcs_bias, 5),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "description": "Published Abstract, Results, and Discussion report VLAS mean bias as 0.007, which matches the recomputed standard error of the bias (0.00733) rather than the actual mean bias (0.01063, rounded to 0.01 in Fig. 4 caption).",
            "vlas_bias": round(vlas_se, 5),
        },
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
