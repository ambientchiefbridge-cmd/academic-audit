#!/usr/bin/env python3
"""Deterministic multilingual translation-overlap and historical primary-source quotation forensics."""
from __future__ import annotations

import math
import re
from typing import Any
import unicodedata

YEAR_RE = re.compile(r"\b(?:1[4-9]\d{2}|20[0-2]\d)\b")
NUM_RE = re.compile(r"\b\d{2,}\b")
PROPER_NOUN_RE = re.compile(r"\b[A-Z\u00C0-\u00DE][a-z\u00DF-\u00FF]{3,}\b")
NEGATION_WORDS = {"not", "never", "no", "none", "neither", "nor", "cannot", "without", "refused", "denied"}
STOP_CAPS = {
    "the", "this", "that", "these", "those", "however", "therefore", "moreover", "although", "because",
    "while", "when", "where", "after", "before", "during", "under", "first", "second", "third", "table",
    "figure", "section", "chapter", "note", "page", "pages", "press", "university", "journal", "review",
    "aber", "oder", "und", "der", "die", "das", "eine", "einer", "dans", "pour", "avec", "sans", "mais",
    "como", "para", "sobre", "entre", "desde", "anche", "dopo", "prima", "nella", "dalla",
}


def _strip_accents(s: str) -> str:
    nfkd = unicodedata.normalize("NFKD", str(s or ""))
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def _extract_language_invariant_anchors(text: str) -> list[str]:
    """Extract ordered language-invariant anchors: years, multi-digit numbers, and proper-noun entities."""
    out: list[str] = []
    # Walk tokens in original order preserving sequence
    for m in re.finditer(r"\b(?:1[4-9]\d{2}|20[0-2]\d)\b|\b\d{2,}\b|\b[A-Z\u00C0-\u00DE][a-z\u00DF-\u00FF]{3,}\b", str(text or "")):
        raw = m.group(0)
        norm = _strip_accents(raw).lower()
        if norm in STOP_CAPS:
            continue
        if not out or out[-1] != norm:
            out.append(norm)
    return out


def _lcs_len(a: list[str], b: list[str]) -> int:
    if not a or not b:
        return 0
    m, n = len(a), len(b)
    dp = [0] * (n + 1)
    for i in range(1, m + 1):
        prev = 0
        ai = a[i - 1]
        for j in range(1, n + 1):
            cur = dp[j]
            if ai == b[j - 1]:
                dp[j] = prev + 1
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            prev = cur
    return dp[n]


def verify_cross_language_citation_and_entity_overlap(
    target_passage: str,
    prior_foreign_passage: str,
    target_pub_year: int,
    prior_pub_year: int,
    prior_author_surnames: list[str],
    shared_authors: list[str] | None = None,
    target_full_text: str = "",
    prior_work_title_anchor: str = "",
    explicit_target_sequence: list[str] | None = None,
    explicit_prior_sequence: list[str] | None = None,
    min_lcs: int = 7,
) -> dict[str, Any]:
    """Detect uncredited cross-language translation plagiarism via order-preserving entity, date, and citation alignment."""
    t_seq = [str(x).strip().lower() for x in (explicit_target_sequence or []) if str(x).strip()] or _extract_language_invariant_anchors(target_passage)
    p_seq = [str(x).strip().lower() for x in (explicit_prior_sequence or []) if str(x).strip()] or _extract_language_invariant_anchors(prior_foreign_passage)

    lcs = _lcs_len(t_seq, p_seq)
    perm_p = 1.0 / math.factorial(min(lcs, 15)) if lcs >= 2 else 1.0
    disjoint = not bool([s for s in (shared_authors or []) if str(s).strip()])
    temporal_ok = int(prior_pub_year) > 0 and int(target_pub_year) > int(prior_pub_year)

    full_low = _strip_accents(target_full_text or target_passage).lower()
    cited_prior = False
    for surn in prior_author_surnames or []:
        s_clean = _strip_accents(surn).strip().lower()
        if len(s_clean) >= 3 and re.search(rf"\b{re.escape(s_clean)}\b", full_low):
            cited_prior = True
            break
    if prior_work_title_anchor and _strip_accents(prior_work_title_anchor).strip().lower() in full_low:
        cited_prior = True

    confirmed = temporal_ok and disjoint and (not cited_prior) and (lcs >= int(min_lcs)) and (perm_p < 2e-4)
    return {
        "check_type": "archival_humanities_forensics",
        "mode": "cross_language_citation_and_entity_overlap",
        "target_anchor_count": len(t_seq),
        "prior_anchor_count": len(p_seq),
        "ordered_lcs_length": lcs,
        "order_permutation_p_bound": float(f"{perm_p:.3e}"),
        "temporal_priority_ok": temporal_ok,
        "disjoint_authors": disjoint,
        "prior_work_cited": cited_prior,
        "feasible": not confirmed,
        "verdict_code": "CROSS_LANGUAGE_OVERLAP_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def _norm_quote_tokens(text: str) -> list[str]:
    s = _strip_accents(text).lower()
    s = s.replace("\u2018", "'").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\ufb01", "fi").replace("\ufb02", "fl")
    return re.findall(r"[a-z0-9]+", s)


def verify_primary_source_quote_verification(
    claimed_quote: str,
    canonical_primary_source_text: str,
    claimed_source_year: int | None = None,
    canonical_source_year: int | None = None,
    min_quote_tokens: int = 8,
) -> dict[str, Any]:
    """Verify a claimed historical primary-source quotation and date against canonical digitized archival text."""
    q_toks = _norm_quote_tokens(claimed_quote)
    c_toks = _norm_quote_tokens(canonical_primary_source_text)
    if len(q_toks) < int(min_quote_tokens):
        raise ValueError(f"claimed_quote must contain at least {min_quote_tokens} word tokens")
    if not c_toks:
        raise ValueError("canonical_primary_source_text is empty")

    # Sliding window search for best matching window in canonical text
    w = len(q_toks)
    q_set = set(q_toks)
    best_overlap = 0.0
    best_window: list[str] = []
    win_len = min(len(c_toks), max(w + 4, int(1.3 * w)))
    step = max(1, w // 4)
    for start in range(0, max(1, len(c_toks) - win_len + 1), step):
        cand = c_toks[start : start + win_len]
        ov = len(q_set & set(cand)) / max(1, len(q_set))
        if ov > best_overlap:
            best_overlap = ov
            best_window = cand

    issues: list[dict[str, Any]] = []
    if best_overlap < 0.55:
        issues.append(
            {
                "kind": "fabricated_or_absent_primary_source_quote",
                "best_token_containment": round(best_overlap, 4),
                "quote_token_count": len(q_toks),
            }
        )
    else:
        q_negs = sum(1 for t in q_toks if t in NEGATION_WORDS)
        c_negs = sum(1 for t in best_window if t in NEGATION_WORDS)
        if (q_negs % 2) != (c_negs % 2):
            issues.append(
                {
                    "kind": "negation_altered_primary_source_quote",
                    "claimed_quote_negations": q_negs,
                    "canonical_window_negations": c_negs,
                    "best_token_containment": round(best_overlap, 4),
                }
            )

    if claimed_source_year is not None and canonical_source_year is not None:
        if abs(int(claimed_source_year) - int(canonical_source_year)) >= 1:
            issues.append(
                {
                    "kind": "primary_source_date_mismatch",
                    "claimed_source_year": int(claimed_source_year),
                    "canonical_source_year": int(canonical_source_year),
                }
            )

    confirmed = bool(issues)
    return {
        "check_type": "archival_humanities_forensics",
        "mode": "primary_source_quote_verification",
        "best_token_containment": round(best_overlap, 4),
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "PRIMARY_SOURCE_MISQUOTATION" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_archival_humanities_forensics(mode: str, **params: Any) -> dict[str, Any]:
    """Unified dispatcher for archival_humanities_forensics kernel checks."""
    m = str(mode or "").strip().lower()
    if m == "cross_language_citation_and_entity_overlap":
        return verify_cross_language_citation_and_entity_overlap(**params)
    if m == "primary_source_quote_verification":
        return verify_primary_source_quote_verification(**params)
    raise ValueError(f"Unsupported archival_humanities_forensics mode: {mode!r}")
