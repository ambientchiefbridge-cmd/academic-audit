#!/usr/bin/env python3
"""Stratified open-access cohort ingestor querying Europe PMC (core US-academic metadata) across all six tracks."""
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
ORCID_RE = re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[0-9X]\b")
US_GEO_RE = re.compile(
    r"(?:\bUnited States(?: of America)?\b|\bU\.?S\.?A\.?\b|"
    r",\s*(?:AL|AK|AZ|AR|CA|CO|CT|DE|DC|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY)(?:\s+\d{5})?(?:[.,;\s]|$)|"
    r"\.edu\b)"
)
ACADEMIC_INST_RE = re.compile(
    r"\b(?:University|Univ\.|College|Institute|School of|Medical Center|Health System|Hospital|Clinic|"
    r"Laboratory|Center for|Department of|Division of|Polytechnic|Caltech|MIT|UCLA|UCSF|UCSD|NYU|UNC|USC|"
    r"UPenn|UMich|UT Southwestern|MD Anderson|Memorial Sloan Kettering|Mayo Clinic|Cleveland Clinic|"
    r"Broad Institute|Salk Institute|Scripps Research|Fred Hutchinson|Dana-Farber|Brigham and Women's|"
    r"Massachusetts General|Johns Hopkins|Mount Sinai|Cedars-Sinai|Vanderbilt|Stanford|Harvard|Yale|"
    r"Princeton|Columbia|Cornell|Duke|Northwestern|Berkeley)\b",
    re.IGNORECASE,
)
INST_CLAUSE_RE = re.compile(
    r"\b(?:University[^,;]*|[^,;]*University|[^,;]*College[^,;]*|[^,;]*Institute[^,;]*|"
    r"[^,;]*School of Medicine|[^,;]*School of Public Health|Mayo Clinic|Cleveland Clinic|"
    r"Memorial Sloan Kettering[^,;]*|MD Anderson[^,;]*|Massachusetts General Hospital|"
    r"Brigham and Women's Hospital|Johns Hopkins[^,;]*|Fred Hutchinson[^,;]*|Dana-Farber[^,;]*|"
    r"Broad Institute|Salk Institute|Scripps Research|Mount Sinai[^,;]*|Cedars-Sinai[^,;]*)\b",
    re.IGNORECASE,
)
DEPT_PREFIX_RE = re.compile(
    r"^(?:Department|Dept\.?|Division|Section|Program|Center|Centre|Unit|Laboratory|Lab|Office|Faculty)\s+of\s+[^,]+$",
    re.IGNORECASE,
)


def _slug_work_id(pmcid: str, track: str) -> str:
    clean = re.sub(r"[^a-z0-9]+", "-", pmcid.lower()).strip("-")
    prefix = track.split("-")[0][:4]
    return f"{prefix}-{clean}"


def _clean_text(s: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", str(s or ""))).split())


def _is_us_academic_aff(aff: str) -> bool:
    txt = _clean_text(aff)
    if not txt:
        return False
    return bool(US_GEO_RE.search(txt) and ACADEMIC_INST_RE.search(txt))


def _extract_institution_name(aff: str) -> str:
    txt = _clean_text(aff)
    parts = [p.strip(" .;") for p in re.split(r"[,;]", txt) if p.strip(" .;")]
    for part in parts:
        if DEPT_PREFIX_RE.match(part):
            continue
        m = INST_CLAUSE_RE.search(part)
        if m:
            cand = re.sub(r"\s+\d{5}(?:-\d{4})?$", "", part).strip(" .;-")
            if 4 <= len(cand) <= 120:
                return cand
    for part in parts:
        if ACADEMIC_INST_RE.search(part) and not DEPT_PREFIX_RE.match(part):
            cand = re.sub(r"\s+\d{5}(?:-\d{4})?$", "", part).strip(" .;-")
            if 4 <= len(cand) <= 120:
                return cand
    return txt[:110].strip(" .;,")


def _author_affs(author_obj: dict[str, Any]) -> list[str]:
    details = (author_obj.get("authorAffiliationDetailsList") or {}).get("authorAffiliation") or []
    out: list[str] = []
    for item in details:
        a = _clean_text(item.get("affiliation") or "")
        if a:
            out.append(a)
    return out


def _extract_us_academic_core_meta(
    rec: dict[str, Any],
    require_us_academic: bool = True,
) -> dict[str, Any] | None:
    """Verify lead/senior US academic authorship and extract ORCIDs, US institutions, and grant funders."""
    top_aff = _clean_text(rec.get("affiliation") or "")
    raw_authors = (rec.get("authorList") or {}).get("author") or []

    first_affs = _author_affs(raw_authors[0]) if raw_authors else []
    last_affs = _author_affs(raw_authors[-1]) if len(raw_authors) > 1 else []
    lead_senior_affs = ([top_aff] if top_aff else []) + first_affs + last_affs

    has_us_lead_or_senior = any(_is_us_academic_aff(a) for a in lead_senior_affs)
    if require_us_academic and not has_us_lead_or_senior:
        return None

    # Collect up to 4 unique clean US institutions (prioritizing lead/senior affiliations)
    all_us_affs = [a for a in lead_senior_affs if _is_us_academic_aff(a)]
    if len(all_us_affs) < 4:
        for au in raw_authors[1:-1]:
            for a in _author_affs(au):
                if _is_us_academic_aff(a):
                    all_us_affs.append(a)
                    if len(all_us_affs) >= 8:
                        break
            if len(all_us_affs) >= 8:
                break

    institutions: list[dict[str, Any]] = []
    seen_insts: set[str] = set()
    for a in all_us_affs:
        iname = _extract_institution_name(a)
        key = iname.lower()
        if iname and key not in seen_insts:
            seen_insts.add(key)
            institutions.append({"name": iname, "ror": None})
            if len(institutions) >= 4:
                break

    if require_us_academic and not institutions:
        return None

    # Extract up to 5 structured authors (first 4 + last/senior author if >4) with ORCIDs
    n_auth = len(raw_authors)
    if n_auth <= 5:
        selected_indices = list(range(n_auth))
    else:
        selected_indices = [0, 1, 2, 3, n_auth - 1]

    authors: list[dict[str, Any]] = []
    for idx in selected_indices:
        au = raw_authors[idx]
        first_n = _clean_text(au.get("firstName") or "")
        last_n = _clean_text(au.get("lastName") or "")
        full_n = _clean_text(au.get("fullName") or "")
        name = f"{first_n} {last_n}".strip() if (first_n and last_n) else full_n
        if not name or len(name) > 100:
            continue
        orcid = None
        aid = au.get("authorId") or {}
        if str(aid.get("type") or "").upper() == "ORCID":
            m_orc = ORCID_RE.search(str(aid.get("value") or ""))
            if m_orc:
                orcid = m_orc.group(0)
        if idx == 0:
            pos = "first"
        elif idx == n_auth - 1 and n_auth > 1:
            pos = "last"
        else:
            pos = "middle"
        authors.append({"name": name, "orcid": orcid, "position": pos})

    # Extract up to 6 unique grant agencies
    funders: list[str] = []
    seen_funders: set[str] = set()
    for gr in ((rec.get("grantsList") or {}).get("grant") or []):
        agency = _clean_text(gr.get("agency") or "")
        if agency and len(agency) <= 100 and agency.lower() not in seen_funders:
            seen_funders.add(agency.lower())
            funders.append(agency)
            if len(funders) >= 6:
                break

    return {
        "authors": authors,
        "institutions": institutions,
        "funders": funders,
    }


def _search_europe_pmc_paginated(
    query: str,
    max_results: int,
    sort: str = "",
    result_type: str = "core",
    existing_pmcids: frozenset[str] = frozenset(),
) -> list[dict[str, Any]]:
    collected: list[dict[str, Any]] = []
    local_seen: set[str] = set()
    cursor = "*"
    page_cap = 250 if result_type == "core" else 1000
    page_size = min(page_cap, max(50, max_results))
    max_pages = min(10, max(2, (max_results + page_size - 1) // page_size + 4))

    for _ in range(max_pages):
        if len(collected) >= max_results:
            break
        qparams: dict[str, str] = {
            "query": query,
            "format": "json",
            "resultType": result_type,
            "pageSize": str(page_size),
            "cursorMark": cursor,
        }
        if sort:
            qparams["sort"] = sort
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{urllib.parse.urlencode(qparams)}"
        raw = _http_get(url, timeout=40, retries=2)
        data = json.loads(raw.decode("utf-8"))
        batch = list((data.get("resultList") or {}).get("result") or [])
        if not batch:
            break
        for rec in batch:
            pmc = str(rec.get("pmcid") or "").strip().upper()
            if pmc and (pmc in existing_pmcids or pmc in local_seen):
                continue
            if pmc:
                local_seen.add(pmc)
            collected.append(rec)
        next_cursor = str(data.get("nextCursorMark") or "").strip()
        if not next_cursor or next_cursor == cursor:
            break
        cursor = next_cursor
    return collected


def _extract_openalex_enrichment(oa: dict[str, Any], max_authors: int = 200) -> dict[str, Any]:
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


def _fetch_track_records(
    track: dict[str, Any],
    limit_per_track: int,
    existing_pmcids: frozenset[str] = frozenset(),
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    tid = track["id"]
    subqueries = [str(q).strip() for q in (track.get("epmc_subqueries") or []) if str(q).strip()]
    if not subqueries:
        subqueries = [str(track["epmc_query"]).strip()]

    # Query newest orthogonal subqueries first so incremental waves hit fresh pages immediately.
    ordered_subqueries = list(reversed(subqueries))
    n_sub = len(ordered_subqueries)
    base_quota = max(50, (limit_per_track + n_sub - 1) // n_sub)
    records: list[dict[str, Any]] = []
    track_seen = set(existing_pmcids)
    for idx, sq in enumerate(ordered_subqueries):
        sort_val = "CITED desc" if idx in (0, 1) else ""
        fetch_n = min(1250, max(150, int(base_quota * 1.9)))
        try:
            batch = _search_europe_pmc_paginated(
                sq,
                max_results=fetch_n,
                sort=sort_val,
                result_type="core",
                existing_pmcids=frozenset(track_seen),
            )
            for r in batch:
                pmc = str(r.get("pmcid") or "").strip().upper()
                if pmc:
                    track_seen.add(pmc)
            print(f"  [{tid:16s}] subquery {idx + 1}/{n_sub} (sort={sort_val or 'default'}): fetched {len(batch)} unseen core rows", flush=True)
            records.extend(batch)
        except Exception as exc:
            print(f"  [{tid:16s}] subquery {idx + 1}/{n_sub} failed: {exc}", flush=True)
    return track, records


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


def _trim_round_robin_to_budget(
    preserved_works: list[dict[str, Any]],
    new_works: list[dict[str, Any]],
    max_catalog_bytes: int,
) -> list[dict[str, Any]]:
    """Trim newly appended works evenly across tracks only if total serialized JSON exceeds max_catalog_bytes."""
    def _size_of(cand: list[dict[str, Any]]) -> int:
        payload = {
            "schema": "academic-audit-works.v1",
            "generated_at_utc": "2026-01-01T00:00:00Z",
            "works": preserved_works + cand,
        }
        return len(_serialize_works_json(payload).encode("utf-8"))

    if max_catalog_bytes <= 0 or _size_of(new_works) <= max_catalog_bytes:
        return new_works

    by_track: dict[str, list[dict[str, Any]]] = {}
    for w in new_works:
        by_track.setdefault(str(w.get("track") or ""), []).append(w)
    # Keep highest-scoring works first per track
    for t in by_track:
        by_track[t].sort(key=lambda w: (-int(w.get("score", 0)), w["id"]))

    lo, hi = 0, max((len(v) for v in by_track.values()), default=0)
    best_k = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        cand = [w for t in sorted(by_track) for w in by_track[t][:mid]]
        if _size_of(cand) <= max_catalog_bytes:
            best_k = mid
            lo = mid + 1
        else:
            hi = mid - 1
    trimmed = [w for t in sorted(by_track) for w in by_track[t][:best_k]]
    print(
        f"Trimmed newly appended works evenly to {best_k}/track ({len(trimmed)} total new works) to stay within {max_catalog_bytes:,} bytes.",
        flush=True,
    )
    return trimmed


def ingest_cohort(
    root: Path,
    limit_per_track: int = 8,
    enrich_jats: bool = False,
    dry_run: bool = False,
    skip_openalex: bool = False,
    allow_global: bool = False,
    max_catalog_bytes: int = 48_000_000,
) -> list[dict[str, Any]]:
    tracks_data = json.loads((root / "catalog" / "tracks.json").read_text(encoding="utf-8"))
    tracks = [t for t in (tracks_data.get("tracks") or []) if str(t.get("epmc_query") or "").strip()]
    cache_dir = root / ".desk" / "cache" / "_ingest"

    works_path = root / "catalog" / "works.json"
    existing_data = json.loads(works_path.read_text(encoding="utf-8")) if works_path.is_file() else {"works": []}
    preserved_works = list(existing_data.get("works") or [])

    seen_ids: set[str] = {str(w.get("id") or "") for w in preserved_works if w.get("id")}
    seen_pmcids: set[str] = {str(w.get("pmcid") or "").strip().upper() for w in preserved_works if w.get("pmcid")}
    seen_dois: set[str] = {normalize_doi(str(w.get("doi") or "")) for w in preserved_works if w.get("doi")}
    frozen_existing_pmcids = frozenset(seen_pmcids)

    with concurrent.futures.ThreadPoolExecutor(max_workers=min(6, max(1, len(tracks)))) as ex:
        track_batches = list(
            ex.map(lambda tr: _fetch_track_records(tr, limit_per_track, frozen_existing_pmcids), tracks)
        )

    raw_candidates: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    for track, results in track_batches:
        tid = track["id"]
        added = 0
        us_filtered_out = 0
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

            pub_type_raw = rec.get("pubType") or ((rec.get("pubTypeList") or {}).get("pubType") or [])
            pub_type = " ".join(str(x) for x in pub_type_raw).lower() if isinstance(pub_type_raw, list) else str(pub_type_raw).lower()
            if any(bad in pub_type for bad in ("retracted", "erratum", "published erratum", "corrigendum", "review")):
                if "peer-review" not in pub_type:
                    continue

            title = _clean_text(rec.get("title") or "")
            if not (10 <= len(title) <= 385) or NOISE_TITLE_RE.match(title):
                continue

            jinfo_j = (rec.get("journalInfo") or {}).get("journal") or {}
            journal_title = _clean_text(rec.get("journalTitle") or jinfo_j.get("title") or "")
            if not (1 <= len(journal_title) <= 195):
                continue

            pub_year_s = str(rec.get("pubYear") or "").strip()
            if not pub_year_s.isdigit():
                continue
            pub_year = int(pub_year_s)
            if not (1995 <= pub_year <= 2026):
                continue

            core_meta = _extract_us_academic_core_meta(rec, require_us_academic=not allow_global)
            if core_meta is None:
                us_filtered_out += 1
                continue

            seen_ids.add(wid)
            seen_pmcids.add(pmcid)
            seen_dois.add(ndoi)
            raw_candidates.append((track, rec, core_meta))
            added += 1
        print(
            f"  [{tid:16s}] selected {added} verified US-academic works (filtered_non_us_lead={us_filtered_out})",
            flush=True,
        )

    def _enrich_one(triple: tuple[dict[str, Any], dict[str, Any], dict[str, Any]]) -> dict[str, Any] | None:
        track, rec, core_meta = triple
        tid = track["id"]
        pmcid = str(rec.get("pmcid") or "").strip().upper()
        doi = str(rec.get("doi") or "").strip()
        title = _clean_text(rec.get("title") or "")
        jinfo_j = (rec.get("journalInfo") or {}).get("journal") or {}
        journal_title = _clean_text(rec.get("journalTitle") or jinfo_j.get("title") or "")
        issn = str(
            rec.get("journalIssn") or jinfo_j.get("issn") or jinfo_j.get("essn") or ""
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
            "authors": core_meta["authors"],
            "institutions": core_meta["institutions"],
            "funders": core_meta["funders"],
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
            "authors": oa_meta.get("authors") or core_meta["authors"],
            "institutions": oa_meta.get("institutions") or core_meta["institutions"],
            "funders": oa_meta.get("funders") or core_meta["funders"],
            "editors": jats_meta.get("editors") or [],
            "review_timeline": jats_meta.get("review_timeline"),
            "nct_ids": jats_meta.get("nct_ids") or [],
            "data_deposit_urls": jats_meta.get("data_deposit_urls") or [],
        }
        if scan_text(json.dumps(work_obj, ensure_ascii=False), check_intent_language=False):
            return None
        return work_obj

    if skip_openalex and not enrich_jats:
        new_epmc_works = [w for w in (_enrich_one(t) for t in raw_candidates) if w is not None]
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            new_epmc_works = [w for w in ex.map(_enrich_one, raw_candidates) if w is not None]

    new_epmc_works.sort(key=lambda w: (w["track"], -int(w.get("score", 0)), w["id"]))
    if max_catalog_bytes > 0:
        new_epmc_works = _trim_round_robin_to_budget(preserved_works, new_epmc_works, max_catalog_bytes)
    works = preserved_works + new_epmc_works

    if not dry_run:
        payload = {
            "schema": "academic-audit-works.v1",
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "works": works,
        }
        works_path.write_text(_serialize_works_json(payload), encoding="utf-8", newline="\n")

    orcid_works = sum(1 for w in new_epmc_works if any(a.get("orcid") for a in (w.get("authors") or [])))
    funded_works = sum(1 for w in new_epmc_works if w.get("funders"))
    print(
        f"Preserved {len(preserved_works)} existing works + appended {len(new_epmc_works)} US-academic works "
        f"(with_orcid={orcid_works}, with_funders={funded_works}, total={len(works)}, dry_run={dry_run})",
        flush=True,
    )
    return works


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest stratified US-academic open-access works across all six tracks.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--limit-per-track", type=int, default=8)
    parser.add_argument("--enrich-jats", action="store_true", help="Also download JATS XML to extract editors/NCTs")
    parser.add_argument("--skip-openalex", action="store_true", help="Use fast Europe PMC core metadata without OpenAlex per-DOI lookups")
    parser.add_argument("--allow-global", action="store_true", help="Allow non-US lead/senior authors instead of enforcing US academic authorship")
    parser.add_argument("--max-catalog-bytes", type=int, default=48_000_000, help="Hard byte ceiling for catalog/works.json (0 disables trimming)")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    ingest_cohort(
        root=Path(args.root),
        limit_per_track=args.limit_per_track,
        enrich_jats=args.enrich_jats,
        dry_run=args.dry_run,
        skip_openalex=args.skip_openalex,
        allow_global=args.allow_global,
        max_catalog_bytes=args.max_catalog_bytes,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
