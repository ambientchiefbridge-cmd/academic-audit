#!/usr/bin/env python3
"""Ingest >10-year-old (pub_year <= 2015) US law review articles for the curated filterable author roster.

Combines pre-verified seed works with live Crossref, Unpaywall, free OpenAlex singleton DOI lookups,
and sequential Internet Archive Wayback playback resolution (web/2024id_/) for Cloudflare-blocked
Bepress Digital Commons / eScholarship PDFs. Preserves all existing works across the other 6 tracks.
"""
from __future__ import annotations

import argparse
import concurrent.futures
from datetime import datetime, timezone
import hashlib
import html
import json
from pathlib import Path
import re
import socket
import threading
import time
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

socket.setdefaulttimeout(8)

ROOT = Path(__file__).resolve().parent.parent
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
    "scholarship.law.",
    "digitalcommons.",
    "commons.stmarytx.edu",
    "repository.uchastings.edu",
    "repository.uclawsf.edu",
    "chicagounbound.uchicago.edu",
    "escholarship.org",
    "lawdigitalcommons.",
    "scholarlycommons.law.",
    "ir.lawnet.fordham.edu",
    "via.library.depaul.edu",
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
    max_redirections = 3


_OPENER = urllib.request.build_opener(_LimitedRedirect)


def _probe_pdf_url(url: str, timeout: int = 7) -> tuple[bool, str]:
    """Check whether URL returns a real %PDF- stream with a hard daemon-thread wall-clock timeout."""
    if not url:
        return False, ""
    result: list[tuple[bool, str]] = []

    def _do_probe() -> None:
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": "application/pdf,*/*",
                },
            )
            with _OPENER.open(req, timeout=timeout) as resp:
                head = resp.read(16)
                result.append((head[:5] == b"%PDF-", resp.geturl()))
        except Exception:
            result.append((False, ""))

    th = threading.Thread(target=_do_probe, daemon=True)
    th.start()
    th.join(timeout=timeout + 1)
    return result[0] if result else (False, "")


def _resolve_oa_pdf(raw_url: str) -> tuple[str, str]:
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
        ok, final_u = _probe_pdf_url(u, timeout=5)
        if ok:
            return final_u, u
        return "", u
    # Sequential polite Wayback playback redirect (never concurrent CDX bursts)
    time.sleep(0.2)
    wb_probe = f"https://web.archive.org/web/2024id_/{u}"
    ok_wb, final_wb = _probe_pdf_url(wb_probe, timeout=6)
    if ok_wb and "web.archive.org/web/" in final_wb:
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
            # Require full first-name match (or exact 1-char initial when given is 1 char or variant has initial like R.)
            if given[0] == v_first:
                return True
            if (len(given[0]) == 1 and v_first.startswith(given[0])) or (
                len(v_first) == 1 and given[0].startswith(v_first)
            ):
                if len(given) >= 2 and len(v_first) == 1:
                    return True
                if len(given[0]) == 1:
                    return True
            # Handle middle-name-used-as-first-name variants (e.g. R. Ted Cruz -> Ted in given)
            if v_first in given:
                return True
    return False


def _make_work_id(author_id: str, pub_year: int, title: str) -> str:
    short_auth = author_id.split("-")[0][:10]
    digest = hashlib.sha1(f"{author_id}|{pub_year}|{title.lower()}".encode("utf-8")).hexdigest()[:6]
    return re.sub(r"[^a-z0-9-]+", "", f"lawr-{short_auth}-{pub_year}-{digest}")


def _lookup_unpaywall_or_openalex_pdf(doi: str) -> str:
    clean_doi = doi.strip()
    if not clean_doi:
        return ""
    try:
        up = _get_json(
            f"https://api.unpaywall.org/v2/{urllib.parse.quote(clean_doi, safe='')}?email={UNPAYWALL_EMAIL}",
            timeout=6,
        )
        best = up.get("best_oa_location") or {}
        if best.get("url_for_pdf"):
            return str(best["url_for_pdf"])
        for loc in up.get("oa_locations") or []:
            if loc.get("url_for_pdf"):
                return str(loc["url_for_pdf"])
    except Exception:
        pass
    return ""


def _discover_crossref_works(author: dict[str, Any], max_items: int) -> list[dict[str, Any]]:
    variants = list(author.get("byline_variants") or [author["name"]])
    q_name = variants[0]
    url = (
        "https://api.crossref.org/works?"
        + urllib.parse.urlencode(
            {
                "rows": "25",
                "filter": f"until-pub-date:{CUTOFF_MAX_YEAR}-12-31,type:journal-article",
                "query.author": q_name,
                "query.container-title": "Law",
            }
        )
    )
    try:
        items = (_get_json(url, timeout=16).get("message") or {}).get("items") or []
    except Exception:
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
        if not _is_legal_venue(venue):
            continue
        cr_authors = it.get("author") or []
        if not _author_matches_variants(cr_authors, variants):
            continue
        title = _clean_text((it.get("title") or [""])[0])
        if not title or len(title) < 8:
            continue
        # Skip short editorial notices / errata / table of contents
        if re.match(r"^(?:front matter|back matter|errat|table of contents|masthead|index)\b", title, re.IGNORECASE):
            continue
        tkey = re.sub(r"[^a-z0-9]+", "", title.lower())
        if tkey in seen_titles:
            continue
        seen_titles.add(tkey)
        doi = str(it.get("DOI") or "").strip()
        issns = it.get("ISSN") or []
        author_objs = [
            {"name": _clean_text(f"{a.get('given', '')} {a.get('family', '')}"), "orcid": None}
            for a in cr_authors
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
    return found[: max_items * 2]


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
    if author["role"] in ("sitting_judge", "politician") and oa_pdf_url:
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
        "title": title,
        "doi": doi,
        "pmcid": "",
        "oa_pdf_url": oa_pdf_url,
        "original_pdf_url": original_pdf_url,
        "pub_year": int(pub_year),
        "journal_name": journal_name,
        "journal_issn": journal_issn,
        "subfield": "Law & Legal Scholarship",
        "is_retracted": False,
        "nct_ids": [],
        "data_deposit_urls": [],
        "authors": authors_list,
        "institutions": [{"name": author["institution"], "ror": None}],
        "score": score,
    }


def ingest_law_reviews(
    root: Path,
    affiliation: str = "all",
    role: str = "all",
    max_per_author: int = 2,
    dry_run: bool = False,
) -> list[dict[str, Any]]:
    roster_path = root / "catalog" / "law_review_authors.json"
    roster_data = json.loads(roster_path.read_text(encoding="utf-8"))
    authors = list(roster_data.get("authors") or [])

    aff_f = affiliation.strip().lower()
    role_f = role.strip().lower()
    selected_authors = [
        a for a in authors
        if (aff_f in ("", "all") or str(a.get("political_affiliation") or "").lower() == aff_f)
        and (role_f in ("", "all") or str(a.get("role") or "").lower() == role_f)
    ]

    # Fetch Crossref + Unpaywall metadata concurrently across all selected authors, then resolve Wayback PDFs sequentially
    def _gather_author(author: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]], list[tuple[dict[str, Any], str]]]:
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
            doi = str(sw.get("doi") or "").strip()
            cand_pdf = ""
            if not oa_pdf and doi:
                cand_pdf = _lookup_unpaywall_or_openalex_pdf(doi)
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
                    "cand_pdf": cand_pdf,
                }
            )
        cr_pairs: list[tuple[dict[str, Any], str]] = []
        if len(seed_recs) < max_per_author:
            for cand in _discover_crossref_works(author, max_items=max_per_author):
                tkey = re.sub(r"[^a-z0-9]+", "", cand["title"].lower())
                if tkey in seen_tkeys:
                    continue
                seen_tkeys.add(tkey)
                cand_pdf = _lookup_unpaywall_or_openalex_pdf(cand["doi"])
                cr_pairs.append((cand, cand_pdf))
        return author, seed_recs, cr_pairs

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        gathered = list(ex.map(_gather_author, selected_authors))

    ingested: list[dict[str, Any]] = []
    for author, seed_recs, cr_pairs in gathered:
        aid = author["author_id"]
        author_works: list[dict[str, Any]] = []
        for item in seed_recs:
            rec = item["rec"]
            if not rec["oa_pdf_url"] and item["cand_pdf"]:
                oa_pdf, orig_pdf = _resolve_oa_pdf(item["cand_pdf"])
                rec["oa_pdf_url"] = oa_pdf
                rec["original_pdf_url"] = orig_pdf
                if oa_pdf:
                    rec["score"] = 96 if author["role"] in ("sitting_judge", "politician") else 92
            author_works.append(rec)

        if len(author_works) < max_per_author:
            resolved_cands: list[dict[str, Any]] = []
            probes_done = 0
            for cand, cand_pdf in cr_pairs:
                oa_pdf, orig_pdf = ("", cand_pdf)
                if cand_pdf and probes_done < 2:
                    probes_done += 1
                    oa_pdf, orig_pdf = _resolve_oa_pdf(cand_pdf)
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
            f"  [{author['political_affiliation']:12s} | {author['role']:13s}] {aid:20s}: "
            f"{len(author_works)} work(s) <=2015 ({pdf_n} PDF-verified)",
            flush=True,
        )
        ingested.extend(author_works)

    if not dry_run:
        works_path = root / "catalog" / "works.json"
        existing_data = json.loads(works_path.read_text(encoding="utf-8")) if works_path.is_file() else {"works": []}
        existing_works = list(existing_data.get("works") or [])
        # Preserve all non-law-reviews tracks untouched; replace/merge law-reviews entries cleanly
        other_tracks = [w for w in existing_works if w.get("track") != "law-reviews"]
        existing_lawr = {w["id"]: w for w in existing_works if w.get("track") == "law-reviews"}
        if aff_f in ("", "all") and role_f in ("", "all"):
            merged_lawr = ingested
        else:
            for w in ingested:
                existing_lawr[w["id"]] = w
            merged_lawr = list(existing_lawr.values())

        merged_all = other_tracks + merged_lawr
        out_obj = {
            "schema": existing_data.get("schema", "academic-audit-works.v1"),
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "works": merged_all,
        }
        works_path.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(
            f"Updated catalog/works.json: {len(other_tracks)} existing track works preserved + "
            f"{len(merged_lawr)} law-reviews works (total={len(merged_all)})."
        )
    return ingested


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest >10-year-old law review articles for roster authors.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--affiliation", default="all", choices=["all", "Democratic", "Republican", "Unclassified"])
    parser.add_argument("--role", default="all", choices=["all", "sitting_judge", "politician", "professor"])
    parser.add_argument("--max-per-author", type=int, default=2)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    ingest_law_reviews(
        root=Path(args.root),
        affiliation=args.affiliation,
        role=args.role,
        max_per_author=args.max_per_author,
        dry_run=args.dry_run,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
