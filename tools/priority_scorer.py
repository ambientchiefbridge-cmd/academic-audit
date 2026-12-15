#!/usr/bin/env python3
"""Dynamic 3-pillar audit priority and entity-association scoring engine for academic-audit.

Computes transparent, reproducible priority scores (0-100) across catalog/works.json without
mutating the append-only catalog:
  1. Impact & Importance (0-30): age-normalized citation stock + velocity, venue tier, authority.
  2. Detection Surface (0-35): empirical/trial/regression/COI checkability, Empirical Bayes
     venue discrepancy prior, turnaround speed, and cached precheck lead bonuses.
  3. Relatedness & Association Risk (0-35): shared co-author team, author, handling editor,
     funder, institution, and venue links with prior FINDING_CONFIRMED audits (dampened by
     REPRODUCED_CLEAN history), plus multi-paper catalog cluster leverage.

Priority scores rank operational audit value and shared metadata links; they never presume error.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import itertools
import json
import math
from pathlib import Path
import re
import sys
from typing import Any
import unicodedata

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from headline_impact import resolve_headline_impact  # noqa: E402

JOURNAL_ALIASES: dict[str, str] = {
    "front psychol": "frontiers in psychology",
    "frontiers in psychology": "frontiers in psychology",
    "plos one": "plos one",
    "plo s one": "plos one",
    "front public health": "frontiers in public health",
    "frontiers in public health": "frontiers in public health",
    "front oncol": "frontiers in oncology",
    "frontiers in oncology": "frontiers in oncology",
    "behav sci basel": "behavioral sciences",
    "behav sci": "behavioral sciences",
    "behavioral sciences": "behavioral sciences",
    "behavioral sciences basel switzerland": "behavioral sciences",
    "sci rep": "scientific reports",
    "scientific reports": "scientific reports",
    "nat commun": "nature communications",
    "nature communications": "nature communications",
    "jama netw open": "jama network open",
    "jama network open": "jama network open",
    "front nutr": "frontiers in nutrition",
    "frontiers in nutrition": "frontiers in nutrition",
    "bmc psychol": "bmc psychology",
    "bmc psychology": "bmc psychology",
    "int j womens health": "international journal of women's health",
    "international journal of women's health": "international journal of women's health",
    "jmir ment health": "jmir mental health",
    "jmir mental health": "jmir mental health",
    "j med internet res": "journal of medical internet research",
    "journal of medical internet research": "journal of medical internet research",
    "nat med": "nature medicine",
    "nature medicine": "nature medicine",
    "bmj open": "bmj open",
    "lancet": "the lancet",
    "the lancet": "the lancet",
    "lancet london england": "the lancet",
    "bmj": "bmj",
    "bmj clinical research ed": "bmj",
    "n engl j med": "new england journal of medicine",
    "nejm": "new england journal of medicine",
    "new england journal of medicine": "new england journal of medicine",
    "proc natl acad sci u s a": "pnas",
    "pnas": "pnas",
    "plos med": "plos medicine",
    "plos medicine": "plos medicine",
    "j consum policy": "journal of consumer policy",
    "journal of consumer policy": "journal of consumer policy",
}

ISSN_ALIASES: dict[str, str] = {
    "0099-5355": "0140-6736",  # The Lancet (electronic/print pair)
    "0007-1447": "1756-1833",  # BMJ
    "1476-4687": "0028-0836",  # Nature
    "1438-8871": "1439-4456",  # Journal of Medical Internet Research
    "1467-8624": "0009-3920",  # Child Development
}

TIER1_VENUES: set[str] = {
    "nature",
    "science",
    "cell",
    "the lancet",
    "new england journal of medicine",
    "jama",
    "bmj",
    "pnas",
    "nature medicine",
    "plos medicine",
    "harvard law review",
    "yale law journal",
    "stanford law review",
    "columbia law review",
    "university of chicago law review",
    "new york university law review",
    "nyu law review",
    "michigan law review",
    "virginia law review",
    "california law review",
    "critical inquiry",
    "pmla",
    "american historical review",
    "past & present",
    "past and present",
    "journal of philosophy",
    "philosophical review",
    "mind",
    "nous",
    "ethics",
    "history and theory",
    "new literary history",
    "representations",
    "language",
    "linguistic inquiry",
    "speculum",
    "classical quarterly",
    "american economic review",
    "journal of political economy",
    "quarterly journal of economics",
    "econometrica",
    "review of economic studies",
    "review of economics and statistics",
}

TIER2_VENUES: set[str] = {
    "nature communications",
    "jama network open",
    "scientific reports",
    "plos one",
    "frontiers in psychology",
    "frontiers in public health",
    "frontiers in oncology",
    "frontiers in nutrition",
    "bmj open",
    "nutrients",
    "minnesota law review",
    "notre dame law review",
    "william & mary law review",
    "william and mary law review",
    "fordham law review",
    "fordham journal of corporate & financial law",
    "texas law review",
    "georgetown law journal",
    "vanderbilt law review",
    "cornell law review",
    "environmental humanities",
    "small axe",
    "small axe a caribbean journal of criticism",
    "public culture",
    "signs",
    "applied linguistics",
    "discourse studies",
    "language teaching",
    "church history",
    "journal of economic history",
    "american economic journal applied economics",
    "american economic journal economic policy",
    "journal of development economics",
    "journal of public economics",
    "journal of labor economics",
    "economic journal",
    "nber working paper series",
}

TRIAL_TITLE_RE = re.compile(
    r"\b(?:randomized|randomised|clinical trial|phase\s+(?:i{1,3}|iv|[1-4])|placebo|double-blind|trial)\b",
    re.IGNORECASE,
)
STAT_TITLE_RE = re.compile(
    r"\b(?:mediation|moderated|structural equation|regression|cross-sectional|survey|questionnaire|"
    r"scale|anova|mendelian randomisation|mendelian randomization|meta-analysis|cohort|odds ratio)\b",
    re.IGNORECASE,
)
ML_BIO_TITLE_RE = re.compile(
    r"\b(?:machine learning|deep learning|neural network|feature selection|classification|prediction|"
    r"western blot|immunoblot|transcriptom\w*|microarray)\b",
    re.IGNORECASE,
)
COI_POLICY_TITLE_RE = re.compile(
    r"\b(?:e-cigarette|vaping|tobacco|nicotine|smoking|opioid|firearm|gun|abortion|pregnancy termination|"
    r"vaccine|pharmaceutical|beverage|sugar|cannabis|social media)\b",
    re.IGNORECASE,
)
LAW_COI_TITLE_RE = re.compile(
    r"\b(?:corporate|merger|acquisition|revlon|antitrust|arbitration|securities|patent|bankruptcy|"
    r"pharmaceutical|energy|environmental|class action|tort|regulation|shareholder|fiduciary)\b",
    re.IGNORECASE,
)
META_ANALYSIS_TITLE_RE = re.compile(
    r"\b(?:systematic review|meta-analysis|randomized|randomised|clinical trial)\b",
    re.IGNORECASE,
)
NON_EMPIRICAL_TITLE_RE = re.compile(
    r"(?:\b(?:prisma(?:\s+20\d\d|\s*-\s*[a-z]+)?|strobe(?:\s*-\s*[a-z]+)?|consort(?:\s+20\d\d)?|"
    r"spirit\s+20\d\d|tripod(?:\+ai)?|robins-[ie]|equator\s+network|reporting\s+guideline[s]?|"
    r"guideline[s]?\s+for\s+(?:reporting|performing|conducting)|explanation\s+and\s+elaboration|"
    r"a\s+guide,\s+glossary,\s+and\s+checklist)\b|"
    r"\bstudy\s+protocol\b|\bprotocol\s+for\s+a\s+(?:randomized|randomised|double-blind|clinical|"
    r"cluster|pilot|multicenter|multi-center|phase)\b|:\s*a?\s*protocol\s+for\b|"
    r"\bcurrent\s+methods\s+and\s+challenges\b|\brecent\s+developments\s+in\s+mendelian\s+randomi[sz]ation\b|"
    r":\s*a\s+review\.?$|\ba\s+tutorial\s+on\b|\ba\s+blueprint\s+for\s+efficient\b|"
    r"\bprinciples\s+of\s+confounder\s+selection\b|"
    r"\ban\s+examination\s+of\s+multivariable\s+mendelian\s+randomi[sz]ation\b)",
    re.IGNORECASE,
)
REPRO_CRISIS_SURFACE_RE = re.compile(
    r"\b(?:experiment[s]?\s+[1-9]|study\s+[1-9]|multi-study|priming|ego\s+depletion|social\s+exclusion|"
    r"moral\s+judgment|framing|nudge|stereotype\s+threat|western\s+blot|immunoblot|xenograft|"
    r"apoptosis|cell\s+viability|mtt\s+assay|proliferation|replication|reproducib\w*)\b",
    re.IGNORECASE,
)
REPRO_CRISIS_VENUES: set[str] = {
    "psychological science",
    "journal of personality and social psychology",
    "journal of experimental social psychology",
    "journal of experimental psychology general",
    "cognition",
    "emotion",
    "personality and social psychology bulletin",
    "journal of consumer research",
    "organizational behavior and human decision processes",
    "management science",
    "judgment and decision making",
    "pnas",
    "elife",
    "cancer research",
    "oncogene",
    "oncotarget",
    "cell reports",
    "journal of biological chemistry",
    "plos biology",
}
HIGH_SEVERITY_VERDICTS: set[str] = {
    "SYNTHETIC_DATA_DISPERSION_ANOMALY",
    "SUBPANEL_DUPLICATION_MATCH",
    "BASELINE_DISTRIBUTION_ANOMALY",
    "REGISTERED_ENDPOINT_DIVERGENCE",
    "UNDECLARED_SUBSET_DEPENDENCE",
    "PREPROCESSING_DATA_LEAKAGE",
    "EVIDENTIAL_FRAGILITY_ANOMALY",
    "DECISION_P_MISMATCH",
    "BOUNDED_DISTRIBUTION_INFEASIBLE",
    "DISGUISED_PLAGIARISM_SPINBOT",
    "UNATTRIBUTED_VERBATIM_OVERLAP",
    "UNDISCLOSED_FUNDING_OR_COI",
    "PHANTOM_OR_MISMATCHED_CITATION",
    "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY",
    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY",
    "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY",
    "PLOT_GEOMETRY_STAT_MISMATCH",
    "CITATION_SEQUENCE_PARAPHRASE_OVERLAP",
    "TABLE_SKELETON_TEMPLATE_CLONE",
    "UNQUOTED_PAWN_SACRIFICE_OVERLAP",
    "FOOTNOTE_STRING_LAUNDERING",
    "LEGAL_AUTHORITY_MISQUOTATION",
    "UNDISCLOSED_CASE_COUNSEL_COI",
    "UNDISCLOSED_DUPLICATE_PUBLICATION",
    "PANEL_OR_DID_DATA_ANOMALY",
    "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION",
    "DOCUMENT_PROVENANCE_ANACHRONISM",
    "VECTOR_CURVE_OR_MASKING_ANOMALY",
    "NUCLEOTIDE_REAGENT_MISMATCH",
    "MISIDENTIFIED_CELL_LINE_OR_ACCESSION",
    "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY",
    "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY",
    "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY",
    "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION",
    "CROSS_LANGUAGE_OVERLAP_ANOMALY",
    "PRIMARY_SOURCE_MISQUOTATION",
    "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY",
    "LLM_GENERATION_RESIDUE_ARTIFACT",
    "GRANT_OR_ETHICS_RECORD_CONTRADICTION",
    "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY",
    "BLOT_SPLICE_OR_SCALE_CONTRADICTION",
    "SEEDED_RNG_DATA_GENERATION",
}
STANDARD_VERDICTS: set[str] = {
    "ARITHMETIC_IMPOSSIBILITY",
    "DF_SAMPLE_SIZE_MISMATCH",
    "REGRESSION_CI_STAT_IMPOSSIBILITY",
    "CONTINGENCY_MARGIN_IMPOSSIBILITY",
    "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY",
    "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY",
}
NON_EMPIRICAL_TRACKS: set[str] = {"humanities", "law-reviews"}
INITIALS_TOKEN_RE = re.compile(r"^[A-Z]{1,3}$")
NON_ALNUM_RE = re.compile(r"[^a-z0-9\s]+")
SPACE_RE = re.compile(r"\s+")
COMMON_HOMONYM_SURNAMES: set[str] = {
    "li", "wang", "zhang", "liu", "chen", "yang", "huang", "zhao", "wu", "zhou",
    "xu", "sun", "ma", "zhu", "hu", "guo", "lin", "he", "gao", "luo", "kim", "lee",
    "park", "smith", "jones", "brown", "johnson", "williams", "miller", "davis",
}

RELATION_PRIORITY = {
    "same_team": 0,
    "same_author": 1,
    "same_handling_editor": 2,
    "same_funder": 3,
    "same_institution": 4,
    "same_journal": 5,
}


def _strip_accents(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", str(text or ""))
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def _clean_key(text: str) -> str:
    s = _strip_accents(text).lower().replace("\u2010", " ").replace("\u2013", " ").replace("-", " ")
    # Collapse single-letter dotted initials (e.g. "T.H." / "T. H." -> "th")
    s = re.sub(r"\b([a-z])\.\s*([a-z])\b\.?", r"\1\2", s)
    s = re.sub(r"\b([a-z])\s+([a-z])\b", r"\1\2", s)
    s = NON_ALNUM_RE.sub(" ", s)
    return SPACE_RE.sub(" ", s).strip()


def normalize_journal_key(journal_name: str, journal_issn: str = "") -> str:
    cleaned = _clean_key(journal_name)
    if cleaned in JOURNAL_ALIASES:
        return JOURNAL_ALIASES[cleaned]
    if cleaned:
        return cleaned
    issn = str(journal_issn or "").strip().upper()
    issn = ISSN_ALIASES.get(issn, issn)
    return f"issn:{issn.lower()}" if issn else ""


def _parse_author_parts(name: str) -> tuple[str, str, str]:
    """Return (surname, initials, first_given) normalized to lowercase ascii tokens.

    Handles both OpenAlex ('Veronika Whitesell Skrivankova', 'Frank H. Easterbrook')
    and Europe PMC ('Karataev MM', 'Akkaliyev Y', 'Wang Y') formats.
    """
    raw = _strip_accents(str(name or "")).replace(".", " ").replace(",", " ").replace("\u2010", "-")
    tokens = [t.strip() for t in SPACE_RE.split(raw) if t.strip()]
    if not tokens:
        return "", "", ""
    if len(tokens) == 1:
        tok = re.sub(r"[^a-z0-9]", "", tokens[0].lower())
        return tok, "", ""

    # Europe PMC format: "Surname FM" or "De La Cruz JM" where last token is 1-3 ALL-CAPS initials
    last_raw = tokens[-1]
    if INITIALS_TOKEN_RE.fullmatch(last_raw) and any(ch.islower() for ch in tokens[0]):
        surname = re.sub(r"[^a-z0-9]", "", tokens[-2].lower())
        initials = last_raw.lower()
        return surname, initials, ""

    # OpenAlex / standard Western format: "First [Middle...] Surname"
    # Strip trailing suffixes like Jr, III, PhD
    suffixes = {"jr", "sr", "ii", "iii", "iv", "phd", "md"}
    while len(tokens) > 2 and tokens[-1].lower() in suffixes:
        tokens.pop()
    surname = re.sub(r"[^a-z0-9]", "", tokens[-1].lower())
    given_tokens = [re.sub(r"[^a-z0-9]", "", t.lower()) for t in tokens[:-1]]
    given_tokens = [t for t in given_tokens if t]
    initials = "".join(t[0] for t in given_tokens[:3])
    first_given = given_tokens[0] if given_tokens and len(given_tokens[0]) >= 3 else ""
    return surname, initials, first_given


def _extract_raw_entities(work: dict[str, Any]) -> dict[str, Any]:
    """Extract raw candidate entity keys and labels before catalog-frequency collision filtering."""
    author_entries: list[dict[str, Any]] = []
    seen_team_tokens: list[tuple[str, str]] = []
    roster_aid = str(work.get("roster_author_id") or "").strip().lower()
    roster_name = str(work.get("roster_author_name") or "").strip()

    for idx, a in enumerate(work.get("authors") or []):
        if isinstance(a, str):
            a_name = a.strip()
            orcid = ""
        elif isinstance(a, dict):
            a_name = str(a.get("name") or "").strip()
            orcid = str(a.get("orcid") or "").removeprefix("https://orcid.org/").strip()
        else:
            continue
        if not a_name and not orcid:
            continue
        surname, initials, first_given = _parse_author_parts(a_name)
        strong_keys: list[str] = []
        if orcid:
            strong_keys.append(f"orcid:{orcid.lower()}")
        if roster_aid and (idx == 0 or (roster_name and roster_name.lower() == a_name.lower())):
            strong_keys.append(f"roster:{roster_aid}")
        if surname and first_given and not (surname in COMMON_HOMONYM_SURNAMES and len(first_given) <= 4):
            strong_keys.append(f"name:{surname}_{first_given}")

        init_key = f"{surname}_{initials}" if (surname and initials) else ""
        author_entries.append(
            {
                "label": a_name or orcid,
                "surname": surname,
                "initials": initials,
                "strong_keys": strong_keys,
                "init_key": init_key,
            }
        )
        if init_key:
            seen_team_tokens.append((init_key, a_name or init_key))

    # Include roster_author_id even if authors list is empty
    if roster_aid and not any(f"roster:{roster_aid}" in e["strong_keys"] for e in author_entries):
        author_entries.append(
            {
                "label": roster_name or roster_aid,
                "surname": "",
                "initials": "",
                "strong_keys": [f"roster:{roster_aid}"],
                "init_key": "",
            }
        )

    # Co-author team dyads (2+ shared authors) for normal-sized research teams (2..15 authors)
    team_keys: list[tuple[str, str]] = []
    if 2 <= len(seen_team_tokens) <= 15:
        dedup_tokens: list[tuple[str, str]] = []
        used_k: set[str] = set()
        for k, lbl in seen_team_tokens[:10]:
            if k not in used_k:
                used_k.add(k)
                dedup_tokens.append((k, lbl))
        for (k1, l1), (k2, l2) in itertools.combinations(dedup_tokens, 2):
            if k1 <= k2:
                team_keys.append((f"team:{k1}+{k2}", f"{l1} & {l2}"))
            else:
                team_keys.append((f"team:{k2}+{k1}", f"{l2} & {l1}"))

    inst_keys: list[tuple[str, str]] = []
    seen_inst: set[str] = set()
    for inst in work.get("institutions") or []:
        if isinstance(inst, str):
            iname = inst.strip()
            ror = ""
        elif isinstance(inst, dict):
            iname = str(inst.get("name") or "").strip()
            ror = str(inst.get("ror") or "").removeprefix("https://ror.org/").strip().lower()
        else:
            continue
        k = f"inst:{ror}" if ror else (f"inst_name:{_clean_key(iname)}" if _clean_key(iname) else "")
        if k and k not in seen_inst:
            seen_inst.add(k)
            inst_keys.append((k, iname or ror))

    editor_keys: list[tuple[str, str]] = []
    seen_ed: set[str] = set()
    for ed in work.get("editors") or []:
        if isinstance(ed, str):
            ename = ed.strip()
            eorcid = ""
        elif isinstance(ed, dict):
            ename = str(ed.get("name") or "").strip()
            eorcid = str(ed.get("orcid") or "").removeprefix("https://orcid.org/").strip().lower()
        else:
            continue
        k = f"editor:{eorcid}" if eorcid else (f"editor:{_clean_key(ename)}" if _clean_key(ename) else "")
        if k and k not in seen_ed:
            seen_ed.add(k)
            editor_keys.append((k, ename or eorcid))

    funder_keys: list[tuple[str, str]] = []
    seen_fn: set[str] = set()
    for fn in work.get("funders") or []:
        fname = str(fn or "").strip()
        fk = _clean_key(fname)
        if fk and len(fk) >= 4 and f"funder:{fk}" not in seen_fn:
            seen_fn.add(f"funder:{fk}")
            funder_keys.append((f"funder:{fk}", fname))

    jname = str(work.get("journal_name") or "").strip()
    jissn = str(work.get("journal_issn") or "").strip()
    jkey = normalize_journal_key(jname, jissn)

    return {
        "author_entries": author_entries,
        "team_keys": team_keys,
        "inst_keys": inst_keys,
        "editor_keys": editor_keys,
        "funder_keys": funder_keys,
        "journal_key": jkey,
        "journal_label": jname or jkey,
    }


def _finalize_author_keys(raw_entries: list[dict[str, Any]], init_freq: dict[str, int]) -> list[tuple[str, str]]:
    """Apply collision guard to surname+initials keys while always keeping strong keys."""
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for entry in raw_entries:
        lbl = entry["label"]
        for sk in entry["strong_keys"]:
            if sk not in seen:
                seen.add(sk)
                out.append((sk, lbl))
        ik = entry["init_key"]
        surname = entry["surname"]
        initials = entry["initials"]
        if ik and len(surname) >= 6 and (len(initials) >= 2 or init_freq.get(ik, 0) <= 8):
            k = f"init:{ik}"
            if k not in seen:
                seen.add(k)
                out.append((k, lbl))
    return out


def extract_work_entities(work: dict[str, Any], init_freq: dict[str, int] | None = None) -> dict[str, Any]:
    """Public helper returning finalized entity keys for a single work."""
    raw = _extract_raw_entities(work)
    freq = init_freq if init_freq is not None else {}
    return {
        "author_keys": _finalize_author_keys(raw["author_entries"], freq),
        "team_keys": raw["team_keys"],
        "inst_keys": raw["inst_keys"],
        "editor_keys": raw["editor_keys"],
        "funder_keys": raw["funder_keys"],
        "journal_key": raw["journal_key"],
        "journal_label": raw["journal_label"],
    }


def is_non_empirical_work(title: str, journal_name: str = "") -> bool:
    """Return True for reporting guidelines, checklists, study protocols without results, and methodological tutorials."""
    t = str(title or "").strip()
    j = str(journal_name or "").strip().lower()
    if t and NON_EMPIRICAL_TITLE_RE.search(t):
        return True
    if "research protocols" in j and ("protocol" in t.lower() or "design" in t.lower()):
        return True
    return False


def compute_audit_finding_weight(aud: dict[str, Any]) -> float:
    """Severity-, headline-impact-, and empirical-scope-weighted contagion factor for a FINDING_CONFIRMED audit."""
    if str(aud.get("effective_verdict") or "") != "FINDING_CONFIRMED":
        return 0.0
    imp = str(aud.get("headline_finding_impact") or "").strip()
    if imp and imp != "affects_headline":
        return 0.0
    if is_non_empirical_work(str(aud.get("title") or ""), str(aud.get("journal_name") or "")):
        return 0.12
    codes = [str(c) for c in (aud.get("verdict_codes") or []) if c and c != "REPRODUCED_CLEAN"]
    if any(c in HIGH_SEVERITY_VERDICTS for c in codes):
        return 1.25
    if any(c in STANDARD_VERDICTS for c in codes):
        return 1.0
    if codes:
        return 0.45
    return 1.0


def _load_audits_from_disk(root: Path) -> list[dict[str, Any]]:
    audits_dir = root / "audits"
    out: list[dict[str, Any]] = []
    if not audits_dir.is_dir():
        return out
    for d in sorted(audits_dir.iterdir()):
        mf = d / "manifest.json"
        pf = d / "proof.json"
        if not (d.is_dir() and mf.is_file() and pf.is_file()):
            continue
        try:
            manifest = json.loads(mf.read_text(encoding="utf-8"))
            proof = json.loads(pf.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        superseded = False
        reb_dir = d / "rebuttals"
        if reb_dir.is_dir():
            for rd in reb_dir.iterdir():
                rj = rd / "rebuttal.json"
                if rd.is_dir() and rj.is_file():
                    try:
                        rdata = json.loads(rj.read_text(encoding="utf-8"))
                        if rdata.get("claimed_outcome") == "AUDIT_SUPERSEDED_BY_COUNTERPROOF":
                            superseded = True
                    except (OSError, json.JSONDecodeError):
                        continue
        verdict = str(proof.get("overall_verdict") or manifest.get("overall_verdict") or "")
        effective = "REPRODUCED_CLEAN" if superseded else verdict
        wm = dict(proof.get("work_meta") or manifest.get("work_meta") or {})
        codes = sorted({str(c.get("claimed_verdict") or "") for c in (proof.get("checks") or []) if c.get("claimed_verdict")})
        impact_status = resolve_headline_impact(proof, manifest, superseded=superseded)["status"]
        out.append(
            {
                "work_id": d.name,
                "track": str(proof.get("track") or manifest.get("track") or ""),
                "title": str(wm.get("title") or ""),
                "subfield": str(wm.get("subfield") or ""),
                "pub_year": wm.get("pub_year"),
                "effective_verdict": effective,
                "headline_finding_impact": impact_status,
                "verdict_codes": codes,
                "authors": wm.get("authors") or [],
                "institutions": wm.get("institutions") or [],
                "editors": wm.get("editors") or [],
                "funders": wm.get("funders") or [],
                "journal_name": str(wm.get("journal_name") or ""),
                "journal_issn": str(wm.get("journal_issn") or ""),
                "roster_author_id": str(wm.get("roster_author_id") or ""),
                "roster_author_name": str(wm.get("roster_author_name") or ""),
            }
        )
    return out


def _read_local_precheck_bonus(root: Path, wid: str) -> tuple[float, list[str]]:
    p = root / ".desk" / "cache" / wid / "precheck_leads.json"
    if not p.is_file():
        return 0.0, []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return 0.0, []
    pts = 0.0
    notes: list[str] = []
    if data.get("nhst_flagged"):
        pts += 4.0
        notes.append(f"precheck:nhst_flagged({len(data['nhst_flagged'])})")
    if data.get("spinbot_tells_found"):
        pts += 4.0
        notes.append(f"precheck:spinbot({len(data['spinbot_tells_found'])})")
    fab_total = int((data.get("fabrication_leads") or {}).get("total_flagged") or 0)
    if fab_total > 0:
        pts += 5.0
        notes.append(f"precheck:fabrication_lead({fab_total})")
    frag_total = int((data.get("fragility_leads") or {}).get("total_flagged") or 0)
    if frag_total > 0:
        pts += 4.5
        notes.append(f"precheck:evidential_fragility({frag_total})")
    conc = data.get("concealment_leads") or {}
    if conc.get("correlation_matrices_flagged"):
        pts += 5.0
        notes.append(f"precheck:corr_matrix_non_psd({len(conc['correlation_matrices_flagged'])})")
    if conc.get("retracted_citations_flagged"):
        pts += 4.0
        notes.append(f"precheck:retracted_refs({len(conc['retracted_citations_flagged'])})")
    if conc.get("retrospective_registration_flagged"):
        pts += 3.0
        notes.append("precheck:retrospective_registration")
    if conc.get("supplement_files_found"):
        pts += 2.0
        notes.append(f"precheck:supplements({conc['supplement_files_found']})")
    if data.get("linked_github_repos"):
        pts += 3.0
        notes.append(f"precheck:code_repos({len(data['linked_github_repos'])})")
    if data.get("figure_files_found"):
        pts += 2.0
        notes.append(f"precheck:figures({data['figure_files_found']})")
    ncts = (data.get("editorial_metadata") or {}).get("nct_ids") or []
    if ncts or data.get("funding_groups"):
        pts += 2.0
        if ncts:
            notes.append(f"precheck:nct({len(ncts)})")
        if data.get("funding_groups"):
            notes.append("precheck:funding_group")
    return min(11.0, pts), notes


def _build_audit_feedback_state(
    audits: list[dict[str, Any]],
    raw_audits: list[dict[str, Any]],
    init_freq: dict[str, int],
) -> dict[str, Any]:
    """Aggregate deduplicated, severity-weighted entity, venue, track, and subfield feedback from completed audits."""
    confirmed_by_entity: dict[str, list[tuple[str, str, list[str], float]]] = defaultdict(list)
    clean_by_entity: dict[str, list[tuple[str, str]]] = defaultdict(list)
    journal_counts: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0])  # [weighted_confirmed, total]
    track_stats: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0])
    subfield_stats: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0])

    seen_audit_titles: set[tuple[str, str]] = set()
    dedup_audits_count = 0
    substantive_confirmed_count = 0
    non_emp_audits_count = 0

    for aud, ra in zip(audits, raw_audits):
        awid = str(aud.get("work_id") or "")
        verdict = str(aud.get("effective_verdict") or "")
        codes = list(aud.get("verdict_codes") or [])
        aud_title = str(aud.get("title") or "")
        aud_jname = str(aud.get("journal_name") or "")
        tkey = _clean_key(aud_title)[:90]
        if len(tkey) >= 25:
            if (tkey, verdict) in seen_audit_titles:
                continue
            seen_audit_titles.add((tkey, verdict))

        dedup_audits_count += 1
        non_emp = is_non_empirical_work(aud_title, aud_jname)
        if non_emp:
            non_emp_audits_count += 1
        base_weight = compute_audit_finding_weight(aud)
        counts_for_feedback = (verdict == "FINDING_CONFIRMED" and base_weight > 0.0)
        if counts_for_feedback and not non_emp:
            substantive_confirmed_count += 1

        n_auth = len(aud.get("authors") or [])
        author_dilution = math.sqrt(6.0 / min(50, n_auth)) if n_auth > 6 else 1.0
        actor_weight = base_weight * author_dilution

        aud_track = str(aud.get("track") or "")
        if aud_track:
            track_stats[aud_track][1] += 1.0
            if counts_for_feedback:
                track_stats[aud_track][0] += min(1.0, base_weight)

        sub_key = _clean_key(str(aud.get("subfield") or ""))
        if sub_key:
            subfield_stats[sub_key][1] += 1.0
            if counts_for_feedback:
                subfield_stats[sub_key][0] += min(1.0, base_weight)

        akeys = _finalize_author_keys(ra["author_entries"], init_freq)
        actor_pairs: list[tuple[str, str]] = akeys + ra["team_keys"]
        context_pairs: list[tuple[str, str]] = ra["inst_keys"] + ra["editor_keys"] + ra["funder_keys"]

        jkey = ra["journal_key"]
        if jkey:
            journal_counts[jkey][1] += 1.0
            if counts_for_feedback:
                journal_counts[jkey][0] += min(1.0, base_weight)
            context_pairs.append((f"journal:{jkey}", ra["journal_label"]))

        for ek, elbl in actor_pairs:
            if counts_for_feedback:
                confirmed_by_entity[ek].append((awid, elbl, codes, actor_weight))
            elif verdict == "REPRODUCED_CLEAN":
                clean_by_entity[ek].append((awid, elbl))

        for ek, elbl in context_pairs:
            if counts_for_feedback:
                confirmed_by_entity[ek].append((awid, elbl, codes, base_weight))
            elif verdict == "REPRODUCED_CLEAN":
                clean_by_entity[ek].append((awid, elbl))

    return {
        "confirmed_by_entity": confirmed_by_entity,
        "clean_by_entity": clean_by_entity,
        "journal_counts": journal_counts,
        "track_stats": track_stats,
        "subfield_stats": subfield_stats,
        "dedup_audits_count": dedup_audits_count,
        "substantive_confirmed_count": substantive_confirmed_count,
        "non_emp_audits_count": non_emp_audits_count,
    }


def _clean_doi_key(raw: str) -> str:
    d = str(raw or "").strip()
    d = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^doi:\s*", "", d, flags=re.IGNORECASE)
    return d.rstrip(".,;:)").lower()


def _load_community_requests(root: Path) -> dict[str, int]:
    """Load community reader request counts from catalog/requests.json and optional .desk/live_requests.json."""
    counts: dict[str, int] = {}
    for rel in (root / "catalog" / "requests.json", root / ".desk" / "live_requests.json"):
        if not rel.is_file():
            continue
        try:
            data = json.loads(rel.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for item in data.get("requests") or data.get("items") or []:
            if not isinstance(item, dict):
                continue
            cnt = max(0, int(item.get("count") or 0))
            if cnt <= 0:
                continue
            keys: list[str] = []
            raw_k = str(item.get("key") or "").strip().lower()
            if raw_k:
                keys.append(raw_k)
            wid = str(item.get("work_id") or "").strip().lower()
            if wid:
                keys.append(f"work_id:{wid}")
            doi = _clean_doi_key(str(item.get("doi") or ""))
            if doi:
                keys.append(f"doi:{doi}")
            pmcid = str(item.get("pmcid") or "").strip().lower()
            if pmcid:
                keys.append(f"pmcid:{pmcid}")
            pmid = re.sub(r"\D+", "", str(item.get("pmid") or "")).lstrip("0")
            if pmid:
                keys.append(f"pmid:{pmid}")
            for k in keys:
                if cnt > counts.get(k, 0):
                    counts[k] = cnt
    return counts


def _load_community_tips(root: Path) -> dict[str, dict[str, Any]]:
    """Load anonymous tipline triage counts and categories from catalog/tips.json and .desk/live_tips.json."""
    by_key: dict[str, dict[str, Any]] = {}
    for rel in (root / "catalog" / "tips.json", root / ".desk" / "live_tips.json"):
        if not rel.is_file():
            continue
        try:
            data = json.loads(rel.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for item in data.get("tips") or data.get("items") or []:
            if not isinstance(item, dict):
                continue
            cnt = max(0, int(item.get("tip_count") or item.get("count") or 0))
            if cnt <= 0:
                continue
            cats = [str(c).strip() for c in (item.get("categories") or []) if str(c).strip()]
            keys: list[str] = []
            raw_k = str(item.get("key") or "").strip().lower()
            if raw_k:
                keys.append(raw_k)
            wid = str(item.get("work_id") or "").strip().lower()
            if wid:
                keys.append(f"work_id:{wid}")
            doi = _clean_doi_key(str(item.get("doi") or ""))
            if doi:
                keys.append(f"doi:{doi}")
            pmcid = str(item.get("pmcid") or "").strip().lower()
            if pmcid:
                keys.append(f"pmcid:{pmcid}")
            pmid = re.sub(r"\D+", "", str(item.get("pmid") or "")).lstrip("0")
            if pmid:
                keys.append(f"pmid:{pmid}")
            for k in keys:
                cur = by_key.get(k)
                if cur is None or cnt > int(cur.get("tip_count") or 0):
                    by_key[k] = {"tip_count": cnt, "categories": cats}
                elif cats:
                    merged_cats = list(dict.fromkeys(list(cur.get("categories") or []) + cats))
                    cur["categories"] = merged_cats[:8]
    return by_key


def _load_external_retraction_entities(
    root: Path,
    works: list[dict[str, Any]],
    init_freq: dict[str, int],
) -> dict[str, list[dict[str, Any]]]:
    """Index externally retracted works by ORCID and unambiguous author keys for cascade triage."""
    by_entity: dict[str, list[dict[str, Any]]] = defaultdict(list)
    records: list[dict[str, Any]] = []

    ext_path = root / "catalog" / "external_retractions.json"
    if ext_path.is_file():
        try:
            payload = json.loads(ext_path.read_text(encoding="utf-8"))
            if isinstance(payload, dict):
                records.extend(r for r in (payload.get("records") or []) if isinstance(r, dict))
        except (OSError, json.JSONDecodeError):
            pass

    for w in works:
        if bool(w.get("is_retracted")):
            records.append(
                {
                    "doi": _clean_doi_key(str(w.get("doi") or "")),
                    "work_id": str(w.get("id") or ""),
                    "title": str(w.get("title") or ""),
                    "authors": list(w.get("authors") or []),
                    "source": str(w.get("retraction_source") or "catalog_is_retracted"),
                    "retraction_year": w.get("retraction_year"),
                }
            )

    seen_pair: set[tuple[str, str]] = set()
    for rec in records:
        rec_id = _clean_doi_key(str(rec.get("doi") or "")) or str(rec.get("work_id") or rec.get("id") or rec.get("title") or "").strip().lower()
        if not rec_id:
            continue
        raw_ent = _extract_raw_entities({"authors": rec.get("authors") or []})
        # Only use strong keys (ORCID, roster, or non-homonym full surname+first_given) or rare init_keys
        akeys = _finalize_author_keys(raw_ent["author_entries"], init_freq)
        for ak, albl in akeys:
            if ak.startswith("init:"):
                # Require stronger identity than surname+initials alone unless surname is non-homonym & rare
                surn = ak.removeprefix("init:").split("_", 1)[0]
                if surn in COMMON_HOMONYM_SURNAMES:
                    continue
            pair = (ak, rec_id)
            if pair in seen_pair:
                continue
            seen_pair.add(pair)
            by_entity[ak].append(
                {
                    "retracted_id": rec_id,
                    "doi": _clean_doi_key(str(rec.get("doi") or "")),
                    "title": str(rec.get("title") or "")[:160],
                    "entity": albl,
                    "source": str(rec.get("source") or "external_retraction"),
                    "retraction_year": rec.get("retraction_year"),
                }
            )
    return by_entity


def score_catalog_works(
    root: Path,
    works: list[dict[str, Any]] | None = None,
    audits: list[dict[str, Any]] | None = None,
    reference_year: int = 2026,
    check_local_precheck: bool = True,
) -> list[dict[str, Any]]:
    """Compute dynamic 3-pillar adaptive priority scores and association links for all catalog works."""
    if works is None:
        wpath = root / "catalog" / "works.json"
        works = list(json.loads(wpath.read_text(encoding="utf-8")).get("works") or []) if wpath.is_file() else []
    if audits is None:
        audits = _load_audits_from_disk(root)

    # Pass 1: Extract raw entities and measure surname+initial frequency across catalog + audits
    init_freq: dict[str, int] = defaultdict(int)
    raw_works: list[dict[str, Any]] = []
    for w in works:
        rw = _extract_raw_entities(w)
        raw_works.append(rw)
        seen_in_work: set[str] = set()
        for ae in rw["author_entries"]:
            ik = ae["init_key"]
            if ik and ik not in seen_in_work:
                seen_in_work.add(ik)
                init_freq[ik] += 1

    raw_audits: list[dict[str, Any]] = []
    for aud in audits:
        ra = _extract_raw_entities(aud)
        raw_audits.append(ra)
        seen_in_aud: set[str] = set()
        for ae in ra["author_entries"]:
            ik = ae["init_key"]
            if ik and ik not in seen_in_aud:
                seen_in_aud.add(ik)
                init_freq[ik] += 1

    # Pass 2: Build deduplicated, severity-weighted entity, venue, track, and subfield feedback
    fb = _build_audit_feedback_state(audits, raw_audits, init_freq)
    confirmed_by_entity = fb["confirmed_by_entity"]
    clean_by_entity = fb["clean_by_entity"]
    journal_counts = fb["journal_counts"]
    track_stats = fb["track_stats"]
    subfield_stats = fb["subfield_stats"]
    adaptive_active = len(audits) >= 5
    dedup_n = max(1, int(fb["dedup_audits_count"]))

    # Pass 3: Build catalog inverted indexes for sibling cluster detection (O(N))
    works_by_author: dict[str, list[str]] = defaultdict(list)
    works_by_team: dict[str, list[str]] = defaultdict(list)
    works_by_inst: dict[str, list[str]] = defaultdict(list)
    final_entities: list[dict[str, Any]] = []

    for w, rw in zip(works, raw_works):
        wid = str(w.get("id") or "")
        akeys = _finalize_author_keys(rw["author_entries"], init_freq)
        ent = {
            "author_keys": akeys,
            "team_keys": rw["team_keys"],
            "inst_keys": rw["inst_keys"],
            "editor_keys": rw["editor_keys"],
            "funder_keys": rw["funder_keys"],
            "journal_key": rw["journal_key"],
            "journal_label": rw["journal_label"],
        }
        final_entities.append(ent)
        for ak, _ in akeys:
            works_by_author[ak].append(wid)
        for tk, _ in rw["team_keys"]:
            works_by_team[tk].append(wid)
        for ik, _ in rw["inst_keys"]:
            works_by_inst[ik].append(wid)

    # Pass 4: Score every catalog work
    req_counts = _load_community_requests(root)
    tip_records = _load_community_tips(root)
    ext_retractions_by_entity = _load_external_retraction_entities(root, works, init_freq)
    p0 = 0.40
    alpha_tr = 3.0
    scored: list[dict[str, Any]] = []
    for w, ent in zip(works, final_entities):
        wid = str(w.get("id") or "")
        track = str(w.get("track") or "")
        title = str(w.get("title") or "")
        journal_raw = str(w.get("journal_name") or "")
        pub_year = int(w.get("pub_year") or reference_year)
        cites = max(0, int(w.get("cited_by_count") or 0))
        age = max(1.0, float(reference_year - pub_year) + 0.5)
        cites_per_year = cites / age
        non_emp = is_non_empirical_work(title, journal_raw)

        # --- Pillar 1: Impact & Importance (0..30) ---
        cite_stock_pts = min(11.0, 2.2 * math.log10(1.0 + cites))
        cite_vel_pts = min(9.0, 3.6 * math.log10(1.0 + cites_per_year))

        jkey = ent["journal_key"]
        if jkey in TIER1_VENUES:
            venue_tier_pts = 7.0
        elif jkey in TIER2_VENUES:
            venue_tier_pts = 3.5
        elif jkey:
            venue_tier_pts = 1.5
        else:
            venue_tier_pts = 0.0

        role = str(w.get("author_role") or "").lower()
        authority_pts = 0.0
        if role in ("federal_district_judge", "state_lower_judge"):
            authority_pts += 4.5
        elif role in ("sitting_judge", "politician"):
            authority_pts += 3.5
        elif role == "professor":
            authority_pts += 1.5
        if (not non_emp) and META_ANALYSIS_TITLE_RE.search(title):
            authority_pts += 2.0
        venue_auth_pts = min(10.0, venue_tier_pts + authority_pts)
        impact_score = round(min(30.0, cite_stock_pts + cite_vel_pts + venue_auth_pts), 2)

        # --- Pillar 2: Detection Likelihood (0..35) ---
        surface_pts = 0.0
        if track == "law-reviews":
            surface_pts += 6.0 if LAW_COI_TITLE_RE.search(title) else 2.0
        elif track == "humanities":
            surface_pts += 4.5
        else:
            if track == "clinical-trials" or w.get("nct_ids") or TRIAL_TITLE_RE.search(title):
                surface_pts += 6.5
            if track in ("psych-behavior", "nutrition-epi", "applied-econ") or STAT_TITLE_RE.search(title):
                surface_pts += 6.5
            if w.get("data_deposit_urls") or track in ("ml-compbio", "preclinical-bio", "alzheimers-neuro") or ML_BIO_TITLE_RE.search(title):
                surface_pts += 4.5
            if COI_POLICY_TITLE_RE.search(title):
                surface_pts += 4.5
        deep_artifact_pts = 0.0
        deposit_urls = [str(u or "") for u in (w.get("data_deposit_urls") or []) + (w.get("code_repo_urls") or [])]
        if deposit_urls:
            deep_artifact_pts += 6.0
        elif w.get("oa_pdf_url"):
            deep_artifact_pts += 2.5
        surface_pts = min(22.0, surface_pts + deep_artifact_pts)

        k_j, n_j = journal_counts.get(jkey, [0.0, 0.0])
        eb_rate = (k_j + 2.0 * 0.35) / (n_j + 2.0)
        venue_risk_pts = max(0.0, min(7.0, (eb_rate - 0.20) * 10.0))

        turnaround = (w.get("review_timeline") or {}).get("turnaround_days")
        turnaround_pts = 0.0
        if isinstance(turnaround, (int, float)):
            if turnaround <= 35:
                turnaround_pts = 3.0
            elif turnaround <= 60:
                turnaround_pts = 1.5

        repro_crisis_pts = 0.0
        if not non_emp:
            if track in ("psych-behavior", "preclinical-bio", "alzheimers-neuro", "applied-econ") and 1998 <= pub_year <= 2019:
                repro_crisis_pts += 2.0
            if REPRO_CRISIS_SURFACE_RE.search(title) or bool(w.get("data_deposit_urls")):
                repro_crisis_pts += 2.0
            if jkey in REPRO_CRISIS_VENUES:
                repro_crisis_pts += 2.0
        repro_crisis_pts = min(6.0, repro_crisis_pts)

        track_eb_delta = 0.0
        sub_eb_delta = 0.0
        explore_ucb = 0.0
        if adaptive_active:
            k_tr, n_tr = track_stats.get(track, [0.0, 0.0])
            eb_tr = (k_tr + alpha_tr * p0) / (n_tr + alpha_tr)
            track_eb_delta = max(-5.5, min(5.5, (eb_tr - p0) * 12.0))
            if track and track not in NON_EMPIRICAL_TRACKS:
                explore_ucb = min(4.0, 2.2 * math.sqrt(math.log(1.0 + dedup_n) / (1.0 + n_tr)))
            sub_key = _clean_key(str(w.get("subfield") or ""))
            if sub_key and subfield_stats.get(sub_key, [0.0, 0.0])[1] >= 1.0:
                k_sb, n_sb = subfield_stats[sub_key]
                eb_sb = (k_sb + 2.0 * p0) / (n_sb + 2.0)
                sub_eb_delta = max(-2.5, min(3.5, (eb_sb - p0) * 8.0))

        precheck_pts, precheck_tags = _read_local_precheck_bonus(root, wid) if check_local_precheck else (0.0, [])
        detection_score = round(
            max(
                0.0,
                min(
                    35.0,
                    surface_pts
                    + venue_risk_pts
                    + turnaround_pts
                    + precheck_pts
                    + repro_crisis_pts
                    + track_eb_delta
                    + sub_eb_delta
                    + explore_ucb,
                ),
            ),
            2,
        )

        # --- Pillar 3: Relatedness & Association Risk (0..35) ---
        confirmed_links: list[dict[str, Any]] = []
        clean_links: list[dict[str, Any]] = []
        seen_cl: set[tuple[str, str]] = set()
        seen_clean: set[tuple[str, str]] = set()
        relation_boosts: dict[str, float] = {}
        assoc_tags: list[str] = list(precheck_tags)

        def _damp(ek: str) -> float:
            kc = sum(h[3] for h in (confirmed_by_entity.get(ek) or []))
            kl = float(len(clean_by_entity.get(ek) or []))
            return (kc + 0.5) / (kc + kl + 0.5)

        def _collect_relation(rel_name: str, pairs: list[tuple[str, str]], base_w: float, extra_w: float, cap_w: float) -> None:
            best_rel_boost = 0.0
            for ek, elbl in pairs:
                chits = [h for h in (confirmed_by_entity.get(ek) or []) if h[0] != wid]
                lhits = [h for h in (clean_by_entity.get(ek) or []) if h[0] != wid]
                if chits:
                    d = _damp(ek)
                    w_sum = sum(h[3] for h in chits)
                    if rel_name == "same_institution":
                        inst_n = len(works_by_inst.get(ek) or [])
                        spec = 1.0 / math.log10(9.0 + max(1, inst_n))
                        b = min(cap_w, (base_w * min(1.25, w_sum) * spec + extra_w * max(0.0, w_sum - 1.0)) * d)
                    elif rel_name == "same_journal":
                        b = min(cap_w, base_w * w_sum * d)
                    else:
                        b = min(cap_w, (base_w * min(1.25, w_sum) + extra_w * max(0.0, w_sum - 1.0)) * d)
                    if b > best_rel_boost:
                        best_rel_boost = b
                    for awid, albl, acodes, aw in chits:
                        dedup_k = (rel_name, awid)
                        if dedup_k not in seen_cl:
                            seen_cl.add(dedup_k)
                            confirmed_links.append(
                                {
                                    "relation": rel_name,
                                    "entity": elbl or albl,
                                    "audited_work_id": awid,
                                    "verdict_codes": acodes,
                                    "weight": round(aw, 2),
                                }
                            )
                for awid, albl in lhits:
                    dedup_k = (rel_name, awid)
                    if dedup_k not in seen_clean:
                        seen_clean.add(dedup_k)
                        clean_links.append({"relation": rel_name, "entity": elbl or albl, "audited_work_id": awid})
            if best_rel_boost > 0.0:
                relation_boosts[rel_name] = best_rel_boost

        _collect_relation("same_team", ent["team_keys"], base_w=22.0, extra_w=3.0, cap_w=26.0)
        _collect_relation("same_author", ent["author_keys"], base_w=18.0, extra_w=3.0, cap_w=24.0)
        _collect_relation("same_handling_editor", ent["editor_keys"], base_w=13.0, extra_w=2.5, cap_w=18.0)
        _collect_relation("same_funder", ent["funder_keys"], base_w=10.0, extra_w=2.0, cap_w=14.0)
        _collect_relation("same_institution", ent["inst_keys"], base_w=8.0, extra_w=2.0, cap_w=11.0)
        if jkey:
            _collect_relation("same_journal", [(f"journal:{jkey}", ent["journal_label"])], base_w=2.0, extra_w=0.0, cap_w=5.0)

        confirmed_links.sort(key=lambda x: (-float(x.get("weight") or 0.0), RELATION_PRIORITY.get(x["relation"], 9), x["audited_work_id"]))
        clean_links.sort(key=lambda x: (RELATION_PRIORITY.get(x["relation"], 9), x["audited_work_id"]))

        if relation_boosts:
            vals = sorted(relation_boosts.values(), reverse=True)
            prior_finding_pts = min(26.0, vals[0] + 0.45 * sum(vals[1:]))
        else:
            prior_finding_pts = 0.0

        # External retraction cascade boost for non-retracted sibling works by an author with a logged retraction
        w_doi_clean_pre = _clean_doi_key(str(w.get("doi") or ""))
        ext_ret_links: list[dict[str, Any]] = []
        seen_ext_ret: set[str] = set()
        if not bool(w.get("is_retracted")):
            for ak, _ in ent["author_keys"]:
                for rrec in ext_retractions_by_entity.get(ak) or []:
                    rid = str(rrec.get("retracted_id") or "")
                    if not rid or rid == wid.lower() or (w_doi_clean_pre and rid == w_doi_clean_pre):
                        continue
                    if rid not in seen_ext_ret:
                        seen_ext_ret.add(rid)
                        ext_ret_links.append(rrec)
        ext_ret_pts = min(22.0, 18.0 + 3.0 * (len(ext_ret_links) - 1)) if ext_ret_links else 0.0
        if ext_ret_pts > 0.0:
            prior_finding_pts = min(
                26.0,
                max(prior_finding_pts, ext_ret_pts) + 0.30 * min(prior_finding_pts, ext_ret_pts),
            )
            assoc_tags.append(f"external_retraction_cascade:{len(ext_ret_links)}")

        # Sibling cluster leverage in catalog (same_team, same_author, same_institution)
        team_sibs: set[str] = set()
        for tk, _ in ent["team_keys"]:
            for swid in works_by_team.get(tk) or []:
                if swid != wid:
                    team_sibs.add(swid)
        auth_sibs: set[str] = set()
        for ak, _ in ent["author_keys"]:
            for swid in works_by_author.get(ak) or []:
                if swid != wid:
                    auth_sibs.add(swid)
        inst_sibs: set[str] = set()
        for ik, _ in ent["inst_keys"]:
            members = works_by_inst.get(ik) or []
            if 2 <= len(members) <= 31:
                for swid in members:
                    if swid != wid:
                        inst_sibs.add(swid)

        n_team_sibs = len(team_sibs)
        n_auth_sibs = len(auth_sibs)
        n_inst_sibs = len(inst_sibs)

        team_cluster_pts = min(6.0, 2.4 * math.log2(1 + n_team_sibs)) if n_team_sibs else 0.0
        auth_cluster_pts = min(5.5, 2.0 * math.log2(1 + n_auth_sibs)) if n_auth_sibs else 0.0
        inst_cluster_pts = min(2.5, 0.9 * math.log2(1 + n_inst_sibs)) if n_inst_sibs else 0.0
        cluster_pts = min(9.0, max(team_cluster_pts, auth_cluster_pts) + inst_cluster_pts)

        association_score = round(min(35.0, prior_finding_pts + cluster_pts), 2)

        # Build concise association tags & ordered related work IDs
        if non_emp:
            assoc_tags.append("demoted:non_empirical")
        for cl in confirmed_links[:3]:
            assoc_tags.append(f"finding:{cl['relation']}({cl['entity'][:24]}->{cl['audited_work_id']})")
        if n_team_sibs:
            assoc_tags.append(f"cluster:team({n_team_sibs})")
        elif n_auth_sibs:
            assoc_tags.append(f"cluster:author({n_auth_sibs})")
        if n_inst_sibs:
            assoc_tags.append(f"cluster:inst({n_inst_sibs})")

        related_ordered: list[str] = []
        seen_rel_id: set[str] = set()
        for bucket in (sorted(team_sibs), sorted(auth_sibs), sorted(inst_sibs)):
            for swid in bucket:
                if swid not in seen_rel_id:
                    seen_rel_id.add(swid)
                    related_ordered.append(swid)
                    if len(related_ordered) >= 8:
                        break
            if len(related_ordered) >= 8:
                break

        has_full_text = bool(w.get("pmcid") or w.get("oa_pdf_url"))
        raw_total = min(100.0, impact_score + detection_score + association_score)
        non_emp_mult = 0.28 if non_emp else 1.0
        base_priority = raw_total * 0.15 if not has_full_text else raw_total * non_emp_mult

        w_doi_clean = _clean_doi_key(str(w.get("doi") or ""))
        w_pmc_clean = str(w.get("pmcid") or "").strip().lower()
        w_pmid_clean = re.sub(r"\D+", "", str(w.get("pmid") or "")).lstrip("0")
        req_count = max(
            req_counts.get(f"work_id:{wid.lower()}", 0),
            req_counts.get(f"doi:{w_doi_clean}", 0) if w_doi_clean else 0,
            req_counts.get(f"pmcid:{w_pmc_clean}", 0) if w_pmc_clean else 0,
            req_counts.get(f"pmid:{w_pmid_clean}", 0) if w_pmid_clean else 0,
        )
        demand_boost = round(min(3.5, 1.5 * math.log2(1.0 + req_count)), 2) if req_count > 0 else 0.0
        if req_count > 0:
            assoc_tags.append("community_requested")

        tip_match: dict[str, Any] = {}
        for tk in (
            f"work_id:{wid.lower()}",
            f"doi:{w_doi_clean}" if w_doi_clean else "",
            f"pmcid:{w_pmc_clean}" if w_pmc_clean else "",
            f"pmid:{w_pmid_clean}" if w_pmid_clean else "",
        ):
            if tk and tk in tip_records:
                if int(tip_records[tk].get("tip_count") or 0) > int(tip_match.get("tip_count") or 0):
                    tip_match = tip_records[tk]
        tip_count = int(tip_match.get("tip_count") or 0)
        tip_cats = list(tip_match.get("categories") or [])
        tipline_boost = round(min(12.0, 7.0 + 2.5 * math.log2(tip_count)), 2) if tip_count > 0 else 0.0
        if tip_count > 0:
            assoc_tags.append(f"tipline_flagged({tip_count})")

        priority_score = round(min(100.0, base_priority + demand_boost + tipline_boost), 2)

        scored.append(
            {
                "work_id": wid,
                "track": track,
                "title": title,
                "doi": w_doi_clean,
                "pmcid": str(w.get("pmcid") or "").strip().upper(),
                "journal_name": journal_raw,
                "pub_year": pub_year,
                "cited_by_count": cites,
                "has_full_text": has_full_text,
                "is_non_empirical": non_emp,
                "request_count": req_count,
                "demand_boost": demand_boost,
                "tipline_count": tip_count,
                "tipline_boost": tipline_boost,
                "tipline_categories": tip_cats,
                "priority_score": priority_score,
                "impact_score": impact_score,
                "detection_score": detection_score,
                "association_score": association_score,
                "score_components": {
                    "citation_stock": round(cite_stock_pts, 2),
                    "citation_velocity": round(cite_vel_pts, 2),
                    "venue_and_authority": round(venue_auth_pts, 2),
                    "forensic_surface": round(surface_pts, 2),
                    "venue_eb_prior": round(venue_risk_pts, 2),
                    "turnaround_speed": round(turnaround_pts, 2),
                    "local_precheck": round(precheck_pts, 2),
                    "repro_crisis_signal": round(repro_crisis_pts, 2),
                    "adaptive_track_eb": round(track_eb_delta, 2),
                    "adaptive_subfield_eb": round(sub_eb_delta, 2),
                    "exploration_ucb": round(explore_ucb, 2),
                    "non_empirical_multiplier": non_emp_mult,
                    "prior_finding_contagion": round(prior_finding_pts, 2),
                    "external_retraction_cascade": round(ext_ret_pts, 2),
                    "catalog_cluster_leverage": round(cluster_pts, 2),
                    "community_demand": demand_boost,
                    "community_tipline": tipline_boost,
                },
                "associations": {
                    "confirmed_links": confirmed_links[:10],
                    "clean_links": clean_links[:6],
                    "external_retraction_links": ext_ret_links[:6],
                    "related_catalog_counts": {
                        "same_author": n_auth_sibs,
                        "same_team": n_team_sibs,
                        "same_institution": n_inst_sibs,
                    },
                    "related_work_ids": related_ordered,
                    "association_tags": assoc_tags[:5],
                },
            }
        )

    scored.sort(key=lambda x: (-x["priority_score"], x["work_id"]))
    return scored


def summarize_adaptive_priors(
    root: Path,
    works: list[dict[str, Any]] | None = None,
    audits: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Return structured adaptive feedback metrics learned from completed audits for CLI and web display."""
    if works is None:
        wpath = root / "catalog" / "works.json"
        works = list(json.loads(wpath.read_text(encoding="utf-8")).get("works") or []) if wpath.is_file() else []
    if audits is None:
        audits = _load_audits_from_disk(root)

    init_freq: dict[str, int] = defaultdict(int)
    for w in works:
        rw = _extract_raw_entities(w)
        for ae in rw["author_entries"]:
            if ae["init_key"]:
                init_freq[ae["init_key"]] += 1
    raw_audits: list[dict[str, Any]] = []
    for aud in audits:
        ra = _extract_raw_entities(aud)
        raw_audits.append(ra)
        for ae in ra["author_entries"]:
            if ae["init_key"]:
                init_freq[ae["init_key"]] += 1

    fb = _build_audit_feedback_state(audits, raw_audits, init_freq)
    dedup_n = max(1, int(fb["dedup_audits_count"]))
    adaptive_active = len(audits) >= 5
    p0 = 0.40
    alpha_tr = 3.0

    all_tracks = sorted({str(w.get("track") or "") for w in works if w.get("track")} | set(fb["track_stats"].keys()))
    track_rows: list[dict[str, Any]] = []
    for tr in all_tracks:
        k_tr, n_tr = fb["track_stats"].get(tr, [0.0, 0.0])
        eb_tr = (k_tr + alpha_tr * p0) / (n_tr + alpha_tr)
        eb_delta = max(-5.5, min(5.5, (eb_tr - p0) * 12.0)) if adaptive_active else 0.0
        ucb = min(4.0, 2.2 * math.sqrt(math.log(1.0 + dedup_n) / (1.0 + n_tr))) if (adaptive_active and tr not in NON_EMPIRICAL_TRACKS) else 0.0
        track_rows.append(
            {
                "track": tr,
                "audits_n": int(round(n_tr)),
                "weighted_findings": round(k_tr, 2),
                "eb_yield_pct": round(100.0 * eb_tr, 1),
                "eb_delta": round(eb_delta, 2),
                "explore_ucb": round(ucb, 2),
                "net_priority_shift": round(eb_delta + ucb, 2),
            }
        )
    track_rows.sort(key=lambda r: (-r["net_priority_shift"], r["track"]))

    demoted_non_empirical = sum(
        1 for w in works if is_non_empirical_work(str(w.get("title") or ""), str(w.get("journal_name") or ""))
    )

    actor_rows: list[dict[str, Any]] = []
    for ek, hits in fb["confirmed_by_entity"].items():
        if not (ek.startswith("orcid:") or ek.startswith("name:") or ek.startswith("team:")):
            continue
        w_sum = sum(h[3] for h in hits)
        if w_sum < 0.75:
            continue
        clean_n = len(fb["clean_by_entity"].get(ek) or [])
        actor_rows.append(
            {
                "entity_key": ek,
                "label": hits[0][1],
                "weighted_hits": round(w_sum, 2),
                "clean_controls": clean_n,
                "audit_ids": sorted({h[0] for h in hits}),
            }
        )
    actor_rows.sort(key=lambda r: (-r["weighted_hits"], r["clean_controls"], r["label"]))

    return {
        "adaptive_active": adaptive_active,
        "total_audits": len(audits),
        "dedup_audits": fb["dedup_audits_count"],
        "substantive_confirmed_audits": fb["substantive_confirmed_count"],
        "non_empirical_audits_dampened": fb["non_emp_audits_count"],
        "catalog_non_empirical_demoted": demoted_non_empirical,
        "tracks": track_rows,
        "top_substantive_actors": actor_rows[:12],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score and rank academic-audit catalog works.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--track", default="")
    parser.add_argument("--exclude-track", default="")
    parser.add_argument("--work-id", default="")
    parser.add_argument("--only-associated", action="store_true")
    parser.add_argument("--priors", action="store_true", help="Print adaptive Empirical Bayes track/actor feedback priors")
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    root = Path(args.root)
    if args.priors:
        priors = summarize_adaptive_priors(root)
        if args.json:
            print(json.dumps(priors, indent=2, ensure_ascii=False))
            return 0
        print(
            f"Adaptive priors (active={priors['adaptive_active']} | dedup_audits={priors['dedup_audits']} "
            f"| substantive_findings={priors['substantive_confirmed_audits']} "
            f"| demoted_non_empirical_catalog={priors['catalog_non_empirical_demoted']})"
        )
        for tr in priors["tracks"]:
            print(
                f"  {tr['track']:16s} | audits={tr['audits_n']:2d} | w_find={tr['weighted_findings']:4.1f} "
                f"| EB={tr['eb_yield_pct']:4.1f}% | delta={tr['eb_delta']:+5.2f} | UCB={tr['explore_ucb']:+4.2f} "
                f"| net={tr['net_priority_shift']:+5.2f}"
            )
        return 0

    scored = score_catalog_works(root)
    if args.work_id:
        match = next((x for x in scored if x["work_id"] == args.work_id), None)
        if not match:
            print(f"Work ID not found: {args.work_id}")
            return 1
        print(json.dumps(match, indent=2, ensure_ascii=False))
        return 0

    done = {d.name for d in (root / "audits").iterdir() if d.is_dir() and (d / "manifest.json").is_file()} if (root / "audits").is_dir() else set()
    excl = {t.strip().lower() for t in str(args.exclude_track or "").split(",") if t.strip()}
    rows = [
        x for x in scored
        if x["work_id"] not in done
        and x["has_full_text"]
        and (not args.track or x["track"].lower() == args.track.lower())
        and (x["track"].lower() not in excl)
        and (not args.only_associated or bool(x["associations"]["confirmed_links"]) or x["association_score"] >= 3.0)
    ]

    if args.json:
        print(json.dumps(rows[: args.top], indent=2, ensure_ascii=False))
        return 0

    for idx, x in enumerate(rows[: args.top], start=1):
        tags = ", ".join(x["associations"]["association_tags"][:2])
        tag_str = f" [{tags}]" if tags else ""
        print(
            f"#{idx:3d} {x['work_id']:26s} | {x['track']:14s} | prio={x['priority_score']:5.1f} "
            f"(I:{x['impact_score']:4.1f} D:{x['detection_score']:4.1f} A:{x['association_score']:4.1f}) | "
            f"{(x['title'] + tag_str)[:76]}"
        )
    print(f"Total ranked open full-text works: {len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
