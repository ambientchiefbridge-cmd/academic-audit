#!/usr/bin/env python3
"""Ingest open-access education scholarship (2006-2026) into catalog/works.json.

Supports two modes:
1. Default (`--target N`): Top-N highest-cited Europe PMC education works with JATS quantitative XML verification.
2. Bulk corpus (`--bulk-corpus`): Exhaustively harvests open-access empirical education articles from
   (a) Europe PMC JATS XML across 55+ dedicated education journals and strict education topics in clean journals, and
   (b) ERIC peer-reviewed quantitative empirical journal articles (https://files.eric.ed.gov/fulltext/<EJ>.pdf),
   deduplicates against existing catalog/audits, validates every record against verify_queue invariants,
   writes compact one-work-per-line JSON under `--max-catalog-bytes` (default 82 MB), and screens the top
   `--top-screen` (default 50) highest-cited new works for immediate quantitative auditing.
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
from verify_queue import (  # noqa: E402
    PMCID_RE,
    WORK_ID_RE,
    is_public_https_url,
    normalize_doi,
    serialize_works_json,
    verify_queue_additions,
)

EPMC_SEARCH_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
ERIC_SEARCH_URL = "https://api.ies.ed.gov/eric/"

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
    "education sciences",
    "education and information technologies",
    "international journal of educational technology in higher education",
    "smart learning environments",
    "interactive learning environments",
    "research in science education",
    "journal of biology education",
    "journal of biological education",
    "biochemistry and molecular biology education",
    "advances in physiology education",
    "journal of undergraduate neuroscience education",
    "journal of statistics and data science education",
    "journal of statistics education",
    "primus",
    "journal of educational measurement",
    "journal of school psychology",
    "school psychology",
    "early childhood research quarterly",
    "journal of learning disabilities",
    "reading research quarterly",
    "scientific studies of reading",
    "journal for research in mathematics education",
    "educational studies in mathematics",
    "zdm",
    "economics of education review",
    "education finance and policy",
    "sociology of education",
    "journal of higher education",
    "research in higher education",
    "review of higher education",
    "assessment & evaluation in higher education",
    "active learning in higher education",
    "language learning",
    "tesol quarterly",
    "studies in second language acquisition",
    "system",
    "journal of educational computing research",
    "techtrends",
    "distance education",
    "online learning",
    "international review of research in open and distributed learning",
    "cogent education",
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

EDUCATION_BULK_QUERIES: list[tuple[str, str, int]] = [
    (
        "Bulk Dedicated Journals A",
        'OPEN_ACCESS:Y AND IN_EPMC:Y AND HAS_FT:Y AND PUB_YEAR:[2006 TO 2026] '
        'AND (JOURNAL:"CBE life sciences education" OR JOURNAL:"International journal of STEM education" '
        'OR JOURNAL:"npj science of learning" OR JOURNAL:"Frontiers in education" '
        'OR JOURNAL:"Journal of educational psychology" OR JOURNAL:"Educational psychology review" '
        'OR JOURNAL:"Learning and instruction" OR JOURNAL:"Computers & education" '
        'OR JOURNAL:"Contemporary educational psychology" OR JOURNAL:"Journal of microbiology & biology education" '
        'OR JOURNAL:"British journal of educational psychology" OR JOURNAL:"Mind, brain, and education" '
        'OR JOURNAL:"AERA open" OR JOURNAL:"Educational researcher" OR JOURNAL:"Review of educational research" '
        'OR JOURNAL:"American educational research journal" OR JOURNAL:"Journal of research in science teaching" '
        'OR JOURNAL:"Science education" OR JOURNAL:"Higher education" OR JOURNAL:"Teaching and teacher education" '
        'OR JOURNAL:"Journal of the learning sciences" OR JOURNAL:"Reading and writing" '
        'OR JOURNAL:"Physical review physics education research" OR JOURNAL:"Journal of chemical education")',
        10,
    ),
    (
        "Bulk Dedicated Journals B",
        'OPEN_ACCESS:Y AND IN_EPMC:Y AND HAS_FT:Y AND PUB_YEAR:[2006 TO 2026] '
        'AND (JOURNAL:"Educational evaluation and policy analysis" OR JOURNAL:"Studies in higher education" '
        'OR JOURNAL:"Journal of research on educational effectiveness" OR JOURNAL:"Journal of science education and technology" '
        'OR JOURNAL:"Instructional science" OR JOURNAL:"Journal of computer assisted learning" '
        'OR JOURNAL:"British journal of educational technology" OR JOURNAL:"Educational technology research and development" '
        'OR JOURNAL:"Journal of engineering education" OR JOURNAL:"International journal of science education" '
        'OR JOURNAL:"Education sciences" OR JOURNAL:"Education and information technologies" '
        'OR JOURNAL:"International journal of educational technology in higher education" OR JOURNAL:"Smart learning environments" '
        'OR JOURNAL:"Interactive learning environments" OR JOURNAL:"Research in science education" '
        'OR JOURNAL:"Journal of biology education" OR JOURNAL:"Journal of biological education" '
        'OR JOURNAL:"Biochemistry and molecular biology education" OR JOURNAL:"Advances in physiology education" '
        'OR JOURNAL:"Journal of undergraduate neuroscience education" OR JOURNAL:"Journal of statistics and data science education" '
        'OR JOURNAL:"Journal of statistics education" OR JOURNAL:"PRIMUS")',
        10,
    ),
    (
        "Bulk Dedicated Journals C",
        'OPEN_ACCESS:Y AND IN_EPMC:Y AND HAS_FT:Y AND PUB_YEAR:[2006 TO 2026] '
        'AND (JOURNAL:"Journal of educational measurement" OR JOURNAL:"Journal of school psychology" '
        'OR JOURNAL:"School psychology" OR JOURNAL:"Early childhood research quarterly" '
        'OR JOURNAL:"Journal of learning disabilities" OR JOURNAL:"Reading research quarterly" '
        'OR JOURNAL:"Scientific studies of reading" OR JOURNAL:"Journal for research in mathematics education" '
        'OR JOURNAL:"Educational studies in mathematics" OR JOURNAL:"ZDM" OR JOURNAL:"Economics of education review" '
        'OR JOURNAL:"Education finance and policy" OR JOURNAL:"Sociology of education" OR JOURNAL:"Journal of higher education" '
        'OR JOURNAL:"Research in higher education" OR JOURNAL:"Review of higher education" '
        'OR JOURNAL:"Assessment & evaluation in higher education" OR JOURNAL:"Active learning in higher education" '
        'OR JOURNAL:"Language learning" OR JOURNAL:"TESOL quarterly" OR JOURNAL:"Studies in second language acquisition" '
        'OR JOURNAL:"System" OR JOURNAL:"Journal of educational computing research" OR JOURNAL:"TechTrends" '
        'OR JOURNAL:"Distance education" OR JOURNAL:"Online learning" '
        'OR JOURNAL:"International review of research in open and distributed learning" OR JOURNAL:"Cogent education")',
        10,
    ),
    (
        "Bulk Clean Psychology & Multidisciplinary Education Topics",
        'OPEN_ACCESS:Y AND IN_EPMC:Y AND HAS_FT:Y AND PUB_YEAR:[2006 TO 2026] '
        'AND TITLE:("academic achievement" OR "achievement gap" OR "math anxiety" OR "mathematics achievement" '
        'OR "reading comprehension" OR "teacher effectiveness" OR "school readiness" OR "early numeracy" '
        'OR "early literacy" OR "phonics" OR "class size" OR "charter school" OR "growth mindset" '
        'OR "flipped classroom" OR "retrieval practice" OR "testing effect" OR "self-regulated learning" '
        'OR "undergraduate STEM" OR "peer instruction" OR "course-based undergraduate research" '
        'OR "STEM education" OR "higher education" OR "classroom instruction" OR "learning gains" '
        'OR "undergraduate biology" OR "undergraduate physics" OR "undergraduate chemistry" '
        'OR "student engagement" OR "student motivation" OR "school climate" OR "teacher burnout" '
        'OR "teacher training" OR "preservice teachers" OR "elementary school" OR "secondary school" '
        'OR "middle school" OR "high school students" OR "college students" OR "university students" '
        'OR "kindergarten" OR "preschool" OR "educational attainment" OR "school dropout" '
        'OR "tutoring" OR "homework" OR "formative assessment" OR "standardized testing" OR "curriculum") '
        'AND (JOURNAL:"Frontiers in psychology" OR JOURNAL:"PLoS ONE" OR JOURNAL:"BMC psychology" '
        'OR JOURNAL:"Scientific reports" OR JOURNAL:"Behavioral sciences" OR JOURNAL:"Sage open" '
        'OR JOURNAL:"Heliyon" OR JOURNAL:"Acta psychologica" OR JOURNAL:"Journal of intelligence" '
        'OR JOURNAL:"Developmental psychology" OR JOURNAL:"Child development" '
        'OR JOURNAL:"Psychology research and behavior management" '
        'OR JOURNAL:"Proceedings of the National Academy of Sciences of the United States of America") '
        'AND NOT TITLE:("patient" OR "patients" OR "clinical" OR "nursing" OR "medical" OR "dental" '
        'OR "pharmacy" OR "suicide" OR "depression" OR "anxiety disorder" OR "covid-19" OR "sars-cov-2" '
        'OR "smoking" OR "alcohol" OR "obesity" OR "sleep" OR "smartphone" OR "addiction" OR "cancer" '
        'OR "diabetes" OR "malaria" OR "cleft" OR "vaccine" OR "biomass" OR "deep learning" OR "neural network")',
        12,
    ),
]

ERIC_BULK_QUERIES: list[tuple[str, str, int]] = [
    (
        "ERIC Quantitative Research EJ",
        'id:EJ* AND peerreviewed:T AND e_fulltextauth:1 AND publicationtype:"Reports - Research" '
        'AND publicationdateyear:[2006 TO 2026] '
        'AND subject:("Statistical Analysis" OR "Analysis of Variance" OR "Regression (Statistics)" '
        'OR "Control Groups" OR "Pretests Posttests" OR "Randomized Controlled Trials" '
        'OR "Quasiexperimental Design" OR "Structural Equation Models" OR "Effect Size" '
        'OR "Meta Analysis" OR "Correlation" OR "T Tests")',
        30000,
    ),
    (
        "ERIC Empirical Research EJ",
        'id:EJ* AND peerreviewed:T AND e_fulltextauth:1 AND publicationtype:"Reports - Research" '
        'AND publicationdateyear:[2006 TO 2026]',
        30000,
    ),
]

ERIC_HIGH_QUANT_SUBJECTS = {
    "randomized controlled trials",
    "quasiexperimental design",
    "meta analysis",
    "structural equation models",
    "analysis of variance",
    "regression (statistics)",
    "effect size",
    "pretests posttests",
    "control groups",
    "statistical analysis",
    "t tests",
    "correlation",
}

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
    "diagnostics",
    "malaria",
    "bioinformatics",
    "archives of disease in childhood",
    "neuroanatomy",
    "research metrics",
    "systems biology",
    "histopathology",
    "pathology",
    "radiology",
    "oncology",
    "cardiology",
    "dermatology",
    "urology",
    "psychopharmacology",
    "immunology",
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
    r"neural\s+networks|inverse\s+materials|materials\s+design|ensemble-sindy|sparse\s+model|"
    r"histopathology|sinus|neurites|culture\s+medium|mammalian\s+cells|clefts|bibliometric|"
    r"snowballing|deep\s+active\s+learning|convolutional\s+neural|machine\s+learning|"
    r"automatic\s+segmentation|automated\s+tracing|classification\s+strategy|minority\s+class|"
    r"interatomic|chemical\s+space)\b",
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

EMAIL_OR_PHONE_HINT_RE = re.compile(r"@|\+?\d[\d\s()-]{8,}\d")
ERIC_ID_RE = re.compile(r"^EJ\d{4,10}$", re.IGNORECASE)


def _norm_title_key(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(title or "").lower())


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
    return json.loads(_http_get(url, timeout=45, retries=3).decode("utf-8"))


def _eric_query(search: str, start: int = 0, rows: int = 2000) -> dict[str, Any]:
    params = urllib.parse.urlencode(
        {
            "search": search,
            "rows": str(rows),
            "start": str(start),
            "fields": "id,title,author,source,issn,publicationdateyear,subject,publicationtype",
            "format": "json",
        }
    )
    url = f"{ERIC_SEARCH_URL}?{params}"
    return json.loads(_http_get(url, timeout=45, retries=3).decode("utf-8"))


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
            "finance",
            "tuition",
            "dropout",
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


def _epmc_to_catalog_entry(
    rec: dict[str, Any],
    pmcid: str,
    max_authors: int = 200,
    max_institutions: int = 15,
) -> dict[str, Any] | None:
    title = " ".join(html.unescape(str(rec.get("title") or "")).split()).strip().rstrip(".")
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
    journal = " ".join(html.unescape(str(j_obj.get("title") or "")).split()).strip()[:190]
    jl = journal.lower()
    if jl not in DEDICATED_EDUCATION_JOURNALS and any(bad in jl for bad in EXCLUDED_JOURNAL_KEYWORDS):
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
            if aff_text and not EMAIL_OR_PHONE_HINT_RE.search(aff_text):
                rec_ins = {"name": aff_text[:160], "ror": None}
                a_insts.append(rec_ins)
                insts_seen.setdefault(aff_text[:120].lower(), rec_ins)
        pos = "first" if idx == 0 else ("last" if idx == len(raw_authors) - 1 else "middle")
        authors.append(
            {
                "name": full_name[:100],
                "orcid": orcid,
                "position": pos,
                "is_corresponding": False,
                "institutions": a_insts[:2],
            }
        )

    funders: list[str] = []
    for g in ((rec.get("grantsList") or {}).get("grant") or []):
        agency = " ".join(str(g.get("agency") or "").split()).strip()
        if agency and agency not in funders:
            funders.append(agency[:120])

    score = 92 if cited >= 150 else (89 if cited >= 75 else (86 if cited >= 20 else 82))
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
        "authors": authors[:max_authors],
        "institutions": list(insts_seen.values())[:max_institutions],
        "funders": funders[:8],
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


def _normalize_eric_author(raw: str) -> str:
    txt = " ".join(html.unescape(str(raw or "")).split()).strip()
    if not txt or EMAIL_OR_PHONE_HINT_RE.search(txt):
        return ""
    if "," in txt:
        parts = [p.strip() for p in txt.split(",", 1)]
        if parts[0] and parts[1]:
            return f"{parts[1]} {parts[0]}"[:100]
    return txt[:100]


def _eric_to_catalog_entry(doc: dict[str, Any], is_high_quant: bool = False) -> dict[str, Any] | None:
    eid = str(doc.get("id") or "").strip().upper()
    if not ERIC_ID_RE.fullmatch(eid):
        return None
    wid = f"educ-{eid.lower()}"
    if not WORK_ID_RE.fullmatch(wid):
        return None

    title = " ".join(html.unescape(str(doc.get("title") or "")).split()).strip().rstrip(".")
    if not (12 <= len(title) <= 380):
        return None
    if EXCLUDED_TITLE_RE.search(title) or NON_EMPIRICAL_TITLE_RE.search(title):
        return None

    try:
        pub_year = int(doc.get("publicationdateyear") or 0)
    except (TypeError, ValueError):
        return None
    if not (2006 <= pub_year <= 2026):
        return None

    journal = " ".join(html.unescape(str(doc.get("source") or "ERIC Peer-Reviewed Journal")).split()).strip()[:190]
    jl = journal.lower()
    if jl not in DEDICATED_EDUCATION_JOURNALS and any(bad in jl for bad in EXCLUDED_JOURNAL_KEYWORDS):
        return None

    raw_issns = doc.get("issn") or []
    issn_val = ""
    if isinstance(raw_issns, list) and raw_issns:
        issn_val = re.sub(r"^E?ISSN[-:\s]*", "", str(raw_issns[0] or ""), flags=re.IGNORECASE).strip()[:32]
    elif isinstance(raw_issns, str):
        issn_val = re.sub(r"^E?ISSN[-:\s]*", "", raw_issns, flags=re.IGNORECASE).strip()[:32]

    raw_authors = doc.get("author") or []
    clean_names = [_normalize_eric_author(a) for a in raw_authors[:10]]
    clean_names = [n for n in clean_names if n]
    authors: list[dict[str, Any]] = []
    for idx, name in enumerate(clean_names):
        pos = "first" if idx == 0 else ("last" if idx == len(clean_names) - 1 else "middle")
        authors.append(
            {
                "name": name,
                "orcid": None,
                "position": pos,
                "is_corresponding": False,
                "institutions": [],
            }
        )

    subjects = [str(s).strip().lower() for s in (doc.get("subject") or [])]
    quant_hit = is_high_quant or any(s in ERIC_HIGH_QUANT_SUBJECTS for s in subjects)
    score = 82 if quant_hit else 76
    oa_pdf_url = f"https://files.eric.ed.gov/fulltext/{eid}.pdf"

    entry: dict[str, Any] = {
        "id": wid,
        "track": "education-policy",
        "stratum": "community_added",
        "score": score,
        "pmcid": "",
        "doi": "",
        "openalex_id": "",
        "title": title,
        "pub_year": pub_year,
        "journal_name": journal,
        "journal_issn": issn_val,
        "subfield": _classify_education_subfield(title, journal),
        "cited_by_count": 0,
        "is_retracted": False,
        "authors": authors,
        "institutions": [],
        "funders": [],
        "editors": [],
        "review_timeline": {
            "received_date": None,
            "accepted_date": None,
            "published_date": f"{pub_year}-01-01",
            "turnaround_days": None,
        },
        "nct_ids": [],
        "data_deposit_urls": [],
        "oa_pdf_url": oa_pdf_url,
    }
    if scan_text(json.dumps(entry, ensure_ascii=False), check_intent_language=False):
        return None
    return entry


def _validate_single_entry(
    w: dict[str, Any],
    seen_ids: set[str],
    seen_pmcids: set[str],
    seen_dois: set[str],
) -> bool:
    wid = str(w.get("id") or "")
    if not WORK_ID_RE.fullmatch(wid) or not wid.startswith("educ-") or wid in seen_ids:
        return False
    if w.get("track") != "education-policy" or w.get("stratum") != "community_added":
        return False
    sc = w.get("score")
    if isinstance(sc, bool) or not isinstance(sc, int) or not (50 <= sc <= 95):
        return False
    title = str(w.get("title") or "").strip()
    if not (5 <= len(title) <= 400):
        return False
    if len(str(w.get("journal_name") or "").strip()) > 200:
        return False
    pmcid = str(w.get("pmcid") or "").strip().upper()
    ndoi = normalize_doi(str(w.get("doi") or ""))
    oa_pdf_url = str(w.get("oa_pdf_url") or "").strip()
    if pmcid:
        if not PMCID_RE.fullmatch(pmcid) or pmcid in seen_pmcids:
            return False
    if ndoi and ndoi in seen_dois:
        return False
    has_pmc = bool(pmcid and PMCID_RE.fullmatch(pmcid))
    has_pdf = bool(oa_pdf_url and is_public_https_url(oa_pdf_url))
    if oa_pdf_url and not has_pdf:
        return False
    if not has_pmc and not has_pdf:
        return False
    return True


def _load_existing_dedup_sets(root: Path) -> tuple[list[dict[str, Any]], set[str], set[str], set[str], set[str]]:
    works_path = root / "catalog" / "works.json"
    old_data = json.loads(works_path.read_text(encoding="utf-8"))
    existing_works = list(old_data.get("works") or [])
    existing_ids = {str(w.get("id") or "") for w in existing_works if w.get("id")}
    existing_pmcids = {str(w.get("pmcid") or "").strip().upper() for w in existing_works if w.get("pmcid")}
    existing_dois = {normalize_doi(str(w.get("doi") or "")) for w in existing_works if w.get("doi")}
    existing_titles = {_norm_title_key(str(w.get("title") or "")) for w in existing_works if w.get("title")}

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
                    wm = p.get("work_meta") or {}
                    if wm.get("title"):
                        existing_titles.add(_norm_title_key(str(wm["title"])))
                except (OSError, json.JSONDecodeError):
                    pass
    existing_titles.discard("")
    return existing_works, existing_ids, existing_pmcids, existing_dois, existing_titles


def _harvest_epmc_candidates(queries: list[tuple[str, str, int]], page_size: int = 100) -> dict[str, dict[str, Any]]:
    raw_by_pmc: dict[str, dict[str, Any]] = {}
    for label, q_str, max_pages in queries:
        cursor = "*"
        for page_idx in range(max_pages):
            try:
                data = _epmc_query(q_str, page_size=page_size, cursor_mark=cursor)
                results = ((data.get("resultList") or {}).get("result") or [])
                for rec in results:
                    pmc = normalize_pmcid(str(rec.get("pmcid") or ""))
                    if not pmc:
                        continue
                    prev = raw_by_pmc.get(pmc)
                    if prev is None or int(rec.get("citedByCount") or 0) > int(prev.get("citedByCount") or 0):
                        raw_by_pmc[pmc] = rec
                next_cursor = str(data.get("nextCursorMark") or "")
                print(
                    f"[{label}] p{page_idx + 1}: hitCount={data.get('hitCount', 0)}, got={len(results)}, unique={len(raw_by_pmc)}",
                    flush=True,
                )
                if not next_cursor or next_cursor == cursor or not results:
                    break
                cursor = next_cursor
                time.sleep(0.15)
            except Exception as exc:
                print(f"WARN {label} p{page_idx + 1}: {exc}", flush=True)
                break
    return raw_by_pmc


def _screen_top_quantitative_pmc(
    root: Path,
    candidates: list[dict[str, Any]],
    target_count: int,
    journal_cap: int = 12,
    pre_cap: int = 16,
) -> tuple[list[dict[str, Any]], dict[str, dict[str, int]]]:
    shortlist: list[dict[str, Any]] = []
    journal_counts_pre: Counter[str] = Counter()
    for entry in candidates:
        jkey = entry["journal_name"].lower().strip()
        if journal_counts_pre[jkey] >= pre_cap:
            continue
        journal_counts_pre[jkey] += 1
        shortlist.append(entry)
        if len(shortlist) >= max(target_count * 3, 150):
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
    with ThreadPoolExecutor(max_workers=4) as pool:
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
        if journal_counts[jkey] >= journal_cap:
            continue
        journal_counts[jkey] += 1
        xml_stats_by_wid[wid] = qinfo
        selected.append(entry)

    return selected, xml_stats_by_wid


def ingest_education(
    root: Path = ROOT,
    target_count: int = 50,
    dry_run: bool = False,
    manifest_out: Path | None = None,
) -> dict[str, Any]:
    existing_works, existing_ids, existing_pmcids, existing_dois, _ = _load_existing_dedup_sets(root)
    raw_by_pmc = _harvest_epmc_candidates(EDUCATION_QUERIES, page_size=100)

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

    selected, xml_stats_by_wid = _screen_top_quantitative_pmc(root, pre_filtered, target_count=target_count)
    if len(selected) < target_count:
        raise RuntimeError(f"Only found {len(selected)} qualifying education works (needed {target_count}).")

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

    works_path = root / "catalog" / "works.json"
    if not dry_run and accepted:
        updated = {
            "schema": "academic-audit-works.v1",
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "works": running_works,
        }
        works_path.write_text(serialize_works_json(updated), encoding="utf-8", newline="\n")

    if manifest_out is not None:
        manifest_out.parent.mkdir(parents=True, exist_ok=True)
        payload = [{**w, "xml_screen": xml_stats_by_wid.get(w["id"], {})} for w in accepted]
        manifest_out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    sub_counts = Counter(w["subfield"] for w in accepted)
    summary = {
        "added_count": len(accepted),
        "total_catalog_works": len(running_works),
        "by_subfield": dict(sub_counts),
        "min_cites": min((w["cited_by_count"] for w in accepted), default=0),
        "max_cites": max((w["cited_by_count"] for w in accepted), default=0),
        "dry_run": dry_run,
    }
    print(json.dumps(summary, indent=2))
    return summary


def ingest_education_bulk(
    root: Path = ROOT,
    max_catalog_bytes: int = 82_000_000,
    top_screen: int = 50,
    skip_eric: bool = False,
    dry_run: bool = False,
    manifest_out: Path | None = None,
) -> dict[str, Any]:
    existing_works, seen_ids, seen_pmcids, seen_dois, seen_titles = _load_existing_dedup_sets(root)
    ts_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    base_serialized = serialize_works_json(
        {"schema": "academic-audit-works.v1", "generated_at_utc": ts_utc, "works": existing_works}
    ).encode("utf-8")
    current_bytes = len(base_serialized)
    byte_budget = max_catalog_bytes - 256
    print(
        f"Existing catalog: {len(existing_works):,} works, compact bytes={current_bytes:,}, cap={max_catalog_bytes:,}",
        flush=True,
    )

    if current_bytes >= byte_budget:
        raise RuntimeError(f"Compact baseline catalog ({current_bytes:,}) already meets cap ({byte_budget:,}).")

    # Layer 1: Exhaustive Europe PMC open-access education JATS XML harvest
    raw_by_pmc = _harvest_epmc_candidates(EDUCATION_BULK_QUERIES, page_size=1000)
    layer1_candidates: list[dict[str, Any]] = []
    for rec in sorted(raw_by_pmc.values(), key=lambda r: (-int(r.get("citedByCount") or 0), str(r.get("pmcid") or ""))):
        pmc = normalize_pmcid(str(rec.get("pmcid") or ""))
        if not pmc or pmc in seen_pmcids:
            continue
        doi = str(rec.get("doi") or "").strip()
        ndoi = normalize_doi(doi) if doi else ""
        if ndoi and ndoi in seen_dois:
            continue
        entry = _epmc_to_catalog_entry(rec, pmc, max_authors=12, max_institutions=8)
        if not entry:
            continue
        tkey = _norm_title_key(entry["title"])
        if not tkey or tkey in seen_titles:
            continue
        if not _validate_single_entry(entry, seen_ids, seen_pmcids, seen_dois):
            continue
        seen_ids.add(entry["id"])
        seen_pmcids.add(pmc)
        if ndoi:
            seen_dois.add(ndoi)
        seen_titles.add(tkey)
        layer1_candidates.append(entry)

    print(f"Layer 1 (Europe PMC) clean deduplicated candidates: {len(layer1_candidates):,}", flush=True)

    appended_pmc: list[dict[str, Any]] = []
    for entry in layer1_candidates:
        line_bytes = len(("    " + json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + ",\n").encode("utf-8"))
        if current_bytes + line_bytes > byte_budget:
            print(f"Reached byte budget during Layer 1 at +{len(appended_pmc):,} EPMC works.", flush=True)
            break
        current_bytes += line_bytes
        appended_pmc.append(entry)

    # Layer 2: ERIC peer-reviewed quantitative EJ PDF harvest within remaining byte budget
    appended_eric: list[dict[str, Any]] = []
    if not skip_eric and current_bytes + 1024 < byte_budget:
        for label, q_str, max_rows in ERIC_BULK_QUERIES:
            if current_bytes + 1024 >= byte_budget:
                break
            is_quant_query = "Quantitative" in label
            start = 0
            page_rows = 2000
            total_found = None
            while start < max_rows and current_bytes + 1024 < byte_budget:
                try:
                    data = _eric_query(q_str, start=start, rows=page_rows)
                except Exception as exc:
                    print(f"WARN {label} start={start}: {exc}", flush=True)
                    break
                resp = data.get("response") or {}
                if total_found is None:
                    total_found = int(resp.get("numFound") or 0)
                    print(f"[{label}] numFound={total_found:,}", flush=True)
                docs = resp.get("docs") or []
                if not docs:
                    break
                added_page = 0
                budget_hit = False
                for doc in docs:
                    entry = _eric_to_catalog_entry(doc, is_high_quant=is_quant_query)
                    if not entry:
                        continue
                    tkey = _norm_title_key(entry["title"])
                    if not tkey or tkey in seen_titles:
                        continue
                    if not _validate_single_entry(entry, seen_ids, seen_pmcids, seen_dois):
                        continue
                    line_bytes = len(
                        ("    " + json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + ",\n").encode("utf-8")
                    )
                    if current_bytes + line_bytes > byte_budget:
                        budget_hit = True
                        break
                    seen_ids.add(entry["id"])
                    seen_titles.add(tkey)
                    current_bytes += line_bytes
                    appended_eric.append(entry)
                    added_page += 1
                print(
                    f"[{label}] start={start:,}: got={len(docs)}, added={added_page}, "
                    f"total_eric={len(appended_eric):,}, est_bytes={current_bytes:,}",
                    flush=True,
                )
                if budget_hit:
                    print(f"Reached max_catalog_bytes ceiling ({max_catalog_bytes:,}) during {label}.", flush=True)
                    break
                start += len(docs)
                if start >= (total_found or 0):
                    break
                time.sleep(0.15)

    all_added = appended_pmc + appended_eric
    if not all_added:
        raise RuntimeError("Bulk ingestion produced zero new qualifying education works.")

    # Verify schema invariants via verify_queue_additions on a 25-work mixed sample chunk
    sample_chunk = appended_pmc[:15] + appended_eric[:10]
    if sample_chunk:
        base_obj = {"schema": "academic-audit-works.v1", "works": existing_works}
        head_obj = {"schema": "academic-audit-works.v1", "works": existing_works + sample_chunk}
        ok_sample, sample_errs, _ = verify_queue_additions(root, base_obj, head_obj, live_fetch=False)
        if not ok_sample:
            raise RuntimeError(f"Mixed 25-work sample failed verify_queue_additions: {sample_errs[:5]}")

    final_works = existing_works + all_added
    final_payload = {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": ts_utc,
        "works": final_works,
    }
    final_text = serialize_works_json(final_payload)
    final_bytes = len(final_text.encode("utf-8"))
    if final_bytes > max_catalog_bytes:
        raise RuntimeError(f"Final serialized catalog ({final_bytes:,} B) exceeded cap ({max_catalog_bytes:,} B).")

    works_path = root / "catalog" / "works.json"
    if not dry_run:
        works_path.write_text(final_text, encoding="utf-8", newline="\n")

    selected_top: list[dict[str, Any]] = []
    xml_stats_by_wid: dict[str, dict[str, int]] = {}
    if top_screen > 0 and appended_pmc:
        selected_top, xml_stats_by_wid = _screen_top_quantitative_pmc(root, appended_pmc, target_count=top_screen)
        if manifest_out is not None:
            manifest_out.parent.mkdir(parents=True, exist_ok=True)
            m_payload = [{**w, "xml_screen": xml_stats_by_wid.get(w["id"], {})} for w in selected_top]
            manifest_out.write_text(json.dumps(m_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    total_edu = sum(1 for w in final_works if w.get("track") == "education-policy")
    summary = {
        "added_total": len(all_added),
        "added_epmc": len(appended_pmc),
        "added_eric": len(appended_eric),
        "total_education_policy": total_edu,
        "total_catalog_works": len(final_works),
        "catalog_bytes": final_bytes,
        "top_screened_count": len(selected_top),
        "top_screened_min_cites": min((w["cited_by_count"] for w in selected_top), default=0),
        "top_screened_max_cites": max((w["cited_by_count"] for w in selected_top), default=0),
        "by_subfield_added": dict(Counter(w["subfield"] for w in all_added)),
        "dry_run": dry_run,
    }
    print(json.dumps(summary, indent=2))
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest open-access education scholarship works into catalog/works.json.")
    parser.add_argument("--target", type=int, default=50)
    parser.add_argument("--bulk-corpus", action="store_true")
    parser.add_argument("--max-catalog-bytes", type=int, default=82_000_000)
    parser.add_argument("--top-screen", type=int, default=50)
    parser.add_argument("--skip-eric", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--manifest-out", type=str, default="")
    args = parser.parse_args(argv)
    m_path = Path(args.manifest_out) if args.manifest_out else None
    if args.bulk_corpus:
        ingest_education_bulk(
            ROOT,
            max_catalog_bytes=args.max_catalog_bytes,
            top_screen=args.top_screen,
            skip_eric=args.skip_eric,
            dry_run=args.dry_run,
            manifest_out=m_path,
        )
    else:
        ingest_education(ROOT, target_count=args.target, dry_run=args.dry_run, manifest_out=m_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
