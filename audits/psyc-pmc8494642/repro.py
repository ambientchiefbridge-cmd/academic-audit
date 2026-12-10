#!/usr/bin/env python3
# Apache-2.0
"""Deterministic pure-stdlib reproduction of Extended Data Fig. 9g chi-square statistics and VISTA counts for PMC8494642."""
from __future__ import annotations

import json
import math


def pearson_chi2_2x2(a: int, b: int, c: int, d: int) -> dict[str, float]:
    n = a + b + c + d
    r1, r2 = a + b, c + d
    c1, c2 = a + c, b + d
    chi2 = 0.0
    for obs, r, col in ((a, r1, c1), (b, r1, c2), (c, r2, c1), (d, r2, c2)):
        exp = (r * col) / n
        chi2 += ((obs - exp) ** 2) / exp
    # Exact upper tail of chi2(df=1) equals erfc(sqrt(chi2 / 2))
    p_two_sided = math.erfc(math.sqrt(chi2 / 2.0))
    return {
        "n_total": float(n),
        "chi2": round(chi2, 6),
        "p_two_sided": p_two_sided,
        "neglog10_p": -math.log10(p_two_sided),
    }


def main() -> None:
    va_nova = pearson_chi2_2x2(1831, 1145, 563, 993)
    va_deab = pearson_chi2_2x2(1831, 1145, 1160, 1462)

    rep_nova_neglog10 = -math.log10(3.209e-59)
    rep_deab_neglog10 = -math.log10(2.79e-38)

    delta_nova = abs(va_nova["neglog10_p"] - rep_nova_neglog10)
    delta_deab = abs(va_deab["neglog10_p"] - rep_deab_neglog10)
    max_delta = round(max(delta_nova, delta_deab), 6)

    vista_atac_pct = round(100.0 * 304 / 319, 4)
    vista_abc_pct = round(100.0 * 67 / 319, 4)

    out = {
        "declared_methods_run": {
            "va_vs_nova_chi2": va_nova["chi2"],
            "va_vs_nova_p_two_sided": va_nova["p_two_sided"],
            "va_vs_nova_neglog10_p": round(va_nova["neglog10_p"], 6),
            "va_vs_deab_chi2": va_deab["chi2"],
            "va_vs_deab_p_two_sided": va_deab["p_two_sided"],
            "va_vs_deab_neglog10_p": round(va_deab["neglog10_p"], 6),
            "vista_atac_overlap_pct": vista_atac_pct,
            "vista_abc_overlap_pct": vista_abc_pct,
            "max_neglog10_p_delta": max_delta,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
