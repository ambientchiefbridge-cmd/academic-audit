#!/usr/bin/env python3
"""Deterministic verification of claimed NIH/NSF federal grant records and recycled ethics/IRB approval numbers."""
from __future__ import annotations

import re
from typing import Any

ORG_STOPWORDS = {
    "university", "of", "the", "for", "and", "in", "at", "institute", "medical",
    "center", "centre", "school", "medicine", "hospital", "college", "department",
    "research", "health", "sciences", "science", "national", "state", "general",
    "inc", "llc", "corp",
}

HUMAN_POP_RE = re.compile(r"\b(?:human|patients?|participants?|clinical\s+trial|pregnant|adults?|children|adolescents?|outpatients?|inpatients?)\b", re.I)
ANIMAL_POP_RE = re.compile(r"\b(?:mice|mouse|murine|rats?|sprague[- ]dawley|wistar|c57bl|balb/c|zebrafish|rabbits?|porcine|canine|macaque|iacuc|animal\s+care)\b", re.I)


def _norm_surname(raw: str) -> str:
    s = " ".join(str(raw or "").replace(".", " ").split()).strip()
    if not s:
        return ""
    if "," in s:
        s = s.split(",", 1)[0].strip()
    toks = re.findall(r"[A-Za-z-]+", s)
    return toks[-1].lower() if toks else ""


def _org_tokens(orgs: list[str] | str) -> set[str]:
    if isinstance(orgs, str):
        orgs_l = [orgs]
    else:
        orgs_l = list(orgs or [])
    out: set[str] = set()
    for o in orgs_l:
        for tok in re.findall(r"[a-z0-9]{3,}", str(o or "").lower()):
            if tok not in ORG_STOPWORDS:
                out.add(tok)
    return out


def _extract_year(raw: str | int | None) -> int | None:
    if raw is None:
        return None
    m = re.search(r"\b(19\d{2}|20\d{2})\b", str(raw))
    return int(m.group(1)) if m else None


def verify_federal_grant_record(
    grant_id: str,
    canonical_grant_obj: dict[str, Any],
    paper_author_surnames: list[str],
    paper_institutions: list[str] | None = None,
    paper_pub_year: int | None = None,
    agency: str = "nih",
    discloses_subaward_or_collaboration: bool = False,
) -> dict[str, Any]:
    """Cross-check a paper's claimed NIH RePORTER or NSF Award grant against canonical JSON records."""
    gid_clean = re.sub(r"\s+", "", str(grant_id or "").upper())
    if not gid_clean:
        raise ValueError("federal_grant_verification requires non-empty grant_id")
    if not isinstance(canonical_grant_obj, dict):
        raise ValueError("federal_grant_verification requires canonical_grant_obj dict")

    paper_sn = {_norm_surname(s) for s in (paper_author_surnames or []) if _norm_surname(s)}
    if not paper_sn:
        raise ValueError("federal_grant_verification requires non-empty paper_author_surnames")

    agency_norm = str(agency or "nih").strip().lower()
    records: list[dict[str, Any]] = []
    if isinstance(canonical_grant_obj.get("results"), list):
        records = [r for r in canonical_grant_obj["results"] if isinstance(r, dict)]
    elif isinstance((canonical_grant_obj.get("response") or {}).get("award"), list):
        records = [r for r in canonical_grant_obj["response"]["award"] if isinstance(r, dict)]
    elif any(k in canonical_grant_obj for k in ("project_num", "id", "principal_investigators", "piLastName")):
        records = [canonical_grant_obj]

    anomalies: list[dict[str, Any]] = []
    if not records:
        anomalies.append(
            {
                "kind": "grant_id_not_found",
                "agency": agency_norm,
                "grant_id": gid_clean,
                "records_returned": 0,
            }
        )
        return {
            "check_type": "grant_and_ethics_forensics",
            "mode": "federal_grant_verification",
            "agency": agency_norm,
            "grant_id": gid_clean,
            "anomalies": anomalies,
            "feasible": False,
            "verdict_code": "GRANT_OR_ETHICS_RECORD_CONTRADICTION",
        }

    # Aggregate PI surnames, org names, and project dates across returned matching award rows
    pi_surnames: set[str] = set()
    award_orgs: list[str] = []
    start_years: list[int] = []
    end_years: list[int] = []
    matched_titles: list[str] = []

    for rec in records:
        if rec.get("project_title"):
            matched_titles.append(str(rec["project_title"]))
        elif rec.get("title"):
            matched_titles.append(str(rec["title"]))

        for pi in rec.get("principal_investigators") or []:
            if isinstance(pi, dict):
                sn = _norm_surname(str(pi.get("last_name") or pi.get("full_name") or ""))
                if sn:
                    pi_surnames.add(sn)
        if rec.get("piLastName"):
            sn = _norm_surname(str(rec["piLastName"]))
            if sn:
                pi_surnames.add(sn)
        for co in rec.get("coPDPI") or []:
            sn = _norm_surname(str(co))
            if sn:
                pi_surnames.add(sn)
        if rec.get("contact_pi_name"):
            sn = _norm_surname(str(rec["contact_pi_name"]))
            if sn:
                pi_surnames.add(sn)

        org_obj = rec.get("organization")
        if isinstance(org_obj, dict) and org_obj.get("org_name"):
            award_orgs.append(str(org_obj["org_name"]))
        elif rec.get("awardeeName"):
            award_orgs.append(str(rec["awardeeName"]))

        sy = _extract_year(rec.get("project_start_date") or rec.get("startDate") or rec.get("award_notice_date"))
        ey = _extract_year(rec.get("project_end_date") or rec.get("expDate"))
        if sy is not None:
            start_years.append(sy)
        if ey is not None:
            end_years.append(ey)

    shared_pis = sorted(paper_sn & pi_surnames)
    paper_org_toks = _org_tokens(paper_institutions or [])
    award_org_toks = _org_tokens(award_orgs)
    shared_orgs = sorted(paper_org_toks & award_org_toks) if (paper_org_toks and award_org_toks) else []

    if (
        not discloses_subaward_or_collaboration
        and pi_surnames
        and not shared_pis
        and (not paper_org_toks or not award_org_toks or not shared_orgs)
    ):
        anomalies.append(
            {
                "kind": "pi_and_institution_completely_disjoint",
                "paper_surnames": sorted(paper_sn),
                "canonical_pi_surnames": sorted(pi_surnames),
                "paper_org_tokens": sorted(paper_org_toks),
                "canonical_org_tokens": sorted(award_org_toks),
            }
        )

    if paper_pub_year is not None:
        pub_yr = int(paper_pub_year)
        if start_years and min(start_years) >= pub_yr + 2:
            anomalies.append(
                {
                    "kind": "grant_starts_after_publication",
                    "paper_pub_year": pub_yr,
                    "grant_earliest_start_year": min(start_years),
                }
            )
        if end_years and max(end_years) <= pub_yr - 10:
            anomalies.append(
                {
                    "kind": "grant_expired_long_before_study",
                    "paper_pub_year": pub_yr,
                    "grant_latest_end_year": max(end_years),
                }
            )

    confirmed = bool(anomalies)
    return {
        "check_type": "grant_and_ethics_forensics",
        "mode": "federal_grant_verification",
        "agency": agency_norm,
        "grant_id": gid_clean,
        "records_returned": len(records),
        "canonical_pi_surnames": sorted(pi_surnames),
        "shared_pi_surnames": shared_pis,
        "shared_org_tokens": shared_orgs,
        "matched_project_titles": matched_titles[:3],
        "anomalies": anomalies,
        "feasible": not confirmed,
        "verdict_code": "GRANT_OR_ETHICS_RECORD_CONTRADICTION" if confirmed else "REPRODUCED_CLEAN",
    }


def _subject_class(text: str) -> str:
    t = str(text or "")
    has_h = bool(HUMAN_POP_RE.search(t))
    has_a = bool(ANIMAL_POP_RE.search(t))
    if has_h and not has_a:
        return "human"
    if has_a and not has_h:
        return "animal"
    return "unknown"


def verify_recycled_ethics_approval_number(
    approval_id: str,
    paper_a_meta: dict[str, Any],
    paper_b_meta: dict[str, Any],
    discloses_shared_cohort_or_umbrella_irb: bool = False,
) -> dict[str, Any]:
    """Detect recycled IRB / IACUC / ethics protocol numbers across unrelated author groups or incompatible species."""
    clean_id = re.sub(r"[^A-Za-z0-9]", "", str(approval_id or "").upper())
    digit_count = sum(ch.isdigit() for ch in clean_id)
    if len(clean_id) < 5 or digit_count < 2:
        raise ValueError("recycled_ethics_approval_number requires an approval_id with >=5 alphanumeric chars and >=2 digits")

    sn_a = {_norm_surname(x) for x in (paper_a_meta.get("authors") or []) if _norm_surname(x)}
    sn_b = {_norm_surname(x) for x in (paper_b_meta.get("authors") or []) if _norm_surname(x)}
    shared_sn = sorted(sn_a & sn_b)

    org_a = _org_tokens(paper_a_meta.get("institutions") or [])
    org_b = _org_tokens(paper_b_meta.get("institutions") or [])
    shared_orgs = sorted(org_a & org_b)

    class_a = _subject_class(f"{paper_a_meta.get('species_or_population', '')} {paper_a_meta.get('approval_quote', '')}")
    class_b = _subject_class(f"{paper_b_meta.get('species_or_population', '')} {paper_b_meta.get('approval_quote', '')}")

    anomalies: list[dict[str, Any]] = []
    if not discloses_shared_cohort_or_umbrella_irb:
        if sn_a and sn_b and not shared_sn and org_a and org_b and not shared_orgs:
            anomalies.append(
                {
                    "kind": "disjoint_authors_and_institutions",
                    "paper_a_work_id": paper_a_meta.get("work_id"),
                    "paper_b_work_id": paper_b_meta.get("work_id"),
                    "paper_a_surnames": sorted(sn_a),
                    "paper_b_surnames": sorted(sn_b),
                }
            )
        if class_a in ("human", "animal") and class_b in ("human", "animal") and class_a != class_b:
            anomalies.append(
                {
                    "kind": "incompatible_species_or_subject_class",
                    "paper_a_subject_class": class_a,
                    "paper_b_subject_class": class_b,
                }
            )

    confirmed = bool(anomalies)
    return {
        "check_type": "grant_and_ethics_forensics",
        "mode": "recycled_ethics_approval_number",
        "normalized_approval_id": clean_id,
        "shared_author_surnames": shared_sn,
        "shared_org_tokens": shared_orgs,
        "paper_a_subject_class": class_a,
        "paper_b_subject_class": class_b,
        "discloses_shared_cohort_or_umbrella_irb": bool(discloses_shared_cohort_or_umbrella_irb),
        "anomalies": anomalies,
        "feasible": not confirmed,
        "verdict_code": "GRANT_OR_ETHICS_RECORD_CONTRADICTION" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_grant_and_ethics_forensics(mode: str, **kwargs: Any) -> dict[str, Any]:
    """Dispatch federal grant verification and recycled ethics/IRB protocol checks."""
    mode_norm = str(mode or "").strip().lower()
    if mode_norm == "federal_grant_verification":
        return verify_federal_grant_record(**kwargs)
    if mode_norm == "recycled_ethics_approval_number":
        return verify_recycled_ethics_approval_number(**kwargs)
    raise ValueError(f"Unsupported grant_and_ethics_forensics mode: {mode!r}")
