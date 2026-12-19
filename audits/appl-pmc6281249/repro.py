#!/usr/bin/env python3
"""Deterministic stdlib reproduction witness for PMC6281249 S1/S2 Appendix DOCX files."""
from __future__ import annotations

import hashlib
import json
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

EXPECTED_SHA256 = {
    "blob_supp_s001_docx.docx": "84b76ad8d68316e2ee94b004cc54a7386d412f50d67537c42fad1b35dfb8d652",
    "blob_supp_s002_docx.docx": "a292aa05c4ec184232611d8f43f7c680a386e222d87af755d298c48cc8996463",
}

WNS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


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


def read_docx_table_rows(path: Path) -> list[list[str]]:
    with zipfile.ZipFile(path, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    tbl = root.find(".//w:tbl", WNS)
    if tbl is None:
        raise ValueError(f"No table found in {path.name}")
    rows: list[list[str]] = []
    for tr in tbl.findall("w:tr", WNS):
        cells: list[str] = []
        for tc in tr.findall("w:tc", WNS):
            txt = "".join(t.text or "" for t in tc.findall(".//w:t", WNS)).strip()
            cells.append(txt)
        rows.append(cells)
    return rows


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

    # S1 Appendix: country list & asterisk / dagger exclusion markers
    s1_rows = read_docx_table_rows(paths["blob_supp_s001_docx.docx"])
    headers = s1_rows[0]
    by_col: dict[str, list[str]] = {h: [] for h in headers}
    for row in s1_rows[1:-1]:
        for h, val in zip(headers, row):
            if val:
                by_col[h].append(val)

    total_countries = sum(len(v) for v in by_col.values())
    starred_counts = {h: sum(1 for x in v if "*" in x) for h, v in by_col.items()}
    dagger_counts = {h: sum(1 for x in v if "\u2020" in x) for h, v in by_col.items()}
    total_starred = sum(starred_counts.values())
    total_dagger = sum(dagger_counts.values())
    included_countries = total_countries - total_starred
    lmic_included = sum(len(by_col[h]) - starred_counts[h] for h in headers[:3])
    hic_included = len(by_col[headers[3]]) - starred_counts[headers[3]]

    # S2 Appendix: verify distinct Spec (2) rows for Population aged 15-64 vs Population female
    s2_rows = read_docx_table_rows(paths["blob_supp_s002_docx.docx"])
    age_spec2_n = None
    fem_spec2_n = None
    for row in s2_rows:
        if not row:
            continue
        label = row[0].lower()
        if "15-64" in label and len(row) >= 4:
            age_spec2_n = float(row[3].split("*")[0].strip())
        elif "female" in label and len(row) >= 4:
            fem_spec2_n = float(row[3].split("*")[0].strip())
    if age_spec2_n is None or fem_spec2_n is None:
        raise ValueError("Could not parse S2 Appendix Spec (2) rows")

    diff_s2 = round(age_spec2_n - fem_spec2_n, 6)

    out = {
        "verified_sha256": verified,
        "declared_methods_run": {
            "total_countries": total_countries,
            "starred_excluded_countries": total_starred,
            "included_countries": included_countries,
            "max_obs_spec1_14yr": included_countries * 14,
            "lmic_included_countries": lmic_included,
            "max_obs_lmic_14yr": lmic_included * 14,
            "hic_included_countries": hic_included,
            "dagger_excluded_fig4": total_dagger,
            "fig4_real_price_countries": total_countries - total_dagger,
            "s2_age_spec2_n_coef": age_spec2_n,
            "s2_female_spec2_n_coef": fem_spec2_n,
            "s2_age_minus_female_spec2_n": diff_s2,
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "description": "Main text and Table 2 note 1 state 14 countries excluded (64 included, max 896 country-years >= N=887), which differs by 3 countries from S1 Appendix where 17 countries carry '*' (61 remaining, max 854 < N=887; 37 LMICs, max 518 < N=565).",
            "included_countries": 64,
            "starred_excluded_countries": 14,
            "max_obs_spec1_14yr": 64 * 14,
        },
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
