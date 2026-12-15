#!/usr/bin/env python3
"""Ingest and triage flagship The Lancet (2016-2026) PMC Open Access articles.

Supports two sub-workflows (or both together):
1. `--ingest`: Query NCBI PubMed for all open-access PMC articles in flagship *The Lancet*
   (ISSN 0140-6736, 2016-2026, excluding comments, letters, editorials, news, and errata),
   enrich citation/author/institution metadata via OpenAlex in batches, deduplicate against
   catalog/works.json, validate a sample chunk with verify_queue_additions, and append new entries.
2. `--triage`: Collect all flagship *The Lancet* (2016-2026) works in catalog/works.json,
   download/cache canonical JATS XML into .desk/cache/<work_id>/, run deterministic forensic
   screens (NHST, GRIM/GRIMMER, Carlisle-Stouffer, variance hyper-uniformity, cloned tuples,
   terminal-digit bias, correlation PSD, seeded PRNG, log-ratio CI, timeline impossibility,
   LLM residue, spinbot tells, p-curve fragility, and ClinicalTrials.gov timeline checks),
   and write a detailed report to .desk/lancet_10yr_triage.json.
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import html
import json
import math
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

from lxml import etree

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from desk import NHST_CHI2_RE, NHST_F_RE, NHST_T_RE, SPINBOT_TELLS, _scan_wave2_text_leads  # noqa: E402
from forensics.correlation_and_matrix import (  # noqa: E402
    extract_jats_correlation_matrices,
    verify_correlation_matrix_psd,
)
from forensics.fabrication_indicators import extract_jats_table_forensic_leads  # noqa: E402
from forensics.registry_diff import analyze_registry_timeline  # noqa: E402
from forensics.reproducibility_crisis import extract_evidential_fragility_leads  # noqa: E402
from forensics.seeded_rng_forensics import scan_jats_and_supplements_for_seeded_rng  # noqa: E402
from forensics.source_anchor import (  # noqa: E402
    _http_get,
    extract_jats_editorial_metadata,
    fetch_clinicaltrials_study,
    fetch_jats_xml,
    normalize_pmcid,
)
from forensics.stat_consistency import verify_nhst  # noqa: E402
from forensics.structural_isomorphism import extract_jats_reference_dois  # noqa: E402
from forensics.table_ratio_and_subgroup import verify_log_ratio_ci_midpoint  # noqa: E402
from safety_and_redact import scan_text  # noqa: E402
from verify_queue import (  # noqa: E402
    PMCID_RE,
    normalize_doi,
    serialize_works_json,
    verify_queue_additions,
)

PUBMED_ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
PUBMED_ESUMMARY_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
OPENALEX_WORKS_URL = "https://api.openalex.org/works"
LANCET_ISSN_L = "0140-6736"

DEFAULT_PUBMED_TERM = (
    '"Lancet"[ta] AND 2016:2026[dp] AND "pubmed pmc open access"[sb] '
    'NOT ("Comment"[pt] OR "Letter"[pt] OR "Editorial"[pt] OR "News"[pt])'
)

NOISE_TITLE_RE = re.compile(
    r"^(?:erratum|correction|corrigendum|author correction|publisher correction|"
    r"department of error|reply to|comment on|response to|front matter|back matter|"
    r"masthead|table of contents|editorial|correspondence)\b",
    re.IGNORECASE,
)
NOISE_PUBTYPES = {
    "comment",
    "letter",
    "editorial",
    "news",
    "published erratum",
}
TRIAL_PUBTYPES = {
    "randomized controlled trial",
    "clinical trial",
    "clinical trial, phase i",
    "clinical trial, phase ii",
    "clinical trial, phase iii",
    "clinical trial, phase iv",
    "controlled clinical trial",
    "pragmatic clinical trial",
    "equivalence trial",
}
TRIAL_TITLE_RE = re.compile(
    r"\b(?:randomis(?:ed|ation)|randomiz(?:ed|ation)|phase\s*(?:1|2|3|4|i|ii|iii|iv)\b|"
    r"double-blind|placebo-controlled|open-label\s+trial|non-?inferiority\s+trial|"
    r"clinical\s+trial|factorial\s+trial|cluster-randomi[sz]ed)\b",
    re.IGNORECASE,
)
LANCET_INTERPUNCT_RE = re.compile(r"(?<=\d)\u00b7(?=\d)")
LANCET_RATIO_CI_RE = re.compile(
    r"\b(OR|aOR|HR|aHR|RR|aRR|IRR|(?i:(?:adjusted\s+)?(?:common\s+)?(?:odds|hazard|risk|incidence\s+rate)\s+ratio|"
    r"relative\s+risk))(?i:\s*(?:was|were|of|=|:|\s))?\s*(\d+\.\d+)\s*"
    r"(?i:\(|\[|[,;]\s*95%\s*CI\s*[:=]?\s*\(?|,?\s*95%\s*CI\s*[:=]?\s*\(?)\s*(\d+\.\d+)\s*"
    r"(?i:[-\u2013\u2014]|to|,)\s*(\d+\.\d+)"
)
RATIO_KIND_MAP = {
    "odds ratio": "OR",
    "adjusted odds ratio": "aOR",
    "common odds ratio": "OR",
    "hazard ratio": "HR",
    "adjusted hazard ratio": "aHR",
    "risk ratio": "RR",
    "adjusted risk ratio": "aRR",
    "relative risk": "RR",
    "incidence rate ratio": "IRR",
}
YEAR_RE = re.compile(r"\b(20(?:1[6-9]|2[0-6]))\b")
DATE_DAY_RE = re.compile(r"^(\d{4})[-/\s]+([A-Za-z]{3}|\d{2})(?:[-/\s]+(\d{1,2}))?")
MONTH_MAP = {
    "jan": "01", "feb": "02", "mar": "03", "apr": "04", "may": "05", "jun": "06",
    "jul": "07", "aug": "08", "sep": "09", "oct": "10", "nov": "11", "dec": "12",
}


def _http_get_json(url: str, timeout: int = 30, retries: int = 3) -> dict[str, Any]:
    raw = _http_get(url, timeout=timeout, retries=retries)
    return json.loads(raw.decode("utf-8", errors="replace"))


def _clean_title(raw: str) -> str:
    txt = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", str(raw or ""))).split()).strip()
    if txt.endswith(".") and not txt.endswith("..."):
        txt = txt[:-1].strip()
    return txt[:380]


def _parse_pubmed_year_and_date(pubdate: str) -> tuple[int | None, str | None]:
    s = str(pubdate or "").strip()
    m_yr = YEAR_RE.search(s)
    year = int(m_yr.group(1)) if m_yr else None
    iso_date: str | None = None
    m_d = DATE_DAY_RE.match(s)
    if m_d:
        y = m_d.group(1)
        mon_raw = m_d.group(2).lower()
        mon = mon_raw if mon_raw.isdigit() else MONTH_MAP.get(mon_raw[:3], "")
        day = f"{int(m_d.group(3)):02d}" if m_d.group(3) else "01"
        if mon:
            iso_date = f"{y}-{mon}-{day}"
    elif year:
        iso_date = f"{year}-01-01"
    return year, iso_date


def _is_lancet_flagship_work(w: dict[str, Any]) -> bool:
    """Return True if a catalog/works.json entry belongs to flagship The Lancet (2016-2026)."""
    py = w.get("pub_year")
    if isinstance(py, bool) or not isinstance(py, int) or not (2016 <= py <= 2026):
        return False
    jname = str(w.get("journal_name") or "").strip().lower()
    issn = str(w.get("journal_issn") or "").strip().lower()
    if jname in ("the lancet", "lancet", "lancet (london, england)"):
        return True
    if issn == LANCET_ISSN_L:
        return True
    doi = normalize_doi(str(w.get("doi") or ""))
    return doi.startswith("10.1016/s0140-6736(")


def classify_lancet_track(pubtypes: list[str], title: str) -> tuple[str, str, str]:
    """Return (track_id, work_id_prefix, subfield) for a flagship Lancet work."""
    pt_lower = {str(p or "").strip().lower() for p in pubtypes}
    if (pt_lower & TRIAL_PUBTYPES) or TRIAL_TITLE_RE.search(title or ""):
        return "clinical-trials", "clin", "Clinical Trials & Interventional Medicine"
    return "nutrition-epi", "nutr", "Global Health & Epidemiology"


def is_noise_record(pubtypes: list[str], title: str) -> bool:
    """Return True if the PubMed record is an editorial, letter, comment, news item, or erratum."""
    pt_lower = {str(p or "").strip().lower() for p in pubtypes}
    if pt_lower & NOISE_PUBTYPES:
        return True
    clean = _clean_title(title)
    if len(clean) < 10:
        return True
    return bool(NOISE_TITLE_RE.search(clean))


def fetch_pubmed_lancet_pmids(term: str = DEFAULT_PUBMED_TERM) -> tuple[int, list[str]]:
    """Fetch all PMIDs matching flagship The Lancet 2016-2026 PMC Open Access search."""
    pmids: list[str] = []
    retstart = 0
    retmax = 500
    hit_count = 0
    while True:
        qs = urllib.parse.urlencode(
            {"db": "pubmed", "term": term, "retmode": "json", "retmax": str(retmax), "retstart": str(retstart)}
        )
        res = _http_get_json(f"{PUBMED_ESEARCH_URL}?{qs}")
        es = res.get("esearchresult") or {}
        if retstart == 0:
            hit_count = int(es.get("count") or 0)
        batch = [str(x).strip() for x in (es.get("idlist") or []) if str(x).strip()]
        if not batch:
            break
        pmids.extend(batch)
        retstart += len(batch)
        if retstart >= hit_count:
            break
        time.sleep(0.38)
    # Preserve order while deduplicating
    seen: set[str] = set()
    unique_pmids: list[str] = []
    for p in pmids:
        if p not in seen:
            seen.add(p)
            unique_pmids.append(p)
    return hit_count, unique_pmids


def fetch_pubmed_summaries(pmids: list[str], chunk_size: int = 200) -> list[dict[str, Any]]:
    """Fetch esummary JSON records for a list of PMIDs."""
    records: list[dict[str, Any]] = []
    for i in range(0, len(pmids), chunk_size):
        chunk = pmids[i : i + chunk_size]
        qs = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "json"})
        res = _http_get_json(f"{PUBMED_ESUMMARY_URL}?{qs}")
        result = res.get("result") or {}
        for pmid in chunk:
            rec = result.get(pmid)
            if isinstance(rec, dict):
                rec.setdefault("uid", pmid)
                records.append(rec)
        if i + chunk_size < len(pmids):
            time.sleep(0.38)
    return records


def fetch_openalex_by_dois(dois: list[str], chunk_size: int = 25) -> dict[str, dict[str, Any]]:
    """Batch-query OpenAlex works by DOI and return a map keyed by normalized DOI."""
    out: dict[str, dict[str, Any]] = {}
    clean_dois = [d for d in (normalize_doi(x) for x in dois) if d]
    for i in range(0, len(clean_dois), chunk_size):
        chunk = clean_dois[i : i + chunk_size]
        filt = "doi:" + "|".join(f"https://doi.org/{d}" for d in chunk)
        qs = urllib.parse.urlencode({"filter": filt, "per-page": "50"})
        try:
            res = _http_get_json(f"{OPENALEX_WORKS_URL}?{qs}", timeout=25, retries=2)
            for w in res.get("results") or []:
                ndoi = normalize_doi(str(w.get("doi") or ""))
                if ndoi:
                    out[ndoi] = w
        except Exception as exc:
            print(f"WARN OpenAlex batch chunk {i}: {exc}", flush=True)
        time.sleep(0.15)
    return out


def build_lancet_catalog_entry(
    pubmed_rec: dict[str, Any],
    oa_work: dict[str, Any] | None = None,
) -> dict[str, Any] | None:
    """Convert a PubMed esummary record (+ optional OpenAlex record) into a catalog/works.json entry."""
    pubtypes = [str(p) for p in (pubmed_rec.get("pubtype") or [])]
    title = _clean_title(str((oa_work or {}).get("title") or pubmed_rec.get("title") or ""))
    if is_noise_record(pubtypes, title):
        return None

    pmcid = ""
    doi = ""
    for aid in pubmed_rec.get("articleids") or []:
        itype = str(aid.get("idtype") or "").lower()
        val = str(aid.get("value") or "").strip()
        if itype == "pmc" and not pmcid:
            pmcid = normalize_pmcid(val)
        elif itype == "doi" and not doi:
            doi = normalize_doi(val)

    if not pmcid or not PMCID_RE.fullmatch(pmcid):
        return None

    pub_year, pub_date = _parse_pubmed_year_and_date(str(pubmed_rec.get("pubdate") or ""))
    if oa_work and isinstance(oa_work.get("publication_year"), int):
        oa_yr = oa_work["publication_year"]
        if 2016 <= oa_yr <= 2026:
            pub_year = oa_yr
    if oa_work and oa_work.get("publication_date"):
        pub_date = str(oa_work["publication_date"])
    if pub_year is None or not (2016 <= pub_year <= 2026):
        return None

    track, prefix, subfield = classify_lancet_track(pubtypes, title)
    wid = f"{prefix}-{pmcid.lower()}"
    cited = int((oa_work or {}).get("cited_by_count") or 0)
    oa_id = str((oa_work or {}).get("id") or "").rstrip("/").rsplit("/", 1)[-1] or None

    # Compute priority score in valid [50, 95] range
    base = 76 if track == "clinical-trials" else 64
    cite_boost = min(17, int(round(3.5 * math.log10(cited + 1))))
    score = max(50, min(95, base + cite_boost))

    authors: list[dict[str, Any]] = []
    insts_seen: dict[str, dict[str, Any]] = {}
    if oa_work and oa_work.get("authorships"):
        for a in oa_work.get("authorships") or []:
            a_obj = a.get("author") or {}
            name = str(a_obj.get("display_name") or "").strip()
            if not name:
                continue
            orcid = str(a_obj.get("orcid") or "").removeprefix("https://orcid.org/").strip() or None
            a_insts: list[dict[str, Any]] = []
            for ins in a.get("institutions") or []:
                iname = str(ins.get("display_name") or "").strip()
                ror = str(ins.get("ror") or "").removeprefix("https://ror.org/").strip() or None
                if iname:
                    rec_ins = {"name": iname, "ror": ror}
                    a_insts.append(rec_ins)
                    insts_seen.setdefault(ror or iname.lower(), rec_ins)
            authors.append(
                {
                    "name": name,
                    "orcid": orcid,
                    "position": str(a.get("author_position") or "middle"),
                    "is_corresponding": bool(a.get("is_corresponding", False)),
                    "institutions": a_insts,
                }
            )
    else:
        raw_auths = [a for a in (pubmed_rec.get("authors") or []) if str(a.get("name") or "").strip()]
        for idx, a in enumerate(raw_auths):
            pos = "first" if idx == 0 else ("last" if idx == len(raw_auths) - 1 else "middle")
            authors.append(
                {
                    "name": str(a.get("name") or "").strip(),
                    "orcid": None,
                    "position": pos,
                    "is_corresponding": False,
                    "institutions": [],
                }
            )

    funders: list[str] = []
    for g in (oa_work or {}).get("grants") or []:
        fn = str(g.get("funder_display_name") or "").strip()
        if fn and fn not in funders:
            funders.append(fn)

    entry: dict[str, Any] = {
        "id": wid,
        "track": track,
        "stratum": "community_added",
        "score": score,
        "pmcid": pmcid,
        "doi": doi,
        "openalex_id": oa_id,
        "title": title,
        "pub_year": pub_year,
        "journal_name": "The Lancet",
        "journal_issn": LANCET_ISSN_L,
        "subfield": subfield,
        "cited_by_count": cited,
        "is_retracted": bool((oa_work or {}).get("is_retracted", False)),
        "authors": authors[:200],
        "authors_truncated": len(authors) > 200,
        "institutions": list(insts_seen.values())[:15],
        "funders": funders[:12],
        "editors": [],
        "review_timeline": {
            "received_date": None,
            "accepted_date": None,
            "published_date": pub_date or None,
            "turnaround_days": None,
        },
        "nct_ids": [],
        "data_deposit_urls": [],
        "ingestion_sleeve": "lancet_10yr_2016_2026",
    }
    if scan_text(json.dumps(entry, ensure_ascii=False), check_intent_language=False):
        return None
    return entry


def ingest_lancet(
    root: Path = ROOT,
    *,
    dry_run: bool = False,
    max_catalog_bytes: int = 95_000_000,
) -> dict[str, Any]:
    """Harvest flagship The Lancet (2016-2026) PMC OA articles and append new works to catalog/works.json."""
    works_path = root / "catalog" / "works.json"
    old_data = json.loads(works_path.read_text(encoding="utf-8"))
    existing_works = list(old_data.get("works") or [])
    existing_ids = {str(w.get("id") or "") for w in existing_works}
    existing_pmcids = {str(w.get("pmcid") or "").strip().upper() for w in existing_works if w.get("pmcid")}
    existing_dois = {normalize_doi(str(w.get("doi") or "")) for w in existing_works if w.get("doi")}

    print("Querying PubMed E-utilities for flagship The Lancet (2016-2026, PMC OA)...", flush=True)
    hit_count, pmids = fetch_pubmed_lancet_pmids()
    print(f"Found {hit_count} hits ({len(pmids)} unique PMIDs). Fetching summaries...", flush=True)
    summaries = fetch_pubmed_summaries(pmids)

    # Extract DOIs & filter out obvious pre-existing or no-PMCID records before hitting OpenAlex
    filtered_recs: list[tuple[dict[str, Any], str, str]] = []
    already_in_catalog = 0
    skipped_noise_or_no_pmc = 0
    for rec in summaries:
        pmcid = ""
        doi = ""
        for aid in rec.get("articleids") or []:
            itype = str(aid.get("idtype") or "").lower()
            val = str(aid.get("value") or "").strip()
            if itype == "pmc" and not pmcid:
                pmcid = normalize_pmcid(val)
            elif itype == "doi" and not doi:
                doi = normalize_doi(val)
        pubtypes = [str(p) for p in (rec.get("pubtype") or [])]
        title = str(rec.get("title") or "")
        if not pmcid or not PMCID_RE.fullmatch(pmcid) or is_noise_record(pubtypes, title):
            skipped_noise_or_no_pmc += 1
            continue
        if pmcid in existing_pmcids or (doi and doi in existing_dois):
            already_in_catalog += 1
            continue
        filtered_recs.append((rec, pmcid, doi))

    dois_to_enrich = [doi for _, _, doi in filtered_recs if doi]
    print(f"Enriching {len(dois_to_enrich)} new candidate DOIs via OpenAlex...", flush=True)
    oa_by_doi = fetch_openalex_by_dois(dois_to_enrich)

    added: list[dict[str, Any]] = []
    seen_new_ids: set[str] = set()
    seen_new_pmcids: set[str] = set()
    seen_new_dois: set[str] = set()

    for rec, pmcid, doi in filtered_recs:
        if pmcid in seen_new_pmcids or (doi and doi in seen_new_dois):
            continue
        oa_w = oa_by_doi.get(doi) if doi else None
        entry = build_lancet_catalog_entry(rec, oa_work=oa_w)
        if not entry:
            skipped_noise_or_no_pmc += 1
            continue
        wid = entry["id"]
        if wid in existing_ids or wid in seen_new_ids:
            continue
        seen_new_ids.add(wid)
        seen_new_pmcids.add(pmcid)
        if doi:
            seen_new_dois.add(doi)
        added.append(entry)

    # Validate sample chunk <= 25 via verify_queue_additions
    if added:
        sample = added[:25]
        base_obj = {"schema": "academic-audit-works.v1", "works": existing_works}
        head_obj = {"schema": "academic-audit-works.v1", "works": existing_works + sample}
        ok_sample, sample_errs, _ = verify_queue_additions(root, base_obj, head_obj, live_fetch=False)
        if not ok_sample:
            raise RuntimeError(f"Sample chunk failed verify_queue_additions: {sample_errs[:5]}")

    final_works = existing_works + added
    ts_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    payload = {"schema": "academic-audit-works.v1", "generated_at_utc": ts_utc, "works": final_works}
    serialized = serialize_works_json(payload)
    cat_bytes = len(serialized.encode("utf-8"))
    if cat_bytes > max_catalog_bytes:
        raise RuntimeError(f"Catalog bytes ({cat_bytes:,}) exceed max_catalog_bytes ({max_catalog_bytes:,}).")

    if not dry_run and added:
        works_path.write_text(serialized, encoding="utf-8", newline="\n")

    lancet_scope_count = sum(1 for w in final_works if _is_lancet_flagship_work(w))
    added_ct = sum(1 for w in added if w["track"] == "clinical-trials")
    added_epi = sum(1 for w in added if w["track"] == "nutrition-epi")
    summary = {
        "pubmed_hits": hit_count,
        "summaries_fetched": len(summaries),
        "skipped_noise_or_no_pmc": skipped_noise_or_no_pmc,
        "already_in_catalog": already_in_catalog,
        "added_total": len(added),
        "added_clinical_trials": added_ct,
        "added_nutrition_epi": added_epi,
        "catalog_bytes": cat_bytes,
        "total_catalog_works": len(final_works),
        "total_lancet_2016_2026_scope": lancet_scope_count,
        "dry_run": dry_run,
    }
    print(json.dumps(summary, indent=2))
    return summary


def screen_jats_xml_for_triage(
    raw_xml: bytes,
    *,
    work_id: str,
    title: str = "",
) -> dict[str, Any]:
    """Run all deterministic local JATS XML forensic checks on a single paper."""
    jats_meta = extract_jats_editorial_metadata(raw_xml)
    norm_xml_str = LANCET_INTERPUNCT_RE.sub(".", raw_xml.decode("utf-8", errors="replace"))
    norm_xml = norm_xml_str.encode("utf-8")
    xml_root = etree.fromstring(norm_xml, parser=etree.XMLParser(recover=True))
    full_text = " ".join(" ".join(xml_root.itertext()).replace("\u2212", "-").split())

    nhst_leads: list[dict[str, Any]] = []
    for m in NHST_T_RE.finditer(full_text):
        try:
            df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
            res = verify_nhst("t", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))
            nhst_leads.append({"quote": m.group(0), **res})
        except Exception:
            continue
    for m in NHST_F_RE.finditer(full_text):
        try:
            df1, df2, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), m.group(5)
            res = verify_nhst("f", stat_v, float(p_str), op, df1=df1, df2=df2, p_decimals=max(2, len(p_str) - 1))
            nhst_leads.append({"quote": m.group(0), **res})
        except Exception:
            continue
    for m in NHST_CHI2_RE.finditer(full_text):
        try:
            df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
            res = verify_nhst("chi2", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))
            nhst_leads.append({"quote": m.group(0), **res})
        except Exception:
            continue

    nhst_decision = [x for x in nhst_leads if x.get("verdict_code") == "DECISION_P_MISMATCH"]
    nhst_minor = [x for x in nhst_leads if x.get("verdict_code") in ("MINOR_NHST_DRIFT", "DF_SAMPLE_SIZE_MISMATCH")]

    fab_leads = extract_jats_table_forensic_leads(norm_xml)
    frag_leads = extract_evidential_fragility_leads(norm_xml)
    try:
        rng_leads = scan_jats_and_supplements_for_seeded_rng(norm_xml)
    except Exception:
        rng_leads = {"sequences_scanned": 0, "total_flagged": 0, "hits": []}

    corr_mats = extract_jats_correlation_matrices(norm_xml)
    corr_flagged: list[dict[str, Any]] = []
    for cm in corr_mats:
        try:
            psd_res = verify_correlation_matrix_psd(cm["corr_matrix"], decimals=cm["decimals"], labels=cm["variables"])
            if psd_res.get("verdict_code") != "REPRODUCED_CLEAN":
                corr_flagged.append({"table_id": cm["table_id"], **psd_res})
        except Exception:
            continue

    wave2 = _scan_wave2_text_leads(full_text, paper_title=title, jats_meta=jats_meta)
    low_text = full_text.lower()
    spinbot_hits = [p for p in SPINBOT_TELLS if p in low_text]
    ref_dois = extract_jats_reference_dois(norm_xml)

    llm_hits = (wave2.get("llm_residue") or {}).get("unquoted_residue_hits") or []
    tl_anom = (wave2.get("review_timeline") or {}).get("anomalies") or []
    ratio_flagged = [
        x
        for x in (wave2.get("ratio_ci_flagged") or [])
        if re.match(r"^(?:OR|aOR|HR|aHR|RR|aRR|IRR)\b", str(x.get("quote") or "").strip())
    ]
    seen_ratios = {str(x.get("quote") or "") for x in ratio_flagged}
    lancet_ratio_scanned = 0
    for m in LANCET_RATIO_CI_RE.finditer(full_text):
        if lancet_ratio_scanned >= 50:
            break
        q_str = m.group(0)
        if q_str in seen_ratios:
            continue
        raw_kind = " ".join(m.group(1).lower().split())
        kind = RATIO_KIND_MAP.get(raw_kind, raw_kind.upper())
        r_s, lo_s, hi_s = m.group(2), m.group(3), m.group(4)
        dec = max(len(r_s.split(".")[1]), len(lo_s.split(".")[1]), len(hi_s.split(".")[1]))
        lancet_ratio_scanned += 1
        try:
            chk = verify_log_ratio_ci_midpoint(
                ratio=float(r_s),
                ci_low=float(lo_s),
                ci_high=float(hi_s),
                decimals=dec,
                ratio_kind=kind,
            )
            if chk["verdict_code"] != "REPRODUCED_CLEAN":
                seen_ratios.add(q_str)
                ratio_flagged.append({"quote": q_str, **chk})
        except Exception:
            continue

    flag_reasons: list[str] = []
    if nhst_decision:
        flag_reasons.append(f"nhst_decision_error({len(nhst_decision)})")
    if nhst_minor:
        flag_reasons.append(f"nhst_minor_drift({len(nhst_minor)})")
    if fab_leads.get("carlisle_baseline_leads"):
        flag_reasons.append(f"carlisle_baseline({len(fab_leads['carlisle_baseline_leads'])})")
    if fab_leads.get("variance_hyper_uniformity_leads"):
        flag_reasons.append(f"variance_hyper_uniformity({len(fab_leads['variance_hyper_uniformity_leads'])})")
    if fab_leads.get("cloned_tuple_leads"):
        flag_reasons.append(f"cloned_tuples({len(fab_leads['cloned_tuple_leads'])})")
    if fab_leads.get("terminal_digit_leads"):
        flag_reasons.append("terminal_digit_bias")
    if fab_leads.get("grim_grimmer_leads"):
        flag_reasons.append(f"grim_grimmer({len(fab_leads['grim_grimmer_leads'])})")
    if corr_flagged:
        flag_reasons.append(f"correlation_psd({len(corr_flagged)})")
    if int(rng_leads.get("total_flagged") or 0) > 0:
        flag_reasons.append(f"seeded_rng({rng_leads['total_flagged']})")
    if llm_hits:
        flag_reasons.append(f"llm_residue({len(llm_hits)})")
    if spinbot_hits:
        flag_reasons.append(f"spinbot_tells({len(spinbot_hits)})")
    if tl_anom:
        flag_reasons.append(f"review_timeline({len(tl_anom)})")
    if ratio_flagged:
        flag_reasons.append(f"log_ratio_ci({len(ratio_flagged)})")
    if int(frag_leads.get("total_flagged") or 0) > 0:
        flag_reasons.append("pcurve_fragility")

    return {
        "work_id": work_id,
        "word_count": len(full_text.split()),
        "tables_parsed": int(fab_leads.get("tables_parsed") or 0),
        "nct_ids": list(jats_meta.get("nct_ids") or []),
        "received_date": jats_meta.get("received_date"),
        "accepted_date": jats_meta.get("accepted_date"),
        "ref_dois_count": len(ref_dois),
        "nhst_scanned": len(nhst_leads),
        "nhst_decision_errors": len(nhst_decision),
        "nhst_minor_drift": len(nhst_minor),
        "ratio_ci_scanned": max(int(wave2.get("ratio_ci_scanned") or 0), lancet_ratio_scanned),
        "ratio_ci_flagged": len(ratio_flagged),
        "carlisle_leads": len(fab_leads.get("carlisle_baseline_leads") or []),
        "variance_leads": len(fab_leads.get("variance_hyper_uniformity_leads") or []),
        "cloned_leads": len(fab_leads.get("cloned_tuple_leads") or []),
        "terminal_digit_leads": len(fab_leads.get("terminal_digit_leads") or []),
        "grim_leads": len(fab_leads.get("grim_grimmer_leads") or []),
        "corr_psd_flagged": len(corr_flagged),
        "seeded_rng_flagged": int(rng_leads.get("total_flagged") or 0),
        "llm_residue_hits": len(llm_hits),
        "spinbot_hits": len(spinbot_hits),
        "review_timeline_anomalies": len(tl_anom),
        "pcurve_flagged": int(frag_leads.get("total_flagged") or 0),
        "flag_reasons": flag_reasons,
    }


def _fetch_and_screen_work(root: Path, work: dict[str, Any]) -> dict[str, Any]:
    wid = str(work["id"])
    pmcid = str(work.get("pmcid") or "").strip().upper()
    cache_dir = root / ".desk" / "cache" / wid
    already_audited = (root / "audits" / wid / "proof.json").is_file()
    base_rec: dict[str, Any] = {
        "work_id": wid,
        "pmcid": pmcid,
        "doi": work.get("doi") or "",
        "track": work.get("track") or "",
        "pub_year": work.get("pub_year"),
        "cited_by_count": int(work.get("cited_by_count") or 0),
        "is_retracted": bool(work.get("is_retracted", False)),
        "already_audited": already_audited,
        "title": work.get("title") or "",
    }
    try:
        xml_bytes, _, _, _ = fetch_jats_xml(pmcid, cache_dir)
    except Exception as exc:
        return {**base_rec, "status": "fetch_error", "error": str(exc), "flag_reasons": []}
    try:
        screened = screen_jats_xml_for_triage(xml_bytes, work_id=wid, title=base_rec["title"])
    except Exception as exc:
        return {**base_rec, "status": "parse_error", "error": str(exc), "flag_reasons": []}
    return {**base_rec, "status": "ok", **screened}


def _screen_nct_timelines(
    root: Path,
    results: list[dict[str, Any]],
    max_workers: int = 4,
) -> None:
    """Attach ClinicalTrials.gov retrospective registration / post-completion update flags."""
    targets: list[tuple[dict[str, Any], str]] = []
    for r in results:
        if r.get("status") != "ok":
            continue
        ncts = r.get("nct_ids") or []
        if ncts:
            targets.append((r, str(ncts[0])))

    if not targets:
        return

    print(f"Checking ClinicalTrials.gov timelines for {len(targets)} works with NCT IDs...", flush=True)

    def _one(item: tuple[dict[str, Any], str]) -> tuple[dict[str, Any], str, dict[str, Any] | None]:
        rec, nct = item
        cache_dir = root / ".desk" / "cache" / rec["work_id"]
        try:
            ct_json = fetch_clinicaltrials_study(nct, cache_dir)
            tl = analyze_registry_timeline(ct_json, paper_received_date=str(rec.get("received_date") or ""))
            return rec, nct, tl
        except Exception:
            return rec, nct, None

    with ThreadPoolExecutor(max_workers=max(1, min(max_workers, 5))) as ex:
        for rec, nct, tl in ex.map(_one, targets):
            if not tl:
                continue
            retro = bool(tl.get("retrospective_registration_gt90d"))
            post_up = bool(tl.get("post_completion_update_gt30d"))
            rec["nct_primary"] = nct
            rec["ct_retrospective_gt90d"] = retro
            rec["ct_retrospective_days"] = tl.get("retrospective_days")
            rec["ct_post_completion_update_gt30d"] = post_up
            if retro:
                rec["flag_reasons"].append(f"ct_retrospective_reg({nct})")
            if post_up:
                rec["flag_reasons"].append(f"ct_post_completion_update({nct})")


def triage_lancet(
    root: Path = ROOT,
    *,
    max_workers: int = 5,
    triage_out: Path | None = None,
) -> dict[str, Any]:
    """Run deterministic automated triage over 100% of flagship The Lancet (2016-2026) works."""
    works_path = root / "catalog" / "works.json"
    data = json.loads(works_path.read_text(encoding="utf-8"))
    scope_works = [w for w in (data.get("works") or []) if _is_lancet_flagship_work(w) and w.get("pmcid")]
    scope_works.sort(key=lambda w: (-int(w.get("cited_by_count") or 0), str(w.get("id") or "")))

    print(f"Starting deterministic triage across {len(scope_works)} flagship The Lancet works...", flush=True)
    results: list[dict[str, Any]] = []
    done = 0
    with ThreadPoolExecutor(max_workers=max(1, min(max_workers, 8))) as ex:
        futs = [ex.submit(_fetch_and_screen_work, root, w) for w in scope_works]
        for fut in as_completed(futs):
            results.append(fut.result())
            done += 1
            if done % 100 == 0 or done == len(scope_works):
                ok_so_far = sum(1 for r in results if r.get("status") == "ok")
                flagged_so_far = sum(1 for r in results if r.get("flag_reasons"))
                print(
                    f"  Progress: {done}/{len(scope_works)} processed | ok={ok_so_far} | flagged={flagged_so_far}",
                    flush=True,
                )

    _screen_nct_timelines(root, results, max_workers=min(max_workers, 4))

    for r in results:
        reasons = r.get("flag_reasons") or []
        cites = int(r.get("cited_by_count") or 0)
        # Weight high-signal arithmetic/data/registry anomalies above softer text-only flags
        strong_hits = sum(
            1
            for tag in reasons
            if not tag.startswith(("llm_residue", "pcurve_fragility", "ct_post_completion_update"))
        )
        r["strong_flag_count"] = strong_hits
        r["triage_priority"] = round(strong_hits * 100.0 + len(reasons) * 20.0 + min(50.0, cites / 50.0), 2)

    results.sort(key=lambda r: (-r["triage_priority"], -int(r.get("cited_by_count") or 0), r["work_id"]))

    flag_counter: Counter[str] = Counter()
    for r in results:
        for tag in r.get("flag_reasons") or []:
            key = tag.split("(", 1)[0]
            flag_counter[key] += 1

    ok_count = sum(1 for r in results if r.get("status") == "ok")
    fetch_err = sum(1 for r in results if r.get("status") == "fetch_error")
    parse_err = sum(1 for r in results if r.get("status") == "parse_error")
    audited_count = sum(1 for r in results if r.get("already_audited"))
    flagged = [r for r in results if r.get("flag_reasons")]
    strong_flagged = [r for r in results if int(r.get("strong_flag_count") or 0) > 0]
    top_trials = sorted(
        [r for r in results if r.get("track") == "clinical-trials" and not r.get("already_audited") and r.get("status") == "ok"],
        key=lambda r: (-int(r.get("cited_by_count") or 0), r["work_id"]),
    )

    out_path = triage_out or (root / ".desk" / "lancet_10yr_triage.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scope_total": len(scope_works),
        "xml_ok": ok_count,
        "fetch_errors": fetch_err,
        "parse_errors": parse_err,
        "already_audited": audited_count,
        "flagged_total": len(flagged),
        "strong_flagged_total": len(strong_flagged),
        "flags_by_type": dict(flag_counter.most_common()),
        "top_flagged": flagged[:40],
        "top_unaudited_trials": top_trials[:30],
        "results": results,
    }
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    print("\n=== LANCET 10-YEAR TRIAGE SUMMARY ===")
    print(
        json.dumps(
            {
                "scope_total": len(scope_works),
                "xml_ok": ok_count,
                "fetch_errors": fetch_err,
                "parse_errors": parse_err,
                "already_audited": audited_count,
                "flagged_total": len(flagged),
                "strong_flagged_total": len(strong_flagged),
                "flags_by_type": dict(flag_counter.most_common()),
                "report_path": str(out_path),
            },
            indent=2,
        )
    )
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest and triage flagship The Lancet (2016-2026) PMC OA works.")
    parser.add_argument("--ingest", action="store_true", help="Ingest missing flagship The Lancet 2016-2026 works.")
    parser.add_argument("--triage", action="store_true", help="Run automated JATS + CT.gov triage across all works in scope.")
    parser.add_argument("--dry-run", action="store_true", help="Do not write catalog/works.json during --ingest.")
    parser.add_argument("--max-workers", type=int, default=5, help="Concurrent worker count for JATS XML fetching.")
    parser.add_argument("--max-catalog-bytes", type=int, default=95_000_000, help="Hard byte limit for catalog/works.json.")
    parser.add_argument("--triage-out", type=str, default="", help="Optional output path for JSON triage report.")
    args = parser.parse_args(argv)

    if not args.ingest and not args.triage:
        parser.error("Specify at least one of --ingest or --triage.")

    if args.ingest:
        ingest_lancet(ROOT, dry_run=args.dry_run, max_catalog_bytes=args.max_catalog_bytes)
    if args.triage:
        out_p = Path(args.triage_out) if args.triage_out else None
        triage_lancet(ROOT, max_workers=args.max_workers, triage_out=out_p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
