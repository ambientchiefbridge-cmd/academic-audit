#!/usr/bin/env python3
"""Deterministic forensic verifier for historical (>10-year-old) law review text overlap and attribution."""
from __future__ import annotations

import re
from typing import Any

from forensics.source_anchor import extract_pdf_pages_text, normalize_pdf_text

WORD_RE = re.compile(r"[a-z0-9']+")
QUOTE_INTRO_RE = re.compile(
    r"(?:\bquoting\b|\bwrote\s*:|\bstated\s*:|\bobserved\s*:|\bin\s+the\s+words\s+of\b|\bas\s+[A-Z][A-Za-z.' -]{1,40}\s+(?:wrote|noted|observed|argued|stated|explained))",
    re.IGNORECASE,
)
PRIMARY_LAW_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\b\d+\s+U\.S\.C\.?\s*(?:§|sec\.|section)?", re.IGNORECASE),
    re.compile(r"\bRestatement\s+\((?:First|Second|Third)\)", re.IGNORECASE),
    re.compile(r"\bU\.S\.\s+Const\.?\s+(?:art\.|amend\.)", re.IGNORECASE),
    re.compile(r"\bFed\.\s+R\.\s+(?:Civ|Crim|Evid|App)\.\s+P\.", re.IGNORECASE),
    re.compile(r"\b\d+\s+U\.S\.\s+\d+\b"),
)


def _words(text: str) -> list[str]:
    return WORD_RE.findall(normalize_pdf_text(text).lower())


def _max_contiguous_word_run(seq_a: list[str], seq_b: list[str]) -> int:
    if not seq_a or not seq_b:
        return 0
    prev = [0] * (len(seq_b) + 1)
    best = 0
    for wa in seq_a:
        curr = [0] * (len(seq_b) + 1)
        for j, wb in enumerate(seq_b, start=1):
            if wa == wb:
                v = prev[j - 1] + 1
                curr[j] = v
                if v > best:
                    best = v
        prev = curr
    return best


def _lcs_word_length(seq_a: list[str], seq_b: list[str]) -> int:
    if not seq_a or not seq_b:
        return 0
    # Bound sequence length for deterministic fast execution on long passages
    a = seq_a[:400]
    b = seq_b[:400]
    prev = [0] * (len(b) + 1)
    for wa in a:
        curr = [0] * (len(b) + 1)
        for j, wb in enumerate(b, start=1):
            if wa == wb:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = prev[j] if prev[j] >= curr[j - 1] else curr[j - 1]
        prev = curr
    return prev[-1]


def _ngram_containment(target_words: list[str], prior_words: list[str], n: int = 5) -> float:
    if len(target_words) < n or len(prior_words) < n:
        return 0.0
    prior_grams = {tuple(prior_words[i : i + n]) for i in range(len(prior_words) - n + 1)}
    target_grams = [tuple(target_words[i : i + n]) for i in range(len(target_words) - n + 1)]
    hits = sum(1 for g in target_grams if g in prior_grams)
    return round(hits / len(target_grams), 4)


def _dehyphen(text: str) -> str:
    return re.sub(r"([A-Za-z])-\s+([a-z])", r"\1\2", normalize_pdf_text(text))


def _check_quote_context(haystack: str, passage: str) -> bool:
    norm_h = _dehyphen(haystack)
    norm_p = _dehyphen(passage)
    idx = norm_h.find(norm_p)
    if idx < 0:
        return False
    pre = norm_h[max(0, idx - 160) : idx]
    post = norm_h[idx + len(norm_p) : idx + len(norm_p) + 160]
    if norm_p.startswith('"') and norm_p.endswith('"'):
        return True
    # Check whether passage sits inside an enclosing quotation pair in immediate context
    pre_tail = pre[-40:]
    post_head = post[:40]
    if ('"' in pre_tail and '"' in post_head) and (pre_tail.count('"') % 2 == 1):
        return True
    if QUOTE_INTRO_RE.search(pre[-120:]):
        return True
    return False


def _looks_like_blockquote_intro(haystack: str, passage: str) -> bool:
    """Detect Bluebook Rule 5.1 indented block-quote framing (preceding colon or quote-intro verb)."""
    norm_h = _dehyphen(haystack)
    norm_p = _dehyphen(passage)
    idx = norm_h.find(norm_p)
    if idx <= 0:
        return False
    pre = norm_h[max(0, idx - 140) : idx].rstrip()
    if pre.endswith(":"):
        return True
    if QUOTE_INTRO_RE.search(pre[-120:]):
        return True
    return False


def _looks_like_primary_authority(passage: str, word_count: int) -> bool:
    hits = sum(1 for pat in PRIMARY_LAW_PATTERNS if pat.search(passage))
    if hits >= 2 and word_count < 85:
        return True
    return False


def _has_attribution(text: str, surnames: list[str], title_anchor: str) -> bool:
    norm = _dehyphen(text)
    for s in surnames:
        clean = str(s or "").strip()
        if len(clean) >= 2 and re.search(rf"\b{re.escape(clean)}\b", norm, re.IGNORECASE):
            return True
    clean_title = _dehyphen(title_anchor)
    if len(clean_title) >= 12 and clean_title.lower() in norm.lower():
        return True
    return False


def verify_law_review_overlap(
    target_passage: str,
    prior_passage: str,
    target_pub_year: int,
    prior_pub_year: int,
    shared_authors: list[str],
    prior_author_surnames: list[str],
    prior_work_title_anchor: str = "",
    target_pdf_bytes: bytes | None = None,
    target_full_text: str = "",
    target_page_start: int | None = None,
    target_page_end: int | None = None,
    max_historical_pub_year: int = 2015,
    min_passage_words: int = 35,
    min_contiguous_words: int = 25,
    check_mode: str = "unattributed_overlap",
    allow_pawn_sacrifice: bool = False,
) -> dict[str, Any]:
    """Deterministically verify unattributed verbatim overlap or proper footnote attribution in >10-year-old law reviews."""
    pages: list[str] = []
    if target_pdf_bytes is not None:
        pages = extract_pdf_pages_text(target_pdf_bytes)
        full_text = " ".join(pages)
    else:
        full_text = normalize_pdf_text(target_full_text)
        pages = [full_text] if full_text else []

    if target_page_start is not None and pages:
        ps = max(1, int(target_page_start))
        pe = min(len(pages), int(target_page_end if target_page_end is not None else ps))
        passage_window = " ".join(pages[ps - 1 : pe])
        # Local footnote window covers page_start-1 through page_end+1 (law review footnotes often spill 1 page)
        fn_lo = max(0, ps - 2)
        fn_hi = min(len(pages), pe + 1)
        local_fn_window = " ".join(pages[fn_lo:fn_hi])
    else:
        passage_window = full_text
        local_fn_window = full_text

    norm_target = _dehyphen(target_passage)
    norm_window = _dehyphen(passage_window)
    passage_anchored = bool(norm_target and (norm_target in norm_window or norm_target in _dehyphen(full_text)))

    t_words = _words(target_passage)
    p_words = _words(prior_passage)
    target_wc = len(t_words)
    prior_wc = len(p_words)
    max_contig = _max_contiguous_word_run(t_words, p_words)
    ngram5 = _ngram_containment(t_words, p_words, n=5)
    lcs_len = _lcs_word_length(t_words, p_words)
    lcs_ratio = round(lcs_len / max(1, min(target_wc, prior_wc)), 4)

    historical_cutoff_ok = int(target_pub_year) <= int(max_historical_pub_year)
    if check_mode == "attribution_control":
        temporal_priority_ok = int(prior_pub_year) <= int(target_pub_year)
    else:
        temporal_priority_ok = int(prior_pub_year) < int(target_pub_year)
    disjoint_authors = len(shared_authors) == 0

    enclosed_in_quotes = _check_quote_context(passage_window, target_passage)
    blockquote_framed = _looks_like_blockquote_intro(passage_window, target_passage)
    primary_authority = _looks_like_primary_authority(target_passage, target_wc)
    cited_local = _has_attribution(local_fn_window, prior_author_surnames, prior_work_title_anchor)
    cited_anywhere = _has_attribution(full_text, prior_author_surnames, prior_work_title_anchor)

    verdict_code = "REPRODUCED_CLEAN"
    if check_mode == "attribution_control":
        if not historical_cutoff_ok:
            raise ValueError(
                f"Target article pub_year={target_pub_year} exceeds >10-year historical cutoff ({max_historical_pub_year})"
            )
        if not passage_anchored:
            raise ValueError("Target passage not found verbatim in target document for attribution_control")
        properly_attributed = cited_local and temporal_priority_ok
        clearly_original = (max_contig < 12) and (ngram5 < 0.15)
        if not (properly_attributed or clearly_original):
            raise ValueError(
                f"attribution_control failed: passage shows overlap (max_contig={max_contig}, ngram5={ngram5}) "
                f"without local footnote attribution (cited_local={cited_local})"
            )
        confirmed = False
    elif check_mode == "pawn_sacrifice_overlap" or (check_mode == "unattributed_overlap" and allow_pawn_sacrifice):
        unattributed_lexical = (
            target_wc >= min_passage_words
            and (max_contig >= min_contiguous_words or (lcs_ratio >= 0.72 and ngram5 >= 0.45))
        )
        pawn_lexical = (
            target_wc >= max(35, min_passage_words)
            and (max_contig >= max(30, min_contiguous_words) or (target_wc >= 40 and lcs_ratio >= 0.80 and ngram5 >= 0.60))
        )
        base_ok = (
            historical_cutoff_ok
            and temporal_priority_ok
            and disjoint_authors
            and passage_anchored
            and (not enclosed_in_quotes)
            and (not blockquote_framed)
            and (not primary_authority)
        )
        if base_ok and (not cited_local) and unattributed_lexical:
            confirmed = True
            verdict_code = "UNATTRIBUTED_VERBATIM_OVERLAP"
        elif base_ok and (cited_local or cited_anywhere) and pawn_lexical:
            confirmed = True
            verdict_code = "UNQUOTED_PAWN_SACRIFICE_OVERLAP"
        else:
            confirmed = False
            verdict_code = "REPRODUCED_CLEAN"
    else:
        lexical_overlap_confirmed = (
            target_wc >= min_passage_words
            and (max_contig >= min_contiguous_words or (lcs_ratio >= 0.72 and ngram5 >= 0.45))
        )
        confirmed = (
            historical_cutoff_ok
            and temporal_priority_ok
            and disjoint_authors
            and passage_anchored
            and lexical_overlap_confirmed
            and (not enclosed_in_quotes)
            and (not primary_authority)
            and (not cited_local)
        )
        verdict_code = "UNATTRIBUTED_VERBATIM_OVERLAP" if confirmed else "REPRODUCED_CLEAN"

    return {
        "check_type": "law_review_overlap",
        "check_mode": check_mode,
        "historical_cutoff_ok": historical_cutoff_ok,
        "max_historical_pub_year": int(max_historical_pub_year),
        "target_pub_year": int(target_pub_year),
        "prior_pub_year": int(prior_pub_year),
        "temporal_priority_ok": temporal_priority_ok,
        "disjoint_authors": disjoint_authors,
        "passage_anchored": passage_anchored,
        "target_word_count": target_wc,
        "prior_word_count": prior_wc,
        "max_contiguous_words": max_contig,
        "ngram5_containment": ngram5,
        "lcs_word_ratio": lcs_ratio,
        "enclosed_in_quotes": enclosed_in_quotes,
        "blockquote_framed": blockquote_framed,
        "looks_like_primary_authority": primary_authority,
        "cited_in_local_footnotes_or_page": cited_local,
        "cited_anywhere_in_document": cited_anywhere,
        "feasible": not confirmed,
        "verdict_code": verdict_code,
    }
