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

JOURNAL_ALIASES: dict[str, str] = {
    "front psychol": "frontiers in psychology",
    "frontiers in psychology": "frontiers in psychology",
    "plos one": "plos one",
    "front public health": "frontiers in public health",
    "frontiers in public health": "frontiers in public health",
    "front oncol": "frontiers in oncology",
    "frontiers in oncology": "frontiers in oncology",
    "behav sci basel": "behavioral sciences",
    "behav sci": "behavioral sciences",
    "behavioral sciences": "behavioral sciences",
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
    "nat med": "nature medicine",
    "nature medicine": "nature medicine",
    "bmj open": "bmj open",
    "lancet": "the lancet",
    "the lancet": "the lancet",
    "bmj": "bmj",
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
GUIDELINE_TITLE_RE = re.compile(
    r"\b(?:guideline|consensus|systematic review|meta-analysis|randomized|randomised|clinical trial|strobe|consort)\b",
    re.IGNORECASE,
)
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
    s = NON_ALNUM_RE.sub(" ", s)
    return SPACE_RE.sub(" ", s).strip()


def normalize_journal_key(journal_name: str, journal_issn: str = "") -> str:
    cleaned = _clean_key(journal_name)
    if cleaned in JOURNAL_ALIASES:
        return JOURNAL_ALIASES[cleaned]
    if cleaned:
        return cleaned
    issn = str(journal_issn or "").strip().lower()
    return f"issn:{issn}" if issn else ""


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
        out.append(
            {
                "work_id": d.name,
                "track": str(proof.get("track") or manifest.get("track") or ""),
                "effective_verdict": effective,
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
    ncts = (data.get("editorial_metadata") or {}).get("nct_ids") or []
    if ncts or data.get("funding_groups"):
        pts += 2.0
        if ncts:
            notes.append(f"precheck:nct({len(ncts)})")
        if data.get("funding_groups"):
            notes.append("precheck:funding_group")
    return min(7.0, pts), notes


def score_catalog_works(
    root: Path,
    works: list[dict[str, Any]] | None = None,
    audits: list[dict[str, Any]] | None = None,
    reference_year: int = 2026,
    check_local_precheck: bool = True,
) -> list[dict[str, Any]]:
    """Compute dynamic 3-pillar priority scores and association links for all catalog works."""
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

    # Pass 2: Build audited entity indexes (FINDING_CONFIRMED vs REPRODUCED_CLEAN)
    confirmed_by_entity: dict[str, list[tuple[str, str, list[str]]]] = defaultdict(list)
    clean_by_entity: dict[str, list[tuple[str, str]]] = defaultdict(list)
    journal_counts: dict[str, list[int]] = defaultdict(lambda: [0, 0])  # [confirmed, total]

    for aud, ra in zip(audits, raw_audits):
        awid = str(aud.get("work_id") or "")
        verdict = str(aud.get("effective_verdict") or "")
        codes = list(aud.get("verdict_codes") or [])
        akeys = _finalize_author_keys(ra["author_entries"], init_freq)
        all_typed: list[tuple[str, str]] = (
            akeys
            + ra["team_keys"]
            + ra["inst_keys"]
            + ra["editor_keys"]
            + ra["funder_keys"]
        )
        jkey = ra["journal_key"]
        if jkey:
            journal_counts[jkey][1] += 1
            if verdict == "FINDING_CONFIRMED":
                journal_counts[jkey][0] += 1
            all_typed.append((f"journal:{jkey}", ra["journal_label"]))

        for ek, elbl in all_typed:
            if verdict == "FINDING_CONFIRMED":
                confirmed_by_entity[ek].append((awid, elbl, codes))
            elif verdict == "REPRODUCED_CLEAN":
                clean_by_entity[ek].append((awid, elbl))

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
    scored: list[dict[str, Any]] = []
    for w, ent in zip(works, final_entities):
        wid = str(w.get("id") or "")
        track = str(w.get("track") or "")
        title = str(w.get("title") or "")
        pub_year = int(w.get("pub_year") or reference_year)
        cites = max(0, int(w.get("cited_by_count") or 0))
        age = max(1.0, float(reference_year - pub_year) + 0.5)
        cites_per_year = cites / age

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
        if GUIDELINE_TITLE_RE.search(title):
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
            if w.get("data_deposit_urls") or track in ("ml-compbio", "preclinical-bio") or ML_BIO_TITLE_RE.search(title):
                surface_pts += 4.5
            if COI_POLICY_TITLE_RE.search(title):
                surface_pts += 4.5
        surface_pts = min(18.0, surface_pts)

        k_j, n_j = journal_counts.get(jkey, [0, 0])
        eb_rate = (k_j + 2.0 * 0.35) / (n_j + 2.0)
        venue_risk_pts = max(0.0, min(7.0, (eb_rate - 0.20) * 10.0))

        turnaround = (w.get("review_timeline") or {}).get("turnaround_days")
        turnaround_pts = 0.0
        if isinstance(turnaround, (int, float)):
            if turnaround <= 35:
                turnaround_pts = 3.0
            elif turnaround <= 60:
                turnaround_pts = 1.5

        precheck_pts, precheck_tags = _read_local_precheck_bonus(root, wid) if check_local_precheck else (0.0, [])
        detection_score = round(min(35.0, surface_pts + venue_risk_pts + turnaround_pts + precheck_pts), 2)

        # --- Pillar 3: Relatedness & Association Risk (0..35) ---
        confirmed_links: list[dict[str, Any]] = []
        clean_links: list[dict[str, Any]] = []
        seen_cl: set[tuple[str, str]] = set()
        seen_clean: set[tuple[str, str]] = set()
        relation_boosts: dict[str, float] = {}
        assoc_tags: list[str] = list(precheck_tags)

        def _damp(ek: str) -> float:
            kc = len(confirmed_by_entity.get(ek) or [])
            kl = len(clean_by_entity.get(ek) or [])
            return (kc + 0.5) / (kc + kl + 0.5)

        def _collect_relation(rel_name: str, pairs: list[tuple[str, str]], base_w: float, extra_w: float, cap_w: float) -> None:
            best_rel_boost = 0.0
            for ek, elbl in pairs:
                chits = [h for h in (confirmed_by_entity.get(ek) or []) if h[0] != wid]
                lhits = [h for h in (clean_by_entity.get(ek) or []) if h[0] != wid]
                if chits:
                    d = _damp(ek)
                    if rel_name == "same_institution":
                        inst_n = len(works_by_inst.get(ek) or [])
                        spec = 1.0 / math.log10(9.0 + max(1, inst_n))
                        b = min(cap_w, (base_w * spec + extra_w * (len(chits) - 1)) * d)
                    elif rel_name == "same_journal":
                        b = min(cap_w, base_w * len(chits) * d)
                    else:
                        b = min(cap_w, (base_w + extra_w * (len(chits) - 1)) * d)
                    if b > best_rel_boost:
                        best_rel_boost = b
                    for awid, albl, acodes in chits:
                        dedup_k = (rel_name, awid)
                        if dedup_k not in seen_cl:
                            seen_cl.add(dedup_k)
                            confirmed_links.append(
                                {
                                    "relation": rel_name,
                                    "entity": elbl or albl,
                                    "audited_work_id": awid,
                                    "verdict_codes": acodes,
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

        confirmed_links.sort(key=lambda x: (RELATION_PRIORITY.get(x["relation"], 9), x["audited_work_id"]))
        clean_links.sort(key=lambda x: (RELATION_PRIORITY.get(x["relation"], 9), x["audited_work_id"]))

        if relation_boosts:
            vals = sorted(relation_boosts.values(), reverse=True)
            prior_finding_pts = min(26.0, vals[0] + 0.45 * sum(vals[1:]))
        else:
            prior_finding_pts = 0.0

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
        priority_score = round(raw_total if has_full_text else raw_total * 0.15, 2)

        scored.append(
            {
                "work_id": wid,
                "track": track,
                "title": title,
                "journal_name": str(w.get("journal_name") or ""),
                "pub_year": pub_year,
                "cited_by_count": cites,
                "has_full_text": has_full_text,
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
                    "prior_finding_contagion": round(prior_finding_pts, 2),
                    "catalog_cluster_leverage": round(cluster_pts, 2),
                },
                "associations": {
                    "confirmed_links": confirmed_links[:10],
                    "clean_links": clean_links[:6],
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


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score and rank academic-audit catalog works.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--track", default="")
    parser.add_argument("--exclude-track", default="")
    parser.add_argument("--work-id", default="")
    parser.add_argument("--only-associated", action="store_true")
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    root = Path(args.root)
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
