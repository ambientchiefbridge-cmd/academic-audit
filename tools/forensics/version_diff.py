#!/usr/bin/env python3
"""Preprint-to-published version resolution and deterministic preprint-vs-publication drift kernel."""
from __future__ import annotations

import json
import re
from typing import Any
import urllib.parse
import urllib.request

USER_AGENT = "academic-audit/1.0 (+https://academicaudit.site/; mailto:academic-audit@users.noreply.github.com)"
PREPRINT_DOI_PREFIXES: tuple[tuple[str, str], ...] = (
    ("10.1101/", "bioRxiv / medRxiv"),
    ("10.48550/arxiv.", "arXiv"),
    ("10.21203/rs.", "Research Square"),
    ("10.2139/ssrn.", "SSRN"),
    ("10.31219/osf.io/", "OSF Preprints"),
    ("10.31234/osf.io/", "PsyArXiv"),
    ("10.26434/chemrxiv", "ChemRxiv"),
    ("10.20944/preprints", "Preprints.org"),
)
ARXIV_ID_RE = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b", re.IGNORECASE)
PREPRINT_DISCLOSURE_RE = re.compile(
    r"\b(?:compared\s+(?:with|to)\s+(?:an?\s+)?(?:earlier|prior|previous)\s+preprint|"
    r"differ(?:s|ed)?\s+from\s+(?:the\s+)?(?:earlier\s+)?preprint|"
    r"updated\s+from\s+(?:the\s+)?(?:biorxiv|medrxiv|arxiv|ssrn|preprint)|"
    r"revised\s+from\s+(?:the\s+)?preprint|"
    r"earlier\s+version\s+(?:posted|appeared)\s+on\s+(?:biorxiv|medrxiv|arxiv|ssrn))\b",
    re.IGNORECASE,
)


def _clean_doi(raw: str) -> str:
    d = str(raw or "").strip()
    d = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^doi:\s*", "", d, flags=re.IGNORECASE)
    return d.rstrip(".,;:)").lower()


def _is_preprint_doi(doi: str) -> tuple[bool, str]:
    clean = _clean_doi(doi)
    for pref, venue in PREPRINT_DOI_PREFIXES:
        if clean.startswith(pref):
            return True, venue
    return False, ""


def _extract_arxiv_id(raw: str) -> str:
    txt = str(raw or "").strip()
    m = re.search(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})(?:v\d+)?", txt, flags=re.IGNORECASE)
    if m:
        return m.group(1)
    m2 = re.search(r"arxiv[:/\s]+(\d{4}\.\d{4,5})(?:v\d+)?", txt, flags=re.IGNORECASE)
    if m2:
        return m2.group(1)
    return ""


def _token_set(text: str) -> set[str]:
    stop = {
        "the", "and", "for", "with", "from", "that", "this", "into", "over", "after",
        "before", "change", "mean", "score", "rate", "level", "levels", "measure",
        "primary", "outcome", "endpoint", "participants", "patients", "subjects", "study",
    }
    toks = re.findall(r"[a-z0-9]{3,}", str(text or "").lower())
    return {t for t in toks if t not in stop}


def _jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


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


def _extract_year_from_crossref(msg: dict[str, Any]) -> int | None:
    for fld in ("published", "published-print", "published-online", "issued", "posted", "created"):
        parts = ((msg.get(fld) or {}).get("date-parts") or [[]])[0]
        if parts and isinstance(parts[0], int):
            return int(parts[0])
    return None


def resolve_work_versions(
    doi: str = "",
    pmcid: str = "",
    title: str = "",
    first_author_surname: str = "",
    crossref_msg: dict[str, Any] | None = None,
    openalex_obj: dict[str, Any] | None = None,
    timeout: int = 8,
    allow_network: bool = True,
) -> dict[str, Any]:
    """Resolve preprint-to-published version relations via Crossref and OpenAlex metadata."""
    clean_d = _clean_doi(doi)
    is_pre_doi, pre_venue = _is_preprint_doi(clean_d)
    arxiv_id = _extract_arxiv_id(clean_d)

    cr_msg = dict(crossref_msg) if isinstance(crossref_msg, dict) else None
    if cr_msg is None and allow_network and clean_d:
        try:
            cr_payload = _http_get_json(
                f"https://api.crossref.org/works/{urllib.parse.quote(clean_d, safe='')}",
                timeout=timeout,
            )
            if isinstance(cr_payload.get("message"), dict):
                cr_msg = cr_payload["message"]
        except Exception:
            cr_msg = None

    oa = dict(openalex_obj) if isinstance(openalex_obj, dict) else None
    if oa is None and allow_network and clean_d:
        try:
            oa_url = f"https://api.openalex.org/works/{urllib.parse.quote('https://doi.org/' + clean_d, safe='')}"
            oa_res = _http_get_json(oa_url, timeout=timeout)
            if isinstance(oa_res, dict) and oa_res.get("id"):
                oa = oa_res
        except Exception:
            oa = None

    stage = "unknown"
    cr_type = str((cr_msg or {}).get("type") or "").strip().lower()
    oa_type = str((oa or {}).get("type") or "").strip().lower()
    if is_pre_doi or cr_type == "posted-content" or oa_type == "preprint":
        stage = "preprint"
    elif clean_d or pmcid or cr_type in ("journal-article", "proceedings-article") or oa_type in ("article", "journal-article"):
        stage = "published"

    linked_versions: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, str]] = set()

    def _add_link(relation: str, scheme: str, value: str, venue: str = "", pub_year: int | None = None, url: str = "") -> None:
        v_clean = _clean_doi(value) if scheme == "doi" else str(value or "").strip()
        if not v_clean:
            return
        if scheme == "doi" and v_clean == clean_d:
            return
        key = (scheme, v_clean.lower())
        if key in seen_keys:
            return
        seen_keys.add(key)
        resolved_url = url or (f"https://doi.org/{v_clean}" if scheme == "doi" else (f"https://arxiv.org/abs/{v_clean}" if scheme == "arxiv" else ""))
        item: dict[str, Any] = {
            "relation": relation,
            "scheme": scheme,
            "value": v_clean,
            "url": resolved_url,
        }
        if venue:
            item["venue"] = venue
        if pub_year:
            item["pub_year"] = int(pub_year)
        linked_versions.append(item)

    # 1. Crossref relation links (is-preprint-of, has-preprint, is-version-of, has-version)
    rel_map = (cr_msg or {}).get("relation") or {}
    if isinstance(rel_map, dict):
        for rel_name, norm_rel in (
            ("is-preprint-of", "is_preprint_of"),
            ("has-preprint", "has_preprint"),
            ("is-version-of", "is_version_of"),
            ("has-version", "has_version"),
        ):
            for entry in rel_map.get(rel_name) or []:
                if not isinstance(entry, dict):
                    continue
                id_type = str(entry.get("id-type") or "").strip().lower()
                id_val = str(entry.get("id") or "").strip()
                if id_type == "doi" and id_val:
                    is_p, p_ven = _is_preprint_doi(id_val)
                    _add_link(norm_rel, "doi", id_val, venue=p_ven if is_p else "")
                    ax = _extract_arxiv_id(id_val)
                    if ax and not arxiv_id:
                        arxiv_id = ax
                elif id_type == "arxiv" and id_val:
                    ax = _extract_arxiv_id("arxiv:" + id_val) or id_val
                    if ax and not arxiv_id:
                        arxiv_id = ax
                    _add_link(norm_rel, "arxiv", ax, venue="arXiv")

    # 2. OpenAlex locations (extract arXiv / bioRxiv / medRxiv repository copies)
    if isinstance(oa, dict):
        for loc in oa.get("locations") or []:
            if not isinstance(loc, dict):
                continue
            landing = str(loc.get("landing_page_url") or "").strip()
            src_name = str((loc.get("source") or {}).get("display_name") or "").strip()
            ax = _extract_arxiv_id(landing)
            if ax:
                if not arxiv_id:
                    arxiv_id = ax
                _add_link("has_preprint" if stage == "published" else "is_version_of", "arxiv", ax, venue=src_name or "arXiv")

        # 3. Title + first-author OpenAlex sibling search when still unpaired
        has_pub_link = any(lv["relation"] == "is_preprint_of" for lv in linked_versions)
        has_pre_link = any(lv["relation"] == "has_preprint" for lv in linked_versions)
        search_title = title.strip() or str(oa.get("title") or "").strip()
        surname = first_author_surname.strip().lower()
        if not surname:
            auths = oa.get("authorships") or []
            if auths and isinstance(auths[0], dict):
                dn = str((auths[0].get("author") or {}).get("display_name") or "").strip()
                if dn:
                    surname = dn.split()[-1].lower()
        if allow_network and search_title and len(search_title) >= 20 and ((stage == "preprint" and not has_pub_link) or (stage == "published" and not has_pre_link)):
            try:
                qs = urllib.parse.urlencode(
                    {
                        "search": search_title[:180],
                        "per-page": "5",
                        "select": "id,doi,title,type,publication_year,authorships,primary_location",
                    }
                )
                sib_payload = _http_get_json(f"https://api.openalex.org/works?{qs}", timeout=timeout)
                t_toks = _token_set(search_title)
                for cand in sib_payload.get("results") or []:
                    if not isinstance(cand, dict):
                        continue
                    c_doi = _clean_doi(str(cand.get("doi") or ""))
                    if not c_doi or c_doi == clean_d:
                        continue
                    c_title = str(cand.get("title") or "")
                    if _jaccard(t_toks, _token_set(c_title)) < 0.72:
                        continue
                    if surname:
                        c_surnames = {
                            str((a.get("author") or {}).get("display_name") or "").strip().split()[-1].lower()
                            for a in (cand.get("authorships") or [])
                            if str((a.get("author") or {}).get("display_name") or "").strip()
                        }
                        if surname not in c_surnames:
                            continue
                    c_is_pre, c_pre_ven = _is_preprint_doi(c_doi)
                    c_type = str(cand.get("type") or "").strip().lower()
                    c_venue = c_pre_ven or str(((cand.get("primary_location") or {}).get("source") or {}).get("display_name") or "")
                    c_yr = cand.get("publication_year")
                    if stage == "preprint" and not c_is_pre and c_type != "preprint":
                        _add_link("is_preprint_of", "doi", c_doi, venue=c_venue, pub_year=c_yr)
                    elif stage == "published" and (c_is_pre or c_type == "preprint"):
                        _add_link("has_preprint", "doi", c_doi, venue=c_venue, pub_year=c_yr)
            except Exception:
                pass

    published_doi = clean_d if stage == "published" else ""
    preprint_doi = clean_d if stage == "preprint" else ""
    for lv in linked_versions:
        if lv["scheme"] == "doi":
            if lv["relation"] == "is_preprint_of" and not published_doi:
                published_doi = lv["value"]
            elif lv["relation"] == "has_preprint" and not preprint_doi:
                preprint_doi = lv["value"]

    has_newer_published = bool(stage == "preprint" and published_doi and published_doi != clean_d)
    return {
        "current_version_stage": stage,
        "has_newer_published_version": has_newer_published,
        "published_doi": published_doi,
        "preprint_doi": preprint_doi,
        "arxiv_id": arxiv_id,
        "preprint_venue": pre_venue if is_pre_doi else "",
        "linked_versions": linked_versions,
    }


def _p_token_present(p_val: float, quote: str) -> bool:
    if not quote.strip():
        return True
    q = quote.replace("\u2212", "-")
    cands = {
        f"{p_val:g}",
        f"{p_val:.2f}",
        f"{p_val:.3f}",
        f"{p_val:.4f}",
        f"{p_val:.2f}".lstrip("0"),
        f"{p_val:.3f}".lstrip("0"),
        f"{p_val:.4f}".lstrip("0"),
    }
    return any(tok in q for tok in cands if tok)


def verify_preprint_publication_drift(
    preprint_claims: dict[str, Any],
    published_claims: dict[str, Any],
    preprint_quote: str = "",
    published_quote: str = "",
    published_full_text: str = "",
) -> dict[str, Any]:
    """Deterministically detect undisclosed outcome switches, sample-size/arm drops, or significance flips between preprint and published versions."""
    pre = preprint_claims or {}
    pub = published_claims or {}
    divergences: list[dict[str, Any]] = []

    # 1. Primary outcome / focal hypothesis switch
    pre_outcomes = [str(x).strip() for x in (pre.get("primary_outcomes") or []) if str(x).strip()]
    pub_outcomes = [str(x).strip() for x in (pub.get("primary_outcomes") or []) if str(x).strip()]
    best_overlap = 1.0
    if pre_outcomes and pub_outcomes:
        pre_sets = [_token_set(o) for o in pre_outcomes]
        pub_sets = [_token_set(o) for o in pub_outcomes]
        overlaps = [max(_jaccard(ps, prs) for prs in pre_sets) for ps in pub_sets]
        best_overlap = min(overlaps) if overlaps else 1.0
        if best_overlap < 0.25:
            divergences.append(
                {
                    "kind": "primary_outcome_switch",
                    "preprint_primary_outcomes": pre_outcomes,
                    "published_primary_outcomes": pub_outcomes,
                    "min_token_jaccard": round(best_overlap, 4),
                }
            )

    # 2. Sample size shift (>20%) or dropped experimental arm
    pre_n = int(pre["sample_n"]) if pre.get("sample_n") is not None else None
    pub_n = int(pub["sample_n"]) if pub.get("sample_n") is not None else None
    n_ratio: float | None = None
    if pre_n and pub_n and pre_n > 0 and pub_n > 0:
        n_ratio = pub_n / pre_n
        pre_n_ok = (not preprint_quote.strip()) or (str(pre_n) in preprint_quote or f"{pre_n:,}" in preprint_quote)
        pub_n_ok = (not published_quote.strip()) or (str(pub_n) in published_quote or f"{pub_n:,}" in published_quote)
        if abs(1.0 - n_ratio) > 0.20 and pre_n_ok and pub_n_ok:
            divergences.append(
                {
                    "kind": "sample_size_or_arm_drop",
                    "subkind": "sample_size_shift_gt20pct",
                    "preprint_sample_n": pre_n,
                    "published_sample_n": pub_n,
                    "ratio_published_to_preprint": round(n_ratio, 4),
                }
            )

    pre_arms = int(pre["arm_count"]) if pre.get("arm_count") is not None else None
    pub_arms = int(pub["arm_count"]) if pub.get("arm_count") is not None else None
    if pre_arms and pub_arms and pre_arms > 0 and pub_arms > 0 and pub_arms < pre_arms:
        divergences.append(
            {
                "kind": "sample_size_or_arm_drop",
                "subkind": "dropped_experimental_arm",
                "preprint_arm_count": pre_arms,
                "published_arm_count": pub_arms,
            }
        )

    # 3. Significance flip (preprint p >= alpha -> published p < alpha on same focal hypothesis)
    alpha = float(pub.get("alpha") or pre.get("alpha") or 0.05)
    pre_p = float(pre["focal_p"]) if pre.get("focal_p") is not None else None
    pub_p = float(pub["focal_p"]) if pub.get("focal_p") is not None else None
    if pre_p is not None and pub_p is not None:
        if pre_p >= alpha and 0.0 <= pub_p < alpha:
            if _p_token_present(pre_p, preprint_quote) and _p_token_present(pub_p, published_quote):
                divergences.append(
                    {
                        "kind": "significance_flip",
                        "hypothesis_label": str(pub.get("hypothesis_label") or pre.get("hypothesis_label") or "focal_test"),
                        "alpha": alpha,
                        "preprint_p": pre_p,
                        "published_p": pub_p,
                    }
                )

    disclosed = bool(pub.get("discloses_version_change", False)) or bool(
        published_full_text and PREPRINT_DISCLOSURE_RE.search(published_full_text)
    )
    confirmed = bool(divergences) and (not disclosed)
    return {
        "check_type": "version_diff",
        "outcome_token_overlap": round(best_overlap, 4),
        "sample_size_ratio": round(n_ratio, 4) if n_ratio is not None else None,
        "disclosed_in_paper": disclosed,
        "divergences": divergences,
        "feasible": not confirmed,
        "verdict_code": "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_working_paper_raw_data_diff(
    working_paper_stats: dict[str, dict[str, float]] | None = None,
    published_stats: dict[str, dict[str, float]] | None = None,
    working_paper_bytes: bytes | None = None,
    working_paper_filename: str = "wp.dta",
    published_bytes: bytes | None = None,
    published_filename: str = "pub.dta",
    variables: list[str] | None = None,
    discloses_version_change: bool = False,
    published_full_text: str = "",
    n_shift_tol: float = 0.15,
    moment_shift_tol: float = 0.20,
) -> dict[str, Any]:
    """Compare working-paper vs published replication-package variable distributions or summary tables."""
    from scipy import stats as sp_stats
    import numpy as np
    from forensics.spreadsheet_forensics import FLOAT_RE, extract_tabular_rows

    def _extract_col_arrays(raw: bytes, fname: str) -> dict[str, np.ndarray]:
        rows = extract_tabular_rows(raw, filename=fname)
        if len(rows) < 2:
            return {}
        hdr = [str(c).strip() for c in rows[0]]
        cols: dict[str, list[float]] = {h: [] for h in hdr}
        for r in rows[1:]:
            for idx, h in enumerate(hdr):
                if idx < len(r):
                    s = str(r[idx]).strip()
                    if FLOAT_RE.match(s):
                        cols[h].append(float(s))
        return {h: np.array(v, dtype=float) for h, v in cols.items() if len(v) >= 5}

    wp_arrs = _extract_col_arrays(working_paper_bytes, working_paper_filename) if working_paper_bytes else {}
    pub_arrs = _extract_col_arrays(published_bytes, published_filename) if published_bytes else {}

    wp_s: dict[str, dict[str, float]] = dict(working_paper_stats or {})
    pub_s: dict[str, dict[str, float]] = dict(published_stats or {})
    for k, arr in wp_arrs.items():
        if k not in wp_s:
            wp_s[k] = {"n": float(len(arr)), "mean": float(np.mean(arr)), "sd": float(np.std(arr, ddof=1))}
    for k, arr in pub_arrs.items():
        if k not in pub_s:
            pub_s[k] = {"n": float(len(arr)), "mean": float(np.mean(arr)), "sd": float(np.std(arr, ddof=1))}

    target_vars = list(variables) if variables else sorted(set(wp_s.keys()) & set(pub_s.keys()))
    if not target_vars:
        raise ValueError("working_paper_raw_data_diff found no overlapping variables between working paper and published data")

    divergences: list[dict[str, Any]] = []
    for var in target_vars:
        if var not in wp_s or var not in pub_s:
            continue
        wa, pa = wp_s[var], pub_s[var]
        wn, pn = float(wa.get("n") or 0), float(pa.get("n") or 0)
        wm, pm = wa.get("mean"), pa.get("mean")
        wsd, psd = wa.get("sd"), pa.get("sd")
        var_flags: list[str] = []
        n_rel = abs(pn - wn) / max(1.0, wn) if (wn > 0 and pn > 0) else 0.0
        if wn > 0 and pn > 0 and n_rel > float(n_shift_tol):
            var_flags.append("sample_n_shift")
        mean_rel = 0.0
        if wm is not None and pm is not None:
            denom = max(abs(float(wm)), float(wsd or 0.0), 1e-6)
            mean_rel = abs(float(pm) - float(wm)) / denom
            if mean_rel > float(moment_shift_tol):
                var_flags.append("mean_shift")
        sd_rel = 0.0
        if wsd is not None and psd is not None and float(wsd) > 1e-9:
            sd_rel = abs(float(psd) - float(wsd)) / float(wsd)
            if sd_rel > float(moment_shift_tol):
                var_flags.append("sd_shift")
        ks_p: float | None = None
        if var in wp_arrs and var in pub_arrs:
            ks_res = sp_stats.ks_2samp(wp_arrs[var], pub_arrs[var])
            ks_p = float(ks_res.pvalue)
            pooled_sd = max(1e-9, float(np.std(wp_arrs[var], ddof=1)))
            if ks_p < 1e-6 and abs(float(np.mean(pub_arrs[var])) - float(np.mean(wp_arrs[var]))) > 0.15 * pooled_sd:
                var_flags.append("raw_distribution_ks_shift")

        if var_flags:
            divergences.append(
                {
                    "variable": var,
                    "flags": var_flags,
                    "wp_n": int(wn) if wn else None,
                    "pub_n": int(pn) if pn else None,
                    "wp_mean": round(float(wm), 5) if wm is not None else None,
                    "pub_mean": round(float(pm), 5) if pm is not None else None,
                    "wp_sd": round(float(wsd), 5) if wsd is not None else None,
                    "pub_sd": round(float(psd), 5) if psd is not None else None,
                    "n_rel_shift": round(n_rel, 4),
                    "mean_rel_shift": round(mean_rel, 4),
                    "sd_rel_shift": round(sd_rel, 4),
                    "ks_p_value": float(f"{ks_p:.3e}") if ks_p is not None else None,
                }
            )

    disclosed = bool(discloses_version_change) or bool(
        published_full_text and PREPRINT_DISCLOSURE_RE.search(published_full_text)
    )
    confirmed = bool(divergences) and (not disclosed)
    return {
        "check_type": "version_diff",
        "mode": "working_paper_raw_data_diff",
        "variables_compared": len(target_vars),
        "disclosed_in_paper": disclosed,
        "divergences": divergences,
        "feasible": not confirmed,
        "verdict_code": "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT" if confirmed else "REPRODUCED_CLEAN",
    }


AUTHOR_CHANGE_DISCLOSURE_RE = re.compile(
    r"\b(?:author(?:ship|s)?\s+(?:was|were|have\s+been|has\s+been)?\s*(?:updated|revised|changed|added|expanded|corrected)|"
    r"added\s+(?:co-?)?authors?\s+(?:since|after|from)\s+(?:the\s+)?preprint|"
    r"corrigendum\s+(?:to|regarding)\s+authorship)\b",
    re.IGNORECASE,
)


def _norm_author_identity(raw_name: str) -> tuple[str, str]:
    """Normalize an author name string to (lowercase_surname, first_initial)."""
    s = " ".join(str(raw_name or "").replace(".", " ").split()).strip()
    if not s:
        return ("", "")
    # Strip trailing ORCID/affiliation markers in parentheses
    s = re.sub(r"\([^)]*\)", "", s).strip()
    if "," in s:
        last_part, rest = [p.strip() for p in s.split(",", 1)]
        first_toks = re.findall(r"[A-Za-z]+", rest)
        last_toks = re.findall(r"[A-Za-z-]+", last_part)
        surname = last_toks[-1].lower() if last_toks else ""
        first_init = first_toks[0][0].lower() if first_toks else ""
        return (surname, first_init)
    toks = re.findall(r"[A-Za-z-]+", s)
    if not toks:
        return ("", "")
    if len(toks) == 1:
        return (toks[0].lower(), "")
    surname = toks[-1].lower()
    first_init = toks[0][0].lower()
    return (surname, first_init)


def _surname_in_set(surname: str, candidates: set[str]) -> bool:
    if not surname:
        return False
    if surname in candidates:
        return True
    parts = [p for p in surname.split("-") if len(p) >= 3]
    for cand in candidates:
        cparts = [p for p in cand.split("-") if len(p) >= 3]
        if any(p == cand or p in cparts for p in parts):
            return True
    return False


def verify_preprint_author_swap(
    preprint_authors: list[str],
    published_authors: list[str],
    discloses_authorship_change: bool = False,
    published_full_text: str = "",
    min_added_authors: int = 2,
    min_replaced_fraction: float = 0.5,
) -> dict[str, Any]:
    """Detect undisclosed authorship-for-sale / majority roster or anchor-author swaps between preprint and published versions."""
    pre_clean = [str(a).strip() for a in (preprint_authors or []) if str(a).strip()]
    pub_clean = [str(a).strip() for a in (published_authors or []) if str(a).strip()]
    if not pre_clean or not pub_clean:
        raise ValueError("preprint_author_swap requires non-empty preprint_authors and published_authors")

    pre_norm = [_norm_author_identity(a) for a in pre_clean]
    pub_norm = [_norm_author_identity(a) for a in pub_clean]
    pre_surnames = [sn for sn, _ in pre_norm if sn]
    pub_surnames = [sn for sn, _ in pub_norm if sn]
    pre_set = set(pre_surnames)
    pub_set = set(pub_surnames)

    retained = sorted(sn for sn in pre_set if _surname_in_set(sn, pub_set))
    dropped = sorted(sn for sn in pre_set if not _surname_in_set(sn, pub_set))
    added = sorted(sn for sn in pub_set if not _surname_in_set(sn, pre_set))
    union_n = max(1, len(pre_set | pub_set))
    jaccard_overlap = len(retained) / float(union_n)
    all_pre_retained = len(dropped) == 0

    first_pre = pre_surnames[0] if pre_surnames else ""
    last_pre = pre_surnames[-1] if pre_surnames else ""
    first_pub = pub_surnames[0] if pub_surnames else ""
    last_pub = pub_surnames[-1] if pub_surnames else ""

    divergences: list[dict[str, Any]] = []
    if len(pre_surnames) >= 2 and not all_pre_retained:
        first_gone = bool(first_pre) and not _surname_in_set(first_pre, pub_set)
        last_gone = bool(last_pre) and not _surname_in_set(last_pre, pub_set)
        if first_gone or last_gone:
            divergences.append(
                {
                    "kind": "first_or_last_author_replaced",
                    "first_author_dropped": first_gone,
                    "last_author_dropped": last_gone,
                    "preprint_first_last": [first_pre, last_pre],
                    "published_first_last": [first_pub, last_pub],
                    "dropped_surnames": dropped,
                }
            )

    if jaccard_overlap < (1.0 - float(min_replaced_fraction)) and len(added) >= int(min_added_authors) and not all_pre_retained:
        divergences.append(
            {
                "kind": "majority_roster_swap",
                "jaccard_overlap": round(jaccard_overlap, 4),
                "added_surnames": added,
                "dropped_surnames": dropped,
            }
        )

    disclosed = bool(discloses_authorship_change) or bool(
        published_full_text and AUTHOR_CHANGE_DISCLOSURE_RE.search(published_full_text)
    )
    confirmed = bool(divergences) and (not disclosed)
    return {
        "check_type": "version_diff",
        "mode": "preprint_author_swap",
        "preprint_author_count": len(pre_clean),
        "published_author_count": len(pub_clean),
        "retained_surnames": retained,
        "dropped_surnames": dropped,
        "added_surnames": added,
        "jaccard_overlap": round(jaccard_overlap, 4),
        "disclosed_in_paper": disclosed,
        "divergences": divergences,
        "feasible": not confirmed,
        "verdict_code": "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT" if confirmed else "REPRODUCED_CLEAN",
    }
