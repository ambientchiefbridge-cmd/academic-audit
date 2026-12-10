#!/usr/bin/env python3
"""Ingest top-cited open-access education scholarship (2006-2026) into catalog/works.json.

Queries the Europe PMC REST API (resultType=core, sort=CITED desc, OPEN_ACCESS:Y, IN_EPMC:Y,
HAS_FT:Y), prioritizes core education journals plus verified multidisciplinary education research,
strictly excludes public-health/MMWR/clinical/medical-education/biological/animal false positives,
verifies live JATS XML quantitative/tabular content, enforces journal diversity caps, deduplicates
against existing catalog/audits, validates in chunks of <= 25 via verify_queue_additions, and
appends stratum='community_added' works under track='education-policy'.
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.parse

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.source_anchor import _http_get, fetch_jats_xml, normalize_pmcid  # noqa: E402
from safety_and_redact import scan_text  # noqa: E402
from verify_queue import normalize_doi, verify_queue_additions  # noqa: E402

EPMC_SEARCH_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

DEDICATED_EDUCATION_JOURNALS = {
    "cbe life sciences education",
    "international journal of stem education",
    "npj science of learning",
    "frontiers in education",
    "journal of educational psychology",
    "educational psychology review",
    "learning and instruction",
    "computers & education",
    "contemporary educational psychology",
    "journal of microbiology & biology education",
    "british journal of educational psychology",
    "mind, brain, and education",
    "aera open",
    "educational researcher",
    "review of educational research",
    "american educational research journal",
    "journal of research in science teaching",
    "science education",
    "higher education",
    "teaching and teacher education",
    "journal of the learning sciences",
    "reading and writing",
    "physical review physics education research",
    "journal of chemical education",
    "educational evaluation and policy analysis",
    "studies in higher education",
    "journal of research on educational effectiveness",
    "journal of science education and technology",
    "instructional science",
    "journal of computer assisted learning",
    "british journal of educational technology",
    "educational technology research and development",
    "journal of engineering education",
    "international journal of science education",
}

EDUCATION_QUERIES: list[tuple[str, str, int]] = [
    (
        "Education Journals A",
        'OPEN_ACCESS:Y AND IN_EPMC:Y AND HAS_FT:Y AND PUB_YEAR:[2006 TO 2026] '
        'AND (JOURNAL:"CBE life sciences education" OR JOURNAL:"International journal of STEM education" '
        'OR JOURNAL:"npj science of learning" OR JOURNAL:"Frontiers in education" '
        'OR JOURNAL:"Journal of educational psychology" OR JOURNAL:"Educational psychology review" '
        'OR JOURNAL:"Learning and instruction" OR JOURNAL:"Computers & education" '
        'OR JOURNAL:"Contemporary educational psychology" OR JOURNAL:"Journal of microbiology & biology education" '
        'OR JOURNAL:"British journal of educational psychology" OR JOURNAL:"Mind, brain, and education")',
        3,
    ),
    (
        "Education Journals B",
        'OPEN_ACCESS:Y AND IN_EPMC:Y AND HAS_FT:Y AND PUB_YEAR:[2006 TO 2026] '
        'AND (JOURNAL:"AERA open" OR JOURNAL:"Educational researcher" OR JOURNAL:"Review of educational research" '
        'OR JOURNAL:"American educational research journal" OR JOURNAL:"Journal of research in science teaching" '
        'OR JOURNAL:"Science education" OR JOURNAL:"Higher education" OR JOURNAL:"Teaching and teacher education" '
        'OR JOURNAL:"Journal of the learning sciences" OR JOURNAL:"Reading and writing" '
        'OR JOURNAL:"Physical review physics education research" OR JOURNAL:"Journal of chemical education" '
        'OR JOURNAL:"Educational evaluation and policy analysis" OR JOURNAL:"Studies in higher education" '
        'OR JOURNAL:"Journal of research on educational effectiveness")',
        2,
    ),
    (
        "Education Journals C",
        'OPEN_ACCESS:Y AND IN_EPMC:Y AND HAS_FT:Y AND PUB_YEAR:[2006 TO 2026] '
        'AND (JOURNAL:"Journal of science education and technology" OR JOURNAL:"Instructional science" '
        'OR JOURNAL:"Journal of computer assisted learning" OR JOURNAL:"British journal of educational technology" '
        'OR JOURNAL:"Educational technology research and development" OR JOURNAL:"Journal of engineering education" '
        'OR JOURNAL:"International journal of science education")',
        2,
    ),
    (
        "Core Pedagogy & Achievement Topics",
        'OPEN_ACCESS:Y AND IN_EPMC:Y AND HAS_FT:Y AND PUB_YEAR:[2006 TO 2026] '
        'AND TITLE:("active learning" OR "growth mindset" OR "flipped classroom" OR "retrieval practice" '
        'OR "testing effect" OR "self-regulated learning" OR "undergraduate STEM" OR "peer instruction" '
        'OR "course-based undergraduate research" OR "spaced repetition" OR "interleaved practice" '
        'OR "STEM education" OR "academic achievement" OR "achievement gap" OR "math anxiety" '
        'OR "mathematics achievement" OR "reading comprehension" OR "classroom instruction" '
        'OR "teacher effectiveness" OR "school readiness" OR "early numeracy" OR "phonics" '
        'OR "early literacy" OR "class size" OR "charter school" OR "learning gains" '
        'OR "undergraduate biology" OR "undergraduate physics" OR "sense of belonging") '
        'AND NOT TITLE:("patient" OR "clinical" OR "nursing" OR "medical" OR "Escherichia" '
        'OR "COVID-19" OR "SARS-CoV-2" OR "virtual screening" OR "materials discovery" '
        'OR "directed evolution" OR "bayesian active learning" OR "tobacco" OR "myopia" OR "asthma")',
        2,
    ),
]

EXCLUDED_JOURNAL_KEYWORDS = (
    "mmwr",
    "morbidity and mortality",
    "medical",
    "gms journal",
    "public health",
    "lancet",
    "nature communications",
    "chemical science",
    "current biology",
    "computational biology",
    "pathogens",
    "parasitology",
    "environment international",
    "environmental health",
    "biological psychiatry",
    "sports medicine",
    "nutrients",
    "nutrition",
    "jmir",
    "bmj",
    "preventing chronic disease",
    "psychiatry",
    "dementia",
    "age and ageing",
    "visualized experiments",
    "science of sleep",
    "behavioral addictions",
    "behavioral nutrition",
    "health and quality of life",
    "health services",
    "cognitive therapy",
    "abnormal child psychology",
    "plos medicine",
    "ophthalmology",
    "biomedical engineering",
    "allergy",
    "medicine",
    "human neuroscience",
    "school health",
    "nursing",
    "nurse ",
    "dental ",
    "pharmacy",
    "pharmaceutical",
    "anatomical sciences",
    "neuroscience",
    "pediatr",
    "epidemiol",
    "systematic reviews",
    "child neuropsychology",
    "advanced science",
    "mathematical, physical, and engineering",
)

EXCLUDED_TITLE_RE = re.compile(
    r"\b(?:patient|patients|clinical|medical\s+student|medical\s+education|health\s+professions|"
    r"nursing|nurse|dental|pharmacy|surgical|residency|dementia|alzheimer|mini\s+mental\s+state|"
    r"covid-19|sars-cov-2|coronavirus|pandemic|genome-wide|gwas|polygenic|breastfeeding|obesity|"
    r"body\s+mass|micronutrient|anemia|oral\s+health|food\s+environment|food\s+insecurity|"
    r"eating\s+behaviou?r|energy\s+drink|sleepiness|sleep\s+quality|aerobic\s+exercise|"
    r"movement\s+guidelines|movement\s+skills|anticoagulation|schistosomiasis|cystic\s+fibrosis|"
    r"virtual\s+screening|materials\s+discovery|directed\s+evolution|bayesian\s+active\s+learning|"
    r"active-learning-guided|swift-active|shoaling|zebrafish|collective\s+motion|"
    r"collective\s+behavior|resident-intruder|mouse|mice|rat|rats|escherichia|sexual\s+violence|"
    r"bystander\s+intervention|smartphone\s+addiction|cell\s+phone|mental\s+disorder|"
    r"psychological\s+distress|psychological\s+well-being|suicide|suicidal|depression|"
    r"therapy\s+outcomes|ehealth|health\s+literacy|life\s+expectancy|mortality|anticoagulant|"
    r"stroke|cancer|diabetes|vaccine|vaccination|malware|phishing|synapses|domain-general|"
    r"decision-making|tobacco|e-cigarette|opioid|myopia|asthma|wheezing|polychlorinated|"
    r"head\s+impact|football|concussion|contact\s+patterns|nonsuicidal|self-injury|"
    r"internet\s+use|hippocampal|perceived\s+stress|coping\s+among|interpersonal\s+violence|"
    r"monkeys|smoking|alcohol|substance\s+use|clerkship|ophthalmology|dna\s+extraction|"
    r"phenol/chloroform|stopping\s+heuristic|adhd|aerobic\s+fitness|cortical\s+thickness|"
    r"prediction\s+error|motor\s+learning|define\s+your\s+goals|backward\s+design|"
    r"neural\s+networks|inverse\s+materials|materials\s+design|ensemble-sindy|sparse\s+model)\b",
    re.IGNORECASE,
)

NON_EMPIRICAL_TITLE_RE = re.compile(
    r"\b(?:meeting\s+report|conference\s+proceedings|guidelines?\s+for|twenty-one\s+teaching\s+strategies|"
    r"from\s+the\s+nih|biocore\s+guide|an\s+agenda\s+for|how\s+to\s+measure|"
    r"promoting\s+student\s+metacognition|an\s+introduction\s+to|editorial|commentary|"
    r"corrigendum|erratum|correction|retraction|book\s+review|review\s+of\s+self-regulated|"
    r"six\s+models\s+and\s+four\s+directions|principles\s+and\s+guidelines\s+for|"
    r"modeling\s+course-based\s+undergraduate\s+research\s+experiences:\s+an\s+agenda)\b",
    re.IGNORECASE,
)

EXCLUDED_PUB_TYPES = {
    "review",
    "review-article",
    "systematic review",
    "conference proceedings",
    "editorial",
    "comment",
    "letter",
    "news",
    "retracted publication",
}

STAT_EVIDENCE_RE = re.compile(
    r"(?:"
    r"\b[pP]\s*[<=>]\s*(?:0?\.\d+|10\b)"
    r"|\b[tFz]\s*\(\s*\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)?\s*\)\s*=\s*-?\d+\.\d+"
    r"|\b(?:SD|SE|OR|RR|HR|ES|CI|df)\s*[=:]\s*-?\d+\.\d+"
    r"|\bchi-square|\bχ2|\bCohen'?s\s+d|\bHedges'?\s+g"
    r"|\bR2\s*=|\br\s*=\s*-?0\.\d+"
    r"|\bn\s*=\s*\d+"
    r")",
    re.IGNORECASE,
)


def _epmc_query(query: str, page_size: int = 100, cursor_mark: str = "*") -> dict[str, Any]:
    params = urllib.parse.urlencode(
        {
            "query": query,
            "resultType": "core",
            "pageSize": str(page_size),
            "cursorMark": cursor_mark,
            "sort": "CITED desc",
            "format": "json",
        }
    )
    url = f"{EPMC_SEARCH_URL}?{params}"
    return json.loads(_http_get(url, timeout=35, retries=3).decode("utf-8"))


def _classify_education_subfield(title: str, journal: str) -> str:
    tl = f"{title} {journal}".lower()
    if any(
        k in tl
        for k in (
            "policy",
            "attainment",
            "underrepresented",
            "graduation",
            "persistence",
            "achievement gap",
            "gender gap",
            "diversity",
            "sense of belonging",
            "faculty",
            "university",
            "charter",
            "socioeconomic",
            "first-generation",
            "minority",
        )
    ):
        return "Education Policy & Equity"
    if any(
        k in tl
        for k in (
            "stem",
            "biology",
            "physics",
            "chemistry",
            "undergraduate",
            "course-based",
            "active learning",
            "flipped classroom",
            "copus",
            "cbe ",
            "genomics education",
            "engineering",
            "calculus",
            "laboratory",
        )
    ):
        return "STEM & Higher-Ed Pedagogy"
    if any(
        k in tl
        for k in (
            "preschool",
            "kindergarten",
            "elementary",
            "early",
            "reading",
            "literacy",
            "phonics",
            "math anxiety",
            "math achievement",
            "mathematics",
            "numeracy",
            "child",
            "adolescent",
            "school",
            "k-12",
            "teacher",
        )
    ):
        return "Early Literacy, Math & Achievement"
    return "Educational Psychology & Learning Sciences"


def _xml_has_quantitative_surface(xml_bytes: bytes) -> tuple[bool, dict[str, int]]:
    try:
        text = xml_bytes.decode("utf-8", errors="ignore")
    except Exception:
        return False, {"tables": 0, "stats": 0, "pcts": 0, "words": 0}
    plain = html.unescape(re.sub(r"<[^>]+>", "", text))
    words = len(plain.split())
    tables = len(re.findall(r"<table-wrap\b", text, flags=re.IGNORECASE))
    stat_hits = len(STAT_EVIDENCE_RE.findall(plain))
    pct_hits = len(re.findall(r"\b\d+(?:\.\d+)?%", plain))
    ok = words >= 1500 and ((tables >= 1 and (stat_hits >= 2 or pct_hits >= 4)) or stat_hits >= 6 or pct_hits >= 15)
    return ok, {"tables": tables, "stats": stat_hits, "pcts": pct_hits, "words": words}


def _epmc_to_catalog_entry(rec: dict[str, Any], pmcid: str) -> dict[str, Any] | None:
    title = " ".join(str(rec.get("title") or "").split()).strip().rstrip(".")
    if not (12 <= len(title) <= 380):
        return None
    if EXCLUDED_TITLE_RE.search(title) or NON_EMPIRICAL_TITLE_RE.search(title):
        return None

    pub_types = [str(p).strip().lower() for p in ((rec.get("pubTypeList") or {}).get("pubType") or [])]
    if any(pt in EXCLUDED_PUB_TYPES for pt in pub_types) and "meta-analysis" not in pub_types:
        return None

    try:
        pub_year = int(rec.get("pubYear") or 0)
    except (TypeError, ValueError):
        return None
    if not (2006 <= pub_year <= 2026):
        return None

    j_obj = ((rec.get("journalInfo") or {}).get("journal") or {})
    journal = " ".join(str(j_obj.get("title") or "").split()).strip()[:190]
    jl = journal.lower()
    if any(bad in jl for bad in EXCLUDED_JOURNAL_KEYWORDS):
        return None

    issn_l = str(j_obj.get("essn") or j_obj.get("issn") or "").strip()
    doi = str(rec.get("doi") or "").strip()
    cited = int(rec.get("citedByCount") or 0)

    authors: list[dict[str, Any]] = []
    insts_seen: dict[str, dict[str, Any]] = {}
    raw_authors = ((rec.get("authorList") or {}).get("author") or [])
    for idx, a in enumerate(raw_authors):
        full_name = " ".join(str(a.get("fullName") or "").split()).strip()
        if not full_name:
            fn = str(a.get("firstName") or "").strip()
            ln = str(a.get("lastName") or "").strip()
            full_name = f"{fn} {ln}".strip()
        if not full_name:
            continue
        orcid = None
        a_id_obj = a.get("authorId")
        if isinstance(a_id_obj, dict) and str(a_id_obj.get("type") or "").upper() == "ORCID":
            orcid = str(a_id_obj.get("value") or "").strip() or None
        a_insts: list[dict[str, Any]] = []
        for aff_item in ((a.get("authorAffiliationDetailsList") or {}).get("authorAffiliation") or []):
            aff_text = " ".join(str(aff_item.get("affiliation") or "").split()).strip()
            if aff_text:
                rec_ins = {"name": aff_text[:180], "ror": None}
                a_insts.append(rec_ins)
                insts_seen.setdefault(aff_text[:120].lower(), rec_ins)
        pos = "first" if idx == 0 else ("last" if idx == len(raw_authors) - 1 else "middle")
        authors.append(
            {
                "name": full_name,
                "orcid": orcid,
                "position": pos,
                "is_corresponding": False,
                "institutions": a_insts[:3],
            }
        )

    funders: list[str] = []
    for g in ((rec.get("grantsList") or {}).get("grant") or []):
        agency = " ".join(str(g.get("agency") or "").split()).strip()
        if agency and agency not in funders:
            funders.append(agency)

    score = 92 if cited >= 150 else (89 if cited >= 75 else 86)
    pub_date = str((rec.get("journalInfo") or {}).get("printPublicationDate") or rec.get("firstPublicationDate") or "") or None
    entry: dict[str, Any] = {
        "id": f"educ-{pmcid.lower()}",
        "track": "education-policy",
        "stratum": "community_added",
        "score": score,
        "pmcid": pmcid,
        "doi": doi,
        "openalex_id": "",
        "title": title,
        "pub_year": pub_year,
        "journal_name": journal,
        "journal_issn": issn_l,
        "subfield": _classify_education_subfield(title, journal),
        "cited_by_count": cited,
        "is_retracted": False,
        "authors": authors[:25],
        "institutions": list(insts_seen.values())[:15],
        "funders": funders[:12],
        "editors": [],
        "review_timeline": {
            "received_date": None,
            "accepted_date": None,
            "published_date": pub_date,
            "turnaround_days": None,
        },
        "nct_ids": [],
        "data_deposit_urls": [],
    }
    if scan_text(json.dumps(entry, ensure_ascii=False), check_intent_language=False):
        return None
    return entry


def ingest_education(
    root: Path = ROOT,
    target_count: int = 50,
    dry_run: bool = False,
    manifest_out: Path | None = None,
) -> dict[str, Any]:
    works_path = root / "catalog" / "works.json"
    old_data = json.loads(works_path.read_text(encoding="utf-8"))
    existing_works = list(old_data.get("works") or [])
    existing_ids = {str(w.get("id") or "") for w in existing_works}
    existing_pmcids = {str(w.get("pmcid") or "").strip().upper() for w in existing_works if w.get("pmcid")}
    existing_dois = {normalize_doi(str(w.get("doi") or "")) for w in existing_works if w.get("doi")}

    audits_dir = root / "audits"
    if audits_dir.is_dir():
        for bdir in audits_dir.iterdir():
            pf = bdir / "proof.json"
            if pf.is_file():
                try:
                    p = json.loads(pf.read_text(encoding="utf-8"))
                    if p.get("pmcid"):
                        existing_pmcids.add(str(p["pmcid"]).strip().upper())
                    if p.get("doi"):
                        nd = normalize_doi(str(p["doi"]))
                        if nd:
                            existing_dois.add(nd)
                except (OSError, json.JSONDecodeError):
                    pass

    raw_by_pmc: dict[str, dict[str, Any]] = {}
    for label, q_str, max_pages in EDUCATION_QUERIES:
        cursor = "*"
        for page_idx in range(max_pages):
            try:
                data = _epmc_query(q_str, page_size=100, cursor_mark=cursor)
                results = ((data.get("resultList") or {}).get("result") or [])
                for rec in results:
                    pmc = normalize_pmcid(str(rec.get("pmcid") or ""))
                    if not pmc:
                        continue
                    prev = raw_by_pmc.get(pmc)
                    if prev is None or int(rec.get("citedByCount") or 0) > int(prev.get("citedByCount") or 0):
                        raw_by_pmc[pmc] = rec
                next_cursor = str(data.get("nextCursorMark") or "")
                print(f"[{label}] p{page_idx + 1}: hitCount={data.get('hitCount', 0)}, got={len(results)}, unique={len(raw_by_pmc)}", flush=True)
                if not next_cursor or next_cursor == cursor or not results:
                    break
                cursor = next_cursor
                time.sleep(0.25)
            except Exception as exc:
                print(f"WARN {label} p{page_idx + 1}: {exc}", flush=True)
                break

    pre_filtered: list[dict[str, Any]] = []
    local_ids: set[str] = set()
    local_pmcids: set[str] = set()
    local_dois: set[str] = set()

    for rec in sorted(raw_by_pmc.values(), key=lambda r: (-int(r.get("citedByCount") or 0), str(r.get("pmcid") or ""))):
        pmc = normalize_pmcid(str(rec.get("pmcid") or ""))
        if not pmc or pmc in existing_pmcids or pmc in local_pmcids:
            continue
        doi = str(rec.get("doi") or "").strip()
        ndoi = normalize_doi(doi) if doi else ""
        if ndoi and (ndoi in existing_dois or ndoi in local_dois):
            continue
        entry = _epmc_to_catalog_entry(rec, pmc)
        if not entry:
            continue
        wid = entry["id"]
        if wid in existing_ids or wid in local_ids:
            continue
        local_ids.add(wid)
        local_pmcids.add(pmc)
        if ndoi:
            local_dois.add(ndoi)
        pre_filtered.append(entry)

    shortlist: list[dict[str, Any]] = []
    journal_counts_pre: Counter[str] = Counter()
    for entry in pre_filtered:
        jkey = entry["journal_name"].lower().strip()
        cap = 15 if "cbe life sciences education" in jkey else 10
        if journal_counts_pre[jkey] >= cap + 5:
            continue
        journal_counts_pre[jkey] += 1
        shortlist.append(entry)
        if len(shortlist) >= max(target_count + 55, 105):
            break

    desk_cache_root = root / ".desk" / "cache"

    def _screen_one(entry: dict[str, Any]) -> tuple[dict[str, Any], bool, dict[str, int], str]:
        wid = entry["id"]
        pmc = entry["pmcid"]
        try:
            xml_bytes, _, _, _ = fetch_jats_xml(pmc, desk_cache_root / wid)
        except Exception as exc:
            return entry, False, {}, f"JATS fetch failed ({exc})"
        ok_quant, qinfo = _xml_has_quantitative_surface(xml_bytes)
        if not ok_quant:
            return entry, False, qinfo, f"insufficient quantitative/table XML ({qinfo})"
        return entry, True, qinfo, "ok"

    screened_results: dict[str, tuple[bool, dict[str, int], str]] = {}
    print(f"Screening JATS XML for {len(shortlist)} shortlisted education candidates...", flush=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        futs = {pool.submit(_screen_one, e): e["id"] for e in shortlist}
        for fut in as_completed(futs):
            e, ok_q, qi, msg = fut.result()
            screened_results[e["id"]] = (ok_q, qi, msg)

    selected: list[dict[str, Any]] = []
    journal_counts: Counter[str] = Counter()
    xml_stats_by_wid: dict[str, dict[str, int]] = {}
    for entry in shortlist:
        if len(selected) >= target_count:
            break
        wid = entry["id"]
        ok_q, qinfo, msg = screened_results.get(wid, (False, {}, "not screened"))
        if not ok_q:
            print(f"SKIP {wid} ({entry['pmcid']}): {msg} - {entry['title'][:60]}", flush=True)
            continue
        jkey = entry["journal_name"].lower().strip()
        cap = 15 if "cbe life sciences education" in jkey else 10
        if journal_counts[jkey] >= cap:
            continue
        journal_counts[jkey] += 1
        xml_stats_by_wid[wid] = qinfo
        selected.append(entry)

    if len(selected) < target_count:
        raise RuntimeError(f"Only found {len(selected)} qualifying education works (needed {target_count}).")

    # Validate in chunks of <= 25 against verify_queue_additions
    running_works = list(existing_works)
    accepted: list[dict[str, Any]] = []
    for i in range(0, len(selected), 25):
        chunk = selected[i : i + 25]
        base_obj = {"schema": "academic-audit-works.v1", "works": running_works}
        head_obj = {"schema": "academic-audit-works.v1", "works": running_works + chunk}
        ok, errs, _ = verify_queue_additions(root, base_obj, head_obj, live_fetch=False)
        if not ok:
            raise RuntimeError(f"Chunk {i // 25} failed verify_queue_additions: {errs[:5]}")
        running_works.extend(chunk)
        accepted.extend(chunk)

    if not dry_run and accepted:
        updated = {
            "schema": "academic-audit-works.v1",
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "works": running_works,
        }
        works_path.write_text(json.dumps(updated, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    if manifest_out is not None:
        manifest_out.parent.mkdir(parents=True, exist_ok=True)
        payload = [
            {
                **w,
                "xml_screen": xml_stats_by_wid.get(w["id"], {}),
            }
            for w in accepted
        ]
        manifest_out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    sub_counts = Counter(w["subfield"] for w in accepted)
    summary = {
        "added_count": len(accepted),
        "total_catalog_works": len(running_works),
        "by_subfield": dict(sub_counts),
        "by_journal": dict(journal_counts),
        "min_cites": min((w["cited_by_count"] for w in accepted), default=0),
        "max_cites": max((w["cited_by_count"] for w in accepted), default=0),
        "dry_run": dry_run,
    }
    print(json.dumps(summary, indent=2))
    for idx, w in enumerate(accepted, 1):
        qs = xml_stats_by_wid.get(w["id"], {})
        print(
            f"{idx:2d}. {w['cited_by_count']:4d} | {w['pub_year']} | {w['id']:16s} | "
            f"T={qs.get('tables',0):2d} S={qs.get('stats',0):3d} P={qs.get('pcts',0):2d} | {w['journal_name'][:28]:28s} | {w['title'][:65]}"
        )
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest top-50 open-access education scholarship works into catalog/works.json.")
    parser.add_argument("--target", type=int, default=50)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--manifest-out", type=str, default="")
    args = parser.parse_args(argv)
    m_path = Path(args.manifest_out) if args.manifest_out else None
    ingest_education(ROOT, target_count=args.target, dry_run=args.dry_run, manifest_out=m_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
