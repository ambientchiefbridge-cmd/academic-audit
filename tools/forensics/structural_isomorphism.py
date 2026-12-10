#!/usr/bin/env python3
"""Deterministic citation-sequence isomorphism, table-skeleton hashing, and retracted-citation dependency verifier."""
from __future__ import annotations

import hashlib
import math
import re
from typing import Any

from lxml import etree
import numpy as np

DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+\b")
RETRACT_WORD_RE = re.compile(r"\b(?:retract(?:ed|ion|ing)?|withdrawn\s+article)\b", re.IGNORECASE)


def _norm(text: str) -> str:
    return " ".join(text.replace("\u2019", "'").split())


def _clean_doi(doi: str) -> str:
    d = str(doi or "").strip()
    d = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^doi:\s*", "", d, flags=re.IGNORECASE)
    return d.rstrip(".,;:)").lower()


def _lcs_length(seq_a: list[str], seq_b: list[str]) -> tuple[int, list[str]]:
    """Exact Longest Common Subsequence length and witness sequence."""
    m, n = len(seq_a), len(seq_b)
    if m == 0 or n == 0:
        return 0, []
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        ai = seq_a[i - 1]
        row_i = dp[i]
        row_prev = dp[i - 1]
        for j in range(1, n + 1):
            if ai == seq_b[j - 1]:
                row_i[j] = row_prev[j - 1] + 1
            else:
                row_i[j] = row_prev[j] if row_prev[j] >= row_i[j - 1] else row_i[j - 1]
    # Backtrack
    out: list[str] = []
    i, j = m, n
    while i > 0 and j > 0:
        if seq_a[i - 1] == seq_b[j - 1]:
            out.append(seq_a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    out.reverse()
    return dp[m][n], out


def verify_retracted_citation_dependency(
    cited_entry_quote: str,
    cited_doi: str,
    canonical_retraction_obj: dict[str, Any],
    target_pub_year: int,
    retraction_notice_year: int | None = None,
    citation_context_quote: str = "",
    meta_analysis_flip_confirmed: bool = False,
) -> dict[str, Any]:
    """Verify whether an anchored reference cites an already-retracted work without disclosing retraction status."""
    clean_d = _clean_doi(cited_doi)
    canon_d = _clean_doi(str(canonical_retraction_obj.get("doi") or ""))
    doi_matched = bool(clean_d and canon_d and clean_d == canon_d)
    is_retracted = bool(canonical_retraction_obj.get("is_retracted", False))

    combined_ctx = f"{cited_entry_quote} {citation_context_quote}"
    ctx_no_doi = DOI_RE.sub(" ", re.sub(r"https?://\S+", " ", combined_ctx))
    retraction_disclosed = bool(RETRACT_WORD_RE.search(ctx_no_doi))

    # Temporal check: distinguish retractions predating target publication from post-publication retractions
    retracted_before_target = (
        retraction_notice_year is not None
        and int(retraction_notice_year) > 0
        and int(target_pub_year) > 0
        and int(retraction_notice_year) < int(target_pub_year)
    )
    post_pub_retraction = (
        retraction_notice_year is not None
        and int(target_pub_year) > 0
        and int(retraction_notice_year) >= int(target_pub_year)
    )

    confirmed = (
        doi_matched
        and is_retracted
        and (not retraction_disclosed)
        and (retracted_before_target or bool(meta_analysis_flip_confirmed))
    )

    return {
        "check_type": "structural_isomorphism",
        "mode": "retracted_citation_dependency",
        "cited_doi": clean_d,
        "canonical_doi": canon_d,
        "doi_matched": doi_matched,
        "canonical_is_retracted": is_retracted,
        "cited_title": str(canonical_retraction_obj.get("title") or ""),
        "cited_publication_year": canonical_retraction_obj.get("publication_year"),
        "target_pub_year": int(target_pub_year),
        "retraction_notice_year": retraction_notice_year,
        "retracted_before_target_pub": retracted_before_target,
        "post_pub_retraction_warning": bool(doi_matched and is_retracted and post_pub_retraction),
        "retraction_disclosed_in_quote_or_context": retraction_disclosed,
        "meta_analysis_flip_confirmed": bool(meta_analysis_flip_confirmed),
        "feasible": not confirmed,
        "verdict_code": "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_citation_sequence_isomorphism(
    target_cited_sequence: list[str],
    prior_cited_sequence: list[str],
    target_pub_year: int,
    prior_pub_year: int,
    shared_authors: list[str] | None = None,
    prior_work_cited_in_target: bool = False,
    min_lcs: int = 7,
    min_window_ratio: float = 0.70,
) -> dict[str, Any]:
    """Detect ordered citation-sequence isomorphism against an earlier uncited work by disjoint authors."""
    seq_t = [_clean_doi(x) or str(x).strip().lower() for x in target_cited_sequence if str(x).strip()]
    seq_p = [_clean_doi(x) or str(x).strip().lower() for x in prior_cited_sequence if str(x).strip()]
    # Deduplicate consecutive duplicates while preserving first-appearance order
    dedup_t = list(dict.fromkeys(seq_t))
    dedup_p = list(dict.fromkeys(seq_p))

    shared_set = set(dedup_t) & set(dedup_p)
    # Restrict both sequences to their shared citations to evaluate ordering preservation
    sub_t = [x for x in dedup_t if x in shared_set]
    sub_p = [x for x in dedup_p if x in shared_set]
    lcs_len, lcs_witness = _lcs_length(sub_t, sub_p)

    # Also compute dense local window ratio in target sequence spanning the LCS witness
    if lcs_witness:
        idxs = [dedup_t.index(x) for x in lcs_witness]
        span_t = (max(idxs) - min(idxs)) + 1
        window_ratio = lcs_len / max(1, span_t)
    else:
        span_t = 0
        window_ratio = 0.0

    # Order permutation probability bound: 1 / L!
    order_perm_p = 1.0 / math.factorial(min(lcs_len, 18)) if lcs_len >= 2 else 1.0
    temporal_ok = int(prior_pub_year) > 0 and int(target_pub_year) > int(prior_pub_year)
    disjoint_ok = len(shared_authors or []) == 0

    confirmed = (
        temporal_ok
        and disjoint_ok
        and (not prior_work_cited_in_target)
        and lcs_len >= int(min_lcs)
        and window_ratio >= float(min_window_ratio)
        and order_perm_p < 2e-4
    )

    return {
        "check_type": "structural_isomorphism",
        "mode": "citation_sequence_isomorphism",
        "target_pub_year": int(target_pub_year),
        "prior_pub_year": int(prior_pub_year),
        "temporal_priority_verified": temporal_ok,
        "disjoint_authors_verified": disjoint_ok,
        "prior_work_cited_in_target": bool(prior_work_cited_in_target),
        "target_unique_citations": len(dedup_t),
        "prior_unique_citations": len(dedup_p),
        "shared_citations": len(shared_set),
        "lcs_length": lcs_len,
        "target_span_covering_lcs": span_t,
        "local_window_ratio": round(window_ratio, 4),
        "order_permutation_p_bound": float(f"{order_perm_p:.3e}"),
        "lcs_witness": lcs_witness[:15],
        "feasible": not confirmed,
        "verdict_code": "CITATION_SEQUENCE_PARAPHRASE_OVERLAP" if confirmed else "REPRODUCED_CLEAN",
    }


def _norm_stub(s: str) -> str:
    cleaned = re.sub(r"\([^)]*\)", "", s.lower())
    cleaned = re.sub(r"[^a-z0-9]+", " ", cleaned).strip()
    return cleaned


def verify_table_skeleton_clone(
    row_labels_a: list[str],
    row_labels_b: list[str],
    cell_ratios_a: list[float],
    cell_ratios_b: list[float],
    disjoint_authors_verified: bool = True,
    disjoint_cohorts_verified: bool = True,
    min_shared_nonboilerplate_rows: int = 12,
    min_cosine_similarity: float = 0.999,
) -> dict[str, Any]:
    """Detect non-standard table-skeleton + cell-ratio template clones across purportedly disjoint cohorts."""
    boilerplate = {"age", "sex", "gender", "male", "female", "total", "bmi", "education", "income", "race", "ethnicity", "smoking", "married", "single", "other", "mean", "sd", "n"}
    stubs_a = [_norm_stub(x) for x in row_labels_a if _norm_stub(x)]
    stubs_b = [_norm_stub(x) for x in row_labels_b if _norm_stub(x)]
    set_a = {s for s in stubs_a if s not in boilerplate}
    set_b = {s for s in stubs_b if s not in boilerplate}
    shared_nonbp = sorted(set_a & set_b)
    jaccard_nonbp = len(shared_nonbp) / max(1, len(set_a | set_b))

    cos_sim = 0.0
    exact_multi_dec_matches = 0
    if len(cell_ratios_a) == len(cell_ratios_b) and len(cell_ratios_a) >= 5:
        va = np.array([float(x) for x in cell_ratios_a], dtype=float)
        vb = np.array([float(x) for x in cell_ratios_b], dtype=float)
        na, nb = float(np.linalg.norm(va)), float(np.linalg.norm(vb))
        if na > 1e-12 and nb > 1e-12:
            cos_sim = float(np.dot(va, vb) / (na * nb))
        exact_multi_dec_matches = sum(1 for x, y in zip(va, vb) if abs(x - y) <= 1e-4 and abs(x) > 1e-4)

    confirmed = (
        bool(disjoint_authors_verified)
        and bool(disjoint_cohorts_verified)
        and len(shared_nonbp) >= int(min_shared_nonboilerplate_rows)
        and jaccard_nonbp >= 0.75
        and (cos_sim >= float(min_cosine_similarity) or exact_multi_dec_matches >= 5)
    )

    return {
        "check_type": "structural_isomorphism",
        "mode": "table_skeleton_clone",
        "shared_nonboilerplate_row_count": len(shared_nonbp),
        "nonboilerplate_row_jaccard": round(jaccard_nonbp, 4),
        "cell_ratio_cosine_similarity": round(cos_sim, 6),
        "exact_ratio_matches": exact_multi_dec_matches,
        "disjoint_authors_verified": disjoint_authors_verified,
        "disjoint_cohorts_verified": disjoint_cohorts_verified,
        "feasible": not confirmed,
        "verdict_code": "TABLE_SKELETON_TEMPLATE_CLONE" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_structural_isomorphism(mode: str = "retracted_citation_dependency", **params: Any) -> dict[str, Any]:
    """Unified dispatcher for structural_isomorphism kernel checks."""
    m = str(mode or "retracted_citation_dependency").strip().lower()
    if m == "retracted_citation_dependency":
        return verify_retracted_citation_dependency(**params)
    if m == "citation_sequence_isomorphism":
        return verify_citation_sequence_isomorphism(**params)
    if m == "table_skeleton_clone":
        return verify_table_skeleton_clone(**params)
    raise ValueError(f"Unsupported structural_isomorphism mode: {mode!r}")


# ---- JATS Extraction Helpers for Batch Retro-Scanning ----

def extract_jats_reference_dois(xml_bytes: bytes) -> list[dict[str, Any]]:
    """Extract ordered references (ref_id, doi, raw_text) from JATS XML <ref-list>."""
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    refs: list[dict[str, Any]] = []
    for ref in root.xpath(".//ref-list//ref"):
        rid = str(ref.get("id") or "")
        text = _norm(" ".join(ref.itertext()))
        doi = ""
        for pid in ref.xpath(".//pub-id[@pub-id-type='doi']"):
            cand = _clean_doi("".join(pid.itertext()))
            if cand:
                doi = cand
                break
        if not doi:
            m = DOI_RE.search(text)
            if m:
                doi = _clean_doi(m.group(0))
        if doi:
            refs.append({"ref_id": rid, "doi": doi, "text": text[:600]})
    return refs


def extract_jats_in_text_citation_order(xml_bytes: bytes) -> list[str]:
    """Extract ordered sequence of cited DOIs as they appear in JATS XML body <xref ref-type='bibr'> tags."""
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    ref_map = {r["ref_id"]: r["doi"] for r in extract_jats_reference_dois(xml_bytes) if r["ref_id"]}
    ordered: list[str] = []
    for xref in root.xpath(".//body//xref[@ref-type='bibr']"):
        rid = str(xref.get("rid") or "").strip()
        for part in rid.split():
            doi = ref_map.get(part)
            if doi:
                ordered.append(doi)
    return ordered


def extract_jats_table_skeletons(xml_bytes: bytes) -> list[dict[str, Any]]:
    """Extract normalized table row-header skeletons and numeric cell-ratio vectors from JATS XML."""
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    skeletons: list[dict[str, Any]] = []
    for tw in root.xpath(".//table-wrap"):
        tid = str(tw.get("id") or "")
        label = _norm(" ".join(" ".join(x.itertext()) for x in tw.xpath("./label")))
        rows = tw.xpath(".//tbody/tr")
        if len(rows) < 6:
            continue
        row_labels: list[str] = []
        pct_vals: list[float] = []
        for tr in rows:
            cells = [_norm(" ".join(c.itertext())) for c in tr.xpath("./td | ./th")]
            if not cells:
                continue
            stub = _norm_stub(cells[0])
            if stub:
                row_labels.append(stub)
            for cell in cells[1:4]:
                m_pct = re.search(r"\((\d+(?:\.\d+)?)\s*%?\)", cell)
                if m_pct:
                    try:
                        pct_vals.append(float(m_pct.group(1)))
                    except ValueError:
                        pass
        if len(row_labels) >= 6:
            sig = hashlib.sha256("|".join(sorted(set(row_labels))).encode("utf-8")).hexdigest()[:16]
            skeletons.append(
                {
                    "table_id": tid or label,
                    "label": label,
                    "row_count": len(row_labels),
                    "row_labels": row_labels,
                    "skeleton_hash": sig,
                    "cell_ratios": pct_vals[:40],
                }
            )
    return skeletons
