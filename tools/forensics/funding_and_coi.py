#!/usr/bin/env python3
"""Deterministic verifier for undisclosed industry funding and competing-interest contradictions across canonical XML."""
from __future__ import annotations

import re
from typing import Any

from lxml import etree

from forensics.source_anchor import extract_pdf_pages_text, normalize_pdf_text

KNOWN_INDUSTRY_FUNDREF_PARENTS: dict[str, dict[str, Any]] = {
    "10.13039/100019021": {
        "funder_name": "Foundation for a Smoke-Free World",
        "renamed_to": "Global Action to End Smoking",
        "corporate_parent": "Philip Morris International",
        "sector": "tobacco_nicotine",
    },
    "10.13039/100015009": {
        "funder_name": "International Life Sciences Institute",
        "renamed_to": "",
        "corporate_parent": "Food and beverage corporate members",
        "sector": "food_beverage",
    },
}

NO_COI_RE = re.compile(
    r"\b(?:declare(?:s)?\s+no\s+(?:competing|conflict)|no\s+competing\s+(?:financial\s+)?interests|"
    r"no\s+conflicts?\s+of\s+interest|nothing\s+to\s+disclose|"
    r"(?:conflicts?\s+of\s+interest|competing\s+interests?)\s*[:.]?\s*none\s+declared)\b",
    re.IGNORECASE,
)
ORCID_RE = re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[0-9X]\b")


def _norm(text: str) -> str:
    return " ".join(text.replace("\u2019", "'").split())


def _extract_doc_text(raw_bytes: bytes) -> str:
    head = raw_bytes.lstrip()
    if head.startswith(b"%PDF-"):
        return _norm(normalize_pdf_text(" ".join(extract_pdf_pages_text(raw_bytes))))
    if head.startswith(b"{"):
        return _norm(raw_bytes.decode("utf-8", errors="replace"))
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(raw_bytes, parser=parser)
    return _norm(" ".join(root.itertext()))


def _extract_author_orcids(root: etree._Element) -> set[str]:
    found: set[str] = set()
    for cid in root.xpath(".//contrib[@contrib-type='author']//contrib-id"):
        m = ORCID_RE.search("".join(cid.itertext()))
        if m:
            found.add(m.group(0))
    return found


def verify_undisclosed_coi(
    target_xml_bytes: bytes,
    claimed_no_coi_quote: str,
    check_mode: str = "intra_xml_industry_funder_omission",
    expected_fundref_id: str = "",
    industry_parent_terms: list[str] | None = None,
    comparator_xml_bytes: bytes | None = None,
    shared_orcid: str = "",
    comparator_coi_quote: str = "",
    undisclosed_entity_terms: list[str] | None = None,
    shared_author_surname: str = "",
) -> dict[str, Any]:
    """Verify documentary contradiction between a 'no competing interests' or star-footnote disclosure and FundRef or same-author COI records."""
    if check_mode == "pdf_undisclosed_affiliation_or_funder":
        t_text = _extract_doc_text(target_xml_bytes)
        norm_bio = _norm(normalize_pdf_text(claimed_no_coi_quote))
        bio_quote_anchored = bool(norm_bio and norm_bio in t_text)
        entity_terms = [str(t).strip() for t in (undisclosed_entity_terms or industry_parent_terms or []) if str(t).strip()]
        entity_mentions = [t for t in entity_terms if t.lower() in t_text.lower()]
        entity_omitted_in_target = bool(entity_terms) and (len(entity_mentions) == 0)

        comparator_verified = False
        if comparator_xml_bytes is not None and comparator_coi_quote and shared_author_surname:
            c_text = _extract_doc_text(comparator_xml_bytes)
            norm_comp = _norm(normalize_pdf_text(comparator_coi_quote))
            comp_quote_ok = bool(norm_comp and norm_comp in c_text)
            surname_re = re.compile(rf"\b{re.escape(shared_author_surname.strip())}\b", re.IGNORECASE)
            author_in_both = bool(surname_re.search(t_text) and surname_re.search(c_text))
            entity_in_comp = any(t.lower() in c_text.lower() for t in entity_terms)
            comparator_verified = comp_quote_ok and author_in_both and entity_in_comp

        confirmed = bio_quote_anchored and entity_omitted_in_target and comparator_verified
        return {
            "check_type": "funding_coi",
            "check_mode": check_mode,
            "bio_disclosure_quote_anchored": bio_quote_anchored,
            "undisclosed_entity_terms_checked": entity_terms,
            "entity_terms_mentioned_in_target": entity_mentions,
            "entity_omitted_in_target": entity_omitted_in_target,
            "shared_author_surname": shared_author_surname or None,
            "comparator_disclosure_verified": comparator_verified,
            "feasible": not confirmed,
            "verdict_code": "UNDISCLOSED_FUNDING_OR_COI" if confirmed else "REPRODUCED_CLEAN",
        }

    parser = etree.XMLParser(recover=True)
    t_root = etree.fromstring(target_xml_bytes, parser=parser)
    t_text = _norm(" ".join(t_root.itertext()))

    norm_no_coi = _norm(claimed_no_coi_quote)
    no_coi_anchored = (norm_no_coi in t_text) and bool(NO_COI_RE.search(norm_no_coi))

    # Extract JATS <funding-group> metadata
    funding_group_texts = [_norm(" ".join(fg.itertext())) for fg in t_root.xpath(".//funding-group")]
    funding_ids = [_norm("".join(fid.itertext())) for fid in t_root.xpath(".//funding-group//institution-id")]
    funding_blob = " | ".join(funding_group_texts + funding_ids)

    fundref_matched = False
    matched_fundref_meta: dict[str, Any] = {}
    if expected_fundref_id:
        if expected_fundref_id.lower() in funding_blob.lower():
            fundref_matched = True
            matched_fundref_meta = KNOWN_INDUSTRY_FUNDREF_PARENTS.get(expected_fundref_id, {"fundref_id": expected_fundref_id})
    else:
        for fid, meta in KNOWN_INDUSTRY_FUNDREF_PARENTS.items():
            if fid.lower() in funding_blob.lower() or meta["funder_name"].lower() in funding_blob.lower():
                fundref_matched = True
                matched_fundref_meta = {"fundref_id": fid, **meta}
                break

    parent_terms = industry_parent_terms or (
        [matched_fundref_meta["corporate_parent"]] if matched_fundref_meta.get("corporate_parent") else []
    )
    parent_mentions = [term for term in parent_terms if term.lower() in t_text.lower()]
    parent_omitted = bool(parent_terms) and (len(parent_mentions) == 0)

    # Optional cross-paper same-ORCID COI verification
    comparator_verified = False
    target_orcids = _extract_author_orcids(t_root)
    comparator_orcids: set[str] = set()
    if comparator_xml_bytes is not None and shared_orcid and comparator_coi_quote:
        c_root = etree.fromstring(comparator_xml_bytes, parser=parser)
        comparator_orcids = _extract_author_orcids(c_root)
        c_text = _norm(" ".join(c_root.itertext()))
        orcid_in_both = (shared_orcid in target_orcids) and (shared_orcid in comparator_orcids)
        comp_quote_ok = _norm(comparator_coi_quote) in c_text
        comparator_verified = orcid_in_both and comp_quote_ok

    if check_mode == "intra_xml_industry_funder_omission":
        confirmed = no_coi_anchored and fundref_matched and parent_omitted
        if comparator_xml_bytes is not None:
            confirmed = confirmed and comparator_verified
    elif check_mode == "cross_paper_orcid_coi_contradiction":
        confirmed = no_coi_anchored and comparator_verified
    else:
        raise ValueError(f"Unsupported check_mode: {check_mode!r}")

    return {
        "check_type": "funding_coi",
        "check_mode": check_mode,
        "no_coi_quote_anchored": no_coi_anchored,
        "funding_group_found": funding_group_texts,
        "fundref_matched": fundref_matched,
        "matched_funder_meta": matched_fundref_meta,
        "parent_terms_checked": parent_terms,
        "parent_terms_mentioned_in_target": parent_mentions,
        "parent_corporate_source_omitted": parent_omitted,
        "shared_orcid": shared_orcid or None,
        "comparator_orcid_coi_verified": comparator_verified,
        "feasible": not confirmed,
        "verdict_code": "UNDISCLOSED_FUNDING_OR_COI" if confirmed else "REPRODUCED_CLEAN",
    }
