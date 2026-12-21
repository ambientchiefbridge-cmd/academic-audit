#!/usr/bin/env python3
"""Verify 3X codon-optimized KRAS ORFs and SRM-MS transitions from PMC6039276."""
from __future__ import annotations

import json
from pathlib import Path

CODON_TABLE = {
    "TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L",
    "TCT": "S", "TCC": "S", "TCA": "S", "TCG": "S",
    "TAT": "Y", "TAC": "Y", "TAA": "*", "TAG": "*",
    "TGT": "C", "TGC": "C", "TGA": "*", "TGG": "W",
    "CTT": "L", "CTC": "L", "CTA": "L", "CTG": "L",
    "CCT": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "CAT": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "CGT": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "ATT": "I", "ATC": "I", "ATA": "I", "ATG": "M",
    "ACT": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "AAT": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "AGT": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GTT": "V", "GTC": "V", "GTA": "V", "GTG": "V",
    "GCT": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "GAT": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "GGT": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}

AA_MONO_MASS = {
    "S": 87.0320284, "F": 147.0684139, "E": 129.0425931,
    "D": 115.0269430, "I": 113.0840640, "H": 137.0589119,
    "Y": 163.0633285, "R": 156.1011110,
}

H_MASS = 1.007825032
O_MASS = 15.99491462
PROTON = 1.007276467
HEAVY_SHIFT = 6 * 1.003354835 + 4 * 0.997034893  # [13C6, 15N4] Arg


def _load_json(filename: str) -> dict:
    here = Path(__file__).resolve().parent
    for cand in (here / filename, here / "data" / filename):
        if cand.is_file():
            return json.loads(cand.read_text(encoding="utf-8"))
    raise FileNotFoundError(filename)


def _translate(seq: str) -> str:
    return "".join(CODON_TABLE[seq[i:i + 3]] for i in range(0, len(seq) - 2, 3))


def main() -> None:
    data = _load_json("kras_codon_opt_and_srm.json")
    orfs = data["kras_orfs"]
    aas = [_translate(s) for s in orfs]
    expected_wt_len = 189  # 188 aa + stop codon

    orf_checks_passed = sum(
        1 for s, aa in zip(orfs, aas)
        if len(s) == 567 and len(aa) == expected_wt_len and aa == aas[0] and aa.endswith("*")
    )
    pairwise_nt_diffs = [
        sum(a != b for a, b in zip(orfs[0], orfs[1])),
        sum(a != b for a, b in zip(orfs[0], orfs[2])),
        sum(a != b for a, b in zip(orfs[1], orfs[2])),
    ]

    pep = data["srm_peptide"]
    pep_pos_1based = aas[0].find(pep) + 1
    pep_span_ok = (pep_pos_1based == data["claimed_start_aa"]) and (pep_pos_1based + len(pep) - 1 == data["claimed_end_aa"])

    h2o = 2 * H_MASS + O_MASS
    m_light = sum(AA_MONO_MASS[c] for c in pep) + h2o
    m_heavy = m_light + HEAVY_SHIFT

    computed_mz = {
        "light_q1_z3": round((m_light + 3 * PROTON) / 3, 2),
        "light_y3_z1": round((sum(AA_MONO_MASS[c] for c in pep[-3:]) + h2o + PROTON) / 1, 2),
        "light_y7_z2": round((sum(AA_MONO_MASS[c] for c in pep[-7:]) + h2o + 2 * PROTON) / 2, 2),
        "light_y8_z2": round((sum(AA_MONO_MASS[c] for c in pep[-8:]) + h2o + 2 * PROTON) / 2, 2),
        "heavy_q1_z3": round((m_heavy + 3 * PROTON) / 3, 2),
        "heavy_y3_z1": round((sum(AA_MONO_MASS[c] for c in pep[-3:]) + h2o + HEAVY_SHIFT + PROTON) / 1, 2),
        "heavy_y7_z2": round((sum(AA_MONO_MASS[c] for c in pep[-7:]) + h2o + HEAVY_SHIFT + 2 * PROTON) / 2, 2),
        "heavy_y8_z2": round((sum(AA_MONO_MASS[c] for c in pep[-8:]) + h2o + HEAVY_SHIFT + 2 * PROTON) / 2, 2),
    }

    reported_mz = data["reported_mz"]
    mz_checks_passed = 0
    mz_deltas = {}
    for k, rep in reported_mz.items():
        delta = round(abs(computed_mz[k] - rep), 4)
        mz_deltas[k] = delta
        if delta <= 0.01:
            mz_checks_passed += 1

    total_passed = orf_checks_passed + (1 if pep_span_ok else 0) + mz_checks_passed
    out = {
        "declared_methods_run": {
            "verified_transition_and_orf_checks": total_passed,
            "orf_checks_passed": orf_checks_passed,
            "pairwise_silent_nt_diffs": pairwise_nt_diffs,
            "peptide_span_1based": [pep_pos_1based, pep_pos_1based + len(pep) - 1],
            "peptide_span_ok": pep_span_ok,
            "mz_checks_passed": mz_checks_passed,
            "computed_mz": computed_mz,
            "reported_mz": reported_mz,
            "mz_abs_deltas_da": mz_deltas,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
