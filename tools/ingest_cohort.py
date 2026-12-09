#!/usr/bin/env python3
"""Stratified open-access cohort ingestor querying Europe PMC and OpenAlex across all six tracks."""
from __future__ import annotations

import argparse
import concurrent.futures
from datetime import datetime, timezone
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


def _slug_work_id(pmcid: str, track: str) -> str:
    clean = re.sub(r"[^a-z0-9]+", "-", pmcid.lower()).strip("-")
    prefix = track.split("-")[0][:4]
    return f"{prefix}-{clean}"


def _search_europe_pmc(query: str, page_size: int = 12) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode(
        {
            "query": query,
            "format": "json",
            "resultType": "lite",
            "pageSize": str(page_size),
            "sort": "CITED desc",
        }
    )
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{params}"
    raw = _http_get(url, timeout=20, retries=1)
    data = json.loads(raw.decode("utf-8"))
    return list((data.get("resultList") or {}).get("result") or [])


def _extract_openalex_enrichment(oa: dict[str, Any]) -> dict[str, Any]:
    authors: list[dict[str, Any]] = []
    institutions_seen: dict[str, dict[str, Any]] = {}
    for auth in oa.get("authorships") or []:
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


def ingest_cohort(
    root: Path,
    limit_per_track: int = 8,
    enrich_jats: bool = False,
    dry_run: bool = False,
    skip_openalex: bool = False,
) -> list[dict[str, Any]]:
    tracks_data = json.loads((root / "catalog" / "tracks.json").read_text(encoding="utf-8"))
    tracks = [t for t in (tracks_data.get("tracks") or []) if str(t.get("epmc_query") or "").strip()]
    epmc_track_ids = {t["id"] for t in tracks}
    cache_dir = root / ".desk" / "cache" / "_ingest"

    works_path = root / "catalog" / "works.json"
    existing_data = json.loads(works_path.read_text(encoding="utf-8")) if works_path.is_file() else {"works": []}
    existing_works = list(existing_data.get("works") or [])
    preserved_works = [
        w
        for w in existing_works
        if str(w.get("track") or "") not in epmc_track_ids
        or str(w.get("stratum") or "stratified_random") != "stratified_random"
    ]
    audited_ids = {
        d.name for d in (root / "audits").iterdir() if d.is_dir() and (d / "manifest.json").is_file()
    } if (root / "audits").is_dir() else set()
    preserved_ids = {w["id"] for w in preserved_works}
    for w in existing_works:
        if w["id"] in audited_ids and w["id"] not in preserved_ids:
            preserved_works.append(w)
            preserved_ids.add(w["id"])

    raw_candidates: list[tuple[dict[str, Any], dict[str, Any]]] = []
    seen_pmcids: set[str] = {str(w.get("pmcid") or "").upper() for w in preserved_works if w.get("pmcid")}

    for track in tracks:
        tid = track["id"]
        query = track["epmc_query"]
        results = _search_europe_pmc(query, page_size=min(100, max(limit_per_track * 2, 25)))
        added = 0
        for rec in results:
            if added >= limit_per_track:
                break
            pmcid = str(rec.get("pmcid") or "").strip().upper()
            doi = str(rec.get("doi") or "").strip()
            title = " ".join(str(rec.get("title") or "").split())
            if not pmcid or not doi or not title or pmcid in seen_pmcids:
                continue
            seen_pmcids.add(pmcid)
            raw_candidates.append((track, rec))
            added += 1

    def _enrich_one(pair: tuple[dict[str, Any], dict[str, Any]]) -> dict[str, Any]:
        track, rec = pair
        tid = track["id"]
        pmcid = str(rec.get("pmcid") or "").strip().upper()
        doi = str(rec.get("doi") or "").strip()
        title = " ".join(str(rec.get("title") or "").split())
        journal_title = str(rec.get("journalTitle") or ((rec.get("journalInfo") or {}).get("journal") or {}).get("title") or "").strip()
        issn = str(rec.get("journalIssn") or ((rec.get("journalInfo") or {}).get("journal") or {}).get("issn") or "").split(",")[0].strip()
        pub_year = int(rec.get("pubYear") or 0) if str(rec.get("pubYear") or "").isdigit() else None
        cited_by = int(rec.get("citedByCount") or 0)

        fallback_meta = {
            "openalex_id": "",
            "journal_name": journal_title,
            "journal_issn": issn,
            "subfield": (track.get("openalex_topic_hints") or [""])[0],
            "field": "",
            "cited_by_count": cited_by,
            "is_retracted": False,
            "authors": [],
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
        return {
            "id": wid,
            "track": tid,
            "stratum": "stratified_random",
            "score": score,
            "pmcid": pmcid,
            "doi": doi,
            "openalex_id": oa_meta.get("openalex_id") or "",
            "title": title,
            "pub_year": pub_year,
            "journal_name": oa_meta.get("journal_name") or journal_title,
            "journal_issn": oa_meta.get("journal_issn") or issn,
            "subfield": oa_meta.get("subfield") or (track.get("openalex_topic_hints") or [""])[0],
            "cited_by_count": max(cited_by, int(oa_meta.get("cited_by_count") or 0)),
            "is_retracted": bool(oa_meta.get("is_retracted", False)),
            "authors": oa_meta.get("authors") or [],
            "institutions": oa_meta.get("institutions") or [],
            "funders": oa_meta.get("funders") or [],
            "editors": jats_meta.get("editors") or [],
            "review_timeline": jats_meta.get("review_timeline"),
            "nct_ids": jats_meta.get("nct_ids") or [],
            "data_deposit_urls": jats_meta.get("data_deposit_urls") or [],
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        new_epmc_works = list(ex.map(_enrich_one, raw_candidates))

    merged_by_id: dict[str, dict[str, Any]] = {}
    for w in preserved_works:
        merged_by_id[w["id"]] = w
    for w in new_epmc_works:
        if w["id"] not in merged_by_id:
            merged_by_id[w["id"]] = w

    works = sorted(merged_by_id.values(), key=lambda w: (w["track"], -int(w.get("score", 0)), w["id"]))

    if not dry_run:
        payload = {
            "schema": "academic-audit-works.v1",
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "works": works,
        }
        works_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    return works


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest stratified open-access works across all six tracks.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--limit-per-track", type=int, default=8)
    parser.add_argument("--enrich-jats", action="store_true", help="Also download JATS XML to extract editors/NCTs")
    parser.add_argument("--skip-openalex", action="store_true", help="Use fast Europe PMC metadata without OpenAlex per-DOI lookups")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    works = ingest_cohort(
        root=Path(args.root),
        limit_per_track=args.limit_per_track,
        enrich_jats=args.enrich_jats,
        dry_run=args.dry_run,
        skip_openalex=args.skip_openalex,
    )
    print(f"Ingested {len(works)} open-access works across 6 tracks (dry_run={args.dry_run})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
