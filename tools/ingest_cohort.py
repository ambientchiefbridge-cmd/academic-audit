#!/usr/bin/env python3
"""Stratified open-access cohort ingestor querying Europe PMC and OpenAlex across all six tracks."""
from __future__ import annotations

import argparse
import concurrent.futures
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import sys
import urllib.parse
from typing import Any

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.source_anchor import (  # noqa: E402
    _http_get,
    extract_jats_editorial_metadata,
    fetch_europe_pmc_jats,
    fetch_openalex_work,
)
from safety_and_redact import scan_text  # noqa: E402
from verify_queue import PMCID_RE, WORK_ID_RE, normalize_doi  # noqa: E402

NOISE_TITLE_RE = re.compile(
    r"^(?:erratum|correction|retraction|corrigendum|author correction|publisher correction|"
    r"reply to|comment on|response to|front matter|back matter|masthead|table of contents|editorial)\b",
    re.IGNORECASE,
)


def _slug_work_id(pmcid: str, track: str) -> str:
    clean = re.sub(r"[^a-z0-9]+", "-", pmcid.lower()).strip("-")
    prefix = track.split("-")[0][:4]
    return f"{prefix}-{clean}"


def _clean_text(s: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", str(s or ""))).split())


def _parse_author_string(author_str: str, limit: int = 4) -> list[dict[str, Any]]:
    raw = _clean_text(author_str).rstrip(".")
    if not raw:
        return []
    out: list[dict[str, Any]] = []
    for part in raw.split(","):
        name = part.strip().rstrip(".")
        if not name or len(name) > 100:
            continue
        out.append({"name": name, "orcid": None})
        if len(out) >= limit:
            break
    return out


def _search_europe_pmc_paginated(
    query: str,
    max_results: int,
    sort: str = "",
) -> list[dict[str, Any]]:
    collected: list[dict[str, Any]] = []
    cursor = "*"
    page_size = min(1000, max(50, max_results))
    max_pages = max(1, (max_results + page_size - 1) // page_size + 2)

    for _ in range(max_pages):
        if len(collected) >= max_results:
            break
        qparams: dict[str, str] = {
            "query": query,
            "format": "json",
            "resultType": "lite",
            "pageSize": str(page_size),
            "cursorMark": cursor,
        }
        if sort:
            qparams["sort"] = sort
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{urllib.parse.urlencode(qparams)}"
        raw = _http_get(url, timeout=35, retries=2)
        data = json.loads(raw.decode("utf-8"))
        batch = list((data.get("resultList") or {}).get("result") or [])
        if not batch:
            break
        collected.extend(batch)
        next_cursor = str(data.get("nextCursorMark") or "").strip()
        if not next_cursor or next_cursor == cursor:
            break
        cursor = next_cursor
    return collected


def _extract_openalex_enrichment(oa: dict[str, Any], max_authors: int = 25) -> dict[str, Any]:
    authors: list[dict[str, Any]] = []
    institutions_seen: dict[str, dict[str, Any]] = {}
    for auth in (oa.get("authorships") or [])[:max_authors]:
        a_obj = auth.get("author") or {}
        orcid = a_obj.get("orcid")
        if orcid:
            orcid = str(orcid).removeprefix("https://orcid.org/").strip()
        insts = []
        for inst in auth.get("institutions") or []:
            iname = str(inst.get("display_name") or "").strip()
            ror = inst.get("ror")
            if ror:
                ror = str(ror).removeprefix("https://ror.org/").strip()
            if iname:
                entry = {"name": iname, "ror": ror}
                insts.append(entry)
                institutions_seen[ror or iname.lower()] = entry
        authors.append(
            {
                "name": str(a_obj.get("display_name") or "").strip(),
                "orcid": orcid,
                "position": str(auth.get("author_position") or "middle"),
                "is_corresponding": bool(auth.get("is_corresponding", False)),
                "institutions": insts,
            }
        )

    primary_loc = (oa.get("primary_location") or {}).get("source") or {}
    primary_topic = oa.get("primary_topic") or {}
    subfield = (primary_topic.get("subfield") or {}).get("display_name") or ""
    field = (primary_topic.get("field") or {}).get("display_name") or ""
    funders = [
        str(g.get("funder_display_name") or "").strip()
        for g in (oa.get("grants") or [])
        if g.get("funder_display_name")
    ]
    return {
        "openalex_id": str(oa.get("id") or "").removeprefix("https://openalex.org/"),
        "journal_name": str(primary_loc.get("display_name") or "").strip(),
        "journal_issn": str(primary_loc.get("issn_l") or "").strip(),
        "subfield": subfield,
        "field": field,
        "cited_by_count": int(oa.get("cited_by_count") or 0),
        "is_retracted": bool(oa.get("is_retracted", False)),
        "authors": authors,
        "institutions": list(institutions_seen.values()),
        "funders": sorted(set(funders)),
    }


def _fetch_track_records(track: dict[str, Any], limit_per_track: int) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    tid = track["id"]
    subqueries = [str(q).strip() for q in (track.get("epmc_subqueries") or []) if str(q).strip()]
    if not subqueries:
        subqueries = [str(track["epmc_query"]).strip()]

    n_sub = len(subqueries)
    base_quota = max(25, (limit_per_track + n_sub - 1) // n_sub)
    records: list[dict[str, Any]] = []
    for idx, sq in enumerate(subqueries):
        sort_val = "CITED desc" if idx == 0 else ""
        # Over-fetch ~1.35x per subquery so after hygiene filtering and cross-track dedup we hit target quotas.
        fetch_n = min(2000, max(100, int(base_quota * 1.35)))
        try:
            batch = _search_europe_pmc_paginated(sq, max_results=fetch_n, sort=sort_val)
            print(f"  [{tid:16s}] subquery {idx + 1}/{n_sub} (sort={sort_val or 'default'}): fetched {len(batch)} raw rows", flush=True)
            records.extend(batch)
        except Exception as exc:
            print(f"  [{tid:16s}] subquery {idx + 1}/{n_sub} failed: {exc}", flush=True)
    return track, records


def ingest_cohort(
    root: Path,
    limit_per_track: int = 8,
    enrich_jats: bool = False,
    dry_run: bool = False,
    skip_openalex: bool = False,
) -> list[dict[str, Any]]:
    tracks_data = json.loads((root / "catalog" / "tracks.json").read_text(encoding="utf-8"))
    tracks = [t for t in (tracks_data.get("tracks") or []) if str(t.get("epmc_query") or "").strip()]
    cache_dir = root / ".desk" / "cache" / "_ingest"

    works_path = root / "catalog" / "works.json"
    existing_data = json.loads(works_path.read_text(encoding="utf-8")) if works_path.is_file() else {"works": []}
    # Strict append-only immutability: preserve ALL existing works verbatim.
    preserved_works = list(existing_data.get("works") or [])

    seen_ids: set[str] = {str(w.get("id") or "") for w in preserved_works if w.get("id")}
    seen_pmcids: set[str] = {str(w.get("pmcid") or "").strip().upper() for w in preserved_works if w.get("pmcid")}
    seen_dois: set[str] = {normalize_doi(str(w.get("doi") or "")) for w in preserved_works if w.get("doi")}

    with concurrent.futures.ThreadPoolExecutor(max_workers=min(6, max(1, len(tracks)))) as ex:
        track_batches = list(ex.map(lambda tr: _fetch_track_records(tr, limit_per_track), tracks))

    raw_candidates: list[tuple[dict[str, Any], dict[str, Any]]] = []
    for track, results in track_batches:
        tid = track["id"]
        added = 0
        for rec in results:
            if added >= limit_per_track:
                break
            if str(rec.get("isOpenAccess") or "").upper() != "Y" or str(rec.get("inEPMC") or "").upper() != "Y":
                continue
            pmcid = str(rec.get("pmcid") or "").strip().upper()
            if not pmcid or not PMCID_RE.fullmatch(pmcid) or pmcid in seen_pmcids:
                continue
            doi = str(rec.get("doi") or "").strip()
            ndoi = normalize_doi(doi)
            if not ndoi or ndoi in seen_dois:
                continue
            wid = _slug_work_id(pmcid, tid)
            if not WORK_ID_RE.fullmatch(wid) or wid in seen_ids:
                continue

            pub_type = str(rec.get("pubType") or "").lower()
            if any(bad in pub_type for bad in ("retracted", "erratum", "published erratum", "corrigendum")):
                continue

            title = _clean_text(rec.get("title") or "")
            if not (10 <= len(title) <= 385) or NOISE_TITLE_RE.match(title):
                continue

            journal_title = _clean_text(
                rec.get("journalTitle") or ((rec.get("journalInfo") or {}).get("journal") or {}).get("title") or ""
            )
            if not (1 <= len(journal_title) <= 195):
                continue

            pub_year_s = str(rec.get("pubYear") or "").strip()
            if not pub_year_s.isdigit():
                continue
            pub_year = int(pub_year_s)
            if not (1995 <= pub_year <= 2026):
                continue

            seen_ids.add(wid)
            seen_pmcids.add(pmcid)
            seen_dois.add(ndoi)
            raw_candidates.append((track, rec))
            added += 1
        print(f"  [{tid:16s}] selected {added} new deduplicated works", flush=True)

    def _enrich_one(pair: tuple[dict[str, Any], dict[str, Any]]) -> dict[str, Any] | None:
        track, rec = pair
        tid = track["id"]
        pmcid = str(rec.get("pmcid") or "").strip().upper()
        doi = str(rec.get("doi") or "").strip()
        title = _clean_text(rec.get("title") or "")
        journal_title = _clean_text(
            rec.get("journalTitle") or ((rec.get("journalInfo") or {}).get("journal") or {}).get("title") or ""
        )
        issn = str(
            rec.get("journalIssn") or ((rec.get("journalInfo") or {}).get("journal") or {}).get("issn") or ""
        ).split(",")[0].strip()
        pub_year = int(str(rec.get("pubYear") or "").strip())
        cited_by = int(rec.get("citedByCount") or 0)

        fallback_meta = {
            "openalex_id": "",
            "journal_name": journal_title,
            "journal_issn": issn,
            "subfield": (track.get("openalex_topic_hints") or [""])[0],
            "field": "",
            "cited_by_count": cited_by,
            "is_retracted": False,
            "authors": _parse_author_string(str(rec.get("authorString") or ""), limit=4),
            "institutions": [],
            "funders": [],
        }
        if skip_openalex:
            oa_meta = fallback_meta
        else:
            try:
                oa_raw = fetch_openalex_work(doi, cache_dir)
                oa_meta = _extract_openalex_enrichment(oa_raw)
            except Exception:
                oa_meta = fallback_meta

        if oa_meta.get("is_retracted"):
            return None

        jats_meta: dict[str, Any] = {
            "editors": [],
            "review_timeline": {"received_date": None, "accepted_date": None, "published_date": None, "turnaround_days": None},
            "nct_ids": [],
            "data_deposit_urls": [],
            "table_count": None,
            "figure_count": None,
        }
        if enrich_jats:
            try:
                xml_bytes, _, _ = fetch_europe_pmc_jats(pmcid, root / ".desk" / "cache" / _slug_work_id(pmcid, tid))
                jats_meta = extract_jats_editorial_metadata(xml_bytes)
            except Exception:
                pass

        wid = _slug_work_id(pmcid, tid)
        score = min(100, 50 + int(min(cited_by, 500) / 10))
        final_journal = _clean_text(oa_meta.get("journal_name") or journal_title)[:195]
        work_obj = {
            "id": wid,
            "track": tid,
            "stratum": "stratified_random",
            "score": score,
            "pmcid": pmcid,
            "doi": doi,
            "openalex_id": oa_meta.get("openalex_id") or "",
            "title": title,
            "pub_year": pub_year,
            "journal_name": final_journal,
            "journal_issn": oa_meta.get("journal_issn") or issn,
            "subfield": oa_meta.get("subfield") or (track.get("openalex_topic_hints") or [""])[0],
            "cited_by_count": max(cited_by, int(oa_meta.get("cited_by_count") or 0)),
            "is_retracted": False,
            "authors": oa_meta.get("authors") or [],
            "institutions": oa_meta.get("institutions") or [],
            "funders": oa_meta.get("funders") or [],
            "editors": jats_meta.get("editors") or [],
            "review_timeline": jats_meta.get("review_timeline"),
            "nct_ids": jats_meta.get("nct_ids") or [],
            "data_deposit_urls": jats_meta.get("data_deposit_urls") or [],
        }
        if scan_text(json.dumps(work_obj, ensure_ascii=False), check_intent_language=False):
            return None
        return work_obj

    if skip_openalex and not enrich_jats:
        new_epmc_works = [w for w in (_enrich_one(p) for p in raw_candidates) if w is not None]
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            new_epmc_works = [w for w in ex.map(_enrich_one, raw_candidates) if w is not None]

    new_epmc_works.sort(key=lambda w: (w["track"], -int(w.get("score", 0)), w["id"]))
    works = preserved_works + new_epmc_works

    if not dry_run:
        payload = {
            "schema": "academic-audit-works.v1",
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "works": works,
        }
        works_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    print(
        f"Preserved {len(preserved_works)} existing works + appended {len(new_epmc_works)} new Europe PMC works "
        f"(total={len(works)}, dry_run={dry_run})",
        flush=True,
    )
    return works


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest stratified open-access works across all six tracks.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--limit-per-track", type=int, default=8)
    parser.add_argument("--enrich-jats", action="store_true", help="Also download JATS XML to extract editors/NCTs")
    parser.add_argument("--skip-openalex", action="store_true", help="Use fast Europe PMC metadata without OpenAlex per-DOI lookups")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    ingest_cohort(
        root=Path(args.root),
        limit_per_track=args.limit_per_track,
        enrich_jats=args.enrich_jats,
        dry_run=args.dry_run,
        skip_openalex=args.skip_openalex,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
