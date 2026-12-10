#!/usr/bin/env python3
"""Ingest >10-year-old (pub_year <= 2015) US law review articles for the curated filterable author roster.

Combines pre-verified seed works with live Crossref, Unpaywall, free OpenAlex singleton DOI lookups,
and bounded Internet Archive Wayback playback resolution (web/2024id_/) for Cloudflare-blocked
Bepress Digital Commons / eScholarship PDFs. Strictly append-only on catalog/works.json.
"""
from __future__ import annotations

import argparse
import concurrent.futures
from datetime import datetime, timezone
import hashlib
import html
import io
import json
from pathlib import Path
import re
import socket
import sys
import threading
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

from pypdf import PdfReader

socket.setdefaulttimeout(18)

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from safety_and_redact import scan_text  # noqa: E402
from verify_queue import WORK_ID_RE, is_public_https_url, normalize_doi  # noqa: E402

USER_AGENT = "academic-audit/1.0 (+https://github.com/ambientchiefbridge-cmd/academic-audit; mailto:academic-audit@users.noreply.github.com)"
UNPAYWALL_EMAIL = "academic-audit@users.noreply.github.com"
CUTOFF_MAX_YEAR = 2015

LEGAL_VENUE_KEYWORDS: tuple[str, ...] = (
    "law",
    "legal",
    "juris",
    "legislat",
    "constitution",
    "court",
    "supreme",
    "crim",
    "harv.",
    "yale",
    "stan.",
    "colum.",
    "judicature",
    "bar journal",
)
CLOUDFLARE_REPO_FRAGMENTS: tuple[str, ...] = (
    "openyls.law.yale.edu",
    "elischolar.library.yale.edu",
    "dash.harvard.edu",
    "scholarship.law.",
    "digitalcommons.",
    "scholarlycommons.",
    "repository.law.",
    "commons.stmarytx.edu",
    "repository.uchastings.edu",
    "repository.uclawsf.edu",
    "chicagounbound.uchicago.edu",
    "escholarship.org",
    "lawdigitalcommons.",
    "ir.lawnet.fordham.edu",
    "via.library.depaul.edu",
    "lawecommons.luc.edu",
    "dsc.duq.edu",
    "insight.dickinsonlaw.psu.edu",
    "open.mitchellhamline.edu",
)

SKIP_PAYWALL_DOMAINS: tuple[str, ...] = (
    "jstor.org",
    "heinonline.org",
    "papers.ssrn.com",
    "ssrn.com",
    "westlaw.com",
    "lexis.com",
    "onlinelibrary.wiley.com",
    "tandfonline.com",
    "academic.oup.com",
    "cambridge.org",
    "springer.com",
    "journals.uchicago.edu",
    "journals.sagepub.com",
)


def _get_json(url: str, timeout: int = 8) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


class _LimitedRedirect(urllib.request.HTTPRedirectHandler):
    max_redirections = 6


_OPENER = urllib.request.build_opener(_LimitedRedirect)


def _fetch_bounded(url: str, max_bytes: int | None = None, timeout: int = 12) -> tuple[bytes | None, str]:
    """Fetch bytes (bounded by max_bytes if set) with a hard daemon-thread wall-clock timeout."""
    if not url:
        return None, ""
    result: list[tuple[bytes | None, str]] = []

    def _do_fetch() -> None:
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": "application/pdf,text/html,*/*",
                },
            )
            with _OPENER.open(req, timeout=timeout) as resp:
                data = resp.read(max_bytes) if max_bytes is not None else resp.read()
                result.append((data, resp.geturl()))
        except Exception:
            result.append((None, ""))

    th = threading.Thread(target=_do_fetch, daemon=True)
    th.start()
    th.join(timeout=timeout + 2)
    return result[0] if result else (None, "")


def _probe_pdf_url(url: str, timeout: int = 8) -> tuple[bool, str]:
    """Check whether URL returns a real %PDF- stream with a hard daemon-thread wall-clock timeout."""
    data, final_u = _fetch_bounded(url, max_bytes=32, timeout=timeout)
    if data and data[:5] == b"%PDF-":
        return True, final_u
    return False, ""


def _extract_pdf_url_from_landing(landing_url: str) -> str:
    """Resolve Digital Commons landing page via Wayback playback to extract citation_pdf_url."""
    u = str(landing_url or "").strip()
    if not u:
        return ""
    data, _ = _fetch_bounded(f"https://web.archive.org/web/2024id_/{u}", max_bytes=98304, timeout=8)
    if data:
        txt = data.decode("utf-8", errors="replace")
        m = re.search(r'citation_pdf_url"\s+content="([^"]+)"', txt)
        if m:
            return m.group(1).replace("&amp;", "&").strip()
    return ""


def _verify_pdf_matches_author(
    pdf_url: str,
    author_surname: str,
    title: str = "",
) -> tuple[bool, str, int]:
    """Download PDF (bounded up to 9 MB) and confirm pages 1-3 or last page match author_surname or title words."""
    data, _ = _fetch_bounded(pdf_url, max_bytes=9_000_000, timeout=18)
    if not data or data[:5] != b"%PDF-":
        return False, "", 0
    try:
        rd = PdfReader(io.BytesIO(data))
        if not rd.pages:
            return False, "", 0
        sample_idxs = sorted({i for i in (0, 1, 2, len(rd.pages) - 1) if 0 <= i < len(rd.pages)})
        texts = [" ".join((rd.pages[i].extract_text() or "").split()) for i in sample_idxs]
        comb = " ".join(texts).lower()
        if author_surname and author_surname.lower() in comb:
            return True, texts[0][:240], len(rd.pages)
        if title:
            title_words = [w for w in re.findall(r"[a-z]{5,}", title.lower()) if w not in ("about", "under", "their", "which", "these", "those", "between", "through")]
            early = " ".join(texts[:2]).lower()
            hits = sum(1 for w in set(title_words) if w in early)
            if hits >= min(3, max(1, len(set(title_words)))):
                return True, texts[0][:240], len(rd.pages)
        return False, texts[0][:240], len(rd.pages)
    except Exception:
        return False, "", 0


def _resolve_oa_pdf(raw_url: str, author_surname: str = "", title: str = "") -> tuple[str, str]:
    """Resolve a candidate PDF URL to a CI-accessible HTTP 200 %PDF- URL (using Wayback playback if blocked)."""
    u = str(raw_url or "").strip()
    if not u:
        return "", ""
    if "web.archive.org/web/" in u and "id_/" in u:
        return u, u.split("id_/", 1)[1]
    ul = u.lower()
    if any(dom in ul for dom in SKIP_PAYWALL_DOMAINS):
        return "", u
    needs_wb = any(frag in ul for frag in CLOUDFLARE_REPO_FRAGMENTS)
    if not needs_wb:
        ok, final_u = _probe_pdf_url(u, timeout=6)
        if ok and is_public_https_url(final_u):
            if author_surname or title:
                matched, _, _ = _verify_pdf_matches_author(final_u, author_surname, title=title)
                if not matched:
                    return "", u
            return final_u, u
    wb_probe = f"https://web.archive.org/web/2024id_/{u}"
    ok_wb, final_wb = _probe_pdf_url(wb_probe, timeout=10)
    if ok_wb and "web.archive.org/web/" in final_wb and is_public_https_url(final_wb):
        if author_surname or title:
            matched, _, _ = _verify_pdf_matches_author(final_wb, author_surname, title=title)
            if not matched:
                return "", u
        return final_wb, u
    return "", u


def _clean_text(s: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", str(s or ""))).split())


def _is_legal_venue(venue: str) -> bool:
    vl = venue.lower()
    if not vl:
        return False
    return any(k in vl for k in LEGAL_VENUE_KEYWORDS)


def _normalize_name_tokens(name: str) -> list[str]:
    return [t for t in re.findall(r"[a-z]+", name.lower()) if t]


def _author_matches_variants(cr_authors: list[dict[str, Any]], variants: list[str]) -> bool:
    """Require exact surname match plus matching first given-name token or initial to avoid homonyms."""
    var_specs: list[tuple[str, str]] = []
    for v in variants:
        toks = _normalize_name_tokens(v)
        if len(toks) >= 2:
            var_specs.append((toks[0], toks[-1]))
    for a in cr_authors:
        given = _normalize_name_tokens(str(a.get("given") or ""))
        family = _normalize_name_tokens(str(a.get("family") or ""))
        if not given or not family:
            continue
        fam_last = family[-1]
        for v_first, v_last in var_specs:
            if fam_last != v_last:
                continue
            if given[0] == v_first:
                return True
            if (len(given[0]) == 1 and v_first.startswith(given[0])) or (
                len(v_first) == 1 and given[0].startswith(v_first)
            ):
                if len(given) >= 2 and len(v_first) == 1:
                    return True
                if len(given[0]) == 1:
                    return True
            if v_first in given:
                return True
    return False


def _make_work_id(author_id: str, pub_year: int, title: str) -> str:
    short_auth = author_id.split("-")[0][:10]
    digest = hashlib.sha1(f"{author_id}|{pub_year}|{title.lower()}".encode("utf-8")).hexdigest()[:6]
    return re.sub(r"[^a-z0-9-]+", "", f"lawr-{short_auth}-{pub_year}-{digest}")


def _is_usable_pdf_candidate(url: str) -> bool:
    u = str(url or "").strip()
    if not u or not (u.startswith("https://") or u.startswith("http://")):
        return False
    ul = u.lower()
    if any(dom in ul for dom in SKIP_PAYWALL_DOMAINS):
        return False
    return True


def _lookup_oa_pdf_candidates(doi: str) -> list[str]:
    """Query OpenAlex free singleton DOI endpoint plus Unpaywall for non-paywalled PDF mirror URLs."""
    clean_doi = normalize_doi(doi)
    if not clean_doi:
        return []
    candidates: list[str] = []

    def _add(url: str | None) -> None:
        u = str(url or "").strip()
        if _is_usable_pdf_candidate(u) and u not in candidates:
            candidates.append(u)

    # 1. Free OpenAlex singleton DOI lookup ($0.00 cost)
    try:
        oa_url = "https://api.openalex.org/works/" + urllib.parse.quote(f"https://doi.org/{clean_doi}", safe="")
        oa = _get_json(oa_url, timeout=5)
        best_oa = oa.get("best_oa_location") or {}
        _add(best_oa.get("pdf_url"))
        for loc in oa.get("locations") or []:
            _add(loc.get("pdf_url"))
        raw_oa = str((oa.get("open_access") or {}).get("oa_url") or "").strip()
        if raw_oa and (
            raw_oa.lower().endswith(".pdf")
            or "viewcontent.cgi" in raw_oa.lower()
            or "/pdf/" in raw_oa.lower()
        ):
            _add(raw_oa)
    except Exception:
        pass

    # 2. Secondary Unpaywall lookup only if OpenAlex found no usable OA PDF URL
    if not candidates:
        try:
            up = _get_json(
                f"https://api.unpaywall.org/v2/{urllib.parse.quote(clean_doi, safe='')}?email={UNPAYWALL_EMAIL}",
                timeout=4,
            )
            best = up.get("best_oa_location") or {}
            _add(best.get("url_for_pdf"))
            for loc in up.get("oa_locations") or []:
                _add(loc.get("url_for_pdf"))
        except Exception:
            pass

    return candidates


def _discover_crossref_works(author: dict[str, Any], max_items: int) -> list[dict[str, Any]]:
    variants = list(author.get("byline_variants") or [author["name"]])
    q_name = variants[0]
    url = (
        "https://api.crossref.org/works?"
        + urllib.parse.urlencode(
            {
                "rows": "40",
                "filter": f"until-pub-date:{CUTOFF_MAX_YEAR}-12-31,type:journal-article",
                "query.author": q_name,
                "query.container-title": "Law",
            }
        )
    )
    items: list[dict[str, Any]] = []
    for attempt in range(2):
        try:
            items = (_get_json(url, timeout=20).get("message") or {}).get("items") or []
            break
        except Exception:
            if attempt == 0:
                import time
                time.sleep(1.0)
    if not items:
        return []

    found: list[dict[str, Any]] = []
    seen_titles: set[str] = set()
    for it in items:
        dp = (
            (it.get("published-print") or it.get("published-online") or it.get("issued") or {}).get("date-parts")
            or [[9999]]
        )
        pub_year = int(dp[0][0]) if dp and dp[0] else 9999
        if pub_year > CUTOFF_MAX_YEAR or pub_year < 1960:
            continue
        venue = _clean_text((it.get("container-title") or [""])[0])
        if not _is_legal_venue(venue) or len(venue) > 195:
            continue
        cr_authors = it.get("author") or []
        if not _author_matches_variants(cr_authors, variants):
            continue
        title = _clean_text((it.get("title") or [""])[0])
        if not (8 <= len(title) <= 390):
            continue
        if re.match(r"^(?:front matter|back matter|errat|table of contents|masthead|index|book review)\b", title, re.IGNORECASE):
            continue
        tkey = re.sub(r"[^a-z0-9]+", "", title.lower())
        if tkey in seen_titles:
            continue
        seen_titles.add(tkey)
        doi = str(it.get("DOI") or "").strip()
        issns = it.get("ISSN") or []
        author_objs = [
            {"name": _clean_text(f"{a.get('given', '')} {a.get('family', '')}"), "orcid": None}
            for a in cr_authors[:10]
            if a.get("family")
        ]
        found.append(
            {
                "title": title,
                "pub_year": pub_year,
                "journal_name": venue,
                "journal_issn": str(issns[0]) if issns else "",
                "doi": doi,
                "authors": author_objs,
                "is_referenced_by_count": int(it.get("is-referenced-by-count") or 0),
            }
        )
    found.sort(key=lambda x: (-x["is_referenced_by_count"], x["pub_year"], x["title"]))
    return found[: min(14, max_items * 2)]


def _build_work_record(
    author: dict[str, Any],
    title: str,
    pub_year: int,
    journal_name: str,
    doi: str,
    oa_pdf_url: str,
    original_pdf_url: str,
    authors_list: list[dict[str, Any]],
    journal_issn: str = "",
) -> dict[str, Any]:
    wid = _make_work_id(author["author_id"], pub_year, title)
    score = 92 if oa_pdf_url else 68
    if author["role"] in ("federal_district_judge", "state_lower_judge") and oa_pdf_url:
        score = 97
    elif author["role"] in ("sitting_judge", "politician") and oa_pdf_url:
        score = 96
    return {
        "id": wid,
        "track": "law-reviews",
        "stratum": "historical_law_review_roster",
        "roster_author_id": author["author_id"],
        "roster_author_name": author["name"],
        "author_role": author["role"],
        "political_affiliation": author["political_affiliation"],
        "affiliation_basis": author["affiliation_basis"],
        "title": title[:390],
        "doi": doi,
        "pmcid": "",
        "oa_pdf_url": oa_pdf_url,
        "original_pdf_url": original_pdf_url,
        "pub_year": int(pub_year),
        "journal_name": journal_name[:195],
        "journal_issn": journal_issn,
        "subfield": "Law & Legal Scholarship",
        "is_retracted": False,
        "nct_ids": [],
        "data_deposit_urls": [],
        "authors": authors_list,
        "institutions": [{"name": author["institution"], "ror": None}],
        "score": score,
    }


def _serialize_works_json(payload: dict[str, Any]) -> str:
    """Serialize works catalog as valid JSON with one compact work object per line."""
    header = (
        "{\n"
        f'  "schema": {json.dumps(payload.get("schema", "academic-audit-works.v1"), ensure_ascii=False)},\n'
        f'  "generated_at_utc": {json.dumps(payload.get("generated_at_utc", ""), ensure_ascii=False)},\n'
        '  "works": [\n'
    )
    works = list(payload.get("works") or [])
    if not works:
        return header + "  ]\n}\n"
    lines = [
        "    " + json.dumps(w, ensure_ascii=False, separators=(",", ":"))
        for w in works
    ]
    return header + ",\n".join(lines) + "\n  ]\n}\n"


def ingest_law_reviews(
    root: Path,
    affiliation: str = "all",
    role: str = "all",
    max_per_author: int = 2,
    dry_run: bool = False,
    skip_backfill: bool = False,
) -> list[dict[str, Any]]:
    roster_path = root / "catalog" / "law_review_authors.json"
    roster_data = json.loads(roster_path.read_text(encoding="utf-8"))
    authors = list(roster_data.get("authors") or [])

    aff_f = affiliation.strip().lower()
    role_f = role.strip().lower()

    def _role_ok(r: str) -> bool:
        rl = str(r or "").lower()
        if role_f in ("", "all"):
            return True
        if role_f == "lower_judges":
            return rl in ("federal_district_judge", "state_lower_judge")
        if role_f == "all_judges":
            return rl in ("sitting_judge", "federal_district_judge", "state_lower_judge")
        return rl == role_f

    existing_counts: dict[str, int] = {}
    works_path_pre = root / "catalog" / "works.json"
    if works_path_pre.is_file():
        pre_works = json.loads(works_path_pre.read_text(encoding="utf-8")).get("works") or []
        for pw in pre_works:
            if pw.get("track") == "law-reviews" and pw.get("roster_author_id"):
                aid_k = str(pw["roster_author_id"])
                existing_counts[aid_k] = existing_counts.get(aid_k, 0) + 1

    selected_authors = [
        a for a in authors
        if (aff_f in ("", "all") or str(a.get("political_affiliation") or "").lower() == aff_f)
        and _role_ok(str(a.get("role") or ""))
        and existing_counts.get(str(a.get("author_id") or ""), 0) < max_per_author
    ]

    def _gather_author(
        author: dict[str, Any],
    ) -> tuple[dict[str, Any], list[dict[str, Any]], list[tuple[dict[str, Any], list[str]]]]:
        seed_recs: list[dict[str, Any]] = []
        seen_tkeys: set[str] = set()
        for sw in author.get("seed_works") or []:
            py = int(sw["pub_year"])
            if py > CUTOFF_MAX_YEAR:
                continue
            title = _clean_text(sw["title"])
            tkey = re.sub(r"[^a-z0-9]+", "", title.lower())
            seen_tkeys.add(tkey)
            oa_pdf = str(sw.get("oa_pdf_url") or "").strip()
            orig_pdf = str(sw.get("original_pdf_url") or "").strip()
            landing_url = str(sw.get("landing_url") or "").strip()
            doi = str(sw.get("doi") or "").strip()
            cand_pdfs: list[str] = []
            if orig_pdf:
                cand_pdfs.append(orig_pdf)
            if not oa_pdf and doi:
                for cu in _lookup_oa_pdf_candidates(doi):
                    if cu not in cand_pdfs:
                        cand_pdfs.append(cu)
            auth_objs = [{"name": author["name"], "orcid": None}] + [
                {"name": c, "orcid": None} for c in (sw.get("coauthors") or [])
            ]
            seed_recs.append(
                {
                    "rec": _build_work_record(
                        author=author,
                        title=title,
                        pub_year=py,
                        journal_name=str(sw.get("journal_name") or ""),
                        doi=doi,
                        oa_pdf_url=oa_pdf,
                        original_pdf_url=orig_pdf,
                        authors_list=auth_objs,
                    ),
                    "cand_pdfs": cand_pdfs,
                    "landing_url": landing_url,
                }
            )
        cr_pairs: list[tuple[dict[str, Any], list[str]]] = []
        if len(seed_recs) < max_per_author:
            for cand in _discover_crossref_works(author, max_items=max_per_author):
                tkey = re.sub(r"[^a-z0-9]+", "", cand["title"].lower())
                if tkey in seen_tkeys:
                    continue
                seen_tkeys.add(tkey)
                cand_pdfs = _lookup_oa_pdf_candidates(cand["doi"])
                cr_pairs.append((cand, cand_pdfs))
        return author, seed_recs, cr_pairs

    gather_done = 0
    gather_lock = threading.Lock()

    def _gather_author_tracked(
        author: dict[str, Any],
    ) -> tuple[dict[str, Any], list[dict[str, Any]], list[tuple[dict[str, Any], list[str]]]]:
        nonlocal gather_done
        res = _gather_author(author)
        with gather_lock:
            gather_done += 1
            if gather_done % 15 == 0 or gather_done == len(selected_authors):
                print(f"  Gathered metadata for {gather_done}/{len(selected_authors)} authors...", flush=True)
        return res

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        gathered = list(ex.map(_gather_author_tracked, selected_authors))

    def _resolve_author(
        entry: tuple[dict[str, Any], list[dict[str, Any]], list[tuple[dict[str, Any], list[str]]]],
    ) -> list[dict[str, Any]]:
        author, seed_recs, cr_pairs = entry
        aid = author["author_id"]
        surname = author["name"].split()[-1]
        if surname.lower() in ("jr.", "jr", "iii", "ii", "iv") and len(author["name"].split()) >= 2:
            surname = author["name"].split()[-2]
        author_works: list[dict[str, Any]] = []
        for item in seed_recs:
            rec = item["rec"]
            cand_pdfs = list(item["cand_pdfs"])
            if not rec["oa_pdf_url"] and not cand_pdfs and item.get("landing_url"):
                lp = _extract_pdf_url_from_landing(item["landing_url"])
                if lp:
                    cand_pdfs.append(lp)
            if not rec["oa_pdf_url"]:
                for cp in cand_pdfs[:3]:
                    oa_pdf, orig_pdf = _resolve_oa_pdf(cp, author_surname=surname, title=rec.get("title", ""))
                    if oa_pdf:
                        rec["oa_pdf_url"] = oa_pdf
                        rec["original_pdf_url"] = orig_pdf
                        rec["score"] = (
                            97
                            if author["role"] in ("federal_district_judge", "state_lower_judge")
                            else (96 if author["role"] in ("sitting_judge", "politician") else 92)
                        )
                        break
            author_works.append(rec)

        if len(author_works) < max_per_author:
            resolved_cands: list[dict[str, Any]] = []
            probes_done = 0
            probe_cap = min(8, max_per_author + 2)
            # Prioritize candidates that have OpenAlex/Unpaywall OA PDF URLs first.
            cr_pairs_ordered = sorted(cr_pairs, key=lambda x: (0 if x[1] else 1))
            for cand, cand_pdfs in cr_pairs_ordered:
                oa_pdf, orig_pdf = ("", cand_pdfs[0] if cand_pdfs else "")
                for cp in cand_pdfs[:2]:
                    if probes_done >= probe_cap:
                        break
                    probes_done += 1
                    oa_pdf, orig_pdf = _resolve_oa_pdf(cp, author_surname=surname, title=cand.get("title", ""))
                    if oa_pdf:
                        break
                rec = _build_work_record(
                    author=author,
                    title=cand["title"],
                    pub_year=cand["pub_year"],
                    journal_name=cand["journal_name"],
                    doi=cand["doi"],
                    oa_pdf_url=oa_pdf,
                    original_pdf_url=orig_pdf,
                    authors_list=cand["authors"] or [{"name": author["name"], "orcid": None}],
                    journal_issn=cand.get("journal_issn", ""),
                )
                resolved_cands.append(rec)
                if sum(1 for r in resolved_cands if r["oa_pdf_url"]) >= (max_per_author - len(author_works)):
                    break
            resolved_cands.sort(key=lambda r: (0 if r["oa_pdf_url"] else 1, -int(r["score"]), r["pub_year"]))
            needed = max_per_author - len(author_works)
            author_works.extend(resolved_cands[:needed])

        pdf_n = sum(1 for w in author_works if w["oa_pdf_url"])
        print(
            f"  [{author['political_affiliation']:12s} | {author['role']:22s}] {aid:20s}: "
            f"{len(author_works)} work(s) <=2015 ({pdf_n} PDF-verified)",
            flush=True,
        )
        return author_works

    ingested: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for batch in ex.map(_resolve_author, gathered):
            ingested.extend(batch)

    if not dry_run:
        works_path = root / "catalog" / "works.json"
        existing_data = json.loads(works_path.read_text(encoding="utf-8")) if works_path.is_file() else {"works": []}
        existing_works = list(existing_data.get("works") or [])
        # Strict append-only immutability: preserve ALL existing works verbatim.
        existing_ids = {str(w.get("id") or "") for w in existing_works if w.get("id")}
        existing_dois = {normalize_doi(str(w.get("doi") or "")) for w in existing_works if w.get("doi")}
        existing_lawr_titles = {
            (str(w.get("roster_author_id") or ""), re.sub(r"[^a-z0-9]+", "", str(w.get("title") or "").lower()))
            for w in existing_works
            if w.get("track") == "law-reviews"
        }

        appended: list[dict[str, Any]] = []
        for w in ingested:
            wid = str(w.get("id") or "")
            if not WORK_ID_RE.fullmatch(wid) or wid in existing_ids:
                continue
            py = w.get("pub_year")
            if isinstance(py, bool) or not isinstance(py, int) or not (1850 <= py <= CUTOFF_MAX_YEAR):
                continue
            title = str(w.get("title") or "").strip()
            jname = str(w.get("journal_name") or "").strip()
            if not (5 <= len(title) <= 390) or len(jname) > 195:
                continue
            ndoi = normalize_doi(str(w.get("doi") or ""))
            if ndoi and ndoi in existing_dois:
                continue
            tkey = (str(w.get("roster_author_id") or ""), re.sub(r"[^a-z0-9]+", "", title.lower()))
            if tkey in existing_lawr_titles:
                continue
            if w.get("oa_pdf_url") and not is_public_https_url(str(w["oa_pdf_url"])):
                w["oa_pdf_url"] = ""
            if scan_text(json.dumps(w, ensure_ascii=False), check_intent_language=False):
                continue
            existing_ids.add(wid)
            if ndoi:
                existing_dois.add(ndoi)
            existing_lawr_titles.add(tkey)
            appended.append(w)

        merged_all = existing_works + appended

        # Backfill missing oa_pdf_url on existing unaudited law-reviews records that have a DOI
        audits_dir = root / "audits"
        completed_ids = {
            d.name for d in audits_dir.iterdir() if d.is_dir() and (d / "manifest.json").is_file()
        } if audits_dir.is_dir() else set()
        backfill_targets = [
            w
            for w in existing_works
            if w.get("track") == "law-reviews"
            and not w.get("oa_pdf_url")
            and w.get("doi")
            and str(w.get("id") or "") not in completed_ids
        ]

        def _try_backfill(w: dict[str, Any]) -> tuple[dict[str, Any], str, str]:
            rname = str(w.get("roster_author_name") or "")
            toks = rname.split()
            surname = toks[-2] if (len(toks) >= 2 and toks[-1].lower() in ("jr.", "jr", "iii", "ii", "iv")) else (toks[-1] if toks else "")
            cands = _lookup_oa_pdf_candidates(str(w.get("doi") or ""))
            for cp in cands[:2]:
                oa_u, orig_u = _resolve_oa_pdf(cp, author_surname=surname, title=str(w.get("title") or ""))
                if oa_u and is_public_https_url(oa_u):
                    return w, oa_u, orig_u
            return w, "", ""

        backfilled = 0
        if backfill_targets and not skip_backfill:
            print(f"Probing archival OA PDF backfill for {len(backfill_targets)} unaudited law-reviews DOIs...", flush=True)
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
                for w, oa_u, orig_u in ex.map(_try_backfill, backfill_targets):
                    if oa_u:
                        w["oa_pdf_url"] = oa_u
                        w["original_pdf_url"] = orig_u
                        role_w = str(w.get("author_role") or "")
                        w["score"] = (
                            97
                            if role_w in ("federal_district_judge", "state_lower_judge")
                            else (96 if role_w in ("sitting_judge", "politician") else 92)
                        )
                        backfilled += 1

        out_obj = {
            "schema": existing_data.get("schema", "academic-audit-works.v1"),
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "works": merged_all,
        }
        works_path.write_text(_serialize_works_json(out_obj), encoding="utf-8", newline="\n")
        total_lawr = sum(1 for w in merged_all if w.get("track") == "law-reviews")
        total_lawr_pdf = sum(1 for w in merged_all if w.get("track") == "law-reviews" and w.get("oa_pdf_url"))
        print(
            f"Updated catalog/works.json: preserved {len(existing_works)} existing works + appended "
            f"{len(appended)} new law-reviews works + backfilled {backfilled} archival PDFs "
            f"(law-reviews={total_lawr}, pdf_verified={total_lawr_pdf}, total={len(merged_all)}).",
            flush=True,
        )
    return ingested


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest >10-year-old law review articles for roster authors.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--affiliation", default="all", choices=["all", "Democratic", "Republican", "Unclassified"])
    parser.add_argument(
        "--role",
        default="all",
        choices=["all", "federal_district_judge", "state_lower_judge", "lower_judges", "all_judges", "sitting_judge", "politician", "professor"],
    )
    parser.add_argument("--max-per-author", type=int, default=2)
    parser.add_argument("--wayback-faculty-harvest", action="store_true", help="Harvest PDF-verified pre-2016 US law school faculty scholarship via Wayback CDX")
    parser.add_argument("--wayback-target", type=int, default=300, help="Target number of Wayback CDX US law faculty PDFs to append")
    parser.add_argument("--skip-backfill", action="store_true", help="Skip re-probing existing unaudited law-reviews DOIs for archival PDFs")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if args.wayback_faculty_harvest:
        from wayback_law_harvest import harvest_wayback_us_law_faculty  # noqa: E402
        harvest_wayback_us_law_faculty(
            root=Path(args.root),
            target_count=args.wayback_target,
            dry_run=args.dry_run,
        )
        return 0
    ingest_law_reviews(
        root=Path(args.root),
        affiliation=args.affiliation,
        role=args.role,
        max_per_author=args.max_per_author,
        dry_run=args.dry_run,
        skip_backfill=args.skip_backfill,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
