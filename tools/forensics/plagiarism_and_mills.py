#!/usr/bin/env python3
"""Deterministic verifier for disguised synonym-spinbot plagiarism and cross-source lexical alignment."""
from __future__ import annotations

import re
from typing import Any


def _norm(text: str) -> str:
    cleaned = text.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").replace("\u2019", "'")
    return " ".join(cleaned.split()).lower()


def verify_spinbot_plagiarism(
    target_passage: str,
    prior_passage: str,
    target_pub_year: int,
    prior_pub_year: int,
    shared_authors: list[str],
    documented_synonym_pairs: list[list[str]],
    retained_anchor_tokens: list[str],
    first_person_appropriation_tokens: list[str] | None = None,
    min_synonym_pairs: int = 4,
    min_retained_anchors: int = 4,
) -> dict[str, Any]:
    """Deterministically verify parallel synonym-substitution plagiarism against an earlier disjoint-author work."""
    t_norm = _norm(target_passage)
    p_norm = _norm(prior_passage)

    temporal_ok = int(prior_pub_year) <= int(target_pub_year)
    disjoint_authors = len(shared_authors) == 0

    verified_pairs: list[dict[str, str]] = []
    missing_pairs: list[list[str]] = []
    for pair in documented_synonym_pairs:
        if len(pair) != 2:
            continue
        orig, spun = _norm(str(pair[0])), _norm(str(pair[1]))
        if orig and spun and (orig in p_norm) and (spun in t_norm):
            verified_pairs.append({"prior_term": str(pair[0]), "target_spun_term": str(pair[1])})
        else:
            missing_pairs.append(pair)

    verified_anchors: list[str] = []
    missing_anchors: list[str] = []
    for tok in retained_anchor_tokens:
        tn = _norm(str(tok))
        if tn and (tn in p_norm) and (tn in t_norm):
            verified_anchors.append(str(tok))
        else:
            missing_anchors.append(str(tok))

    verified_first_person: list[str] = []
    for fp_tok in first_person_appropriation_tokens or []:
        if _norm(str(fp_tok)) in t_norm:
            verified_first_person.append(str(fp_tok))

    # Measure order preservation of retained anchors across both passages
    prior_positions = [p_norm.find(_norm(a)) for a in verified_anchors]
    target_positions = [t_norm.find(_norm(a)) for a in verified_anchors]
    inversions = 0
    total_pairs = 0
    for i in range(len(verified_anchors)):
        for j in range(i + 1, len(verified_anchors)):
            total_pairs += 1
            if (prior_positions[i] < prior_positions[j]) != (target_positions[i] < target_positions[j]):
                inversions += 1
    order_concordance = round(1.0 - (inversions / total_pairs), 4) if total_pairs > 0 else 1.0

    # Sentence count comparison
    prior_sents = [s for s in re.split(r"[.!?]+", p_norm) if len(s.strip()) > 12]
    target_sents = [s for s in re.split(r"[.!?]+", t_norm) if len(s.strip()) > 12]

    confirmed = (
        temporal_ok
        and disjoint_authors
        and len(verified_pairs) >= min_synonym_pairs
        and len(verified_anchors) >= min_retained_anchors
        and order_concordance >= 0.70
        and len(missing_pairs) == 0
        and len(missing_anchors) == 0
    )

    return {
        "check_type": "spinbot_plagiarism",
        "temporal_priority_ok": temporal_ok,
        "disjoint_authors": disjoint_authors,
        "verified_synonym_pairs_count": len(verified_pairs),
        "verified_synonym_pairs": verified_pairs,
        "missing_synonym_pairs": missing_pairs,
        "verified_anchor_count": len(verified_anchors),
        "verified_anchors": verified_anchors,
        "missing_anchors": missing_anchors,
        "anchor_order_concordance": order_concordance,
        "prior_sentence_count": len(prior_sents),
        "target_sentence_count": len(target_sents),
        "first_person_appropriation_matches": verified_first_person,
        "feasible": not confirmed,
        "verdict_code": "DISGUISED_PLAGIARISM_SPINBOT" if confirmed else "REPRODUCED_CLEAN",
    }
