#!/usr/bin/env python3
"""Deterministic citation-integrity kernel, bibliography retraction screening, and external registry precheck."""
from __future__ import annotations

import json
import re
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

from lxml import etree

USER_AGENT = "academic-audit/1.0 (+https://academicaudit.site/; mailto:academic-audit@users.noreply.github.com)"
DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", re.IGNORECASE)
URL_RE = re.compile(r"https?://\S+", re.IGNORECASE)

RETRACT_CRITIQUE_RE = re.compile(
    r"\b(?:retract(?:ed|ion|ions)?|withdrawn|erratum|corrigendum|fraud(?:ulent)?|"
    r"fabricat(?:ed|ion)|discredited|flawed|expression\s+of\s+concern)\b",
    re.IGNORECASE,
)
SUBSTANTIVE_SUPPORT_RE = re.compile(
    r"\b(?:demonstrat(?:e|ed|es|ing)|show(?:n|ed|s)?|confirm(?:ed|s)?|establish(?:ed|es)?|"
    r"prov(?:e|ed|en|es)|report(?:ed|s)?|found|consistent\s+with|support(?:ed|s|ing)?|"
    r"replicat(?:ed|es|ion)|meta-?analysis|significant(?:ly)?|trial|efficacy|"
    r"p\s*[<=>]\s*0?\.\d+|n\s*=\s*\d+)\b",
    re.IGNORECASE,
)

POSITIVE_SIG_RE = re.compile(
    r"\b(?:statistically\s+significant|significant(?:ly)?\s+(?:improv\w+|reduc\w+|increas\w+|"
    r"lower\w*|higher|benefit|effect|associat\w+|correlat\w+|differ\w+)|"
    r"significant\s+(?:benefit|effect|reduction|increase|improvement|difference)|"
    r"demonstrat(?:ed|es)|proved|confirmed\s+(?:efficacy|benefit|that)|"
    r"effective\s+in|p\s*<\s*0?\.0(?:5|1|05|01))\b",
    re.IGNORECASE,
)
NEGATION_SIG_RE = re.compile(
    r"\b(?:not\s+statistically\s+significant|no\s+statistically\s+significant|"
    r"not\s+significant(?:ly)?|no\s+significant|non-?significant|no\s+difference|"
    r"did\s+not\s+(?:significantly|show|find|differ)|failed\s+to\s+(?:show|demonstrate|reach|find)|"
    r"null\s+(?:result|effect|finding)|p\s*>\s*0?\.05)\b",
    re.IGNORECASE,
)
EXPLICIT_P_EQ_RE = re.compile(r"\bp\s*=\s*(0?\.\d+)", re.IGNORECASE)

HUMAN_CLINICAL_RE = re.compile(
    r"\b(?:patients?|clinical\s+trial|randomized\s+controlled\s+trial|randomised\s+controlled\s+trial|"
    r"human\s+(?:participants?|subjects?|cohort|clinical))\b",
    re.IGNORECASE,
)
PRECLINICAL_NONHUMAN_RE = re.compile(
    r"\b(?:mice|mouse|murine|rats?|rodents?|zebrafish|drosophila|in\s+vitro|cell\s+lines?|"
    r"cultured\s+cells?|animal\s+model)\b",
    re.IGNORECASE,
)


def _clean_doi(raw: str) -> str:
    d = str(raw or "").strip()
    d = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^doi:\s*", "", d, flags=re.IGNORECASE)
    return d.rstrip(".,;:)").lower()


def _norm_ws(text: str) -> str:
    return " ".join(str(text or "").replace("\u2212", "-").split())


def _http_get_json(url: str, timeout: int = 8) -> Any:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def classify_citation_reliance(sentence: str) -> str:
    """Classify an in-text citation sentence as substantive_support, passing_mention, or retraction_or_critique_discussion."""
    cleaned = DOI_RE.sub(" ", URL_RE.sub(" ", _norm_ws(sentence)))
    if RETRACT_CRITIQUE_RE.search(cleaned):
        return "retraction_or_critique_discussion"
    if SUBSTANTIVE_SUPPORT_RE.search(cleaned):
        return "substantive_support"
    return "passing_mention"


def _has_large_explicit_p(text: str, threshold: float = 0.10) -> bool:
    for m in EXPLICIT_P_EQ_RE.finditer(text):
        try:
            val = float(m.group(1))
            if val >= threshold:
                return True
        except ValueError:
            continue
    return False


def _extract_canonical_text(canonical_cited_obj: dict[str, Any]) -> str:
    parts: list[str] = []
    for key in ("title", "abstract_text", "full_text", "text"):
        v = canonical_cited_obj.get(key)
        if isinstance(v, str) and v.strip():
            parts.append(v)
    return _norm_ws(" ".join(parts))


def verify_citation_claim_integrity(
    mode: str = "claim_contradiction",
    target_citation_quote: str = "",
    cited_doi: str = "",
    canonical_cited_obj: dict[str, Any] | None = None,
    cited_verbatim_quote: str = "",
    contradiction_kind: str = "significance_reversal",
    target_claimed_n: int | None = None,
    cited_actual_n: int | None = None,
    target_pub_year: int = 0,
    retraction_notice_year: int | None = None,
    cited_entry_quote: str = "",
    meta_analysis_flip_confirmed: bool = False,
) -> dict[str, Any]:
    """Deterministically verify substantive reliance on a retracted work or a direct citation-to-claim contradiction."""
    canon = canonical_cited_obj or {}
    clean_d = _clean_doi(cited_doi)
    canon_d = _clean_doi(str(canon.get("doi") or ""))
    doi_matched = bool(clean_d and canon_d and clean_d == canon_d)

    norm_target = _norm_ws(target_citation_quote)
    norm_entry = _norm_ws(cited_entry_quote)
    norm_cited_quote = _norm_ws(cited_verbatim_quote)
    mode_norm = str(mode or "claim_contradiction").strip().lower()

    if mode_norm == "retracted_source_substantive_reliance":
        is_retracted = bool(canon.get("is_retracted", False))
        reliance = classify_citation_reliance(norm_target)
        combined = DOI_RE.sub(" ", URL_RE.sub(" ", f"{norm_target} {norm_entry}"))
        retraction_disclosed = bool(RETRACT_CRITIQUE_RE.search(combined))
        retracted_before_target = (
            retraction_notice_year is not None
            and int(retraction_notice_year) > 0
            and int(target_pub_year) > 0
            and int(retraction_notice_year) < int(target_pub_year)
        )
        confirmed = (
            doi_matched
            and is_retracted
            and reliance == "substantive_support"
            and (not retraction_disclosed)
            and (retracted_before_target or bool(meta_analysis_flip_confirmed))
        )
        return {
            "check_type": "citation_claim_integrity",
            "mode": mode_norm,
            "cited_doi": clean_d,
            "canonical_doi": canon_d,
            "doi_matched": doi_matched,
            "canonical_is_retracted": is_retracted,
            "reliance_classification": reliance,
            "retraction_disclosed": retraction_disclosed,
            "target_pub_year": int(target_pub_year),
            "retraction_notice_year": retraction_notice_year,
            "retracted_before_target_pub": retracted_before_target,
            "meta_analysis_flip_confirmed": bool(meta_analysis_flip_confirmed),
            "feasible": not confirmed,
            "verdict_code": "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY" if confirmed else "REPRODUCED_CLEAN",
        }

    if mode_norm != "claim_contradiction":
        raise ValueError(f"Unsupported citation_claim_integrity mode: {mode!r}")

    canon_text = _extract_canonical_text(canon)
    cited_quote_anchored = bool(len(norm_cited_quote) >= 25 and norm_cited_quote.lower() in canon_text.lower())

    kind_norm = str(contradiction_kind or "significance_reversal").strip().lower()
    contradiction_confirmed = False
    details: dict[str, Any] = {}

    if kind_norm == "significance_reversal":
        target_claims_positive = bool(POSITIVE_SIG_RE.search(norm_target)) and not bool(NEGATION_SIG_RE.search(norm_target))
        cited_states_null = bool(NEGATION_SIG_RE.search(norm_cited_quote)) or _has_large_explicit_p(norm_cited_quote, 0.10)
        contradiction_confirmed = doi_matched and cited_quote_anchored and target_claims_positive and cited_states_null
        details = {
            "target_claims_positive_significance": target_claims_positive,
            "cited_states_null_or_nonsignificant": cited_states_null,
        }
    elif kind_norm == "sample_size_inflation":
        t_n = int(target_claimed_n) if target_claimed_n is not None else 0
        c_n = int(cited_actual_n) if cited_actual_n is not None else 0
        t_tok_ok = t_n > 0 and (str(t_n) in norm_target or f"{t_n:,}" in norm_target)
        c_tok_ok = c_n > 0 and (str(c_n) in norm_cited_quote or f"{c_n:,}" in norm_cited_quote)
        ratio = (t_n / c_n) if c_n > 0 else 0.0
        inflated = t_n >= 2 * c_n and abs(t_n - c_n) >= 20
        contradiction_confirmed = doi_matched and cited_quote_anchored and t_tok_ok and c_tok_ok and inflated
        details = {
            "target_claimed_n": t_n,
            "cited_actual_n": c_n,
            "target_n_anchored": t_tok_ok,
            "cited_n_anchored": c_tok_ok,
            "inflation_ratio": round(ratio, 3),
        }
    elif kind_norm == "human_clinical_misattribution":
        target_human = bool(HUMAN_CLINICAL_RE.search(norm_target))
        cited_nonhuman = bool(PRECLINICAL_NONHUMAN_RE.search(norm_cited_quote))
        canon_has_human = bool(HUMAN_CLINICAL_RE.search(canon_text))
        contradiction_confirmed = doi_matched and cited_quote_anchored and target_human and cited_nonhuman and (not canon_has_human)
        details = {
            "target_claims_human_clinical": target_human,
            "cited_quote_states_preclinical_nonhuman": cited_nonhuman,
            "canonical_text_mentions_human_clinical": canon_has_human,
        }
    else:
        raise ValueError(f"Unsupported contradiction_kind: {contradiction_kind!r}")

    return {
        "check_type": "citation_claim_integrity",
        "mode": mode_norm,
        "contradiction_kind": kind_norm,
        "cited_doi": clean_d,
        "canonical_doi": canon_d,
        "doi_matched": doi_matched,
        "cited_quote_anchored": cited_quote_anchored,
        "details": details,
        "feasible": not contradiction_confirmed,
        "verdict_code": "CITATION_CLAIM_CONTRADICTION" if contradiction_confirmed else "REPRODUCED_CLEAN",
    }


def _extract_jats_ref_contexts(jats_xml_bytes: bytes, target_dois: set[str]) -> dict[str, list[dict[str, str]]]:
    """Map cited DOIs to their JATS <ref id> and in-text <xref ref-type='bibr'> sentences."""
    out: dict[str, list[dict[str, str]]] = {}
    if not jats_xml_bytes or not target_dois:
        return out
    try:
        root = etree.fromstring(jats_xml_bytes, parser=etree.XMLParser(recover=True))
    except Exception:
        return out

    rid_to_doi: dict[str, str] = {}
    for ref_el in root.xpath(".//ref[@id]"):
        rid = str(ref_el.get("id") or "").strip()
        if not rid:
            continue
        ref_txt = _norm_ws(" ".join(ref_el.itertext()))
        for pub in ref_el.xpath(".//pub-id[@pub-id-type='doi']"):
            d = _clean_doi("".join(pub.itertext()))
            if d in target_dois:
                rid_to_doi[rid] = d
                break
        if rid not in rid_to_doi:
            for m in DOI_RE.finditer(ref_txt):
                d = _clean_doi(m.group(0))
                if d in target_dois:
                    rid_to_doi[rid] = d
                    break

    if not rid_to_doi:
        return out

    for p_el in root.xpath(".//body//p"):
        matched_rids = [
            str(x.get("rid") or "").strip()
            for x in p_el.xpath(".//xref[@ref-type='bibr']")
            if str(x.get("rid") or "").strip() in rid_to_doi
        ]
        if not matched_rids:
            continue
        p_text = _norm_ws(" ".join(p_el.itertext()))
        for rid in dict.fromkeys(matched_rids):
            d = rid_to_doi[rid]
            out.setdefault(d, [])
            if len(out[d]) < 5:
                out[d].append(
                    {
                        "ref_id": rid,
                        "reliance": classify_citation_reliance(p_text),
                        "excerpt": p_text[:360],
                    }
                )
    return out


def screen_reference_retractions(
    ref_dois: list[str],
    jats_xml_bytes: bytes | None = None,
    timeout: int = 10,
) -> dict[str, Any]:
    """Batch-check up to 50 cited DOIs against OpenAlex for retraction status and extract JATS citation context."""
    cleaned: list[str] = []
    seen: set[str] = set()
    for raw in ref_dois or []:
        d = _clean_doi(raw)
        if d and d not in seen:
            seen.add(d)
            cleaned.append(d)
        if len(cleaned) >= 50:
            break

    if not cleaned:
        return {"references_checked": 0, "retracted_references": []}

    doi_filter = "|".join(f"https://doi.org/{d}" for d in cleaned)
    qs = urllib.parse.urlencode(
        {
            "filter": f"doi:{doi_filter}",
            "per-page": "50",
            "select": "id,doi,title,publication_year,is_retracted",
        }
    )
    url = f"https://api.openalex.org/works?{qs}"
    try:
        payload = _http_get_json(url, timeout=timeout)
    except Exception as exc:
        return {"references_checked": 0, "retracted_references": [], "error": str(exc)}

    retracted_items: list[dict[str, Any]] = []
    retracted_dois: set[str] = set()
    for row in payload.get("results") or []:
        if not isinstance(row, dict) or not row.get("is_retracted"):
            continue
        d = _clean_doi(str(row.get("doi") or ""))
        if not d:
            continue
        retracted_dois.add(d)
        retracted_items.append(
            {
                "doi": d,
                "openalex_id": str(row.get("id") or "").rsplit("/", 1)[-1],
                "title": str(row.get("title") or ""),
                "publication_year": row.get("publication_year"),
                "is_retracted": True,
            }
        )

    if retracted_dois and jats_xml_bytes:
        ctx_map = _extract_jats_ref_contexts(jats_xml_bytes, retracted_dois)
        for item in retracted_items:
            ctxs = ctx_map.get(item["doi"]) or []
            item["in_text_contexts"] = ctxs
            item["substantive_support_count"] = sum(1 for c in ctxs if c.get("reliance") == "substantive_support")
            item["passing_mention_count"] = sum(1 for c in ctxs if c.get("reliance") == "passing_mention")

    return {
        "references_checked": len(cleaned),
        "retracted_references": retracted_items,
    }


def query_external_check_registries(
    target_doi: str = "",
    target_pmid: str = "",
    ref_dois: list[str] | None = None,
    timeout: int = 6,
) -> dict[str, Any]:
    """Query Evidence Guide public check endpoints and Crossref notices for prior external flags."""
    clean_t_doi = _clean_doi(target_doi)
    clean_t_pmid = re.sub(r"\D+", "", str(target_pmid or "")).lstrip("0")
    out: dict[str, Any] = {
        "target_doi": clean_t_doi,
        "target_pmid": clean_t_pmid,
        "evidence_guide_target_checks": [],
        "evidence_guide_ref_flagged_count": 0,
        "evidence_guide_ref_flagged_dois": [],
        "crossref_updates": [],
        "crossref_relations": {},
    }

    # 1. Target lookup on Evidence Guide public Checks API
    eg_base = "https://api.evidence.guide/checks/v1/public"
    eg_queries: list[tuple[str, str]] = []
    if clean_t_doi:
        eg_queries.append(("doi", clean_t_doi))
    elif clean_t_pmid:
        eg_queries.append(("pmid", clean_t_pmid))

    for scheme, val in eg_queries:
        url = f"{eg_base}/identifier-checks?" + urllib.parse.urlencode({"scheme": scheme, "value": val})
        try:
            payload = _http_get_json(url, timeout=timeout)
            for item in payload.get("items") or []:
                if not isinstance(item, dict):
                    continue
                fields = item.get("fields") or {}
                sa = fields.get("source_assertion") or {}
                out["evidence_guide_target_checks"].append(
                    {
                        "publication_id": str(item.get("publication_id") or ""),
                        "source_name": str(sa.get("source_name") or ""),
                        "source_uri": str(sa.get("source_uri") or ""),
                        "assertion_kind": str(sa.get("assertion_kind") or ""),
                    }
                )
        except Exception as exc:
            out["evidence_guide_error"] = str(exc)

    # 2. Batch count on target + up to 48 cited DOIs
    batch_ids: list[str] = []
    seen_ids: set[str] = set()
    for d in [clean_t_doi, *(_clean_doi(x) for x in (ref_dois or []))]:
        if d and d not in seen_ids:
            seen_ids.add(d)
            batch_ids.append(f"doi:{d}")
        if len(batch_ids) >= 50:
            break

    if batch_ids:
        qs = urllib.parse.urlencode([("id", ident) for ident in batch_ids])
        try:
            cnt_payload = _http_get_json(f"{eg_base}/identifier-counts?{qs}", timeout=timeout)
            flagged_refs: list[dict[str, Any]] = []
            for ident, res_entry in zip(batch_ids, cnt_payload.get("results") or []):
                if not isinstance(res_entry, dict):
                    continue
                n = int(res_entry.get("approved_count") or 0)
                if n > 0 and ident != f"doi:{clean_t_doi}":
                    flagged_refs.append({"doi": ident.removeprefix("doi:"), "approved_count": n})
            out["evidence_guide_ref_flagged_count"] = len(flagged_refs)
            out["evidence_guide_ref_flagged_dois"] = flagged_refs[:20]
        except Exception:
            pass

    # 3. Crossref update-to / updated-by / relation metadata for errata & retractions
    if clean_t_doi:
        cr_url = f"https://api.crossref.org/works/{urllib.parse.quote(clean_t_doi, safe='')}"
        try:
            cr_payload = _http_get_json(cr_url, timeout=timeout)
            msg = cr_payload.get("message") or {}
            updates: list[dict[str, Any]] = []
            for field in ("update-to", "updated-by"):
                for upd in msg.get(field) or []:
                    if isinstance(upd, dict):
                        updates.append(
                            {
                                "direction": field,
                                "type": str(upd.get("type") or upd.get("label") or ""),
                                "doi": _clean_doi(str(upd.get("DOI") or "")),
                            }
                        )
            out["crossref_updates"] = updates
            if isinstance(msg.get("relation"), dict):
                out["crossref_relations"] = msg["relation"]
        except Exception as exc:
            out["crossref_error"] = str(exc)

    return out
