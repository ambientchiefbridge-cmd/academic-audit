#!/usr/bin/env python3
"""Deterministic network-disabled verification of PMC12356382 XML, S3 assets, PRISMA flow, Table 1, quality scores, and Supplement G/K meta-analyses."""
from __future__ import annotations

import hashlib
import json
import math
import statistics
from pathlib import Path
import xml.etree.ElementTree as ET

XML_NAME = "PMC12356382_fullText.xml"
GR1_NAME = "blob_s3_gr1_jpg.jpg"
MMC1_NAME = "blob_s3_mmc1_pdf.pdf"

EXPECTED_SHAS = {
    XML_NAME: "ca5b750e1ae807c8ba75bd37fadb561207c45f9486910de5399126c4baf93c98",
    GR1_NAME: "ba522209032bf834d715de4298a4538b873045c3caa88205df767fc00ff86981",
    MMC1_NAME: "4daf8774af8a79f33d526a309c39231aeaec74f37484cd53371254513b7dfafe",
}

# Exact forest-plot row tuples (OR, LCL, UCL) from Supplement G-1..G-6 (mmc1.pdf pp. 24-29)
SUPP_G_SERIES = {
    "G1_current_cig": (0.922, 0.764, 1.113, [
        (0.380, 0.249, 0.579), (0.398, 0.104, 1.526), (0.612, 0.348, 1.076),
        (0.613, 0.388, 0.968), (0.648, 0.427, 0.983), (0.707, 0.019, 26.412),
        (0.730, 0.533, 1.000), (0.770, 0.384, 1.543), (0.802, 0.038, 16.800),
        (0.810, 0.665, 0.987), (0.840, 0.758, 0.932), (0.945, 0.908, 0.983),
        (1.010, 0.758, 1.346), (1.041, 0.907, 1.194), (1.154, 1.059, 1.256),
        (1.200, 0.970, 1.484), (1.320, 1.119, 1.558), (1.786, 1.412, 2.259),
        (2.014, 1.819, 2.230), (0.350, 0.003, 40.163), (0.630, 0.189, 2.105),
        (0.840, 0.550, 1.282),
    ]),
    "G2_current_ecig": (1.317, 0.880, 1.972, [
        (0.415, 0.0005, 381.008), (0.748, 0.031, 18.279), (0.780, 0.287, 2.120),
        (0.936, 0.557, 1.572), (0.980, 0.885, 1.085), (1.028, 0.724, 1.460),
        (1.028, 0.339, 3.116), (1.041, 0.907, 1.194), (1.100, 0.917, 1.319),
        (1.800, 1.133, 2.861), (2.484, 2.192, 2.815), (6.150, 3.991, 9.478),
        (0.270, 0.109, 0.669), (0.840, 0.003, 237.081), (2.510, 2.090, 3.015),
    ]),
    "G3_current_cigar": (0.978, 0.552, 1.730, [
        (0.677, 0.025, 18.458), (0.737, 0.023, 24.014), (0.819, 0.057, 11.682),
        (0.860, 0.678, 1.091), (1.080, 0.833, 1.400), (1.197, 1.085, 1.321),
        (3.353, 1.984, 5.668), (0.100, 0.003, 3.473), (0.390, 0.262, 0.580),
    ]),
    "G4_current_chew": (0.892, 0.647, 1.230, [
        (0.536, 0.149, 1.927), (0.633, 0.468, 0.858), (0.800, 0.611, 1.047),
        (0.800, 0.578, 1.107), (1.210, 0.784, 1.867), (4.660, 1.441, 15.066),
    ]),
    "G5_daily_cig": (0.969, 0.820, 1.145, [
        (0.240, 0.143, 0.404), (0.624, 0.172, 2.260), (0.713, 0.364, 1.394),
        (0.800, 0.560, 1.142), (0.880, 0.543, 1.426), (0.937, 0.894, 0.982),
        (0.954, 0.908, 1.001), (0.970, 0.464, 2.027), (0.979, 0.962, 0.997),
        (0.988, 0.975, 1.002), (0.989, 0.974, 1.005), (0.993, 0.979, 1.007),
        (0.995, 0.985, 1.005), (0.998, 0.986, 1.010), (1.029, 0.992, 1.068),
        (1.041, 0.552, 1.964), (1.507, 1.168, 1.945), (2.014, 1.819, 2.230),
    ]),
    "G6_ever_cig": (0.892, 0.773, 1.030, [
        (0.462, 0.414, 0.515), (0.573, 0.208, 1.577), (0.605, 0.183, 2.000),
        (0.630, 0.486, 0.818), (0.667, 0.025, 17.716), (0.683, 0.591, 0.790),
        (0.718, 0.582, 0.885), (0.789, 0.557, 1.118), (0.810, 0.054, 12.062),
        (0.874, 0.592, 1.289), (0.912, 0.671, 1.240), (0.957, 0.745, 1.228),
        (0.965, 0.948, 0.982), (0.972, 0.946, 0.999), (0.975, 0.945, 1.006),
        (0.986, 0.963, 1.009), (0.988, 0.945, 1.034), (0.991, 0.974, 1.009),
        (1.060, 0.829, 1.355), (1.070, 0.831, 1.377), (2.034, 1.657, 2.497),
    ]),
}

# Supplement D-1 printed Total scores (mmc1.pdf pp. 5-6) for Studies 1-24
D1_PRINTED_TOTALS = [
    10, 10, 9, 11, 10, 11, 9, 9, 10, 11, 7, 7,
    11, 12, 12, 11, 8, 12, 13, 13, 11, 6, 5, 5,
]


def reml_pool(rows: list[tuple[float, float, float]]) -> tuple[float, float, float, float, float]:
    z95 = 1.959963984540054
    y = [math.log(o) for o, _, _ in rows]
    v = [((math.log(u) - math.log(l)) / (2.0 * z95)) ** 2 for _, l, u in rows]
    w_fe = [1.0 / vi for vi in v]
    sw_fe = sum(w_fe)
    mu_fe = sum(wi * yi for wi, yi in zip(w_fe, y)) / sw_fe
    q = sum(wi * (yi - mu_fe) ** 2 for wi, yi in zip(w_fe, y))
    df = len(rows) - 1
    i2 = max(0.0, (q - df) / q) * 100.0 if q > 0 else 0.0
    c = sw_fe - sum(wi * wi for wi in w_fe) / sw_fe
    tau2_dl = max(0.0, (q - df) / c) if c > 0 else 0.0

    def ll_reml(t2: float) -> float:
        w = [1.0 / (vi + t2) for vi in v]
        sw = sum(w)
        mu = sum(wi * yi for wi, yi in zip(w, y)) / sw
        return -0.5 * (sum(math.log(vi + t2) for vi in v) + math.log(sw) + sum(wi * (yi - mu) ** 2 for wi, yi in zip(w, y)))

    hi_max = max(5.0, tau2_dl * 5.0 + 1.0)
    steps = 1000
    best_i = max(range(steps + 1), key=lambda idx: ll_reml(hi_max * idx / steps))
    lo = hi_max * max(0, best_i - 1) / steps
    hi = hi_max * min(steps, best_i + 1) / steps
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    for _ in range(55):
        c1 = hi - (hi - lo) / phi
        c2 = lo + (hi - lo) / phi
        if ll_reml(c1) > ll_reml(c2):
            hi = c2
        else:
            lo = c1
    tau2 = 0.5 * (lo + hi)
    if ll_reml(0.0) >= ll_reml(tau2):
        tau2 = 0.0

    w = [1.0 / (vi + tau2) for vi in v]
    sw = sum(w)
    mu = sum(wi * yi for wi, yi in zip(w, y)) / sw
    se = math.sqrt(1.0 / sw)
    return math.exp(mu), math.exp(mu - z95 * se), math.exp(mu + z95 * se), tau2, i2


def grimmer_integer_sum_235_feasible_sd_214() -> tuple[bool, float]:
    """Check whether any 24 integers summing to 235 (only sum giving mean 9.79) can give SD in [2.135, 2.145]."""
    n = 24
    s = 235
    min_delta = 1.0
    # s^2 = 55225 (odd), so sum_y2 must have odd parity as well
    # Sample SD^2 = (sum_y2 - 235^2/24) / 23 in [2.135^2, 2.145^2] = [4.558225, 4.601025]
    for sum_y2 in range(1, 24 * 15 * 15 + 1, 2):
        var = (sum_y2 - (s * s) / n) / (n - 1)
        if var < 0:
            continue
        sd = math.sqrt(var)
        d = abs(sd - 2.14)
        if d < min_delta:
            min_delta = d
        if 2.135 <= sd <= 2.145:
            return True, d
    return False, min_delta


def main() -> None:
    for fname, exp_sha in EXPECTED_SHAS.items():
        raw = Path(fname).read_bytes()
        got = hashlib.sha256(raw).hexdigest()
        if got != exp_sha:
            raise RuntimeError(f"SHA-256 mismatch for {fname}: {got} != {exp_sha}")

    xroot = ET.fromstring(Path(XML_NAME).read_bytes())
    sec3_txt = " ".join("".join(xroot.find(".//body/sec[@id='sec3']/p").itertext()).split())
    assert "19,516 unique articles, of which 19,410 were excluded" in sec3_txt
    assert "retrieved the full text of 97 studies" in sec3_txt

    reproduced = 0
    g_diffs: dict[str, dict[str, float]] = {}
    for key, (rep_or, rep_lo, rep_hi, rows) in SUPP_G_SERIES.items():
        or_v, lo_v, hi_v, t2, i2 = reml_pool(rows)
        diff = abs(or_v - rep_or)
        if diff < 0.003:
            reproduced += 1
        g_diffs[key] = {
            "reported_or": rep_or,
            "recomputed_reml_or": round(or_v, 4),
            "abs_diff": round(diff, 5),
            "tau2": round(t2, 4),
            "i2_pct": round(i2, 2),
        }

    grimmer_ok, min_sd_delta = grimmer_integer_sum_235_feasible_sd_214()
    d1_sum = sum(D1_PRINTED_TOTALS)
    d1_mean = d1_sum / len(D1_PRINTED_TOTALS)
    d1_sd = statistics.stdev(D1_PRINTED_TOTALS)

    supk_se_obs = (math.log(9.594) - math.log(9.574)) / (2.0 * 1.959963984540054)
    supk_se_floor = 1.1425 / math.sqrt(4)

    out = {
        "reproduced_g_models": reproduced,
        "g_model_details": g_diffs,
        "prisma_19516_minus_19410": 19516 - 19410,
        "prisma_reported_sought": 97,
        "prisma_gap": (19516 - 19410) - 97,
        "table1_study_design_exact_pct": round(100.0 * 19.0 / 24.0, 3),
        "table1_study_design_reported_pct": 91.7,
        "quality_grimmer_24_979_214_feasible": grimmer_ok,
        "quality_grimmer_min_sd_delta": round(min_sd_delta, 6),
        "supp_d1_printed_sum": d1_sum,
        "supp_d1_mean": round(d1_mean, 4),
        "supp_d1_sd": round(d1_sd, 4),
        "supp_k_se_obs": round(supk_se_obs, 6),
        "supp_k_se_floor": round(supk_se_floor, 6),
    }
    print(json.dumps({"declared_methods_run": out}, indent=2))


if __name__ == "__main__":
    main()
