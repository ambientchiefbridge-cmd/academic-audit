#!/usr/bin/env python3
"""Deterministic parser and cohort pooling verifier for Supplemental Table S1."""
from __future__ import annotations

import hashlib
import io
import json
import math
from pathlib import Path
import re
import zipfile

from pypdf import PdfReader

ZIP_NAME = "blob_supp_s001_zip.zip"
PDF_MEMBER = "nutrients-2284706-supplementary.pdf"
EXPECTED_ZIP_SHA256 = "5b4dae6dae919661bd1fc82c9faf221ee3b0f95d0365fb0c2dbd7e29fe33512a"
NS = (17, 9, 8)

PATTERNS = {
    "caffeine": r"Caffeine \(mg\)\s+([\d.]+)\s*±\s*([\d.]+)\s+([\d.]+)\s*±\s*([\d.]+)\s+([\d.]+)\s*±\s*([\d.]+)",
    "age": r"Age \(years\)\s+([\d.]+)\s*±\s*([\d.]+)\s+([\d.]+)\s*±\s*([\d.]+)\s+([\d.]+)\s*±\s*([\d.]+)",
    "bmi": r"Body mass index \(kg/m2\)\s+([\d.]+)\s*±\s*([\d.]+)\s+([\d.]+)\s*±\s*([\d.]+)\s+([\d.]+)\s*\(([\d.]+)\)",
    "kcal": r"Daily total calorie intake \(kcal\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)",
    "vit_b2": r"Vitamin B2 \(mg/1000kcal/day\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)",
    "vit_b6": r"Vitamin B6 \(mg/1000kcal/day\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)",
    "hei": r"HEI score1\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)\s+([\d.]+)\s*\(\s*±\s*([\d.]+)\)",
}


def pool_groups(groups: list[tuple[int, float, float]]) -> tuple[float, float]:
    total_n = sum(n for n, _, _ in groups)
    mu = sum(n * m for n, m, _ in groups) / total_n
    ss = sum((n - 1) * (sd ** 2) + n * ((m - mu) ** 2) for n, m, sd in groups)
    return mu, math.sqrt(ss / (total_n - 1))


def main() -> None:
    zip_path = Path(__file__).resolve().parent / ZIP_NAME
    raw = zip_path.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    if actual_sha != EXPECTED_ZIP_SHA256:
        raise RuntimeError(f"Unexpected ZIP SHA-256: {actual_sha}")

    with zipfile.ZipFile(io.BytesIO(raw), "r") as zf:
        pdf_bytes = zf.read(PDF_MEMBER)

    reader = PdfReader(io.BytesIO(pdf_bytes))
    text = " ".join((reader.pages[0].extract_text() or "").split())

    parsed: dict[str, dict[str, float]] = {}
    for key, pat in PATTERNS.items():
        m = re.search(pat, text)
        if not m:
            raise RuntimeError(f"Failed to match Supplemental Table S1 row: {key}")
        vals = [float(x) for x in m.groups()]
        groups = [(NS[0], vals[0], vals[1]), (NS[1], vals[2], vals[3]), (NS[2], vals[4], vals[5])]
        mu, sd = pool_groups(groups)
        parsed[key] = {
            "weighted_mean": round(mu, 6),
            "pooled_sd": round(sd, 6),
            "g1_mean": vals[0],
            "g1_sd": vals[1],
            "g2_mean": vals[2],
            "g2_sd": vals[3],
            "g3_mean": vals[4],
            "g3_sd": vals[5],
        }

    t1_b6_mean = (17 * 0.82 + 17 * 1.02) / 34.0
    out = {
        "declared_methods_run": {
            "zip_sha256": actual_sha,
            "pdf_member": PDF_MEMBER,
            "cohort_n": sum(NS),
            "vit_b6_weighted_mean": parsed["vit_b6"]["weighted_mean"],
            "vit_b6_pooled_sd": parsed["vit_b6"]["pooled_sd"],
            "table1_vit_b6_weighted_mean": round(t1_b6_mean, 6),
            "vit_b6_mean_gap": round(parsed["vit_b6"]["weighted_mean"] - t1_b6_mean, 6),
            "caffeine_pooled_sd": parsed["caffeine"]["pooled_sd"],
            "age_pooled_sd": parsed["age"]["pooled_sd"],
            "bmi_pooled_sd": parsed["bmi"]["pooled_sd"],
            "hei_pooled_sd": parsed["hei"]["pooled_sd"],
            "kcal_pooled_sd": parsed["kcal"]["pooled_sd"],
            "vit_b2_pooled_sd": parsed["vit_b2"]["pooled_sd"],
            "parsed_rows": parsed,
        }
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
