#!/usr/bin/env python3
"""Expand catalog/works.json with empirical siblings of confirmed-finding authors and targeted reproducibility-crisis sleeves.

Queries NCBI PMC Open Access (esearch.fcgi) and OpenAlex batch APIs (zero Europe PMC dependency) to
append verified open-access works (stratum='community_added') without modifying or deleting any
existing entry in catalog/works.json:
  1. Flagged-actor sibling expansion: fetches unseen NCBI-OA empirical works by authors/teams with
     substantive FINDING_CONFIRMED audits (skipping non-empirical reporting guidelines).
  2. Reproducibility-crisis sleeve: targets 2005-2019 multi-experiment psychology/behavioral studies,
     open-data behavioral economics/social science (OSF/Dataverse/Dryad), and 2008-2021 high-citation
     preclinical cell/cancer biology studies.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import time
import urllib.parse
from typing import Any

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.source_anchor import _http_get, reconstruct_openalex_abstract  # noqa: E402
from ingest_cohort import (  # noqa: E402
    NOISE_TITLE_RE,
    _clean_text,
    _extract_openalex_enrichment,
    _slug_work_id,
)
from priority_scorer import (  # noqa: E402
    _load_audits_from_disk,
    compute_audit_finding_weight,
    is_non_empirical_work,
)
from safety_and_redact import scan_text  # noqa: E402
from verify_queue import PMCID_RE, WORK_ID_RE, normalize_doi  # noqa: E402

ORCID_FULL_RE = re.compile(r"^\d{4}-\d{4}-\d{4}-\d{3}[0-9X]$")
OA_PMCID_TAIL_RE = re.compile(r"(?:PMC)?(\d{4,10})/?$", re.IGNORECASE)
DATA_URL_HINT_RE = re.compile(
    r"https?://(?:osf\.io|zenodo\.org|datadryad\.org|figshare\.com|dataverse\.harvard\.edu|openicpsr\.org)/[^\s\"'<>)]+",
    re.IGNORECASE,
)

REPRO_CRISIS_SLEEVES: list[dict[str, Any]] = [
    {
        "name": "psych_multi_experiment_2005_2019",
        "track": "psych-behavior",
        "subfield": "Experimental and Social Psychology",
        "min_year": 2005,
        "max_year": 2019,
        "terms": [
            '("Experiment 1"[tw] AND "Experiment 2"[tw] AND ("psychology"[tw] OR "priming"[tw] OR "framing"[tw] OR "moral"[tw] OR "social"[tw] OR "decision"[tw]) AND 2005:2019[pdat])',
            '("Study 1"[tw] AND "Study 2"[tw] AND "Study 3"[tw] AND ("psychology"[tw] OR "behavioral"[tw] OR "judgment"[tw] OR "attitude"[tw]) AND 2005:2019[pdat])',
        ],
    },
    {
        "name": "open_data_behavioral_econ_social",
        "track": "applied-econ",
        "subfield": "Behavioral Economics and Social Data",
        "min_year": 2012,
        "max_year": 2023,
        "terms": [
            '(("osf.io" OR "dataverse" OR "datadryad") AND ("experiment"[tw] OR "randomized"[tw] OR "difference-in-differences"[tw] OR "regression"[tw]) AND ("economic"[tw] OR "policy"[tw] OR "behavioral"[tw] OR "incentive"[tw]) AND 2012:2023[pdat])',
        ],
    },
    {
        "name": "preclinical_cancer_cell_bio_2008_2021",
        "track": "preclinical-bio",
        "subfield": "Preclinical Cancer and Cell Biology",
        "min_year": 2008,
        "max_year": 2021,
        "terms": [
            '(("western blot" OR "immunoblot") AND ("xenograft"[tw] OR "apoptosis"[tw] OR "proliferation"[tw]) AND ("Cancer Res"[jour] OR "Oncogene"[jour] OR "Proc Natl Acad Sci U S A"[jour] OR "eLife"[jour] OR "Cell Rep"[jour] OR "PLoS Biol"[jour] OR "J Biol Chem"[jour]) AND 2008:2021[pdat])',
            '(("western blot" OR "immunoblot") AND ("cell viability"[tw] OR "MTT assay"[tw] OR "tumor volume"[tw]) AND ("PLoS One"[jour] OR "Sci Rep"[jour] OR "Nat Commun"[jour]) AND 2010:2020[pdat])',
        ],
    },
]


def _extract_pmcid_from_openalex(oa_work: dict[str, Any]) -> str:
    raw_pmc = str((oa_work.get("ids") or {}).get("pmcid") or "").strip()
    if not raw_pmc:
        return ""
    m = OA_PMCID_TAIL_RE.search(raw_pmc)
    return f"PMC{m.group(1)}" if m else ""


def _ncbi_pmc_oa_search(term: str, retmax: int = 70) -> list[str]:
    """Query NCBI PMC esearch restricted strictly to open access[filter] downloadable XML works."""
    full_term = f"open access[filter] AND {term}"
    qparams = {
        "db": "pmc",
        "term": full_term,
        "retmax": str(max(1, min(200, int(retmax)))),
        "retmode": "json",
        "sort": "relevance",
    }
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?{urllib.parse.urlencode(qparams)}"
    raw = _http_get(url, timeout=20, retries=1)
    time.sleep(0.35)
    data = json.loads(raw.decode("utf-8"))
    idlist = (data.get("esearchresult") or {}).get("idlist") or []
    return [f"PMC{str(uid).removeprefix('PMC')}" for uid in idlist if str(uid).strip()]


def _filter_ncbi_oa_pmcids(pmcids: list[str]) -> set[str]:
    """Batch-verify which candidate PMCIDs belong to NCBI PMC's downloadable Open Access XML subset."""
    verified: set[str] = set()
    clean = sorted({p.strip().upper() for p in pmcids if PMCID_RE.fullmatch(p.strip().upper())})
    for idx in range(0, len(clean), 40):
        chunk = clean[idx : idx + 40]
        uid_expr = " OR ".join(f"{p.removeprefix('PMC')}[uid]" for p in chunk)
        try:
            hits = _ncbi_pmc_oa_search(f"({uid_expr})", retmax=len(chunk))
            verified.update(hits)
        except Exception as exc:
            print(f"  [ncbi-oa-verify] chunk failed: {exc}", flush=True)
    return verified


def _openalex_batch_by_pmcids(pmcids: list[str]) -> list[dict[str, Any]]:
    """Fetch OpenAlex work metadata in batches of 35 PMCIDs."""
    results: list[dict[str, Any]] = []
    clean = [p.strip().upper() for p in pmcids if PMCID_RE.fullmatch(p.strip().upper())]
    for idx in range(0, len(clean), 35):
        chunk = clean[idx : idx + 35]
        qparams = {
            "filter": "pmcid:" + "|".join(chunk),
            "per-page": "50",
        }
        url = f"https://api.openalex.org/works?{urllib.parse.urlencode(qparams)}"
        try:
            raw = _http_get(url, timeout=20, retries=1)
            data = json.loads(raw.decode("utf-8"))
            results.extend(data.get("results") or [])
        except Exception as exc:
            print(f"  [openalex-batch] chunk failed: {exc}", flush=True)
    return results


def _has_us_academic_authorship(oa_work: dict[str, Any]) -> bool:
    authorships = oa_work.get("authorships") or []
    if not authorships:
        return False
    lead_senior = [authorships[0]] + ([authorships[-1]] if len(authorships) > 1 else [])
    for au in lead_senior:
        if "US" in (au.get("countries") or []):
            return True
        for inst in au.get("institutions") or []:
            if str(inst.get("country_code") or "").upper() == "US":
                return True
    return False


def _openalex_work_to_catalog_entry(
    oa_work: dict[str, Any],
    track: str,
    subfield_hint: str,
    seen_ids: set[str],
    seen_pmcids: set[str],
    seen_dois: set[str],
    require_us: bool = True,
    min_year: int = 1995,
    max_year: int = 2026,
    source_tag: str = "",
) -> dict[str, Any] | None:
    if oa_work.get("is_retracted"):
        return None
    wtype = str(oa_work.get("type") or "").lower()
    if wtype in ("review", "editorial", "erratum", "retraction", "letter", "paratext"):
        return None
    pmcid = _extract_pmcid_from_openalex(oa_work)
    if not pmcid or not PMCID_RE.fullmatch(pmcid) or pmcid in seen_pmcids:
        return None

    doi = str(oa_work.get("doi") or "").removeprefix("https://doi.org/").removeprefix("http://doi.org/").strip()
    ndoi = normalize_doi(doi)
    if ndoi and ndoi in seen_dois:
        return None

    wid = _slug_work_id(pmcid, track)
    if not WORK_ID_RE.fullmatch(wid) or wid in seen_ids:
        return None

    title = _clean_text(oa_work.get("title") or "")
    if not (10 <= len(title) <= 385) or NOISE_TITLE_RE.match(title):
        return None

    pub_year = int(oa_work.get("publication_year") or 0)
    if not (min_year <= pub_year <= max_year):
        return None

    if require_us and not _has_us_academic_authorship(oa_work):
        return None

    oa_meta = _extract_openalex_enrichment(oa_work, max_authors=8)
    journal_name = _clean_text(oa_meta.get("journal_name") or "")[:195]
    if not journal_name:
        journal_name = "Open Access Journal"
    if is_non_empirical_work(title, journal_name):
        return None

    cited_by = max(0, int(oa_meta.get("cited_by_count") or 0))
    score = max(55, min(92, 60 + int(min(cited_by, 320) / 10)))

    abstract_txt = reconstruct_openalex_abstract(oa_work.get("abstract_inverted_index"))
    deposit_urls = sorted(set(DATA_URL_HINT_RE.findall(abstract_txt)))[:4]

    work_obj: dict[str, Any] = {
        "id": wid,
        "track": track,
        "stratum": "community_added",
        "score": score,
        "pmcid": pmcid,
        "doi": doi,
        "openalex_id": oa_meta.get("openalex_id") or "",
        "title": title,
        "pub_year": pub_year,
        "journal_name": journal_name,
        "journal_issn": oa_meta.get("journal_issn") or "",
        "subfield": oa_meta.get("subfield") or subfield_hint,
        "cited_by_count": cited_by,
        "is_retracted": False,
        "authors": oa_meta.get("authors") or [],
        "institutions": oa_meta.get("institutions") or [],
        "funders": oa_meta.get("funders") or [],
        "editors": [],
        "review_timeline": {"received_date": None, "accepted_date": None, "published_date": None, "turnaround_days": None},
        "nct_ids": [],
        "data_deposit_urls": deposit_urls,
    }
    if source_tag:
        work_obj["ingestion_sleeve"] = source_tag
    if scan_text(json.dumps(work_obj, ensure_ascii=False), check_intent_language=False):
        return None

    seen_ids.add(wid)
    seen_pmcids.add(pmcid)
    if ndoi:
        seen_dois.add(ndoi)
    return work_obj


def expand_flagged_actor_siblings(
    root: Path,
    seen_ids: set[str],
    seen_pmcids: set[str],
    seen_dois: set[str],
    audit_id: str = "",
    max_per_audit: int = 3,
    max_total: int = 24,
) -> list[dict[str, Any]]:
    """Fetch unseen NCBI-OA empirical sibling works by authors of substantive FINDING_CONFIRMED audits via OpenAlex."""
    audits = _load_audits_from_disk(root)
    if audit_id:
        audits = [a for a in audits if a.get("work_id") == audit_id]

    target_audits = [
        a for a in audits
        if a.get("effective_verdict") == "FINDING_CONFIRMED"
        and compute_audit_finding_weight(a) >= 0.9
        and str(a.get("track") or "") not in ("humanities", "law-reviews")
    ]
    target_audits.sort(key=lambda a: (-compute_audit_finding_weight(a), str(a.get("work_id") or "")))

    orcid_to_audit: dict[str, dict[str, Any]] = {}
    name_queries: list[tuple[str, dict[str, Any]]] = []
    for aud in target_audits:
        authors = list(aud.get("authors") or [])
        if not authors:
            continue
        focus = [authors[0]] + ([authors[-1]] if len(authors) > 1 else [])
        found_orcid = False
        for au in focus:
            if isinstance(au, dict):
                orc = str(au.get("orcid") or "").removeprefix("https://orcid.org/").strip()
                aname = str(au.get("name") or "").strip()
            else:
                orc = ""
                aname = str(au or "").strip()
            if orc and ORCID_FULL_RE.fullmatch(orc):
                orcid_to_audit.setdefault(orc, aud)
                found_orcid = True
            elif not found_orcid and aname and len(aname.split()) >= 2 and len(aname) >= 8:
                name_queries.append((aname, aud))

    candidates: list[tuple[dict[str, Any], dict[str, Any]]] = []
    orcids = list(orcid_to_audit.keys())
    for idx in range(0, len(orcids), 8):
        chunk = orcids[idx : idx + 8]
        qparams = {
            "filter": f"authorships.author.orcid:{'|'.join(chunk)},has_pmcid:true,is_oa:true,is_retracted:false",
            "sort": "cited_by_count:desc",
            "per-page": "50",
        }
        url = f"https://api.openalex.org/works?{urllib.parse.urlencode(qparams)}"
        try:
            raw = _http_get(url, timeout=20, retries=1)
            for oa_w in json.loads(raw.decode("utf-8")).get("results") or []:
                matched_aud = None
                for au in oa_w.get("authorships") or []:
                    a_orc = str((au.get("author") or {}).get("orcid") or "").removeprefix("https://orcid.org/").strip()
                    if a_orc in orcid_to_audit:
                        matched_aud = orcid_to_audit[a_orc]
                        break
                if matched_aud is not None:
                    candidates.append((oa_w, matched_aud))
        except Exception as exc:
            print(f"  [sibling-orcid] batch failed: {exc}", flush=True)

    # Also handle substantive audits whose lead/senior authors lacked ORCIDs
    for aname, aud in name_queries[:6]:
        qparams = {
            "filter": f"raw_author_name.search:{aname},has_pmcid:true,is_oa:true,is_retracted:false",
            "sort": "cited_by_count:desc",
            "per-page": "10",
        }
        url = f"https://api.openalex.org/works?{urllib.parse.urlencode(qparams)}"
        try:
            raw = _http_get(url, timeout=15, retries=1)
            for oa_w in json.loads(raw.decode("utf-8")).get("results") or []:
                candidates.append((oa_w, aud))
        except Exception as exc:
            print(f"  [sibling-name] {aname} failed: {exc}", flush=True)

    cand_pmcids = [
        p for oa_w, _ in candidates
        if (p := _extract_pmcid_from_openalex(oa_w)) and p not in seen_pmcids
    ]
    verified_oa_pmcids = _filter_ncbi_oa_pmcids(cand_pmcids) if cand_pmcids else set()

    added: list[dict[str, Any]] = []
    per_audit_counts: dict[str, int] = {}
    for oa_w, aud in candidates:
        if len(added) >= max_total:
            break
        awid = str(aud.get("work_id") or "")
        if per_audit_counts.get(awid, 0) >= max_per_audit:
            continue
        pmcid = _extract_pmcid_from_openalex(oa_w)
        if not pmcid or pmcid not in verified_oa_pmcids:
            continue
        w = _openalex_work_to_catalog_entry(
            oa_w,
            track=str(aud.get("track") or "psych-behavior"),
            subfield_hint=str(aud.get("subfield") or aud.get("track") or "Psychology"),
            seen_ids=seen_ids,
            seen_pmcids=seen_pmcids,
            seen_dois=seen_dois,
            require_us=False,
            source_tag=f"flagged_sibling:{awid}",
        )
        if w is not None:
            added.append(w)
            per_audit_counts[awid] = per_audit_counts.get(awid, 0) + 1

    print(
        f"Expanded {len(added)} verified NCBI-OA empirical sibling works from {len(target_audits)} substantive findings.",
        flush=True,
    )
    return added


def ingest_repro_crisis_sleeve(
    seen_ids: set[str],
    seen_pmcids: set[str],
    seen_dois: set[str],
    limit_psych: int = 25,
    limit_open_data: int = 15,
    limit_preclin: int = 20,
) -> list[dict[str, Any]]:
    """Fetch targeted reproducibility-crisis NCBI-OA empirical works enriched with OpenAlex metadata."""
    quotas = {
        "psych_multi_experiment_2005_2019": max(0, int(limit_psych)),
        "open_data_behavioral_econ_social": max(0, int(limit_open_data)),
        "preclinical_cancer_cell_bio_2008_2021": max(0, int(limit_preclin)),
    }
    added: list[dict[str, Any]] = []
    for sleeve in REPRO_CRISIS_SLEEVES:
        sname = sleeve["name"]
        quota = quotas.get(sname, 15)
        if quota <= 0:
            continue
        unseen_pmcids: list[str] = []
        local_seen: set[str] = set()
        for term in sleeve["terms"]:
            try:
                hits = _ncbi_pmc_oa_search(term, retmax=max(50, quota * 3))
            except Exception as exc:
                print(f"  [{sname}] NCBI search failed: {exc}", flush=True)
                continue
            for p in hits:
                if p not in seen_pmcids and p not in local_seen:
                    local_seen.add(p)
                    unseen_pmcids.append(p)
        oa_works = _openalex_batch_by_pmcids(unseen_pmcids[: max(70, quota * 4)])
        oa_works.sort(key=lambda x: -int(x.get("cited_by_count") or 0))
        got = 0
        for oa_w in oa_works:
            if got >= quota:
                break
            w = _openalex_work_to_catalog_entry(
                oa_w,
                track=sleeve["track"],
                subfield_hint=sleeve["subfield"],
                seen_ids=seen_ids,
                seen_pmcids=seen_pmcids,
                seen_dois=seen_dois,
                require_us=True,
                min_year=int(sleeve["min_year"]),
                max_year=int(sleeve["max_year"]),
                source_tag=sname,
            )
            if w is not None:
                added.append(w)
                got += 1
        print(f"  [{sname}] appended {got} verified NCBI-OA works ({sleeve['track']})", flush=True)
    return added


def run_ingestion(
    root: Path,
    expand_only: bool = False,
    audit_id: str = "",
    max_sibling_total: int = 24,
    limit_psych: int = 25,
    limit_open_data: int = 15,
    limit_preclin: int = 20,
    max_catalog_bytes: int = 92_000_000,
    dry_run: bool = False,
) -> list[dict[str, Any]]:
    works_path = root / "catalog" / "works.json"
    existing_data = json.loads(works_path.read_text(encoding="utf-8")) if works_path.is_file() else {"works": []}
    preserved = list(existing_data.get("works") or [])

    seen_ids = {str(w.get("id") or "") for w in preserved if w.get("id")}
    seen_pmcids = {str(w.get("pmcid") or "").strip().upper() for w in preserved if w.get("pmcid")}
    seen_dois = {normalize_doi(str(w.get("doi") or "")) for w in preserved if w.get("doi")}

    new_works: list[dict[str, Any]] = []
    new_works.extend(
        expand_flagged_actor_siblings(
            root=root,
            seen_ids=seen_ids,
            seen_pmcids=seen_pmcids,
            seen_dois=seen_dois,
            audit_id=audit_id,
            max_per_audit=3,
            max_total=max_sibling_total,
        )
    )
    if not expand_only:
        new_works.extend(
            ingest_repro_crisis_sleeve(
                seen_ids=seen_ids,
                seen_pmcids=seen_pmcids,
                seen_dois=seen_dois,
                limit_psych=limit_psych,
                limit_open_data=limit_open_data,
                limit_preclin=limit_preclin,
            )
        )

    if not new_works:
        print("No new works found to append.", flush=True)
        return []

    final_works = preserved + new_works
    payload = {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "works": final_works,
    }
    serialized = (json.dumps(payload, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    if max_catalog_bytes > 0 and len(serialized) > max_catalog_bytes:
        raise RuntimeError(
            f"Refusing to exceed max_catalog_bytes ({len(serialized):,} > {max_catalog_bytes:,}); existing works untouched."
        )

    if not dry_run:
        works_path.write_bytes(serialized)
    print(
        f"Preserved {len(preserved)} existing works + appended {len(new_works)} new works "
        f"(total={len(final_works)}, bytes={len(serialized):,}, dry_run={dry_run})",
        flush=True,
    )
    return new_works


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Expand catalog with flagged-actor siblings and reproducibility-crisis targets.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--expand-only", action="store_true", help="Only expand sibling works for confirmed substantive findings")
    parser.add_argument("--audit-id", default="", help="Restrict sibling expansion to a single audit work_id")
    parser.add_argument("--max-total", type=int, default=24, help="Max sibling works to append")
    parser.add_argument("--limit-psych", type=int, default=25)
    parser.add_argument("--limit-open-data", type=int, default=15)
    parser.add_argument("--limit-preclin", type=int, default=20)
    parser.add_argument("--max-catalog-bytes", type=int, default=92_000_000)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    run_ingestion(
        root=Path(args.root),
        expand_only=args.expand_only,
        audit_id=args.audit_id,
        max_sibling_total=args.max_total,
        limit_psych=args.limit_psych,
        limit_open_data=args.limit_open_data,
        limit_preclin=args.limit_preclin,
        max_catalog_bytes=args.max_catalog_bytes,
        dry_run=args.dry_run,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
