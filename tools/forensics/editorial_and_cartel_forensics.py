#!/usr/bin/env python3
"""Deterministic editorial ring detection: JATS peer-review timeline impossibilities and editor/reviewer citation stuffing."""
from __future__ import annotations

from collections import Counter
from datetime import date
import re
from statistics import median
from typing import Any

EMPIRICAL_KINDS = {"empirical", "rct", "clinical_trial", "wet_lab", "original_research"}


def _parse_iso_date(raw: str | None) -> date | None:
    s = str(raw or "").strip()[:10]
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return None
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


def _norm_surname(raw: str) -> str:
    s = " ".join(str(raw or "").replace(".", " ").split()).strip()
    if not s:
        return ""
    if "," in s:
        s = s.split(",", 1)[0].strip()
    toks = re.findall(r"[A-Za-z-]+", s)
    return toks[-1].lower() if toks else ""


def verify_review_timeline_impossibility(
    received_date: str = "",
    revised_date: str = "",
    accepted_date: str = "",
    published_date: str = "",
    article_kind: str = "empirical",
    is_invited_or_editorial: bool = False,
    transferred_manuscript_disclosed: bool = False,
    special_issue_batch_dates: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    """Verify JATS/publisher received-revised-accepted chronology and special-issue batch acceptance anomalies."""
    d_rec = _parse_iso_date(received_date)
    d_rev = _parse_iso_date(revised_date)
    d_acc = _parse_iso_date(accepted_date)
    d_pub = _parse_iso_date(published_date)

    anomalies: list[dict[str, Any]] = []
    turnaround_days: int | None = None

    if d_rec is not None and d_acc is not None:
        turnaround_days = (d_acc - d_rec).days
        if not transferred_manuscript_disclosed and turnaround_days < 0:
            anomalies.append(
                {
                    "kind": "chronology_inversion",
                    "detail": "accepted_date precedes received_date",
                    "received_date": d_rec.isoformat(),
                    "accepted_date": d_acc.isoformat(),
                    "delta_days": turnaround_days,
                }
            )
        elif (
            not is_invited_or_editorial
            and not transferred_manuscript_disclosed
            and str(article_kind or "empirical").strip().lower() in EMPIRICAL_KINDS
            and 0 <= turnaround_days <= 2
        ):
            anomalies.append(
                {
                    "kind": "zero_to_two_day_empirical_acceptance",
                    "article_kind": article_kind,
                    "received_date": d_rec.isoformat(),
                    "accepted_date": d_acc.isoformat(),
                    "delta_days": turnaround_days,
                }
            )

    if not transferred_manuscript_disclosed:
        if d_rec is not None and d_rev is not None and d_rev < d_rec:
            anomalies.append(
                {
                    "kind": "chronology_inversion",
                    "detail": "revised_date precedes received_date",
                    "received_date": d_rec.isoformat(),
                    "revised_date": d_rev.isoformat(),
                }
            )
        if d_rev is not None and d_acc is not None and d_acc < d_rev:
            anomalies.append(
                {
                    "kind": "chronology_inversion",
                    "detail": "accepted_date precedes revised_date",
                    "revised_date": d_rev.isoformat(),
                    "accepted_date": d_acc.isoformat(),
                }
            )

    if special_issue_batch_dates:
        acc_counter: Counter[str] = Counter()
        batch_deltas: list[int] = []
        for item in special_issue_batch_dates:
            b_rec = _parse_iso_date(item.get("received_date"))
            b_acc = _parse_iso_date(item.get("accepted_date"))
            if b_acc is not None:
                acc_counter[b_acc.isoformat()] += 1
            if b_rec is not None and b_acc is not None and b_acc >= b_rec:
                batch_deltas.append((b_acc - b_rec).days)
        if acc_counter:
            top_date, top_count = acc_counter.most_common(1)[0]
            med_delta = float(median(batch_deltas)) if batch_deltas else 999.0
            if top_count >= 8 and med_delta <= 5.0 and not transferred_manuscript_disclosed:
                anomalies.append(
                    {
                        "kind": "special_issue_same_day_batch_stamp",
                        "same_day_accepted_date": top_date,
                        "same_day_article_count": top_count,
                        "median_turnaround_days": round(med_delta, 2),
                    }
                )

    confirmed = bool(anomalies)
    return {
        "check_type": "editorial_and_cartel_forensics",
        "mode": "review_timeline_impossibility",
        "received_date": d_rec.isoformat() if d_rec else None,
        "revised_date": d_rev.isoformat() if d_rev else None,
        "accepted_date": d_acc.isoformat() if d_acc else None,
        "published_date": d_pub.isoformat() if d_pub else None,
        "turnaround_days": turnaround_days,
        "article_kind": article_kind,
        "is_invited_or_editorial": bool(is_invited_or_editorial),
        "transferred_manuscript_disclosed": bool(transferred_manuscript_disclosed),
        "anomalies": anomalies,
        "feasible": not confirmed,
        "verdict_code": "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_editor_or_reviewer_citation_stuffing(
    reference_records: list[dict[str, Any]],
    target_author_surnames: list[str],
    handling_editor_surnames: list[str] | None = None,
    reviewer_surnames: list[str] | None = None,
    cited_target_author_name: str = "",
    min_stuffed_refs: int = 6,
    min_stuffed_fraction: float = 0.25,
    unrelated_domain_verified: bool = False,
) -> dict[str, Any]:
    """Detect disproportionate citation concentration to disjoint handling editors, reviewers, or citation-ring targets."""
    refs = list(reference_records or [])
    if len(refs) < 10:
        return {
            "check_type": "editorial_and_cartel_forensics",
            "mode": "editor_or_reviewer_citation_stuffing",
            "total_references": len(refs),
            "reason": "below_minimum_bibliography_size_10",
            "feasible": True,
            "verdict_code": "REPRODUCED_CLEAN",
        }

    own_sn = {_norm_surname(s) for s in (target_author_surnames or []) if _norm_surname(s)}
    ed_sn = {_norm_surname(s) for s in (handling_editor_surnames or []) if _norm_surname(s)} - own_sn
    rev_sn = {_norm_surname(s) for s in (reviewer_surnames or []) if _norm_surname(s)} - own_sn
    ring_sn: set[str] = set()
    if cited_target_author_name and unrelated_domain_verified:
        rsn = _norm_surname(cited_target_author_name)
        if rsn and rsn not in own_sn:
            ring_sn.add(rsn)

    gatekeeper_sn = ed_sn | rev_sn | ring_sn
    if not gatekeeper_sn:
        return {
            "check_type": "editorial_and_cartel_forensics",
            "mode": "editor_or_reviewer_citation_stuffing",
            "total_references": len(refs),
            "disjoint_target_surnames": [],
            "matched_references": 0,
            "matched_fraction": 0.0,
            "feasible": True,
            "verdict_code": "REPRODUCED_CLEAN",
        }

    matched_refs: list[dict[str, Any]] = []
    for idx, ref in enumerate(refs):
        raw_auths = ref.get("authors") or ref.get("author_surnames") or []
        ref_sn = {_norm_surname(str(a)) for a in raw_auths if _norm_surname(str(a))}
        hit_sn = sorted(ref_sn & gatekeeper_sn)
        if hit_sn:
            matched_refs.append(
                {
                    "ref_index": idx + 1,
                    "ref_id": ref.get("ref_id") or f"ref_{idx + 1}",
                    "matched_surnames": hit_sn,
                    "title": str(ref.get("title") or "")[:140],
                }
            )

    frac = len(matched_refs) / float(len(refs))
    confirmed = len(matched_refs) >= int(min_stuffed_refs) and frac >= float(min_stuffed_fraction)
    return {
        "check_type": "editorial_and_cartel_forensics",
        "mode": "editor_or_reviewer_citation_stuffing",
        "total_references": len(refs),
        "disjoint_target_surnames": sorted(gatekeeper_sn),
        "matched_references_count": len(matched_refs),
        "matched_fraction": round(frac, 4),
        "min_stuffed_refs": int(min_stuffed_refs),
        "min_stuffed_fraction": float(min_stuffed_fraction),
        "matched_references_sample": matched_refs[:12],
        "feasible": not confirmed,
        "verdict_code": "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_editorial_and_cartel_forensics(mode: str, **kwargs: Any) -> dict[str, Any]:
    """Dispatch review-timeline impossibility and editor/reviewer citation-stuffing checks."""
    mode_norm = str(mode or "").strip().lower()
    if mode_norm == "review_timeline_impossibility":
        return verify_review_timeline_impossibility(**kwargs)
    if mode_norm == "editor_or_reviewer_citation_stuffing":
        return verify_editor_or_reviewer_citation_stuffing(**kwargs)
    raise ValueError(f"Unsupported editorial_and_cartel_forensics mode: {mode!r}")
