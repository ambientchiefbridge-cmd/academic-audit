#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic offline verification of Ma et al. (2022) GEO scRNA-seq metadata (GSE189903, GSE151530)."""
from __future__ import annotations

import gzip
import json
from collections import Counter
from pathlib import Path


def _read_gz_lines(path: Path) -> list[str]:
    return gzip.decompress(path.read_bytes()).decode("utf-8", errors="replace").splitlines()


def main() -> None:
    # 1. Verify GSE189903 (multiregional cohort: 34 samples, 112,506 cells, 6 malignant-positive cases)
    sm189 = _read_gz_lines(Path("data/GSE189903_series_matrix.txt.gz"))
    gsm189: list[str] = []
    for ln in sm189:
        if ln.startswith("!Sample_geo_accession\t"):
            gsm189 = [tok.strip('"') for tok in ln.split("\t")[1:]]
            break

    info189 = [ln for ln in _read_gz_lines(Path("data/GSE189903_Info.txt.gz")) if ln.strip()]
    rows189 = [ln.replace('"', "").split("\t") for ln in info189[1:]]
    samples189 = Counter(r[1] for r in rows189)
    types189 = Counter(r[3] for r in rows189)
    mal_by_sample189 = Counter(r[1] for r in rows189 if r[3] == "Malignant cell")
    mal_gt10_samples = {s: n for s, n in mal_by_sample189.items() if n > 10}
    mal_patients = sorted({s[:2] for s in mal_gt10_samples})
    all_patients189 = sorted({s[:2] for s in samples189})

    # 2. Verify GSE151530 (NIH scRNA-seq cohort: 46 tumor samples from 25 HCC + 12 iCCA = 37 patients)
    gsm151: list[str] = []
    for fname in [
        "data/GSE151530-GPL18573_series_matrix.txt.gz",
        "data/GSE151530-GPL20301_series_matrix.txt.gz",
        "data/GSE151530-GPL24676_series_matrix.txt.gz",
    ]:
        for ln in _read_gz_lines(Path(fname)):
            if ln.startswith("!Sample_geo_accession\t"):
                gsm151.extend(tok.strip('"') for tok in ln.split("\t")[1:])
                break

    info151 = [ln for ln in _read_gz_lines(Path("data/GSE151530_Info.txt.gz")) if ln.strip()]
    rows151 = [ln.replace('"', "").split("\t") for ln in info151[1:]]
    samples151 = Counter(r[1] for r in rows151)
    types151 = Counter(r[3] for r in rows151)
    patients151 = sorted({s.rstrip("abc") for s in samples151})
    hcc_patients151 = [p for p in patients151 if p.startswith("H")]
    icca_patients151 = [p for p in patients151 if p.startswith("C")]
    mal_by_sample151 = Counter(r[1] for r in rows151 if r[3] == "Malignant cells")
    mal_gt15_samples = {s: n for s, n in mal_by_sample151.items() if n > 15}

    result = {
        "declared_methods_run": {
            "gse189903_gsm_count": len(gsm189),
            "gse189903_sample_count": len(samples189),
            "gse189903_3CT3_absent": "3CT3" not in samples189,
            "gse189903_cell_count": len(rows189),
            "gse189903_patient_count": len(all_patients189),
            "gse189903_malignant_patient_count": len(mal_patients),
            "gse189903_malignant_patients": mal_patients,
            "gse189903_2C_malignant_count": mal_by_sample189.get("2CB", 0)
            + mal_by_sample189.get("2CT1", 0)
            + mal_by_sample189.get("2CT2", 0)
            + mal_by_sample189.get("2CT3", 0),
            "gse189903_cell_types": dict(sorted(types189.items())),
            "gse151530_gsm_count": len(gsm151),
            "gse151530_sample_count": len(samples151),
            "gse151530_patient_count": len(patients151),
            "gse151530_hcc_patient_count": len(hcc_patients151),
            "gse151530_icca_patient_count": len(icca_patients151),
            "gse151530_cell_count": len(rows151),
            "gse151530_gt15_malignant_sample_count": len(mal_gt15_samples),
            "gse151530_cell_types": dict(sorted(types151.items())),
        }
    }
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
