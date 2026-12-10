#!/usr/bin/env python3
"""Paper-mill unedited LLM prompt/refusal residue detection and DOI-less phantom bibliography screening."""
from __future__ import annotations

import re
from typing import Any

LLM_RESIDUE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "llm_revised_prefatory",
        re.compile(
            r"\bcertainly[,!.]?\s+here\s+is\s+(?:a|the|an)\s+"
            r"(?:revised|rewritten|improved|draft|summary|introduction|abstract|section|version|paraphrase)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "llm_rewritten_prefatory",
        re.compile(
            r"\bhere\s+is\s+(?:a|the)\s+(?:revised|rewritten|improved|polished|updated)\s+"
            r"(?:version|paragraph|abstract|section|draft|text)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "llm_as_ai_language_model",
        re.compile(r"\bas\s+an\s+ai\s+language\s+model\b", re.IGNORECASE),
    ),
    (
        "llm_realtime_cutoff",
        re.compile(
            r"\bi\s+(?:don'?t|do\s+not)\s+have\s+access\s+to\s+real[- ]time\s+"
            r"(?:data|information|internet|updates)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "llm_knowledge_cutoff",
        re.compile(r"\bmy\s+knowledge\s+cutoff\s+(?:is|was)\b", re.IGNORECASE),
    ),
    (
        "llm_regenerate_response",
        re.compile(r"\bregenerate\s+response\b", re.IGNORECASE),
    ),
    (
        "llm_refusal_boilerplate",
        re.compile(
            r"\b(?:i\s+cannot\s+fulfill\s+this\s+request|i'?m\s+sorry,?\s+but\s+as\s+an\s+ai)\b",
            re.IGNORECASE,
        ),
    ),
]

LLM_STUDY_TITLE_RE = re.compile(
    r"\b(?:large\s+language\s+model|llms?\b|chatgpt|gpt-3|gpt-4|openai|generative\s+ai|"
    r"prompt\s+engineering|ai[- ]generated|machine[- ]generated|chatbot|jailbreak)\b",
    re.IGNORECASE,
)

PROMPT_QUOTE_CONTEXT_RE = re.compile(
    r"(?:prompt\s*[:=]|chatgpt|gpt-[34]|claude|llm\s+output|chatbot|model\s+response|"
    r"example\s+output|ai\s+reply|generated\s+response|verbatim\s+output)",
    re.IGNORECASE,
)

QUOTED_SPAN_RE = re.compile(r'(["\u201c\u201d\'])([^\n]{4,600}?)\1')

REF_STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "into", "over", "after",
    "before", "study", "analysis", "review", "effect", "effects", "patients",
    "clinical", "using", "based", "among", "between", "under", "role",
}


def _title_tokens(title: str) -> set[str]:
    toks = re.findall(r"[a-z0-9]{3,}", str(title or "").lower())
    return {t for t in toks if t not in REF_STOPWORDS}


def _jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return len(a & b) / float(len(a | b))


def _norm_surname(raw: str) -> str:
    s = " ".join(str(raw or "").replace(".", " ").split()).strip()
    if not s:
        return ""
    if "," in s:
        s = s.split(",", 1)[0].strip()
    else:
        toks = re.findall(r"[A-Za-z-]+", s)
        return toks[-1].lower() if toks else ""
    toks = re.findall(r"[A-Za-z-]+", s)
    return toks[-1].lower() if toks else ""


def _build_quote_mask(text: str) -> list[tuple[int, int]]:
    return [(m.start(), m.end()) for m in QUOTED_SPAN_RE.finditer(text)]


def _in_spans(idx: int, spans: list[tuple[int, int]]) -> bool:
    for s, e in spans:
        if s <= idx < e:
            return True
    return False


def verify_llm_prompt_residue(
    paper_full_text: str,
    paper_title: str = "",
    matched_excerpt: str = "",
    paper_studies_llms_or_prompts: bool = False,
) -> dict[str, Any]:
    """Detect unambiguous unedited LLM assistant prompt/refusal boilerplate outside quotes and LLM-focused studies."""
    text = str(paper_full_text or "").strip()
    if not text:
        raise ValueError("llm_prompt_residue requires non-empty paper_full_text")

    title_and_head = f"{paper_title} {text[:1500]}"
    auto_llm_study = bool(LLM_STUDY_TITLE_RE.search(paper_title or "")) or (
        len(LLM_STUDY_TITLE_RE.findall(text[:1500])) >= 2
    )
    study_guard = bool(paper_studies_llms_or_prompts) or auto_llm_study

    quote_spans = _build_quote_mask(text)
    raw_hits: list[dict[str, Any]] = []
    unquoted_hits: list[dict[str, Any]] = []

    for rule_name, pat in LLM_RESIDUE_PATTERNS:
        for m in pat.finditer(text):
            start, end = m.start(), m.end()
            snippet = " ".join(text[max(0, start - 60) : min(len(text), end + 120)].split())
            ctx_window = text[max(0, start - 140) : min(len(text), end + 140)]
            inside_quote = _in_spans(start, quote_spans) or bool(PROMPT_QUOTE_CONTEXT_RE.search(ctx_window))
            rec = {
                "pattern_id": rule_name,
                "matched_phrase": m.group(0),
                "char_offset": start,
                "inside_quote_or_prompt_context": inside_quote,
                "context_excerpt": snippet[:260],
            }
            raw_hits.append(rec)
            if not inside_quote:
                unquoted_hits.append(rec)

    excerpt_ok = True
    if matched_excerpt.strip():
        low_full = " ".join(text.lower().split())
        low_exc = " ".join(matched_excerpt.lower().split())
        excerpt_ok = low_exc in low_full

    confirmed = (not study_guard) and bool(unquoted_hits) and excerpt_ok
    return {
        "check_type": "llm_and_reference_forensics",
        "mode": "llm_prompt_residue",
        "llm_study_guard_triggered": study_guard,
        "total_pattern_hits": len(raw_hits),
        "unquoted_residue_hits": unquoted_hits,
        "matched_excerpt_verified": excerpt_ok,
        "feasible": not confirmed,
        "verdict_code": "LLM_GENERATION_RESIDUE_ARTIFACT" if confirmed else "REPRODUCED_CLEAN",
    }


def _extract_candidates_from_snapshot(obj: Any) -> list[dict[str, Any]]:
    """Normalize canonical Crossref, OpenAlex, or EuropePMC/PubMed search JSON into candidate items."""
    cands: list[dict[str, Any]] = []
    if isinstance(obj, list):
        for item in obj:
            cands.extend(_extract_candidates_from_snapshot(item))
        return cands
    if not isinstance(obj, dict):
        return cands

    # OpenAlex search payload
    if isinstance(obj.get("results"), list):
        for it in obj["results"]:
            if isinstance(it, dict):
                cands.extend(_extract_candidates_from_snapshot(it))
        return cands
    # Crossref search payload
    msg = obj.get("message")
    if isinstance(msg, dict) and isinstance(msg.get("items"), list):
        for it in msg["items"]:
            if isinstance(it, dict):
                cands.extend(_extract_candidates_from_snapshot(it))
        return cands
    # EuropePMC search payload
    rl = obj.get("resultList")
    if isinstance(rl, dict) and isinstance(rl.get("result"), list):
        for it in rl["result"]:
            if isinstance(it, dict):
                cands.extend(_extract_candidates_from_snapshot(it))
        return cands

    # Single normalized or raw item
    raw_title = obj.get("title") or obj.get("display_name") or ""
    if isinstance(raw_title, list):
        raw_title = raw_title[0] if raw_title else ""
    title = str(raw_title or "").strip()

    surnames: list[str] = []
    if isinstance(obj.get("author_surnames"), list):
        surnames = [_norm_surname(str(x)) for x in obj["author_surnames"] if str(x).strip()]
    elif isinstance(obj.get("authorships"), list):
        for au in obj["authorships"]:
            if isinstance(au, dict):
                dn = str((au.get("author") or {}).get("display_name") or au.get("raw_author_name") or "")
                sn = _norm_surname(dn)
                if sn:
                    surnames.append(sn)
    elif isinstance(obj.get("author"), list):
        for au in obj["author"]:
            if isinstance(au, dict):
                sn = _norm_surname(str(au.get("family") or au.get("name") or ""))
                if sn:
                    surnames.append(sn)
    elif obj.get("authorString"):
        for part in str(obj["authorString"]).split(","):
            toks = re.findall(r"[A-Za-z-]+", part.strip())
            if toks:
                surnames.append(toks[0].lower())

    year: int | None = None
    for yk in ("publication_year", "pubYear", "year"):
        if obj.get(yk) and str(obj[yk]).isdigit():
            year = int(str(obj[yk]))
            break
    if year is None and isinstance(obj.get("issued"), dict):
        dp = ((obj["issued"].get("date-parts") or [[]])[0])
        if dp and isinstance(dp[0], int):
            year = int(dp[0])

    venue = str(
        obj.get("journal")
        or obj.get("journalTitle")
        or ((obj.get("primary_location") or {}).get("source") or {}).get("display_name")
        or ((obj.get("container-title") or [""])[0] if isinstance(obj.get("container-title"), list) else obj.get("container-title") or "")
    ).strip()

    if title or surnames:
        cands.append(
            {
                "title": title,
                "author_surnames": [s for s in surnames if s],
                "year": year,
                "venue": venue,
                "doi": str(obj.get("doi") or obj.get("DOI") or "").strip(),
            }
        )
    return cands


def verify_doiless_phantom_reference(
    cited_entry_quote: str,
    claimed_title: str,
    claimed_author_surnames: list[str],
    claimed_year: int | None = None,
    claimed_journal: str = "",
    canonical_search_results: list[dict[str, Any]] | None = None,
    databases_queried: list[str] | None = None,
    min_title_jaccard: float = 0.55,
) -> dict[str, Any]:
    """Verify whether a DOI-less reference is absent or author-chimera mismatched across canonical search snapshots."""
    if canonical_search_results is None:
        raise ValueError("doiless_phantom_reference requires canonical_search_results snapshot list")

    dbs = [str(d).strip().lower() for d in (databases_queried or []) if str(d).strip()]
    claimed_toks = _title_tokens(claimed_title)
    claimed_sn = {_norm_surname(s) for s in (claimed_author_surnames or []) if _norm_surname(s)}
    if not claimed_toks or not claimed_sn:
        raise ValueError("doiless_phantom_reference requires non-empty claimed_title and claimed_author_surnames")

    candidates: list[dict[str, Any]] = []
    for raw_obj in canonical_search_results:
        candidates.extend(_extract_candidates_from_snapshot(raw_obj))

    best_score = -1.0
    best_cand: dict[str, Any] | None = None
    best_title_j = 0.0
    best_sn_overlap = 0
    chimera_match: dict[str, Any] | None = None
    verified_match: dict[str, Any] | None = None

    for c in candidates:
        ctoks = _title_tokens(c.get("title") or "")
        csn = set(c.get("author_surnames") or [])
        tj = _jaccard(claimed_toks, ctoks)
        ov = len(claimed_sn & csn)
        year_ok = (claimed_year is None) or (c.get("year") is None) or abs(int(c["year"]) - int(claimed_year)) <= 1

        if tj >= float(min_title_jaccard) and ov >= 1:
            verified_match = {
                "title": c.get("title"),
                "title_jaccard": round(tj, 4),
                "shared_surnames": sorted(claimed_sn & csn),
                "year": c.get("year"),
                "doi": c.get("doi"),
            }
            break
        if tj >= 0.25 and ov >= 1 and year_ok and verified_match is None:
            verified_match = {
                "title": c.get("title"),
                "title_jaccard": round(tj, 4),
                "shared_surnames": sorted(claimed_sn & csn),
                "year": c.get("year"),
                "doi": c.get("doi"),
            }

        if tj >= 0.80 and ov == 0 and csn:
            chimera_match = {
                "title": c.get("title"),
                "title_jaccard": round(tj, 4),
                "canonical_author_surnames": sorted(csn),
                "claimed_author_surnames": sorted(claimed_sn),
                "canonical_year": c.get("year"),
                "claimed_year": claimed_year,
            }

        comb = tj + 0.25 * (ov / max(1, len(claimed_sn)))
        if comb > best_score:
            best_score = comb
            best_cand = c
            best_title_j = tj
            best_sn_overlap = ov

    anomalies: list[dict[str, Any]] = []
    if verified_match is None:
        if chimera_match is not None:
            anomalies.append({"kind": "hallucinated_author_venue_chimera", **chimera_match})
        elif len(set(dbs)) >= 2 and (not candidates or best_title_j < 0.35):
            anomalies.append(
                {
                    "kind": "phantom_unindexed_across_canonical_databases",
                    "databases_queried": sorted(set(dbs)),
                    "candidates_evaluated": len(candidates),
                    "best_title_jaccard": round(max(0.0, best_title_j), 4),
                    "best_surname_overlap": best_sn_overlap,
                }
            )

    confirmed = bool(anomalies)
    return {
        "check_type": "llm_and_reference_forensics",
        "mode": "doiless_phantom_reference",
        "databases_queried": sorted(set(dbs)),
        "candidates_evaluated": len(candidates),
        "verified_match": verified_match,
        "best_candidate": best_cand,
        "anomalies": anomalies,
        "feasible": not confirmed,
        "verdict_code": "PHANTOM_OR_MISMATCHED_CITATION" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_llm_and_reference_forensics(mode: str, **kwargs: Any) -> dict[str, Any]:
    """Dispatch unedited LLM prompt residue checks and DOI-less phantom reference verification."""
    mode_norm = str(mode or "").strip().lower()
    if mode_norm == "llm_prompt_residue":
        return verify_llm_prompt_residue(**kwargs)
    if mode_norm == "doiless_phantom_reference":
        return verify_doiless_phantom_reference(**kwargs)
    raise ValueError(f"Unsupported llm_and_reference_forensics mode: {mode!r}")
