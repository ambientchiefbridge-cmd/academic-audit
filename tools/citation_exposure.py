#!/usr/bin/env python3
"""One-hop and two-hop downstream citation exposure rollups for flagged and retracted papers.

Queries NCBI E-utilities elink (pmc_pmc_citedby) in polite batches (plus batched OpenAlex
for non-PMC seeds) during `--refresh` and persists compact, deterministic exposure tables
in catalog/citation_exposure.json so render_site.py, network_graph.py, and CI unit tests
run with zero live network calls.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.parse
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.source_anchor import USER_AGENT, _http_get, normalize_pmcid  # noqa: E402
from lab_sweep import _batch_convert_dois_to_pmcids  # noqa: E402
from verify_queue import normalize_doi  # noqa: E402

SCHEMA_VERSION = "academic-audit-citation-exposure.v1"
ELINK_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi"
OPENALEX_WORKS_URL = "https://api.openalex.org/works"

ALZ_MATCH_RE = re.compile(
    r"\b(?:alzheimer|amyloid|a\u03b2|abeta|tauopathy|neurofibrillary|dementia|"
    r"neurodegenerat\w+|5xfad|3xtg|app/ps1|tg2576|microglia)\b",
    re.IGNORECASE,
)

ALZ_THEME_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("Amyloid & Oligomers", re.compile(r"\b(?:oligomer|amyloid|abeta|a\u03b2|plaque|bace1|gamma-secretase|app\b)", re.I)),
    ("Tau & Synaptic Pathology", re.compile(r"\b(?:tau|tauopathy|tangle|synap\w+|dendrit\w+|ltp|hippocamp\w+)", re.I)),
    ("Animal & Cell Models", re.compile(r"\b(?:mouse|mice|murine|transgenic|5xfad|3xtg|app/ps1|tg2576|water maze|cell line|in vitro)\b", re.I)),
    ("Neuroinflammation & Microglia", re.compile(r"\b(?:microglia|astrocyte|neuroinflam\w+|trem2|nlrp3|cytokine|gliosis)\b", re.I)),
    ("Biomarkers & Neuroimaging", re.compile(r"\b(?:biomarker|csf|cerebrospinal|plasma|pet\b|mri\b|neuroimaging|fdg)\b", re.I)),
    ("Clinical Trials & Therapeutics", re.compile(r"\b(?:trial|randomiz\w+|randomis\w+|placebo|therap\w+|monoclonal|antibody|lecanemab|aducanumab|donanemab|donepezil)\b", re.I)),
    ("Epidemiology & Population Risk", re.compile(r"\b(?:cohort|epidemiolog\w+|incidence|prevalence|risk factor|mortality|population|longitudinal)\b", re.I)),
]

HIGH_STAKES_GUIDELINE_RE = re.compile(
    r"\b(?:clinical\s+practice\s+guideline|cochrane\s+(?:database|systematic\s+review)|"
    r"uspstf|preventive\s+services\s+task\s+force|cdc\s+(?:guideline|recommendation)|"
    r"mmwr|who\s+guideline|nice\s+guideline|nccn\s+guideline|aha/acc|esc\s+guidelines?|"
    r"practice\s+guideline|fda\s+(?:guidance|approval|advisory|label|safety\s+communication)|"
    r"systematic\s+review\s+and\s+meta[- ]analysis)\b",
    re.IGNORECASE,
)
HIGH_STAKES_LEGAL_RE = re.compile(
    r"\b(?:supreme\s+court|court\s+of\s+appeals|district\s+court|circuit\s+court|"
    r"f\.\s?2d|f\.\s?3d|f\.\s?4th|f\.\s?supp\.|u\.s\.\s+reports|s\.\w\.\s?3d|"
    r"amicus\s+(?:curiae|brief)|courtlistener|law\s+review|law\s+journal|"
    r"statute|sentencing\s+commission|regulatory\s+impact)\b",
    re.IGNORECASE,
)


def classify_high_stakes_citing_work(title: str, venue: str = "", work_type: str = "") -> list[str]:
    """Classify a downstream citing record as clinical guideline/regulatory policy or legal/court exposure."""
    blob = f"{title} {venue} {work_type}".strip()
    if not blob:
        return []
    tags: list[str] = []
    if HIGH_STAKES_GUIDELINE_RE.search(blob):
        tags.append("clinical_guideline_or_policy")
    if HIGH_STAKES_LEGAL_RE.search(blob) or str(work_type or "").strip().lower() in ("opinion", "case", "court_opinion"):
        tags.append("legal_opinion_or_scholarship")
    return tags


def summarize_high_stakes_citations(citing_works: list[dict[str, Any]]) -> dict[str, Any]:
    """Summarize downstream high-stakes clinical guideline and court/legal citation counts from citing work metadata."""
    guideline_rows: list[dict[str, Any]] = []
    legal_rows: list[dict[str, Any]] = []
    for cw in citing_works or []:
        if not isinstance(cw, dict):
            continue
        title = str(cw.get("title") or "")
        venue = str(cw.get("venue") or cw.get("journal") or cw.get("court") or "")
        wtype = str(cw.get("type") or cw.get("work_type") or "")
        tags = classify_high_stakes_citing_work(title, venue=venue, work_type=wtype)
        entry = {
            "id": str(cw.get("work_id") or cw.get("id") or cw.get("pmcid") or cw.get("doi") or ""),
            "title": title[:160],
            "venue": venue[:120],
            "hop": cw.get("hop"),
        }
        if "clinical_guideline_or_policy" in tags:
            guideline_rows.append(entry)
        if "legal_opinion_or_policy" in tags or "legal_opinion_or_scholarship" in tags:
            legal_rows.append(entry)
    return {
        "guideline_citations": len(guideline_rows),
        "legal_citations": len(legal_rows),
        "guideline_sample": guideline_rows[:15],
        "legal_sample": legal_rows[:15],
    }


def _pmc_digits(raw: str) -> str:
    norm = normalize_pmcid(raw)
    return norm.removeprefix("PMC") if norm else ""


def _elink_post(params: list[tuple[str, str]], timeout: int = 30) -> dict[str, Any]:
    body = urllib.parse.urlencode(params).encode("utf-8")
    last_err: Exception | None = None
    for attempt in range(3):
        req = urllib.request.Request(
            ELINK_URL,
            data=body,
            headers={
                "User-Agent": USER_AGENT,
                "Content-Type": "application/x-www-form-urlencoded",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            last_err = exc
            if attempt < 2:
                time.sleep(1.2 * (attempt + 1))
    raise RuntimeError(f"NCBI elink failed: {last_err}")


def _fetch_elink_per_id(pmc_nums: list[str], batch_size: int = 35) -> dict[str, set[str]]:
    """Fetch 1-hop citing numeric PMC IDs per input PMC ID."""
    out: dict[str, set[str]] = {p: set() for p in pmc_nums}
    for i in range(0, len(pmc_nums), batch_size):
        batch = pmc_nums[i : i + batch_size]
        params: list[tuple[str, str]] = [
            ("dbfrom", "pmc"),
            ("linkname", "pmc_pmc_citedby"),
            ("retmode", "json"),
            ("tool", "academic-audit"),
            ("email", "academic-audit@users.noreply.github.com"),
        ]
        for pid in batch:
            params.append(("id", pid))
        try:
            data = _elink_post(params, timeout=30)
            for ls in data.get("linksets") or []:
                ids = [str(x) for x in (ls.get("ids") or [])]
                if not ids:
                    continue
                src_id = ids[0]
                citing: set[str] = set()
                for ldb in ls.get("linksetdbs") or []:
                    if str(ldb.get("linkname") or "") == "pmc_pmc_citedby":
                        for lnk in ldb.get("links") or []:
                            citing.add(str(lnk))
                out.setdefault(src_id, set()).update(citing)
        except Exception as exc:
            print(f"WARN elink 1-hop batch {i}: {exc}")
        if i + batch_size < len(pmc_nums):
            time.sleep(0.38)
    return out


def _fetch_elink_union_batches(pmc_nums: list[str], batch_size: int = 100) -> set[str]:
    """Fetch server-side deduplicated citing numeric PMC IDs across batches using comma-joined IDs."""
    union_out: set[str] = set()
    for i in range(0, len(pmc_nums), batch_size):
        batch = pmc_nums[i : i + batch_size]
        params: list[tuple[str, str]] = [
            ("dbfrom", "pmc"),
            ("linkname", "pmc_pmc_citedby"),
            ("retmode", "json"),
            ("tool", "academic-audit"),
            ("email", "academic-audit@users.noreply.github.com"),
            ("id", ",".join(batch)),
        ]
        try:
            data = _elink_post(params, timeout=35)
            for ls in data.get("linksets") or []:
                for ldb in ls.get("linksetdbs") or []:
                    if str(ldb.get("linkname") or "") == "pmc_pmc_citedby":
                        for lnk in ldb.get("links") or []:
                            union_out.add(str(lnk))
        except Exception as exc:
            print(f"WARN elink 2-hop batch {i // batch_size}: {exc}")
        if i + batch_size < len(pmc_nums):
            time.sleep(0.38)
    return union_out


def _fetch_openalex_direct_cites_by_doi(dois: list[str]) -> dict[str, int]:
    """Fetch direct OpenAlex cited_by_count for non-PMC seeds in pipe-OR batches of 40."""
    out: dict[str, int] = {}
    cleaned = list(dict.fromkeys(normalize_doi(d) for d in dois if d and normalize_doi(d)))
    for i in range(0, len(cleaned), 40):
        batch = cleaned[i : i + 40]
        filt = "doi:" + "|".join(batch)
        qs = urllib.parse.urlencode({"filter": filt, "select": "doi,cited_by_count", "per-page": "50"})
        try:
            data = json.loads(_http_get(f"{OPENALEX_WORKS_URL}?{qs}", timeout=20, retries=2).decode("utf-8"))
            for item in data.get("results") or []:
                nd = normalize_doi(str(item.get("doi") or ""))
                if nd:
                    out[nd] = int(item.get("cited_by_count") or 0)
        except Exception:
            continue
        if i + 40 < len(cleaned):
            time.sleep(0.30)
    return out


def _load_audits_and_works(
    root: Path,
    records: list[dict[str, Any]] | None = None,
    works: list[dict[str, Any]] | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if works is None:
        wpath = root / "catalog" / "works.json"
        works = list(json.loads(wpath.read_text(encoding="utf-8")).get("works") or []) if wpath.is_file() else []
    if records is None:
        records = []
        audits_dir = root / "audits"
        if audits_dir.is_dir():
            for d in sorted(audits_dir.iterdir()):
                mf_p = d / "manifest.json"
                if not d.is_dir() or not mf_p.is_file():
                    continue
                try:
                    mf = json.loads(mf_p.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    continue
                # Respect counter-proof rebuttal supersession if present
                eff = str(mf.get("overall_verdict") or "")
                reb_dir = d / "rebuttals"
                if reb_dir.is_dir():
                    for rd in sorted(reb_dir.iterdir()):
                        rmf = rd / "manifest.json"
                        if rmf.is_file():
                            try:
                                ro = json.loads(rmf.read_text(encoding="utf-8"))
                                if ro.get("claimed_outcome") == "AUDIT_SUPERSEDED_BY_COUNTERPROOF":
                                    eff = "REPRODUCED_CLEAN"
                            except (OSError, json.JSONDecodeError):
                                pass
                records.append(
                    {
                        "work_id": str(mf.get("work_id") or d.name),
                        "track": str(mf.get("track") or ""),
                        "effective_verdict": eff,
                        "overall_verdict": str(mf.get("overall_verdict") or ""),
                        "verdict_codes": list(mf.get("verdict_codes") or []),
                        "work_meta": dict(mf.get("work_meta") or {}),
                    }
                )
    return records, works


def _collect_marked_seeds(
    root: Path,
    records: list[dict[str, Any]],
    works: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Collect all FINDING_CONFIRMED audits and retracted catalog works as marked citation seeds."""
    seeds_by_key: dict[str, dict[str, Any]] = {}
    works_by_id = {str(w.get("id") or ""): w for w in works}

    for rec in records:
        verdict = str(rec.get("effective_verdict") or rec.get("overall_verdict") or "")
        if verdict != "FINDING_CONFIRMED":
            continue
        wid = str(rec.get("work_id") or "")
        wm = rec.get("work_meta") or works_by_id.get(wid) or {}
        pmc_num = _pmc_digits(str(wm.get("pmcid") or ""))
        doi = normalize_doi(str(wm.get("doi") or ""))
        key = f"pmc:{pmc_num}" if pmc_num else (f"doi:{doi}" if doi else f"wid:{wid}")
        seeds_by_key[key] = {
            "work_id": wid,
            "title": str(wm.get("title") or wid),
            "track": str(rec.get("track") or wm.get("track") or ""),
            "pmcid": f"PMC{pmc_num}" if pmc_num else "",
            "pmc_num": pmc_num,
            "doi": doi,
            "is_audited": True,
            "is_retracted": bool(wm.get("is_retracted", False)),
            "verdict_codes": list(rec.get("verdict_codes") or []),
        }

    for w in works:
        if not w.get("is_retracted"):
            continue
        wid = str(w.get("id") or "")
        pmc_num = _pmc_digits(str(w.get("pmcid") or ""))
        doi = normalize_doi(str(w.get("doi") or ""))
        key = f"pmc:{pmc_num}" if pmc_num else (f"doi:{doi}" if doi else f"wid:{wid}")
        if key in seeds_by_key:
            seeds_by_key[key]["is_retracted"] = True
            continue
        seeds_by_key[key] = {
            "work_id": wid,
            "title": str(w.get("title") or wid),
            "track": str(w.get("track") or ""),
            "pmcid": f"PMC{pmc_num}" if pmc_num else "",
            "pmc_num": pmc_num,
            "doi": doi,
            "is_audited": False,
            "is_retracted": True,
            "verdict_codes": ["CATALOG_RETRACTED"],
        }

    return list(seeds_by_key.values())


def _classify_alzheimers_themes(work: dict[str, Any]) -> list[str]:
    title = str(work.get("title") or "")
    sub = str(work.get("subfield") or "")
    track = str(work.get("track") or "")
    blob = f"{title} {sub}"
    if track != "alzheimers-neuro" and not ALZ_MATCH_RE.search(blob):
        return []
    matched = [name for name, pat in ALZ_THEME_RULES if pat.search(blob)]
    return matched or ["General Alzheimer's & Dementia"]


def _build_rollups_from_sets(
    seeds: list[dict[str, Any]],
    works: list[dict[str, Any]],
    per_seed_hop1: dict[str, set[str]],
    hop1_union: set[str],
    within_two_steps: set[str],
    non_pmc_cites: dict[str, int],
    hop1_expanded_count: int,
    source_mode: str,
    citing_works_meta: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    seed_pmc_set = {s["pmc_num"] for s in seeds if s.get("pmc_num")}
    seed_wid_set = {s["work_id"] for s in seeds if s.get("work_id")}

    # Intersect catalog works
    track_totals: Counter[str] = Counter()
    track_pmc_totals: Counter[str] = Counter()
    track_seeds: Counter[str] = Counter()
    track_h1: Counter[str] = Counter()
    track_h2: Counter[str] = Counter()

    theme_pmc_totals: Counter[str] = Counter()
    theme_h1: Counter[str] = Counter()
    theme_h2: Counter[str] = Counter()

    catalog_hits: dict[str, int] = {}
    catalog_pmc_by_num: dict[str, list[str]] = defaultdict(list)

    for w in works:
        wid = str(w.get("id") or "")
        tr = str(w.get("track") or "")
        pnum = _pmc_digits(str(w.get("pmcid") or ""))
        if tr:
            track_totals[tr] += 1
        if not pnum:
            continue
        catalog_pmc_by_num[pnum].append(wid)
        if tr:
            track_pmc_totals[tr] += 1
        is_seed = (pnum in seed_pmc_set) or (wid in seed_wid_set)
        is_h1 = (not is_seed) and (pnum in hop1_union)
        is_w2 = (not is_seed) and (pnum in within_two_steps)

        if is_seed and tr:
            track_seeds[tr] += 1
        if is_h1:
            catalog_hits[wid] = 1
            if tr:
                track_h1[tr] += 1
        elif is_w2:
            catalog_hits[wid] = 2
        if is_w2 and tr:
            track_h2[tr] += 1

        themes = _classify_alzheimers_themes(w)
        for th in themes:
            theme_pmc_totals[th] += 1
            if is_h1:
                theme_h1[th] += 1
            if is_w2:
                theme_h2[th] += 1

    # Also count audited seeds not in catalog/works.json under their track
    catalog_wids = {str(w.get("id") or "") for w in works}
    for s in seeds:
        if s["work_id"] not in catalog_wids and s.get("track"):
            track_seeds[s["track"]] += 1

    all_tracks = sorted(set(track_totals.keys()) | set(track_seeds.keys()))
    by_track: list[dict[str, Any]] = []
    for tr in all_tracks:
        pmc_n = int(track_pmc_totals.get(tr, 0))
        h1_n = int(track_h1.get(tr, 0))
        h2_n = int(track_h2.get(tr, 0))
        by_track.append(
            {
                "track": tr,
                "catalog_total": int(track_totals.get(tr, 0)),
                "catalog_pmc_n": pmc_n,
                "marked_seed_n": int(track_seeds.get(tr, 0)),
                "hop1_direct_n": h1_n,
                "hop1_direct_pct": round((100.0 * h1_n / pmc_n), 2) if pmc_n > 0 else 0.0,
                "within_two_steps_n": h2_n,
                "within_two_steps_pct": round((100.0 * h2_n / pmc_n), 2) if pmc_n > 0 else 0.0,
            }
        )
    by_track.sort(key=lambda r: (-r["within_two_steps_pct"], -r["within_two_steps_n"], r["track"]))

    alzheimers_themes: list[dict[str, Any]] = []
    for th, pmc_n in sorted(theme_pmc_totals.items(), key=lambda kv: (-kv[1], kv[0])):
        h1_n = int(theme_h1.get(th, 0))
        h2_n = int(theme_h2.get(th, 0))
        alzheimers_themes.append(
            {
                "theme": th,
                "theme_pmc_n": int(pmc_n),
                "hop1_direct_n": h1_n,
                "hop1_direct_pct": round((100.0 * h1_n / pmc_n), 2) if pmc_n > 0 else 0.0,
                "within_two_steps_n": h2_n,
                "within_two_steps_pct": round((100.0 * h2_n / pmc_n), 2) if pmc_n > 0 else 0.0,
            }
        )
    alzheimers_themes.sort(key=lambda r: (-r["within_two_steps_pct"], -r["theme_pmc_n"], r["theme"]))

    # Per-seed propagation rows
    top_seeds: list[dict[str, Any]] = []
    for s in seeds:
        pnum = s.get("pmc_num") or ""
        h1_set = per_seed_hop1.get(pnum, set()) - seed_pmc_set if pnum else set()
        h1_cnt = len(h1_set) if pnum else int(non_pmc_cites.get(s.get("doi") or "", 0))
        cat_h1 = sum(len(catalog_pmc_by_num.get(c, ())) for c in h1_set)
        top_seeds.append(
            {
                "work_id": s["work_id"],
                "title": s["title"][:180],
                "track": s["track"],
                "pmcid": s["pmcid"],
                "is_audited": bool(s["is_audited"]),
                "is_retracted": bool(s["is_retracted"]),
                "verdict_codes": s["verdict_codes"],
                "hop1_pmc_count": h1_cnt,
                "catalog_hop1_count": cat_h1,
            }
        )
    top_seeds.sort(key=lambda r: (-int(r["is_audited"]), -r["hop1_pmc_count"], -r["catalog_hop1_count"], r["work_id"]))

    total_cat_pmc = sum(track_pmc_totals.values())
    cat_h1_total = sum(1 for v in catalog_hits.values() if v == 1)
    cat_w2_total = len(catalog_hits)

    # Classify downstream high-stakes guideline/policy and court/legal exposure
    exposed_records: list[dict[str, Any]] = []
    seen_hs_ids: set[str] = set()
    for w in works:
        wid = str(w.get("id") or "")
        if wid in catalog_hits:
            seen_hs_ids.add(wid)
            exposed_records.append(
                {
                    "work_id": wid,
                    "title": str(w.get("title") or ""),
                    "venue": str(w.get("journal") or ""),
                    "type": str(w.get("type") or w.get("track") or ""),
                    "hop": catalog_hits[wid],
                }
            )
    for cw in citing_works_meta or []:
        if not isinstance(cw, dict):
            continue
        cid = str(cw.get("work_id") or cw.get("id") or cw.get("pmcid") or cw.get("doi") or "")
        if cid and cid in seen_hs_ids:
            continue
        if cid:
            seen_hs_ids.add(cid)
        exposed_records.append(cw)
    hs_summary = summarize_high_stakes_citations(exposed_records)

    return {
        "schema": SCHEMA_VERSION,
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_mode": source_mode,
        "summary": {
            "marked_seeds": len(seeds),
            "marked_audited_findings": sum(1 for s in seeds if s["is_audited"]),
            "marked_retracted_catalog": sum(1 for s in seeds if s["is_retracted"] and not s["is_audited"]),
            "marked_pmc_seeds": len(seed_pmc_set),
            "pmc_hop1_unique": len(hop1_union),
            "pmc_hop1_expanded_for_hop2": int(hop1_expanded_count),
            "pmc_within_2_hops_unique": len(within_two_steps),
            "non_pmc_direct_citations_sum": sum(non_pmc_cites.values()),
            "catalog_pmc_total": int(total_cat_pmc),
            "catalog_hop1_count": int(cat_h1_total),
            "catalog_hop1_pct": round((100.0 * cat_h1_total / total_cat_pmc), 2) if total_cat_pmc > 0 else 0.0,
            "catalog_within_2_hops_count": int(cat_w2_total),
            "catalog_within_2_hops_pct": round((100.0 * cat_w2_total / total_cat_pmc), 2) if total_cat_pmc > 0 else 0.0,
            "high_stakes_guideline_citations": int(hs_summary["guideline_citations"]),
            "high_stakes_legal_citations": int(hs_summary["legal_citations"]),
        },
        "by_track": by_track,
        "alzheimers_themes": alzheimers_themes,
        "high_stakes_exposure": hs_summary,
        "top_seeds": top_seeds[:30],
        "catalog_hits": catalog_hits,
    }


def refresh_citation_exposure(root: Path = ROOT, max_hop2_batches: int = 45) -> dict[str, Any]:
    """Refresh 1-hop and 2-hop downstream citation exposure live via NCBI elink and persist catalog/citation_exposure.json."""
    records, works = _load_audits_and_works(root)
    seeds = _collect_marked_seeds(root, records, works)

    # Batch-resolve any missing PMCIDs for seeds with DOIs
    missing_dois = [s["doi"] for s in seeds if not s.get("pmc_num") and s.get("doi")]
    if missing_dois:
        doi_map = _batch_convert_dois_to_pmcids(missing_dois)
        for s in seeds:
            if not s.get("pmc_num") and s.get("doi") and s["doi"].lower() in doi_map:
                pmc = doi_map[s["doi"].lower()]
                s["pmcid"] = pmc
                s["pmc_num"] = pmc.removeprefix("PMC")

    seed_pmc_nums = sorted({s["pmc_num"] for s in seeds if s.get("pmc_num")})
    seed_pmc_set = set(seed_pmc_nums)

    # 1. Exact 1-hop PMC citations per seed
    per_seed_hop1 = _fetch_elink_per_id(seed_pmc_nums, batch_size=35) if seed_pmc_nums else {}
    hop1_citing_freq: Counter[str] = Counter()
    for src_id, cset in per_seed_hop1.items():
        for cid in cset:
            if cid not in seed_pmc_set:
                hop1_citing_freq[cid] += 1
    hop1_union = set(hop1_citing_freq.keys())

    # 2. Exact 2-hop PMC citations over up to max_hop2_batches * 100 1-hop citing papers
    catalog_pmc_set = {_pmc_digits(str(w.get("pmcid") or "")) for w in works if w.get("pmcid")}
    hop1_ordered = sorted(
        hop1_union,
        key=lambda cid: (
            -hop1_citing_freq[cid],
            -(1 if cid in catalog_pmc_set else 0),
            cid,
        ),
    )
    cap_n = max_hop2_batches * 100
    hop1_to_expand = hop1_ordered[:cap_n]
    hop2_raw = _fetch_elink_union_batches(hop1_to_expand, batch_size=100) if hop1_to_expand else set()
    within_two_steps = (hop1_union | hop2_raw) - seed_pmc_set

    # 3. Direct OpenAlex citation counts for non-PMC seeds (law reviews, humanities)
    non_pmc_dois = [s["doi"] for s in seeds if not s.get("pmc_num") and s.get("doi")]
    non_pmc_cites = _fetch_openalex_direct_cites_by_doi(non_pmc_dois) if non_pmc_dois else {}

    payload = _build_rollups_from_sets(
        seeds=seeds,
        works=works,
        per_seed_hop1=per_seed_hop1,
        hop1_union=hop1_union,
        within_two_steps=within_two_steps,
        non_pmc_cites=non_pmc_cites,
        hop1_expanded_count=len(hop1_to_expand),
        source_mode="ncbi_elink_pmc_citedby_plus_openalex",
    )

    out_path = root / "catalog" / "citation_exposure.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return payload


def load_or_compute_offline_citation_exposure(
    root: Path = ROOT,
    records: list[dict[str, Any]] | None = None,
    works: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Load persisted catalog/citation_exposure.json with zero network calls, or compute deterministic offline fallback."""
    snap_path = root / "catalog" / "citation_exposure.json"
    if snap_path.is_file():
        try:
            data = json.loads(snap_path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and data.get("schema") == SCHEMA_VERSION:
                return data
        except (OSError, json.JSONDecodeError):
            pass

    # Deterministic offline fallback (used in unit tests or fresh synthetic repos without catalog/citation_exposure.json)
    recs, wks = _load_audits_and_works(root, records=records, works=works)
    seeds = _collect_marked_seeds(root, recs, wks)
    seed_pmc_set = {s["pmc_num"] for s in seeds if s.get("pmc_num")}
    seed_id_tokens = {
        tok
        for s in seeds
        for tok in (s.get("work_id"), s.get("pmcid"), s.get("doi"))
        if tok
    }

    # Build local intra-corpus citation graph if works include referenced_work_ids / referenced_works
    cited_by_local: dict[str, set[str]] = defaultdict(set)
    for w in wks:
        pnum = _pmc_digits(str(w.get("pmcid") or ""))
        if not pnum:
            continue
        refs = list(w.get("referenced_work_ids") or []) + list(w.get("referenced_works") or [])
        for r in refs:
            r_clean = str(r or "").strip()
            r_pnum = _pmc_digits(r_clean)
            if r_pnum:
                cited_by_local[r_pnum].add(pnum)
            elif r_clean in seed_id_tokens:
                for s in seeds:
                    if s.get("pmc_num") and r_clean in (s.get("work_id"), s.get("pmcid"), s.get("doi")):
                        cited_by_local[s["pmc_num"]].add(pnum)

    per_seed_hop1: dict[str, set[str]] = {p: set(cited_by_local.get(p, set())) - seed_pmc_set for p in seed_pmc_set}
    hop1_union: set[str] = set().union(*per_seed_hop1.values()) if per_seed_hop1 else set()
    hop2_raw: set[str] = set()
    for h1 in hop1_union:
        hop2_raw.update(cited_by_local.get(h1, set()))
    within_two = (hop1_union | hop2_raw) - seed_pmc_set

    return _build_rollups_from_sets(
        seeds=seeds,
        works=wks,
        per_seed_hop1=per_seed_hop1,
        hop1_union=hop1_union,
        within_two_steps=within_two,
        non_pmc_cites={},
        hop1_expanded_count=len(hop1_union),
        source_mode="offline_local_graph_fallback",
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compute 1-hop and 2-hop downstream citation exposure for marked papers.")
    parser.add_argument("--refresh", action="store_true", help="Query NCBI elink live and update catalog/citation_exposure.json")
    parser.add_argument("--max-hop2-batches", type=int, default=45)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    if args.refresh:
        data = refresh_citation_exposure(ROOT, max_hop2_batches=int(args.max_hop2_batches))
    else:
        data = load_or_compute_offline_citation_exposure(ROOT)

    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    s = data.get("summary") or {}
    print(
        f"Citation Exposure [{data.get('source_mode')}]: seeds={s.get('marked_seeds')} "
        f"(PMC={s.get('marked_pmc_seeds')}) | PMC 1-hop={s.get('pmc_hop1_unique')} | "
        f"PMC <=2-hop={s.get('pmc_within_2_hops_unique')} | "
        f"Catalog 1-hop={s.get('catalog_hop1_count')} ({s.get('catalog_hop1_pct')}%) | "
        f"Catalog <=2-hop={s.get('catalog_within_2_hops_count')} ({s.get('catalog_within_2_hops_pct')}%)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
