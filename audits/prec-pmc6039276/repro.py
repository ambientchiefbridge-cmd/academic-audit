#!/usr/bin/env python3
"""Verify Table 1 and Methods S23 oligonucleotide sequences against pinned Ensembl human cDNAs."""
from __future__ import annotations

import json
from pathlib import Path

TRANSCRIPT_FILES = {
    "KRAS": ("ENST00000311936", "kras_ENST00000311936.txt"),
    "SOS1": ("ENST00000402219", "sos1_ENST00000402219.txt"),
    "SOS2": ("ENST00000216373", "sos2_ENST00000216373.txt"),
}

OLIGOS_19NT = [
    ("siKRAS#1", "KRAS", "AGAGUGCCUUGACGAUACA"),
    ("siKRAS#2", "KRAS", "CUAUGGUCCUAGUAGGAAA"),
    ("siSOS1#1", "SOS1", "AACAGAAGCUGAUCGCAUA"),
    ("siSOS1#2", "SOS1", "GGCAGAAAUUCGACAAUAU"),
    ("siSOS1#3", "SOS1", "GGAUAUGUUUCAUCAAGAU"),
    ("siSOS2#1", "SOS2", "GGAGUAAGCCAUAAUAUUA"),
    ("siSOS2#2", "SOS2", "ACAAGUCACUAGAAAUUGA"),
    ("siSOS2#3", "SOS2", "GGAAUAUGUCCAACCAGUA"),
    ("siSOS2#4", "SOS2", "UACUCUAGAUCGAAUGUUA"),
    ("shSOS", "SOS1", "GACAGTGTTGTAATGAATT"),
]

DUAL_SHRNA_CHECK = ("shSOS", "SOS2", "GACAGTGTTGTAATGAATT")
PRINTED_SISOS1_4 = "UAGUAGCAGUCUUAGAUA"
CANONICAL_SISOS1_4 = "UAGUAGCAGUCUUAGAAUA"


def _load_seq(filename: str) -> str:
    here = Path(__file__).resolve().parent
    for cand in (here / filename, here / "data" / filename):
        if cand.is_file():
            return cand.read_text(encoding="utf-8").strip().upper()
    raise FileNotFoundError(filename)


def _revcomp(seq: str) -> str:
    return seq.translate(str.maketrans("ACGTU", "TGCAA"))[::-1]


def main() -> None:
    seqs = {gene: _load_seq(fname) for gene, (_, fname) in TRANSCRIPT_FILES.items()}
    results = []
    exact_19nt_match_count = 0
    for label, gene, raw in OLIGOS_19NT:
        dna = raw.replace("U", "T")
        pos_sense = seqs[gene].find(dna)
        pos_anti = seqs[gene].find(_revcomp(dna))
        matched = (len(dna) == 19) and (pos_sense != -1)
        if matched:
            exact_19nt_match_count += 1
        results.append({
            "oligo": label,
            "gene": gene,
            "transcript": TRANSCRIPT_FILES[gene][0],
            "length_nt": len(dna),
            "sense_pos_0based": pos_sense,
            "antisense_pos_0based": pos_anti,
            "exact_19nt_sense_match": matched,
        })

    dual_gene = DUAL_SHRNA_CHECK[1]
    dual_dna = DUAL_SHRNA_CHECK[2]
    dual_sos2_pos = seqs[dual_gene].find(dual_dna)

    s4_printed_dna = PRINTED_SISOS1_4.replace("U", "T")
    s4_canon_dna = CANONICAL_SISOS1_4.replace("U", "T")
    s4_printed_pos = seqs["SOS1"].find(s4_printed_dna)
    s4_canon_pos = seqs["SOS1"].find(s4_canon_dna)

    out = {
        "declared_methods_run": {
            "exact_19nt_match_count": exact_19nt_match_count,
            "dual_shrna_sos2_exact_match": dual_sos2_pos != -1,
            "dual_shrna_sos2_pos_0based": dual_sos2_pos,
            "sisos1_4_printed_length_nt": len(s4_printed_dna),
            "sisos1_4_printed_exact_pos": s4_printed_pos,
            "sisos1_4_canonical_19nt_pos": s4_canon_pos,
            "sisos1_4_omitted_base": "A (1-nt deletion at position 16 relative to ENST00000402219:1017-1035)",
            "per_oligo": results,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
