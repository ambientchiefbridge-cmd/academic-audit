#!/usr/bin/env python3
"""Deterministic legal-scholarship forensic verifiers: Bluebook footnote laundering, caselaw misquotation, and counsel/recycling checks."""
from __future__ import annotations

import math
import re
from typing import Any

from forensics.law_review_overlap import _dehyphen, _has_attribution, _max_contiguous_word_run
from forensics.source_anchor import REPORTER_SLUG_MAP, normalize_pdf_text

WORD_RE = re.compile(r"[a-z0-9']+")
BLUEBOOK_CASE_RE = re.compile(
    r"(?:([A-Z][A-Za-z0-9.&' -]{1,55}\s+v\.\s+[A-Z][A-Za-z0-9.&' -]{1,55}),\s*)?"
    r"\b(\d{1,4})\s+("
    r"U\.S\.|S\.\s*Ct\.|F\.\s*Supp\.\s*3d|F\.\s*Supp\.\s*2d|F\.\s*Supp\.|F\.\s*R\.\s*D\.|"
    r"F\.3d|F\.2d|F\.|A\.3d|A\.2d|N\.E\.3d|N\.E\.2d|N\.W\.2d|P\.3d|P\.2d|"
    r"S\.E\.2d|So\.\s*2d|S\.W\.3d|S\.W\.2d|Cal\.\s*(?:2d|3d|4th)|N\.Y\.2d|Del\.\s*Ch\."
    r")\s+(\d{1,5})(?:,\s*(\d{1,5}(?:[-–]\d{1,5})?))?"
    r"(?:\s*\(([^()]{0,55}?(\d{4}))\))?",
    re.IGNORECASE,
)
BLUEBOOK_ART_RE = re.compile(
    r"\b(\d{1,3})\s+([A-Z][A-Za-z.&' ]{2,35}\s+L\.\s*(?:Rev|J)\.?)\s+(\d{1,5})"
    r"(?:,\s*(\d{1,5}))?\s*\((\d{4})\)",
)
EXPLANATORY_PAREN_RE = re.compile(
    r"^\s*\(\s*((?:holding|noting|explaining|finding|stating|quoting|concluding|"
    r"observing|arguing|recognizing|rejecting|applying|describing|asserting|emphasizing|"
    r"suggesting|discussing|citing|invalidating|upholding|reversing|affirming|"
    r"requiring|establishing|confirming|reasoning|interpreting|prohibiting|allowing|"
    r"limiting|declining|refusing|ruling|defining|evaluating|adopting|extending|"
    r"distinguishing|overruling|relying)[^()]{8,320})\)",
    re.IGNORECASE,
)
COUNSEL_DISCLOSURE_RE = re.compile(
    r"\b(?:counsel\s+(?:for|of\s+record)|represented\s+(?:the\s+)?(?:petitioner|respondent|plaintiff|defendant|appellant|appellee|amici|amicus|party)|"
    r"on\s+the\s+brief|brief\s+for|amicus\s+curiae|amici\s+curiae|litigat(?:ed|ing)|"
    r"retained\s+(?:as|by)|argued\s+the\s+cause|served\s+as\s+counsel)\b",
    re.IGNORECASE,
)
ON_FILE_RE = re.compile(r"\bon\s+file\s+with\s+(?:the\s+)?author\b", re.IGNORECASE)

POLARITY_SWAPS: tuple[tuple[str, str], ...] = (
    ("constitutional", "unconstitutional"),
    ("valid", "invalid"),
    ("lawful", "unlawful"),
    ("permissible", "impermissible"),
    ("reasonable", "unreasonable"),
    ("consistent", "inconsistent"),
    ("applicable", "inapplicable"),
    ("can", "cannot"),
    ("may", "may not"),
    ("will", "will not"),
    ("does", "does not"),
    ("did", "did not"),
    ("is", "is not"),
    ("are", "are not"),
    ("was", "was not"),
    ("were", "were not"),
    ("must", "must not"),
    ("should", "should not"),
    ("shall", "shall not"),
    ("has", "has not"),
    ("have", "have not"),
)
NEGATION_TOKENS: tuple[str, ...] = ("not", "no", "never", "neither", "cannot")


def _words(text: str) -> list[str]:
    return WORD_RE.findall(normalize_pdf_text(text).lower())


def _token_jaccard(a: str, b: str) -> float:
    sa = {w for w in _words(a) if len(w) >= 3}
    sb = {w for w in _words(b) if len(w) >= 3}
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def _lcs_with_witness(seq_a: list[str], seq_b: list[str]) -> tuple[int, list[str]]:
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


def extract_bluebook_citations(text: str) -> list[dict[str, Any]]:
    """Extract ordered Bluebook case and law-review citations plus trailing explanatory parentheticals."""
    norm = normalize_pdf_text(text)
    raw_hits: list[tuple[int, dict[str, Any]]] = []

    for m in BLUEBOOK_CASE_RE.finditer(norm):
        party_prefix = (m.group(1) or "").strip()
        vol = m.group(2).strip()
        rep_raw = " ".join(m.group(3).strip().split())
        rep_norm = rep_raw.lower()
        slug = REPORTER_SLUG_MAP.get(rep_norm) or REPORTER_SLUG_MAP.get(rep_norm.replace(" ", "")) or rep_norm.replace(".", "").replace(" ", "-")
        first_page = m.group(4).strip()
        pin_page = (m.group(5) or "").strip()
        year = int(m.group(7)) if m.group(7) else None
        tail = norm[m.end() : m.end() + 360]
        pm = EXPLANATORY_PAREN_RE.match(tail)
        paren = pm.group(1).strip() if pm else ""
        raw_hits.append(
            (
                m.start(),
                {
                    "kind": "case",
                    "canonical_key": f"{vol} {slug} {first_page}",
                    "citation": f"{vol} {rep_raw} {first_page}",
                    "volume": vol,
                    "reporter": rep_raw,
                    "reporter_slug": slug,
                    "first_page": first_page,
                    "pin_page": pin_page,
                    "year": year,
                    "party_prefix": party_prefix,
                    "parenthetical": paren,
                },
            )
        )

    for m in BLUEBOOK_ART_RE.finditer(norm):
        vol = m.group(1).strip()
        j_norm = re.sub(r"[^a-z0-9]+", "", m.group(2).lower())
        first_page = m.group(3).strip()
        pin_page = (m.group(4) or "").strip()
        year = int(m.group(5))
        tail = norm[m.end() : m.end() + 360]
        pm = EXPLANATORY_PAREN_RE.match(tail)
        paren = pm.group(1).strip() if pm else ""
        raw_hits.append(
            (
                m.start(),
                {
                    "kind": "article",
                    "canonical_key": f"art:{vol}:{j_norm}:{first_page}",
                    "citation": f"{vol} {m.group(2).strip()} {first_page}",
                    "volume": vol,
                    "reporter": m.group(2).strip(),
                    "reporter_slug": j_norm,
                    "first_page": first_page,
                    "pin_page": pin_page,
                    "year": year,
                    "party_prefix": "",
                    "parenthetical": paren,
                },
            )
        )

    raw_hits.sort(key=lambda x: x[0])
    return [item for _, item in raw_hits]


def count_on_file_with_author(text: str) -> int:
    """Count 'on file with author' footnote mentions strictly as a scope-availability metadata note."""
    return len(ON_FILE_RE.findall(normalize_pdf_text(text)))


def verify_bluebook_footnote_laundering(
    target_passage: str,
    prior_passage: str,
    target_pub_year: int,
    prior_pub_year: int,
    shared_authors: list[str],
    prior_author_surnames: list[str],
    prior_work_title_anchor: str = "",
    target_full_text: str = "",
    local_fn_window: str = "",
    max_historical_pub_year: int = 2015,
    min_lcs: int = 6,
    min_window_ratio: float = 0.70,
    min_parenthetical_lcs: int = 4,
    min_parenthetical_jaccard: float = 0.45,
    documented_shared_errors: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Deterministically verify Bluebook footnote string-cite laundering, copied parentheticals, or shared citation errors."""
    t_norm = _dehyphen(target_passage)
    p_norm = _dehyphen(prior_passage)

    t_cites = extract_bluebook_citations(t_norm)
    p_cites = extract_bluebook_citations(p_norm)

    dedup_t: list[str] = []
    t_parens: dict[str, str] = {}
    for c in t_cites:
        k = c["canonical_key"]
        if k not in t_parens and c["parenthetical"]:
            t_parens[k] = c["parenthetical"]
        if k not in dedup_t:
            dedup_t.append(k)

    dedup_p: list[str] = []
    p_parens: dict[str, str] = {}
    for c in p_cites:
        k = c["canonical_key"]
        if k not in p_parens and c["parenthetical"]:
            p_parens[k] = c["parenthetical"]
        if k not in dedup_p:
            dedup_p.append(k)

    shared_set = set(dedup_t) & set(dedup_p)
    sub_t = [k for k in dedup_t if k in shared_set]
    sub_p = [k for k in dedup_p if k in shared_set]
    lcs_len, lcs_witness = _lcs_with_witness(sub_t, sub_p)

    if lcs_witness:
        idxs = [dedup_t.index(k) for k in lcs_witness]
        span_t = (max(idxs) - min(idxs)) + 1
        window_ratio = lcs_len / max(1, span_t)
    else:
        span_t = 0
        window_ratio = 0.0

    order_perm_p = 1.0 / math.factorial(min(lcs_len, 18)) if lcs_len >= 2 else 1.0

    paren_scores: list[float] = []
    for k in lcs_witness:
        if k in t_parens and k in p_parens:
            paren_scores.append(_token_jaccard(t_parens[k], p_parens[k]))
    mean_paren_jaccard = round(sum(paren_scores) / len(paren_scores), 4) if paren_scores else 0.0

    allowed_err_kinds = {"wrong_pin_page", "wrong_year", "party_typo", "quote_typo"}
    verified_errors: list[dict[str, Any]] = []
    for err in documented_shared_errors or []:
        if not isinstance(err, dict):
            continue
        ek = str(err.get("error_kind") or "").strip().lower()
        err_tok = _dehyphen(str(err.get("erroneous_token") or "")).strip()
        truth_tok = _dehyphen(str(err.get("ground_truth_token") or "")).strip()
        if (
            ek in allowed_err_kinds
            and len(err_tok) >= 3
            and truth_tok
            and err_tok.lower() != truth_tok.lower()
            and err_tok.lower() in t_norm.lower()
            and err_tok.lower() in p_norm.lower()
        ):
            verified_errors.append(
                {
                    "error_kind": ek,
                    "erroneous_token": err_tok,
                    "ground_truth_token": truth_tok,
                    "authority_key": str(err.get("authority_key") or ""),
                }
            )

    historical_ok = int(target_pub_year) <= int(max_historical_pub_year)
    temporal_ok = int(prior_pub_year) > 0 and int(prior_pub_year) < int(target_pub_year)
    disjoint_ok = len(shared_authors or []) == 0
    prior_credited_local = _has_attribution(local_fn_window or target_passage, prior_author_surnames, prior_work_title_anchor)
    prior_credited_anywhere = _has_attribution(target_full_text or target_passage, prior_author_surnames, prior_work_title_anchor)

    seq_trigger = lcs_len >= int(min_lcs) and window_ratio >= float(min_window_ratio)
    paren_trigger = (
        lcs_len >= int(min_parenthetical_lcs)
        and len(paren_scores) >= 2
        and mean_paren_jaccard >= float(min_parenthetical_jaccard)
    )
    error_trigger = len(shared_set) >= 2 and len(verified_errors) >= 1

    confirmed = (
        historical_ok
        and temporal_ok
        and disjoint_ok
        and (not prior_credited_local)
        and (seq_trigger or paren_trigger or error_trigger)
    )

    trigger_reasons: list[str] = []
    if seq_trigger:
        trigger_reasons.append("ordered_string_cite_sequence")
    if paren_trigger:
        trigger_reasons.append("copied_explanatory_parentheticals")
    if error_trigger:
        trigger_reasons.append("shared_citation_error_witness")

    return {
        "check_type": "bluebook_footnote_laundering",
        "historical_cutoff_ok": historical_ok,
        "temporal_priority_ok": temporal_ok,
        "disjoint_authors": disjoint_ok,
        "prior_credited_locally": prior_credited_local,
        "prior_credited_anywhere": prior_credited_anywhere,
        "target_unique_authorities": len(dedup_t),
        "prior_unique_authorities": len(dedup_p),
        "shared_authority_count": len(shared_set),
        "lcs_length": lcs_len,
        "local_window_ratio": round(window_ratio, 4),
        "order_permutation_p_bound": float(f"{order_perm_p:.3e}"),
        "lcs_witness": lcs_witness[:15],
        "paired_parenthetical_count": len(paren_scores),
        "mean_parenthetical_jaccard": mean_paren_jaccard,
        "verified_shared_errors": verified_errors,
        "trigger_reasons": trigger_reasons,
        "feasible": not confirmed,
        "verdict_code": "FOOTNOTE_STRING_LAUNDERING" if confirmed else "REPRODUCED_CLEAN",
    }


def _normalize_quote_for_opinion(text: str) -> str:
    s = normalize_pdf_text(text)
    # Remove single-letter bracketed case edits like "[T]he" -> "The"
    s = re.sub(r"\[([A-Za-z])\]", r"\1", s)
    s = re.sub(r"[^a-z0-9\s]", " ", s.lower())
    return " ".join(s.split())


def _split_ellipsis_segments(quote: str) -> list[str]:
    parts = re.split(r"(?:\[\s*\.\s*\.\s*\.\s*\]|\.\s*\.\s*\.)", quote)
    return [_normalize_quote_for_opinion(p) for p in parts if len(_words(p)) >= 4]


def _find_negation_flip_in_opinion(claimed_norm: str, opinion_norm: str) -> str | None:
    toks = claimed_norm.split()
    if len(toks) < 6:
        return None
    # 1. Single negation token removed or inserted
    for i, tok in enumerate(toks):
        if tok in NEGATION_TOKENS:
            cand = " ".join(toks[:i] + toks[i + 1 :])
            if len(cand.split()) >= 5 and cand in opinion_norm:
                return cand
    for i in range(1, len(toks)):
        for neg in NEGATION_TOKENS:
            cand = " ".join(toks[:i] + [neg] + toks[i:])
            if cand in opinion_norm:
                return cand
    # 2. Polarity / antonym swaps
    for pos, neg in POLARITY_SWAPS:
        if re.search(rf"\b{re.escape(pos)}\b", claimed_norm):
            cand = re.sub(rf"\b{re.escape(pos)}\b", neg, claimed_norm, count=1)
            if cand != claimed_norm and cand in opinion_norm:
                return cand
        if re.search(rf"\b{re.escape(neg)}\b", claimed_norm):
            cand = re.sub(rf"\b{re.escape(neg)}\b", pos, claimed_norm, count=1)
            if cand != claimed_norm and cand in opinion_norm:
                return cand
    return None


def _max_window_token_overlap(query_words: list[str], opinion_words: list[str]) -> float:
    q_set = {w for w in query_words if len(w) >= 3}
    if not q_set or not opinion_words:
        return 0.0
    win = max(len(query_words), 10)
    if len(opinion_words) <= win:
        o_set = {w for w in opinion_words if len(w) >= 3}
        return round(len(q_set & o_set) / len(q_set), 4)
    best = 0.0
    step = max(1, win // 3)
    for start in range(0, len(opinion_words) - win + 1, step):
        o_set = {w for w in opinion_words[start : start + win] if len(w) >= 3}
        ov = len(q_set & o_set) / len(q_set)
        if ov > best:
            best = ov
            if best >= 0.85:
                break
    return round(best, 4)


def verify_legal_authority_misquotation(
    mode: str,
    target_quote: str,
    canonical_case_obj: dict[str, Any],
    cited_volume: str = "",
    cited_first_page: str = "",
    claimed_pin_page: int | None = None,
    claimed_case_quote: str = "",
    target_pub_year: int = 0,
    max_historical_pub_year: int = 2015,
) -> dict[str, Any]:
    """Deterministically verify out-of-bounds reporter pin cites or altered/fabricated judicial opinion quotations."""
    mode_norm = str(mode or "").strip().lower()
    canon = canonical_case_obj or {}
    norm_target = normalize_pdf_text(target_quote)

    historical_ok = (int(target_pub_year) <= int(max_historical_pub_year)) if int(target_pub_year) > 0 else True
    canon_first = str(canon.get("first_page") or "").strip()
    canon_last = str(canon.get("last_page") or "").strip()
    first_page_matched = (not str(cited_first_page or "").strip()) or (str(cited_first_page).strip() == canon_first)

    if mode_norm == "pin_cite_out_of_bounds":
        if claimed_pin_page is None:
            raise ValueError("pin_cite_out_of_bounds requires claimed_pin_page")
        pin_int = int(claimed_pin_page)
        first_int = int(canon_first) if canon_first.isdigit() else 0
        last_int = int(canon_last) if canon_last.isdigit() else 0
        pin_anchored = bool(
            re.search(rf"(?:\b{re.escape(canon_first)}\s*,\s*{pin_int}\b|\bat\s+{pin_int}\b)", norm_target, re.IGNORECASE)
        )
        out_of_bounds = first_int > 0 and last_int >= first_int and (pin_int < first_int or pin_int > last_int)
        confirmed = historical_ok and first_page_matched and pin_anchored and out_of_bounds
        return {
            "check_type": "legal_authority_misquotation",
            "mode": mode_norm,
            "case_name": str(canon.get("name_abbreviation") or canon.get("name") or ""),
            "canonical_page_range": [first_int, last_int],
            "claimed_pin_page": pin_int,
            "pin_anchored_in_quote": pin_anchored,
            "pin_out_of_bounds": out_of_bounds,
            "historical_cutoff_ok": historical_ok,
            "first_page_matched": first_page_matched,
            "feasible": not confirmed,
            "verdict_code": "LEGAL_AUTHORITY_MISQUOTATION" if confirmed else "REPRODUCED_CLEAN",
        }

    if mode_norm != "fabricated_or_negation_altered_quote":
        raise ValueError(f"Unsupported legal_authority_misquotation mode: {mode!r}")

    claimed_clean = normalize_pdf_text(claimed_case_quote).strip('"').strip()
    claimed_words = _words(claimed_clean)
    quote_enclosed = bool(
        len(claimed_words) >= 8
        and (f'"{claimed_clean}"' in norm_target or claimed_clean.lower() in norm_target.lower())
        and ('"' in norm_target)
    )
    opinions_raw = str(canon.get("opinions_text") or "").strip()
    if not opinions_raw and isinstance(canon.get("opinions"), list):
        opinions_raw = "\n\n".join(
            str(op.get("text") or "").strip() for op in canon["opinions"] if isinstance(op, dict) and op.get("text")
        ).strip()
    if not opinions_raw:
        opinions_raw = str(canon.get("full_text") or "").strip()
    opinions_norm = _normalize_quote_for_opinion(opinions_raw)
    segments = _split_ellipsis_segments(claimed_clean)

    # Check if all segments exist in order in canonical opinion text
    all_segments_found = bool(segments)
    pos = 0
    for seg in segments:
        idx = opinions_norm.find(seg, pos)
        if idx < 0:
            all_segments_found = False
            break
        pos = idx + len(seg)

    subkind = "exact_match_in_opinion"
    negation_witness: str | None = None
    max_ov: float | None = None
    confirmed = False

    if quote_enclosed and first_page_matched and historical_ok and opinions_norm and (not all_segments_found):
        claimed_norm = _normalize_quote_for_opinion(claimed_clean)
        negation_witness = _find_negation_flip_in_opinion(claimed_norm, opinions_norm)
        if negation_witness:
            subkind = "negation_or_polarity_reversal"
            confirmed = True
        elif len(claimed_words) >= 10 and "..." not in claimed_clean and ". . ." not in claimed_clean:
            max_ov = _max_window_token_overlap(claimed_words, opinions_norm.split())
            if max_ov < 0.45:
                subkind = "verbatim_quote_absent_from_opinion"
                confirmed = True
            else:
                subkind = "minor_paraphrase_or_edit"

    return {
        "check_type": "legal_authority_misquotation",
        "mode": mode_norm,
        "subkind": subkind,
        "case_name": str(canon.get("name_abbreviation") or canon.get("name") or ""),
        "claimed_word_count": len(claimed_words),
        "quote_enclosed_in_target": quote_enclosed,
        "all_segments_found_in_opinion": all_segments_found,
        "negation_reversal_witness": negation_witness,
        "max_window_token_overlap": max_ov,
        "historical_cutoff_ok": historical_ok,
        "first_page_matched": first_page_matched,
        "feasible": not confirmed,
        "verdict_code": "LEGAL_AUTHORITY_MISQUOTATION" if confirmed else "REPRODUCED_CLEAN",
    }


def _strip_quoted_spans(text: str) -> str:
    return re.sub(r'"[^"]{15,600}"', " ", normalize_pdf_text(text))


def _ngram_word_coverage(target_words: list[str], prior_words: list[str], n: int = 8) -> tuple[int, float]:
    if len(target_words) < n or len(prior_words) < n:
        return 0, 0.0
    prior_grams = {tuple(prior_words[i : i + n]) for i in range(len(prior_words) - n + 1)}
    covered = [False] * len(target_words)
    for i in range(len(target_words) - n + 1):
        if tuple(target_words[i : i + n]) in prior_grams:
            for k in range(i, i + n):
                covered[k] = True
    matched = sum(1 for c in covered if c)
    return matched, round(matched / len(target_words), 4)


def verify_legal_coi_and_recycling(
    mode: str,
    target_pub_year: int,
    max_historical_pub_year: int = 2015,
    author_full_name: str = "",
    author_identifying_anchor: str = "",
    case_discussion_quote: str = "",
    star_footnote_text: str = "",
    target_full_text: str = "",
    canonical_case_obj: dict[str, Any] | None = None,
    prior_full_text: str = "",
    prior_pub_year: int = 0,
    shared_author_surname: str = "",
    prior_title_anchor: str = "",
    prior_venue_or_docket_anchor: str = "",
    min_matched_words: int = 250,
    min_overlap_ratio: float = 0.35,
) -> dict[str, Any]:
    """Deterministically verify undisclosed counsel-of-record COI in a discussed case or undisclosed duplicate publication."""
    mode_norm = str(mode or "").strip().lower()
    historical_ok = int(target_pub_year) <= int(max_historical_pub_year)

    if mode_norm == "undisclosed_case_counsel_coi":
        canon = canonical_case_obj or {}
        dec_date = str(canon.get("decision_date") or "")
        m_yr = re.match(r"^(\d{4})", dec_date)
        dec_year = int(m_yr.group(1)) if m_yr else 0
        predates_ok = dec_year > 0 and dec_year <= int(target_pub_year)

        attorneys_blob = normalize_pdf_text(" ".join(canon.get("attorneys") or []))
        name_clean = normalize_pdf_text(author_full_name).strip()
        anchor_clean = normalize_pdf_text(author_identifying_anchor).strip()
        name_parts = [p for p in re.split(r"\s+", name_clean) if p]
        has_middle_or_anchor = len(name_parts) >= 3 or len(anchor_clean) >= 3

        name_in_attorneys = bool(name_clean and re.search(rf"\b{re.escape(name_clean)}\b", attorneys_blob, re.IGNORECASE))
        anchor_in_attorneys = (not anchor_clean) or bool(re.search(rf"\b{re.escape(anchor_clean)}\b", attorneys_blob, re.IGNORECASE))
        counsel_verified = has_middle_or_anchor and name_in_attorneys and anchor_in_attorneys

        disc_norm = normalize_pdf_text(case_discussion_quote)
        case_short = str(canon.get("name_abbreviation") or canon.get("name") or "")
        case_tokens = [w for w in re.findall(r"[A-Za-z]{4,}", case_short) if w.lower() not in {"corp", "bank", "united", "states", "commissioner", "department", "office"}]
        case_discussed = len(_words(disc_norm)) >= 25 and any(re.search(rf"\b{re.escape(t)}\b", disc_norm, re.IGNORECASE) for t in case_tokens[:4])

        disclosure_search_text = f"{normalize_pdf_text(star_footnote_text)} {disc_norm}"
        disclosed_in_star_or_ctx = bool(COUNSEL_DISCLOSURE_RE.search(disclosure_search_text))
        disclosed_anywhere = bool(COUNSEL_DISCLOSURE_RE.search(normalize_pdf_text(target_full_text))) if target_full_text else disclosed_in_star_or_ctx

        confirmed = (
            historical_ok
            and predates_ok
            and counsel_verified
            and case_discussed
            and (not disclosed_in_star_or_ctx)
        )
        return {
            "check_type": "legal_coi_and_recycling",
            "mode": mode_norm,
            "case_name": case_short,
            "decision_year": dec_year,
            "target_pub_year": int(target_pub_year),
            "representation_predates_article": predates_ok,
            "author_in_canonical_attorneys": name_in_attorneys,
            "identifying_anchor_verified": has_middle_or_anchor and anchor_in_attorneys,
            "case_substantively_discussed": case_discussed,
            "counsel_disclosed_in_star_or_context": disclosed_in_star_or_ctx,
            "counsel_disclosed_anywhere": disclosed_anywhere,
            "historical_cutoff_ok": historical_ok,
            "feasible": not confirmed,
            "verdict_code": "UNDISCLOSED_CASE_COUNSEL_COI" if confirmed else "REPRODUCED_CLEAN",
        }

    if mode_norm == "undisclosed_duplicate_or_brief_recycling":
        temporal_ok = int(prior_pub_year) > 0 and int(prior_pub_year) < int(target_pub_year)
        author_ok = bool(str(shared_author_surname or "").strip())
        t_words = _words(_strip_quoted_spans(target_full_text))
        p_words = _words(_strip_quoted_spans(prior_full_text))
        matched_words, overlap_ratio = _ngram_word_coverage(t_words, p_words, n=8)
        # Bound contiguous scan to first 2,500 words for fast deterministic execution
        max_contig = _max_contiguous_word_run(t_words[:2500], p_words[:2500])

        t_norm_full = normalize_pdf_text(target_full_text).lower()
        title_clean = normalize_pdf_text(prior_title_anchor).strip().lower()
        venue_clean = normalize_pdf_text(prior_venue_or_docket_anchor).strip().lower()
        prior_disclosed = bool(
            (len(title_clean) >= 12 and title_clean in t_norm_full)
            or (len(venue_clean) >= 6 and venue_clean in t_norm_full)
        )
        substantial_copy = matched_words >= int(min_matched_words) and (
            overlap_ratio >= float(min_overlap_ratio) or max_contig >= 120
        )
        confirmed = historical_ok and temporal_ok and author_ok and substantial_copy and (not prior_disclosed)
        return {
            "check_type": "legal_coi_and_recycling",
            "mode": mode_norm,
            "target_pub_year": int(target_pub_year),
            "prior_pub_year": int(prior_pub_year),
            "temporal_priority_ok": temporal_ok,
            "target_unquoted_words": len(t_words),
            "matched_8gram_words": matched_words,
            "overlap_ratio": overlap_ratio,
            "max_contiguous_words": max_contig,
            "prior_work_disclosed": prior_disclosed,
            "historical_cutoff_ok": historical_ok,
            "feasible": not confirmed,
            "verdict_code": "UNDISCLOSED_DUPLICATE_PUBLICATION" if confirmed else "REPRODUCED_CLEAN",
        }

    raise ValueError(f"Unsupported legal_coi_and_recycling mode: {mode!r}")
