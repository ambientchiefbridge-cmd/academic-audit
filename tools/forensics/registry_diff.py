#!/usr/bin/env python3
"""Deterministic ClinicalTrials.gov APIv2 registry vs. published paper alignment verifier."""
from __future__ import annotations

import re
from typing import Any


def _token_set(text: str) -> set[str]:
    stop = {
        "the", "and", "for", "with", "from", "that", "this", "into", "over", "after",
        "before", "change", "mean", "score", "rate", "level", "levels", "measure",
        "primary", "outcome", "endpoint", "participants", "patients", "subjects", "study",
    }
    toks = re.findall(r"[a-z0-9]{3,}", text.lower())
    return {t for t in toks if t not in stop}


def _jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def verify_trial_registry_alignment(
    nct_study_json: dict[str, Any],
    paper_claims: dict[str, Any],
) -> dict[str, Any]:
    """Compare ClinicalTrials.gov APIv2 primary outcomes, timeframes, and planned enrollment against paper claims."""
    proto = nct_study_json.get("protocolSection") or {}
    id_mod = proto.get("identificationModule") or {}
    nct_id = str(id_mod.get("nctId") or paper_claims.get("nct_id") or "")

    outcomes_mod = proto.get("outcomesModule") or {}
    reg_primaries = outcomes_mod.get("primaryOutcomes") or []
    reg_measures = [str(o.get("measure") or "").strip() for o in reg_primaries if o.get("measure")]
    reg_timeframes = [str(o.get("timeFrame") or "").strip() for o in reg_primaries if o.get("timeFrame")]

    design_mod = proto.get("designModule") or {}
    enroll_info = design_mod.get("enrollmentInfo") or {}
    reg_n = enroll_info.get("count")
    reg_n = int(reg_n) if isinstance(reg_n, (int, float)) and reg_n > 0 else None

    pub_outcomes = [str(x).strip() for x in (paper_claims.get("published_primary_outcomes") or []) if str(x).strip()]
    pub_timeframe = str(paper_claims.get("published_timeframe") or "").strip()
    analyzed_n = paper_claims.get("analyzed_n")
    analyzed_n = int(analyzed_n) if isinstance(analyzed_n, (int, float)) and analyzed_n > 0 else None
    disclosed = bool(paper_claims.get("disclosed_in_paper", False))

    divergences: list[dict[str, Any]] = []

    # 1. Primary outcome measure lexical overlap check
    best_overlap = 1.0
    if reg_measures and pub_outcomes:
        reg_sets = [_token_set(m) for m in reg_measures]
        pub_sets = [_token_set(m) for m in pub_outcomes]
        overlaps = [max(_jaccard(ps, rs) for rs in reg_sets) for ps in pub_sets]
        best_overlap = min(overlaps) if overlaps else 1.0
        if best_overlap < 0.25:
            divergences.append(
                {
                    "kind": "primary_outcome_switch",
                    "registered_primary_outcomes": reg_measures,
                    "published_primary_outcomes": pub_outcomes,
                    "min_token_jaccard": round(best_overlap, 4),
                }
            )

    # 2. Timeframe divergence check (if both provided)
    if reg_timeframes and pub_timeframe:
        tf_overlap = max(_jaccard(_token_set(pub_timeframe), _token_set(rt)) for rt in reg_timeframes)
        # Also compare numeric time windows (e.g., "12 weeks" vs "4 weeks")
        reg_nums = {tuple(re.findall(r"\d+", rt)) for rt in reg_timeframes if re.findall(r"\d+", rt)}
        pub_nums = tuple(re.findall(r"\d+", pub_timeframe))
        if tf_overlap < 0.20 and pub_nums and reg_nums and pub_nums not in reg_nums:
            divergences.append(
                {
                    "kind": "timeframe_divergence",
                    "registered_timeframes": reg_timeframes,
                    "published_timeframe": pub_timeframe,
                    "token_jaccard": round(tf_overlap, 4),
                }
            )

    # 3. Enrollment / sample-size drop check (>25% unacknowledged difference)
    enrollment_ratio: float | None = None
    if reg_n and analyzed_n:
        enrollment_ratio = analyzed_n / reg_n
        if abs(1.0 - enrollment_ratio) > 0.25:
            divergences.append(
                {
                    "kind": "enrollment_sample_divergence",
                    "registered_enrollment": reg_n,
                    "published_analyzed_n": analyzed_n,
                    "ratio_analyzed_to_registered": round(enrollment_ratio, 4),
                }
            )

    confirmed_divergence = bool(divergences) and (not disclosed)
    return {
        "check_type": "registry_diff",
        "nct_id": nct_id,
        "registered_primary_outcomes": reg_measures,
        "registered_timeframes": reg_timeframes,
        "registered_enrollment": reg_n,
        "published_primary_outcomes": pub_outcomes,
        "published_timeframe": pub_timeframe,
        "published_analyzed_n": analyzed_n,
        "disclosed_in_paper": disclosed,
        "outcome_token_overlap": round(best_overlap, 4),
        "enrollment_ratio": round(enrollment_ratio, 4) if enrollment_ratio is not None else None,
        "divergences": divergences,
        "feasible": not confirmed_divergence,
        "verdict_code": "REGISTERED_ENDPOINT_DIVERGENCE" if confirmed_divergence else "REPRODUCED_CLEAN",
    }
