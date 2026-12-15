#!/usr/bin/env python3
"""Ingest a senior-author-clustered open-access Alzheimer's & Neurodegeneration sleeve into catalog/works.json.

Fetches high-citation open-access PMC primary wet-lab Alzheimer's research articles via OpenAlex
(plus NCBI ID Converter for missing PMCIDs), prioritizes multi-paper senior-author clusters so
cross-paper lab sweeps and network clusters activate immediately, validates every addition in
chunks of <= 25 via verify_queue_additions, and appends stratum='community_added' works under
track='alzheimers-neuro' without modifying or deleting any existing entry.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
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

from forensics.source_anchor import _http_get, normalize_pmcid  # noqa: E402
from lab_sweep import _batch_convert_dois_to_pmcids  # noqa: E402
from safety_and_redact import scan_text  # noqa: E402
from verify_queue import normalize_doi, verify_queue_additions  # noqa: E402

OPENALEX_BASE = "https://api.openalex.org"
REVIEW_NOISE_RE = re.compile(
    r"\b(?:systematic\s+review|meta-analysis|literature\s+review|scoping\s+review|narrative\s+review|"
    r"mini-review|overview\s+of|editorial|commentary|corrigendum|erratum|correction|retraction|"
    r"book\s+review|protocol\s+for|guidelines?\s+for)\b",
    re.IGNORECASE,
)

ALZ_THEME_QUERIES: list[tuple[str, str]] = [
    ("Amyloid & Oligomers", "Alzheimer amyloid beta oligomer western blot mice"),
    ("Tau & Synaptic Pathology", "Alzheimer tau phosphorylation neurofibrillary synapse hippocampus"),
    ("Animal & Cell Models", "Alzheimer APP PS1 5xFAD 3xTg Morris water maze immunohistochemistry"),
    ("Neuroinflammation & Microglia", "Alzheimer microglia neuroinflammation astrocyte immunofluorescence"),
    ("Biomarkers & Neuroimaging", "Alzheimer cerebrospinal fluid plasma p-tau neurodegeneration"),
]

# Well-known high-citation open-access Alzheimer's wet-lab senior-author clusters (multi-paper PMC portfolios)
SEED_SENIOR_AUTHORS: list[str] = [
    "Isidro Ferrer",
    "Walter J. Lukiw",
    "Todd E. Golde",
    "Oliver Wirths",
    "Christian Humpel",
    "Myeong Ok Kim",
    "David M. Holtzman",
    "Marco Colonna",
    "Li-Huei Tsai",
    "Bart De Strooper",
]


def _oa_get(url: str) -> dict[str, Any]:
    return json.loads(_http_get(url, timeout=25, retries=2).decode("utf-8"))


def _classify_alz_subfield(title: str, default_sub: str = "Alzheimer's Disease & Neurodegeneration") -> str:
    tl = title.lower()
    if any(k in tl for k in ("oligomer", "amyloid", "abeta", "aβ", "plaque", "app ", "bace1")):
        return "Amyloid & Oligomers"
    if any(k in tl for k in ("tau", "tangle", "synap", "dendrit", "ltp")):
        return "Tau & Synaptic Pathology"
    if any(k in tl for k in ("microglia", "astrocyte", "neuroinflam", "trem2", "cytokine", "nlrp3")):
        return "Neuroinflammation & Microglia"
    if any(k in tl for k in ("water maze", "5xfad", "3xtg", "app/ps1", "tg2576", "mouse", "mice", "transgenic")):
        return "Animal & Cell Models"
    if any(k in tl for k in ("biomarker", "csf", "plasma", "pet ", "mri", "imaging")):
        return "Biomarkers & Neuroimaging"
    return default_sub


def _oa_work_to_catalog_entry(w: dict[str, Any], pmcid: str, default_sub: str) -> dict[str, Any] | None:
    title = " ".join(str(w.get("title") or "").split()).strip()
    if not (10 <= len(title) <= 380):
        return None
    if REVIEW_NOISE_RE.search(title):
        return None
    pub_year = w.get("publication_year")
    if not isinstance(pub_year, int) or not (1995 <= pub_year <= 2026):
        return None

    doi = str(w.get("doi") or "").removeprefix("https://doi.org/").strip()
    oa_id = str(w.get("id") or "").rstrip("/").rsplit("/", 1)[-1]
    cited = int(w.get("cited_by_count") or 0)
    src = ((w.get("primary_location") or {}).get("source") or {})
    journal = str(src.get("display_name") or "").strip()[:190]
    issn_l = str(src.get("issn_l") or "").strip()

    authors: list[dict[str, Any]] = []
    insts_seen: dict[str, dict[str, Any]] = {}
    for a in w.get("authorships") or []:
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

    funders: list[str] = []
    for g in w.get("grants") or []:
        fn = str(g.get("funder_display_name") or "").strip()
        if fn and fn not in funders:
            funders.append(fn)

    score = 92 if cited >= 150 else (89 if cited >= 50 else 85)
    entry: dict[str, Any] = {
        "id": f"alzh-{pmcid.lower()}",
        "track": "alzheimers-neuro",
        "stratum": "community_added",
        "score": score,
        "pmcid": pmcid,
        "doi": doi,
        "openalex_id": oa_id,
        "title": title,
        "pub_year": pub_year,
        "journal_name": journal,
        "journal_issn": issn_l,
        "subfield": _classify_alz_subfield(title, default_sub),
        "cited_by_count": cited,
        "is_retracted": bool(w.get("is_retracted", False)),
        "authors": authors[:200],
        "authors_truncated": len(authors) > 200,
        "institutions": list(insts_seen.values())[:15],
        "funders": funders[:12],
        "editors": [],
        "review_timeline": {
            "received_date": None,
            "accepted_date": None,
            "published_date": str(w.get("publication_date") or "") or None,
            "turnaround_days": None,
        },
        "nct_ids": [],
        "data_deposit_urls": [],
    }
    if scan_text(json.dumps(entry, ensure_ascii=False), check_intent_language=False):
        return None
    return entry


def ingest_alzheimers(root: Path = ROOT, target_count: int = 200, dry_run: bool = False) -> dict[str, Any]:
    works_path = root / "catalog" / "works.json"
    old_data = json.loads(works_path.read_text(encoding="utf-8"))
    existing_works = list(old_data.get("works") or [])
    existing_ids = {str(w.get("id") or "") for w in existing_works}
    existing_pmcids = {str(w.get("pmcid") or "").strip().upper() for w in existing_works if w.get("pmcid")}
    existing_dois = {normalize_doi(str(w.get("doi") or "")) for w in existing_works if w.get("doi")}

    raw_pool: list[tuple[dict[str, Any], str]] = []
    seen_oa: set[str] = set()

    # 1. Query senior-author wet-lab clusters first so multi-paper lab clusters populate
    for s_name in SEED_SENIOR_AUTHORS:
        try:
            a_qs = urllib.parse.urlencode({"search": s_name, "per-page": "3"})
            a_res = _oa_get(f"{OPENALEX_BASE}/authors?{a_qs}").get("results") or []
            if not a_res:
                continue
            a_res.sort(key=lambda a: -int(a.get("cited_by_count") or 0))
            aid = str(a_res[0].get("id") or "").rstrip("/").rsplit("/", 1)[-1]
            w_qs = urllib.parse.urlencode(
                {
                    "filter": f"author.id:{aid},open_access.is_oa:true,type:article,publication_year:1998-2025",
                    "search": "Alzheimer OR amyloid OR tau OR neurodegeneration OR dementia",
                    "sort": "cited_by_count:desc",
                    "per-page": "25",
                }
            )
            w_res = _oa_get(f"{OPENALEX_BASE}/works?{w_qs}").get("results") or []
            for w in w_res:
                oid = str(w.get("id") or "")
                if oid and oid not in seen_oa:
                    seen_oa.add(oid)
                    raw_pool.append((w, "Alzheimer's Disease & Neurodegeneration"))
            time.sleep(0.25)
        except Exception as exc:
            print(f"WARN author query {s_name}: {exc}")

    # 2. Query thematic high-citation wet-lab Alzheimer's articles
    for theme_label, q_str in ALZ_THEME_QUERIES:
        try:
            w_qs = urllib.parse.urlencode(
                {
                    "filter": "open_access.is_oa:true,type:article,publication_year:2000-2025",
                    "search": q_str,
                    "sort": "cited_by_count:desc",
                    "per-page": "60",
                }
            )
            w_res = _oa_get(f"{OPENALEX_BASE}/works?{w_qs}").get("results") or []
            for w in w_res:
                oid = str(w.get("id") or "")
                if oid and oid not in seen_oa:
                    seen_oa.add(oid)
                    raw_pool.append((w, theme_label))
            time.sleep(0.25)
        except Exception as exc:
            print(f"WARN theme query {theme_label}: {exc}")

    # Batch-resolve missing PMCIDs from DOIs
    missing_dois: list[str] = []
    for w, _ in raw_pool:
        pmc = normalize_pmcid(str((w.get("ids") or {}).get("pmcid") or ""))
        doi = str(w.get("doi") or "").removeprefix("https://doi.org/").strip()
        if not pmc and doi:
            missing_dois.append(doi)
    doi_to_pmc = _batch_convert_dois_to_pmcids(missing_dois[:250]) if missing_dois else {}

    candidates: list[dict[str, Any]] = []
    local_ids: set[str] = set()
    local_pmcids: set[str] = set()
    local_dois: set[str] = set()

    for w, def_sub in raw_pool:
        doi = str(w.get("doi") or "").removeprefix("https://doi.org/").strip()
        ndoi = normalize_doi(doi) if doi else ""
        pmc = normalize_pmcid(str((w.get("ids") or {}).get("pmcid") or ""))
        if not pmc and doi:
            pmc = doi_to_pmc.get(doi.lower(), "")
        if not pmc:
            continue
        if pmc in existing_pmcids or pmc in local_pmcids:
            continue
        if ndoi and (ndoi in existing_dois or ndoi in local_dois):
            continue
        entry = _oa_work_to_catalog_entry(w, pmc, def_sub)
        if not entry:
            continue
        wid = entry["id"]
        if wid in existing_ids or wid in local_ids:
            continue
        local_ids.add(wid)
        local_pmcids.add(pmc)
        if ndoi:
            local_dois.add(ndoi)
        candidates.append(entry)

    # Prioritize multi-paper senior-author clusters and higher citation counts
    last_author_counts: Counter[str] = Counter()
    for c in candidates:
        auths = c.get("authors") or []
        if auths:
            last_key = str(auths[-1].get("orcid") or auths[-1].get("name") or "").lower()
            if last_key:
                last_author_counts[last_key] += 1

    def _cand_rank(c: dict[str, Any]) -> tuple[int, int, str]:
        auths = c.get("authors") or []
        last_key = str(auths[-1].get("orcid") or auths[-1].get("name") or "").lower() if auths else ""
        cluster_n = last_author_counts.get(last_key, 1)
        return (-(1 if cluster_n >= 2 else 0), -int(c.get("cited_by_count") or 0), c["id"])

    candidates.sort(key=_cand_rank)
    selected = candidates[:target_count]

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

    sub_counts = Counter(w["subfield"] for w in accepted)
    summary = {
        "added_count": len(accepted),
        "total_catalog_works": len(running_works),
        "multi_paper_cluster_works": sum(
            1
            for c in accepted
            if c.get("authors") and last_author_counts.get(str(c["authors"][-1].get("orcid") or c["authors"][-1].get("name") or "").lower(), 0) >= 2
        ),
        "by_subfield": dict(sub_counts),
        "dry_run": dry_run,
    }
    print(json.dumps(summary, indent=2))
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest open-access Alzheimer's & Neurodegeneration sleeve into catalog/works.json.")
    parser.add_argument("--target", type=int, default=200)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    ingest_alzheimers(ROOT, target_count=args.target, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
