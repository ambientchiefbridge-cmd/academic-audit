#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify HPA brain-expressed gene count and audit deposited LOFO tables for psyc-pmc7335069."""
from __future__ import annotations

import json
import math
from pathlib import Path


def _mean(xs: list[float]) -> float:
    return sum(xs) / len(xs)


def _pearson(xs: list[float], ys: list[float]) -> float:
    mx = _mean(xs)
    my = _mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy)


def _ols_fit(xs: list[float], ys: list[float]) -> tuple[float, float, float]:
    mx = _mean(xs)
    my = _mean(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    slope = sxy / sxx
    intercept = my - slope * mx
    max_resid = max(abs(y - (slope * x + intercept)) for x, y in zip(xs, ys))
    return slope, intercept, max_resid


def _load_lofo(path: Path) -> tuple[list[str], list[list[float]], list[list[str]]]:
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    header = [tok.strip('"') for tok in lines[0].split()]
    num_rows: list[list[float]] = []
    str_rows: list[list[str]] = []
    for ln in lines[1:]:
        parts = ln.split()
        vals = parts[1:] if len(parts) == len(header) + 1 else parts
        str_rows.append(vals)
        num_rows.append([float(v) for v in vals])
    return header, num_rows, str_rows


def _load_dx(path: Path, n_rows: int = 152) -> list[float]:
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    return [float(v) for v in lines[:n_rows]]


def main() -> None:
    data_dir = Path("data")
    hpa_lines = [
        ln.strip()
        for ln in (data_dir / "brain_genes_HPA.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]

    groups = ["SCAx", "SCAy", "Turner", "Downs", "VELOC", "WAGR"]
    lofo_audit: dict[str, dict[str, object]] = {}
    for grp in groups:
        header, num_rows, str_rows = _load_lofo(data_dir / f"{grp}_MSNs_LOFO.txt")
        gm_dx = _load_dx(data_dir / f"{grp}_GM_DXvNV.txt", n_rows=len(num_rows))
        cols = {h: [row[idx] for row in num_rows] for idx, h in enumerate(header)}
        str_cols = {h: [row[idx] for row in str_rows] for idx, h in enumerate(header)}

        dup_pairs: list[str] = []
        for i in range(len(header)):
            for j in range(i + 1, len(header)):
                hi, hj = header[i], header[j]
                if str_cols[hi] == str_cols[hj]:
                    dup_pairs.append(f"{hi}=={hj}")

        r_vs_msn = {h: round(_pearson(cols["MSN"], cols[h]), 6) for h in header}
        min_feat = min((h for h in header if h != "MSN"), key=lambda h: r_vs_msn[h])
        gm_r = _pearson(gm_dx, cols["GM"])
        slope, intercept, max_resid = _ols_fit(gm_dx, cols["GM"])

        lofo_audit[grp] = {
            "n_regions": len(num_rows),
            "r_vs_msn": r_vs_msn,
            "min_feature": min_feat,
            "string_identical_col_pairs": dup_pairs,
            "lofo_gm_vs_gm_dx_r": round(gm_r, 12),
            "lofo_gm_vs_gm_dx_slope": round(slope, 8),
            "lofo_gm_vs_gm_dx_intercept": round(intercept, 8),
            "lofo_gm_vs_gm_dx_max_abs_resid": float(f"{max_resid:.3e}"),
        }

    out = {
        "declared_methods_run": {
            "hpa_brain_gene_count": float(len(hpa_lines)),
            "lofo_audit": lofo_audit,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
