#!/usr/bin/env python3
"""Deterministic network-disabled verification of PMC5463568 JATS XML, 6 S3 raster figures, raw Cronbach alphas, composite SDs, regressions, and Fisher-z CIs."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

EXPECTED_SHAS = {
    "PMC5463568_fullText.xml": "cf634c051abe7b32280e90d4b81cf73a7cd7f47ec5d7d9d38c2336c39c8ffecf",
    "blob_s3_g001_jpg.jpg": "7909678f88637cd7414a7e7415f245c9247d41d404a81e5eb80b0d825befa86e",
    "blob_s3_g002_jpg.jpg": "49e2560d6b7dd0a999f480b2d8d806e04a3132fcc75a370da5c8b7f9d0d92396",
    "blob_s3_g003_jpg.jpg": "d9bf87ca804947aec08e256b62fdf319e3d893937aea87a0a2c315d198fb4a8c",
    "blob_s3_g004_jpg.jpg": "33f56941ae6262979407c1080576f16224390f1579f3d9a2f4b1c6091a4db063",
    "blob_s3_g005_jpg.jpg": "c6a9268deeccc61c1498f3849d7380cb4bc9181d045a4df3d033020c13b65f8d",
    "blob_s3_g006_jpg.jpg": "67581f469179933151ef0975a861539724121b7a32211e2cda081d6fb0956e35",
}

# Table 1 PCS items 1..13 (mean, SD) from SJA-11-63-g001.jpg (N = 113, range [0, 4])
PCS_T1_ITEMS = [
    (2.4, 1.4), (1.9, 1.4), (1.6, 1.4), (2.2, 1.4), (1.9, 1.4), (2.0, 1.5), (1.3, 1.5),
    (3.1, 1.2), (2.1, 1.4), (2.0, 1.5), (2.1, 1.4), (1.7, 1.5), (1.8, 1.6),
]
PCS_T2_ITEMS = [
    (2.2, 1.4), (1.6, 1.4), (1.3, 1.4), (2.2, 1.4), (1.6, 1.4), (1.8, 1.6), (1.2, 1.5),
    (3.1, 1.2), (2.0, 1.4), (1.8, 1.4), (1.9, 1.4), (1.6, 1.4), (1.4, 1.6),
]
SUB_IDX = {
    "Total": list(range(13)),
    "Rumination": [7, 8, 9, 10],
    "Magnification": [5, 6, 12],
    "Helplessness": [0, 1, 2, 3, 4, 11],
}
SUB_SD_T1 = {"Total": 14.2, "Rumination": 4.5, "Magnification": 4.0, "Helplessness": 6.8}
SUB_SD_T2 = {"Total": 14.1, "Rumination": 4.5, "Magnification": 4.0, "Helplessness": 6.6}
REP_ALPHA_T1 = {"Total": 0.94, "Rumination": 0.81, "Magnification": 0.82, "Helplessness": 0.89}
REP_ALPHA_T2 = {"Total": 0.94, "Rumination": 0.84, "Magnification": 0.81, "Helplessness": 0.89}

# Table 4 10x10 correlation matrix (Total, R, M, H, Worst, Least, Avg, Curr, Sev, Int) from SJA-11-63-g004.jpg
R10_PAIRS = [
    (1, 0, 0.92),
    (2, 0, 0.90), (2, 1, 0.76),
    (3, 0, 0.96), (3, 1, 0.82), (3, 2, 0.80),
    (4, 0, 0.12), (4, 1, 0.16), (4, 2, 0.01), (4, 3, 0.14),
    (5, 0, 0.12), (5, 1, 0.10), (5, 2, 0.14), (5, 3, 0.11), (5, 4, 0.45),
    (6, 0, 0.01), (6, 1, 0.06), (6, 2, -0.04), (6, 3, 0.00), (6, 4, 0.66), (6, 5, 0.63),
    (7, 0, 0.02), (7, 1, 0.04), (7, 2, -0.01), (7, 3, 0.03), (7, 4, 0.46), (7, 5, 0.55), (7, 6, 0.62),
    (8, 0, 0.09), (8, 1, 0.10), (8, 2, 0.04), (8, 3, 0.09), (8, 4, 0.76), (8, 5, 0.81), (8, 6, 0.87), (8, 7, 0.82),
    (9, 0, 0.09), (9, 1, 0.12), (9, 2, -0.03), (9, 3, 0.12), (9, 4, 0.39), (9, 5, 0.36), (9, 6, 0.46), (9, 7, 0.37), (9, 8, 0.48),
]


def alpha_interval_feasible(items: list[tuple[float, float]], idxs: list[int], tot_sd: float, rep_alpha: float) -> tuple[float, bool]:
    k = len(idxs)
    sum_var_nom = sum(items[i][1] ** 2 for i in idxs)
    sum_var_lo = sum(max(0.0, items[i][1] - 0.05) ** 2 for i in idxs)
    sum_var_hi = sum((items[i][1] + 0.05) ** 2 for i in idxs)
    nom = (k / (k - 1)) * (1.0 - sum_var_nom / (tot_sd ** 2))
    lo_a = (k / (k - 1)) * (1.0 - sum_var_hi / (max(0.1, tot_sd - 0.05) ** 2))
    hi_a = (k / (k - 1)) * (1.0 - sum_var_lo / ((tot_sd + 0.05) ** 2))
    ok = (lo_a - 0.005) <= rep_alpha <= (hi_a + 0.005)
    return nom, ok


def main() -> None:
    for fname, exp_sha in EXPECTED_SHAS.items():
        raw = Path(fname).read_bytes()
        got = hashlib.sha256(raw).hexdigest()
        if got != exp_sha:
            raise RuntimeError(f"SHA-256 mismatch for {fname}: {got} != {exp_sha}")

    xroot = ET.fromstring(Path("PMC5463568_fullText.xml").read_bytes())
    sec13 = " ".join("".join(xroot.find(".//body/sec[@id='sec1-3']/p").itertext()).split())
    assert "A total of 113 patients" in sec13

    reproduced_alphas = 0
    alpha_table: dict[str, float] = {}
    for tname, items, sds, reps in [
        ("T1", PCS_T1_ITEMS, SUB_SD_T1, REP_ALPHA_T1),
        ("T2", PCS_T2_ITEMS, SUB_SD_T2, REP_ALPHA_T2),
    ]:
        for sc, idxs in SUB_IDX.items():
            nom, ok = alpha_interval_feasible(items, idxs, sds[sc], reps[sc])
            alpha_table[f"{tname}_{sc}"] = round(nom, 4)
            if ok:
                reproduced_alphas += 1

    # Composite SD checks from Table 4 correlations + Table 1 SDs
    r10 = [[1.0 if i == j else 0.0 for j in range(10)] for i in range(10)]
    for i, j, v in R10_PAIRS:
        r10[i][j] = v
        r10[j][i] = v

    sds_pcs = [4.5, 4.0, 6.8]
    pcs_tot_sd = math.sqrt(sum(sds_pcs[i] * sds_pcs[j] * r10[1 + i][1 + j] for i in range(3) for j in range(3)))
    sds_bpi = [2.1, 2.5, 2.2, 2.7]
    bpi_sev_sd = math.sqrt(sum(sds_bpi[i] * sds_bpi[j] * r10[4 + i][4 + j] for i in range(4) for j in range(4)) / 16.0)

    # Table 2 & sec2-10 linear regression additivity: b_Total = b_R + b_M + b_H
    reg_additivity_diffs = {
        "gender_t1": round(abs((-0.45) - (0.18 - 0.06 - 0.57)), 4),
        "gender_t2": round(abs((-1.70) - (-0.54 - 0.17 - 0.99)), 4),
        "asa_t1": round(abs(1.94 - (0.50 + 0.23 + 1.21)), 4),
        "asa_t2": round(abs(0.86 - (0.20 + 0.14 + 0.52)), 4),
        "marital_t1": round(abs((-0.42) - (-0.68 + 0.24 + 0.02)), 4),
        "marital_t2": round(abs(0.71 - (-0.65 + 0.52 + 0.83)), 4),
        "neuropathic": round(abs(6.51 - (2.13 + 1.18 + 3.20)), 4),
    }

    # Test-retest Fisher z 95% CI (n = 113)
    se_z = 1.0 / math.sqrt(110.0)
    retest_cis = {
        k: [round(math.tanh(math.atanh(r) - 1.959964 * se_z), 3), round(math.tanh(math.atanh(r) + 1.959964 * se_z), 3)]
        for k, r in [("Total", 0.84), ("Rumination", 0.83), ("Magnification", 0.81), ("Helplessness", 0.80)]
    }

    diag_sum = sum([54, 10, 9, 8, 5, 3, 3, 3, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1])

    out = {
        "reproduced_cronbach_alphas": float(reproduced_alphas),
        "raw_cronbach_alphas": alpha_table,
        "pcs_t1_composite_sd": round(pcs_tot_sd, 4),
        "bpi_t1_severity_composite_sd": round(bpi_sev_sd, 4),
        "regression_additivity_diffs": reg_additivity_diffs,
        "test_retest_fisher_z_cis": retest_cis,
        "diagnosis_count_sum": diag_sum,
    }
    print(json.dumps({"declared_methods_run": out}, indent=2))


if __name__ == "__main__":
    main()
