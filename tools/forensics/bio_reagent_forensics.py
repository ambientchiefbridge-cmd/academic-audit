#!/usr/bin/env python3
"""Deterministic molecular biology nucleotide reagent, misidentified cell-line, and GEO/SRA verifier."""
from __future__ import annotations

import re
from typing import Any

COMPLEMENT = str.maketrans("ACGTNacgtn", "TGCANtgcan")

# High-impact ICLAC / Cellosaurus canonical misidentified or cross-contaminated cell lines
CANONICAL_MISIDENTIFIED_CELL_LINES: dict[str, dict[str, Any]] = {
    "hep2": {
        "canonical_name": "HEp-2",
        "cellosaurus_id": "CVCL_1906",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["larynx", "laryngeal", "head and neck", "pharyngeal"],
    },
    "kb": {
        "canonical_name": "KB",
        "cellosaurus_id": "CVCL_0372",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["oral", "epidermoid", "nasopharyngeal", "mouth", "head and neck"],
    },
    "l02": {
        "canonical_name": "L-02 (HL-7702)",
        "cellosaurus_id": "CVCL_6926",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["normal liver", "normal human hepatocyte", "hepatocyte", "hepatic", "liver"],
    },
    "hl7702": {
        "canonical_name": "HL-7702 (L-02)",
        "cellosaurus_id": "CVCL_6926",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["normal liver", "normal human hepatocyte", "hepatocyte", "hepatic", "liver"],
    },
    "changliver": {
        "canonical_name": "Chang liver",
        "cellosaurus_id": "CVCL_0238",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["normal liver", "hepatocyte", "hepatic", "liver"],
    },
    "bgc823": {
        "canonical_name": "BGC-823",
        "cellosaurus_id": "CVCL_3360",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["gastric", "stomach"],
    },
    "sgc7901": {
        "canonical_name": "SGC-7901",
        "cellosaurus_id": "CVCL_0520",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["gastric", "stomach"],
    },
    "mgc803": {
        "canonical_name": "MGC-803",
        "cellosaurus_id": "CVCL_5334",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["gastric", "stomach"],
    },
    "bel7402": {
        "canonical_name": "BEL-7402",
        "cellosaurus_id": "CVCL_5492",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["hepatocellular", "liver", "hcc", "hepatic"],
    },
    "smmc7721": {
        "canonical_name": "SMMC-7721",
        "cellosaurus_id": "CVCL_0534",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["hepatocellular", "liver", "hcc", "hepatic"],
    },
    "mdamb435": {
        "canonical_name": "MDA-MB-435",
        "cellosaurus_id": "CVCL_0417",
        "actual_origin": "M14 (melanoma)",
        "wrong_claimed_terms": ["breast", "mammary"],
    },
    "eca109": {
        "canonical_name": "Eca-109",
        "cellosaurus_id": "CVCL_6898",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["esophageal", "oesophageal", "esophagus"],
    },
    "wish": {
        "canonical_name": "WISH",
        "cellosaurus_id": "CVCL_1909",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["amnion", "amniotic", "placenta"],
    },
    "int407": {
        "canonical_name": "Intestine 407",
        "cellosaurus_id": "CVCL_1907",
        "actual_origin": "HeLa (cervical adenocarcinoma)",
        "wrong_claimed_terms": ["intestine", "intestinal", "jejunum", "ileum", "colon"],
    },
    "ecv304": {
        "canonical_name": "ECV304",
        "cellosaurus_id": "CVCL_2029",
        "actual_origin": "T-24 (urinary bladder carcinoma)",
        "wrong_claimed_terms": ["endothelial", "umbilical vein", "huvec"],
    },
}

MISID_DISCLOSURE_RE = re.compile(
    r"\b(?:misidentif\w*|cross-contaminat\w*|hela\s+(?:contaminat\w*|deriv\w*|subline)|iclac|cellosaurus|m14\s+melanoma)\b",
    re.IGNORECASE,
)


def _norm_nt(seq: str) -> str:
    s = re.sub(r"[^ACGTUacgtu]", "", str(seq or "").upper().replace("5'", "").replace("3'", ""))
    return s.replace("U", "T")


def _revcomp(seq: str) -> str:
    return _norm_nt(seq).translate(COMPLEMENT)[::-1]


def _norm_cell_key(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(name or "").lower())


def verify_nucleotide_reagent_mismatch(
    reagent_kind: str = "primer_pair",
    claimed_gene: str = "",
    claimed_species: str = "Homo sapiens",
    forward_seq: str = "",
    reverse_seq: str = "",
    reagent_seq: str = "",
    canonical_target_sequence: str = "",
    canonical_actual_hit_sequence: str = "",
    actual_hit_gene: str = "",
    claimed_amplicon_bp: int | None = None,
    claimed_non_targeting_control: bool = False,
    min_match_nt: int = 18,
) -> dict[str, Any]:
    """Deterministically verify PCR primers, shRNA, siRNA, sgRNA, or non-targeting controls against canonical RefSeq/Ensembl sequence."""
    rk = str(reagent_kind or "primer_pair").strip().lower()
    target_nt = _norm_nt(canonical_target_sequence)
    actual_nt = _norm_nt(canonical_actual_hit_sequence)
    issues: list[dict[str, Any]] = []

    if claimed_non_targeting_control:
        seq = _norm_nt(reagent_seq or forward_seq)
        if len(seq) < int(min_match_nt):
            raise ValueError(f"Nucleotide reagent sequence length {len(seq)} < min_match_nt {min_match_nt}")
        if not actual_nt:
            raise ValueError("claimed_non_targeting_control check requires canonical_actual_hit_sequence")
        rc = _revcomp(seq)
        hit_sense = seq in actual_nt
        hit_antisense = rc in actual_nt
        if hit_sense or hit_antisense:
            issues.append(
                {
                    "kind": "non_targeting_control_hits_real_gene",
                    "sequence_nt": seq,
                    "actual_hit_gene": actual_hit_gene or "canonical_transcript",
                    "strand": "sense" if hit_sense else "antisense",
                }
            )
        confirmed = bool(issues)
        return {
            "check_type": "bio_reagent_forensics",
            "mode": "nucleotide_reagent_mismatch",
            "reagent_kind": rk,
            "claimed_non_targeting_control": True,
            "issues": issues,
            "feasible": not confirmed,
            "verdict_code": "NUCLEOTIDE_REAGENT_MISMATCH" if confirmed else "REPRODUCED_CLEAN",
        }

    if rk == "primer_pair":
        f_nt = _norm_nt(forward_seq)
        r_nt = _norm_nt(reverse_seq)
        if len(f_nt) < 16 or len(r_nt) < 16:
            raise ValueError("primer_pair requires forward_seq and reverse_seq of at least 16 nt each")
        if not target_nt:
            raise ValueError("primer_pair verification requires canonical_target_sequence")

        f_idx = target_nt.find(f_nt)
        r_rc = _revcomp(r_nt)
        r_idx = target_nt.rfind(r_rc) if f_idx != -1 else target_nt.find(r_rc)
        amplicon_bp: int | None = None

        if f_idx == -1 or r_idx == -1:
            detail: dict[str, Any] = {
                "kind": "primer_fails_to_bind_claimed_gene",
                "claimed_gene": claimed_gene,
                "forward_bound": f_idx != -1,
                "reverse_bound": r_idx != -1,
            }
            if actual_nt and (f_nt in actual_nt or r_rc in actual_nt):
                detail["matches_different_gene"] = actual_hit_gene or "canonical_off_target"
            issues.append(detail)
        elif r_idx + len(r_rc) <= f_idx:
            issues.append(
                {
                    "kind": "inverted_primer_orientation",
                    "forward_pos": f_idx,
                    "reverse_pos": r_idx,
                }
            )
        else:
            amplicon_bp = (r_idx + len(r_rc)) - f_idx
            if claimed_amplicon_bp is not None and abs(amplicon_bp - int(claimed_amplicon_bp)) > max(15, int(0.15 * int(claimed_amplicon_bp))):
                issues.append(
                    {
                        "kind": "amplicon_length_contradiction",
                        "claimed_amplicon_bp": int(claimed_amplicon_bp),
                        "actual_amplicon_bp": amplicon_bp,
                    }
                )

        confirmed = bool(issues)
        return {
            "check_type": "bio_reagent_forensics",
            "mode": "nucleotide_reagent_mismatch",
            "reagent_kind": rk,
            "claimed_gene": claimed_gene,
            "claimed_species": claimed_species,
            "actual_amplicon_bp": amplicon_bp,
            "issues": issues,
            "feasible": not confirmed,
            "verdict_code": "NUCLEOTIDE_REAGENT_MISMATCH" if confirmed else "REPRODUCED_CLEAN",
        }

    # Single-strand reagent (siRNA / shRNA / sgRNA / probe)
    seq = _norm_nt(reagent_seq or forward_seq)
    if len(seq) < int(min_match_nt):
        raise ValueError(f"Single reagent sequence length {len(seq)} < min_match_nt {min_match_nt}")
    rc = _revcomp(seq)
    hits_target = bool(target_nt and (seq in target_nt or rc in target_nt))
    hits_actual = bool(actual_nt and (seq in actual_nt or rc in actual_nt))
    if not hits_target:
        issues.append(
            {
                "kind": "reagent_does_not_target_claimed_gene",
                "claimed_gene": claimed_gene,
                "sequence_nt": seq,
                "confirmed_hits_different_gene": actual_hit_gene if hits_actual else "",
            }
        )
    confirmed = bool(issues)
    return {
        "check_type": "bio_reagent_forensics",
        "mode": "nucleotide_reagent_mismatch",
        "reagent_kind": rk,
        "claimed_gene": claimed_gene,
        "hits_claimed_target": hits_target,
        "hits_alternate_gene": hits_actual,
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "NUCLEOTIDE_REAGENT_MISMATCH" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_misidentified_cell_line(
    cell_line_name: str,
    claimed_tissue_or_cancer: str,
    paper_full_text: str = "",
    discloses_misidentification: bool = False,
    cellosaurus_record_obj: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Verify whether a cell line used as a tissue model is a canonical ICLAC/Cellosaurus misidentified line."""
    key = _norm_cell_key(cell_line_name)
    claimed_low = str(claimed_tissue_or_cancer or "").lower()
    disclosed = bool(discloses_misidentification) or bool(paper_full_text and MISID_DISCLOSURE_RE.search(paper_full_text))

    registry_hit = CANONICAL_MISIDENTIFIED_CELL_LINES.get(key)
    actual_origin = ""
    cellosaurus_id = ""
    is_misid = False

    if isinstance(cellosaurus_record_obj, dict) and cellosaurus_record_obj:
        # Optional canonical Cellosaurus JSON record
        comments = str(cellosaurus_record_obj.get("misidentified_note") or cellosaurus_record_obj.get("comments") or "")
        if bool(cellosaurus_record_obj.get("is_problematic")) or "misidentified" in comments.lower() or "contaminated" in comments.lower():
            is_misid = True
            actual_origin = str(cellosaurus_record_obj.get("actual_origin") or comments[:140])
            cellosaurus_id = str(cellosaurus_record_obj.get("accession") or cellosaurus_record_obj.get("cellosaurus_id") or "")
    elif registry_hit is not None:
        cellosaurus_id = registry_hit["cellosaurus_id"]
        actual_origin = registry_hit["actual_origin"]
        if any(term in claimed_low for term in registry_hit["wrong_claimed_terms"]):
            is_misid = True

    confirmed = is_misid and (not disclosed)
    return {
        "check_type": "bio_reagent_forensics",
        "mode": "misidentified_cell_line",
        "cell_line_name": cell_line_name,
        "cellosaurus_id": cellosaurus_id,
        "claimed_tissue_or_cancer": claimed_tissue_or_cancer,
        "canonical_actual_origin": actual_origin,
        "disclosed_in_paper": disclosed,
        "feasible": not confirmed,
        "verdict_code": "MISIDENTIFIED_CELL_LINE_OR_ACCESSION" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_geo_sra_accession_mismatch(
    accession: str,
    canonical_record_obj: dict[str, Any],
    claimed_sample_n: int | None = None,
    claimed_organism: str = "",
    claimed_tissue_or_disease: str = "",
    discloses_subset: bool = False,
) -> dict[str, Any]:
    """Compare paper claims against a SHA-256-pinned canonical NCBI GEO/SRA metadata snapshot."""
    mismatches: list[dict[str, Any]] = []
    actual_n = canonical_record_obj.get("sample_count")
    actual_n = int(actual_n) if isinstance(actual_n, (int, float)) and actual_n > 0 else None
    actual_org = str(canonical_record_obj.get("organism") or "").strip()
    canon_blob = f"{canonical_record_obj.get('title') or ''} {canonical_record_obj.get('summary') or ''}".lower()

    if claimed_sample_n is not None and actual_n is not None and int(claimed_sample_n) > 0:
        cn = int(claimed_sample_n)
        if cn > actual_n or (not discloses_subset and abs(cn - actual_n) / max(cn, actual_n) > 0.20):
            mismatches.append(
                {
                    "kind": "sample_count_mismatch",
                    "claimed_sample_n": cn,
                    "canonical_sample_count": actual_n,
                }
            )

    if claimed_organism and actual_org:
        if claimed_organism.strip().lower() not in actual_org.lower() and actual_org.lower() not in claimed_organism.strip().lower():
            mismatches.append(
                {
                    "kind": "organism_mismatch",
                    "claimed_organism": claimed_organism,
                    "canonical_organism": actual_org,
                }
            )

    if claimed_tissue_or_disease and canon_blob.strip():
        c_toks = {t for t in re.findall(r"[a-z]{4,}", claimed_tissue_or_disease.lower()) if t not in {"cancer", "tumor", "tumour", "cell", "cells", "tissue", "human", "mouse", "study", "analysis"}}
        if c_toks and not any(tok in canon_blob for tok in c_toks):
            mismatches.append(
                {
                    "kind": "tissue_or_disease_mismatch",
                    "claimed_tissue_or_disease": claimed_tissue_or_disease,
                    "canonical_title_excerpt": str(canonical_record_obj.get("title") or "")[:160],
                }
            )

    confirmed = bool(mismatches)
    return {
        "check_type": "bio_reagent_forensics",
        "mode": "geo_sra_accession_mismatch",
        "accession": accession,
        "mismatches": mismatches,
        "feasible": not confirmed,
        "verdict_code": "MISIDENTIFIED_CELL_LINE_OR_ACCESSION" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_bio_reagent_forensics(mode: str, **params: Any) -> dict[str, Any]:
    """Unified dispatcher for bio_reagent_forensics kernel checks."""
    m = str(mode or "").strip().lower()
    if m == "nucleotide_reagent_mismatch":
        return verify_nucleotide_reagent_mismatch(**params)
    if m == "misidentified_cell_line":
        return verify_misidentified_cell_line(**params)
    if m == "geo_sra_accession_mismatch":
        return verify_geo_sra_accession_mismatch(**params)
    raise ValueError(f"Unsupported bio_reagent_forensics mode: {mode!r}")
