#!/usr/bin/env python3
"""Network-isolated deterministic verification of PMC9858066 Table 1, Table 2 subgroup combinatorics, and primary study records."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

from pypdf import PdfReader

EXPECTED_SHAS = {
    "PMC9858066_fullText.xml": "03c8e689c6857e65bcc405e065171098e9e36e22c9b87a7d6c859c05e9c04326",
    "muche_2021_pdf.pdf": "e14be237e423f276419c9d917c33df12c8f84b796271e0a5378a94385363cd3f",
    "PMC3983888_fullText.xml": "1de76025ebc55127dce7e436dde2aff8e385bc4b571bcc3e1581aaf35a25bd95",
}

# Forest-plot point estimates and 95% CIs from Fig 2 (pone.0280084.g002.jpg) paired with XML Table 1 attributes.
STUDIES = [
    {"id": "Geda YF et al, 2020", "yr": 2019, "n_t1": 741, "n_eff": 741, "resp": 95.7, "qual": 78, "eff": 9.58, "lo": 7.46, "hi": 11.70},
    {"id": "Biza N et al, 2018", "yr": 2016, "n_t1": 509, "n_eff": 509, "resp": 93.2, "qual": 56, "eff": 8.84, "lo": 6.37, "hi": 11.31},
    {"id": "Gelaye AA et al, 2014", "yr": 2011, "n_t1": 493, "n_eff": 493, "resp": 93.0, "qual": 78, "eff": 6.29, "lo": 4.15, "hi": 8.43},
    {"id": "Mitiku S et al, 2015", "yr": 2015, "n_t1": 461, "n_eff": 461, "resp": 95.6, "qual": 67, "eff": 5.86, "lo": 3.71, "hi": 8.00},
    {"id": "Animaw and Bogale, 2014", "yr": 2011, "n_t1": 813, "n_eff": 813, "resp": 96.2, "qual": 89, "eff": 2.83, "lo": 1.69, "hi": 3.97},
    {"id": "Beyene and Meshesha, 2020", "yr": 2019, "n_t1": 548, "n_eff": 548, "resp": 97.8, "qual": 67, "eff": 6.39, "lo": 4.34, "hi": 8.43},
    {"id": "Thomas G et al, 2016", "yr": 2013, "n_t1": 213, "n_eff": 213, "resp": 86.2, "qual": 67, "eff": 9.86, "lo": 5.86, "hi": 13.86},
    {"id": "Romano and Bekele, 2020", "yr": 2019, "n_t1": 222, "n_eff": 222, "resp": 95.7, "qual": 56, "eff": 3.15, "lo": 0.85, "hi": 5.45},
    {"id": "Nigussie T et al, 2020", "yr": 2018, "n_t1": 420, "n_eff": 420, "resp": 99.3, "qual": 78, "eff": 18.81, "lo": 15.07, "hi": 22.55},
    {"id": "Muche ZT, et al, 2021", "yr": 2021, "n_t1": 238, "n_eff": 236, "resp": 98.3, "qual": 56, "eff": 18.64, "lo": 13.68, "hi": 23.61},
]

REPORTED_SUBGROUPS = [
    ("sample_large", lambda s: s["n_eff"] >= 493, 5, 3104, 6.70, 3.91, 9.49, 90.8),
    ("sample_small", lambda s: s["n_eff"] < 493, 5, 1552, 11.04, 5.15, 16.93, 94.4),
    ("quality_high", lambda s: s["qual"] >= 78, 4, 2976, 9.15, 3.76, 14.54, 96.5),
    ("quality_low", lambda s: s["qual"] < 78, 6, 1680, 8.24, 5.25, 11.24, 86.6),
    ("response_high", lambda s: s["resp"] >= 95.0, 7, 3234, 8.90, 5.27, 12.53, 94.8),
    ("response_low", lambda s: s["resp"] < 95.0, 3, 1422, 7.97, 5.85, 10.08, 44.5),
    ("year_before_2015", lambda s: s["yr"] < 2015, 3, 1519, 5.93, 2.28, 9.58, 88.0),
    ("year_2015_plus", lambda s: s["yr"] >= 2015, 7, 3137, 9.79, 6.37, 13.21, 92.1),
]


def dl_pool(items: list[dict[str, float]]) -> dict[str, float]:
    z95 = 1.959963984540054
    effs = [it["eff"] for it in items]
    vars_ = [((it["hi"] - it["lo"]) / (2.0 * z95)) ** 2 for it in items]
    w_fe = [1.0 / v for v in vars_]
    sw_fe = sum(w_fe)
    mu_fe = sum(w * e for w, e in zip(w_fe, effs)) / sw_fe
    q = sum(w * (e - mu_fe) ** 2 for w, e in zip(w_fe, effs))
    df = len(items) - 1
    i2 = max(0.0, (q - df) / q) * 100.0 if q > 0 else 0.0
    c = sw_fe - sum(w * w for w in w_fe) / sw_fe
    tau2 = max(0.0, (q - df) / c) if c > 0 else 0.0
    w_re = [1.0 / (v + tau2) for v in vars_]
    sw_re = sum(w_re)
    mu_re = sum(w * e for w, e in zip(w_re, effs)) / sw_re
    se_re = math.sqrt(1.0 / sw_re)
    return {
        "effect": round(mu_re, 2),
        "ci_low": round(mu_re - z95 * se_re, 2),
        "ci_high": round(mu_re + z95 * se_re, 2),
        "i2_pct": round(i2, 1),
    }


def main() -> None:
    for fname, exp_sha in EXPECTED_SHAS.items():
        got = hashlib.sha256(Path(fname).read_bytes()).hexdigest()
        if got != exp_sha:
            raise RuntimeError(f"SHA-256 mismatch for {fname}: {got} != {exp_sha}")

    # Parse XML Table 1 sample sizes and Table 2 totals
    root = ET.fromstring(Path("PMC9858066_fullText.xml").read_bytes())
    t1 = root.find(".//table-wrap[@id='pone.0280084.t001']")
    t1_rows = t1.findall(".//tbody/tr")
    xml_ns = [int(" ".join("".join(r.findall("./td")[4].itertext()).split())) for r in t1_rows]
    xml_prevs = [float(" ".join("".join(r.findall("./td")[6].itertext()).split())) for r in t1_rows]
    assert xml_ns == [s["n_t1"] for s in STUDIES]
    table1_sum = sum(xml_ns)

    # Verify Muche 2021 PDF sample size and induced count
    reader = PdfReader("muche_2021_pdf.pdf")
    muche_txt = " ".join(" ".join(p.extract_text() or "" for p in reader.pages).split())
    assert "A total of 236 female students were recruited" in muche_txt
    assert "Induced 44(75.9)" in muche_txt
    assert "238" not in muche_txt

    # Verify Gelaye 2014 XML (PMC3983888) induced count: 32 total, 96.9% induced -> 31/493 = 6.29%
    g_root = ET.fromstring(Path("PMC3983888_fullText.xml").read_bytes())
    g_txt = " ".join(" ".join(g_root.itertext()).split())
    assert "96.9%) were induced" in g_txt

    # Exhaustive combinatorial feasibility checks for By study quality (4 vs 6) and By response rate (7 vs 3)
    ns_eff = [s["n_eff"] for s in STUDIES]
    ns_t1 = [s["n_t1"] for s in STUDIES]
    k4_sums_eff = [sum(c) for c in itertools.combinations(ns_eff, 4)]
    k6_sums_eff = [sum(c) for c in itertools.combinations(ns_eff, 6)]
    k4_sums_t1 = [sum(c) for c in itertools.combinations(ns_t1, 4)]
    k6_sums_t1 = [sum(c) for c in itertools.combinations(ns_t1, 6)]

    # Unique 3-study subset summing to 1422 for By response rate Low
    k3_n1422 = [
        [c["id"] for c in comb]
        for comb in itertools.combinations(STUDIES, 3)
        if sum(c["n_eff"] for c in comb) == 1422
    ]

    overall = dl_pool(STUDIES)
    reproduced_subgroups = 0
    subgroup_checks = {}
    for label, pred, k_rep, n_rep, eff_rep, lo_rep, hi_rep, i2_rep in REPORTED_SUBGROUPS:
        sub = [s for s in STUDIES if pred(s)]
        res = dl_pool(sub)
        n_actual = sum(s["n_eff"] for s in sub)
        if len(sub) == k_rep and abs(res["effect"] - eff_rep) <= 0.02 and abs(res["ci_low"] - lo_rep) <= 0.02 and abs(res["ci_high"] - hi_rep) <= 0.02:
            reproduced_subgroups += 1
        subgroup_checks[label] = {
            "k": len(sub),
            "true_n": n_actual,
            "reported_n": n_rep,
            "n_delta": n_actual - n_rep,
            "recomputed": res,
            "reported": {"effect": eff_rep, "ci_low": lo_rep, "ci_high": hi_rep, "i2_pct": i2_rep},
        }

    out = {
        "overall_dl": overall,
        "table1_n_sum": table1_sum,
        "table2_total_n": 4656,
        "table1_muche_printed_n": xml_ns[-1],
        "table1_muche_printed_prev": xml_prevs[-1],
        "muche_primary_pdf_n": 236,
        "muche_primary_pdf_induced_x": 44,
        "quality_k4_max_n_eff": max(k4_sums_eff),
        "quality_k4_max_n_t1": max(k4_sums_t1),
        "quality_k4_hits_2976": k4_sums_eff.count(2976) + k4_sums_t1.count(2976),
        "quality_k6_min_n_eff": min(k6_sums_eff),
        "quality_k6_min_n_t1": min(k6_sums_t1),
        "quality_k6_hits_1680": k6_sums_eff.count(1680) + k6_sums_t1.count(1680),
        "response_low_unique_k3_n1422": k3_n1422,
        "reproduced_subgroups": reproduced_subgroups,
        "subgroup_checks": subgroup_checks,
    }
    print(json.dumps({"declared_methods_run": out}, indent=2))


if __name__ == "__main__":
    main()
