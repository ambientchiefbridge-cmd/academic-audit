#!/usr/bin/env python3
"""Scan all published audits against JATS XML, Crossref/Retraction Watch updated-by, and curated scrutiny notes."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import time
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from prior_scrutiny import (  # noqa: E402
    _clean_doi,
    extract_jats_prior_notices,
    fetch_crossref_updated_by,
    fetch_pubpeer_feedback,
    parse_crossref_updated_by,
    parse_pubpeer_feedback,
    resolve_prior_scrutiny,
)

# Curated pre-audit public scrutiny records verified from public scientific literature/PubPeer records
CURATED_PUBLIC_SCRUTINY: dict[str, dict[str, Any]] = {
    "prec-pmc13412984": {
        "kinds": ["pubpeer_or_public_critique", "published_correction"],
        "earliest_date": "2026-06-09",
        "summary": "Subjected to pre-audit public image scrutiny and a published June 9, 2026 Author Correction prior to the Dec 13, 2026 audit.",
        "sources": ["https://doi.org/10.1038/s41586-026-10763-6"],
    },
}

EXTRA_XML_CACHE_ROOT = Path(r"C:\Users\zachw\.gemini\antigravity\scratch\academic-audit-catalog\.desk\cache")


def _query_crossref_batch(dois: list[str], *, timeout: int = 20) -> tuple[dict[str, list[dict[str, Any]]], bool]:
    """Query Crossref works API for a batch of DOIs returning {clean_doi: updated_by_list} and ok flag."""
    if not dois:
        return {}, True
    filt = ",".join(f"doi:{d}" for d in dois)
    url = (
        "https://api.crossref.org/works?filter="
        + urllib.parse.quote(filt, safe=",:/()")
        + f"&select=DOI,updated-by&rows={max(len(dois) + 5, 50)}"
    )
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "academic-audit/1.0 (mailto:notices@academicaudit.site)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
        items = (payload.get("message") or {}).get("items") or []
        out: dict[str, list[dict[str, Any]]] = {}
        for it in items:
            if not isinstance(it, dict):
                continue
            cd = _clean_doi(it.get("DOI"))
            if cd:
                upd = it.get("updated-by") or []
                if isinstance(upd, list) and upd:
                    out[cd] = upd
        return out, True
    except (OSError, urllib.error.URLError, json.JSONDecodeError, ValueError):
        return {}, False


def sync_prior_scrutiny_registry(
    root: Path,
    *,
    offline: bool = False,
    batch_size: int = 30,
    pubpeer_batch_size: int = 200,
) -> dict[str, Any]:
    reg_path = root / "catalog" / "prior_scrutiny.json"
    existing_entries: dict[str, Any] = {}
    if reg_path.is_file():
        try:
            old = json.loads(reg_path.read_text(encoding="utf-8"))
            if isinstance(old, dict) and isinstance(old.get("entries"), dict):
                existing_entries = old["entries"]
        except (OSError, json.JSONDecodeError):
            existing_entries = {}

    audits_dir = root / "audits"
    works_by_id: dict[str, dict[str, Any]] = {}
    works_path = root / "catalog" / "works.json"
    if works_path.is_file():
        try:
            for w in json.loads(works_path.read_text(encoding="utf-8")).get("works") or []:
                if isinstance(w, dict) and w.get("id"):
                    works_by_id[str(w["id"])] = w
        except (OSError, json.JSONDecodeError):
            works_by_id = {}

    records: list[dict[str, Any]] = []
    unique_dois: list[str] = []
    seen_dois: set[str] = set()

    if audits_dir.is_dir():
        for bdir in sorted(audits_dir.iterdir()):
            ppath = bdir / "proof.json"
            if not (bdir.is_dir() and ppath.is_file()):
                continue
            try:
                proof = json.loads(ppath.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            mpath = bdir / "manifest.json"
            manifest: dict[str, Any] = {}
            if mpath.is_file():
                try:
                    manifest = json.loads(mpath.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    manifest = {}
            wm = dict(proof.get("work_meta") or manifest.get("work_meta") or {})
            wcat = works_by_id.get(bdir.name) or {}
            doi = _clean_doi(wm.get("doi") or wcat.get("doi"))
            pub_date = str(manifest.get("published_at_utc") or "")[:10]
            records.append(
                {
                    "work_id": bdir.name,
                    "doi": doi,
                    "pub_date": pub_date,
                    "proof": proof,
                    "manifest": manifest,
                    "work_meta": wm,
                    "catalog_work": wcat,
                }
            )
            if doi and doi.startswith("10.") and doi not in seen_dois:
                seen_dois.add(doi)
                unique_dois.append(doi)

    crossref_by_doi: dict[str, list[dict[str, Any]]] = {}
    batches_ok = 0
    batches_err = 0
    if not offline and unique_dois:
        bsz = max(1, min(40, int(batch_size)))
        for start in range(0, len(unique_dois), bsz):
            batch = unique_dois[start : start + bsz]
            res, ok = _query_crossref_batch(batch)
            if ok:
                batches_ok += 1
                crossref_by_doi.update(res)
            else:
                # Single-DOI fallback on batch error (for example, malformed DOI character)
                any_ok = False
                for cd in batch:
                    upd = fetch_crossref_updated_by(cd, timeout=8)
                    if upd:
                        crossref_by_doi[cd] = upd
                    any_ok = True
                    time.sleep(0.05)
                if any_ok:
                    batches_ok += 1
                else:
                    batches_err += 1
            time.sleep(0.12)

    pubpeer_by_doi: dict[str, dict[str, Any]] = {}
    pubpeer_batches_ok = 0
    pubpeer_batches_err = 0
    if not offline and unique_dois:
        pbsz = max(1, min(250, int(pubpeer_batch_size)))
        starts = list(range(0, len(unique_dois), pbsz))
        for idx, start in enumerate(starts):
            batch = unique_dois[start : start + pbsz]
            res, ok = fetch_pubpeer_feedback(batch, timeout=25, max_retries=3)
            if ok:
                pubpeer_batches_ok += 1
                pubpeer_by_doi.update(res)
            else:
                pubpeer_batches_err += 1
            if idx < len(starts) - 1:
                time.sleep(1.5)

    entries_out: dict[str, dict[str, Any]] = {}
    status_counts: Counter[str] = Counter()
    kind_counts: Counter[str] = Counter()
    pubpeer_hits = 0

    for rec in records:
        wid = rec["work_id"]
        doi = rec["doi"]
        pub_date = rec["pub_date"]
        wm = dict(rec["work_meta"])
        wcat = rec["catalog_work"]
        if "is_retracted" not in wm and "is_retracted" in wcat:
            wm["is_retracted"] = bool(wcat["is_retracted"])
        if not wm.get("stratum") and wcat.get("stratum"):
            wm["stratum"] = wcat["stratum"]

        merged_kinds: list[str] = []
        merged_sources: list[str] = []
        dates: list[str] = []
        summaries: list[str] = []

        # Preserve prior curated registry entries only offline; always merge CURATED_PUBLIC_SCRUTINY
        seeds = [existing_entries.get(wid), CURATED_PUBLIC_SCRUTINY.get(wid)] if offline else [CURATED_PUBLIC_SCRUTINY.get(wid)]
        for seed in seeds:
            if not isinstance(seed, dict):
                continue
            for k in seed.get("kinds") or []:
                if k not in merged_kinds:
                    merged_kinds.append(k)
            for s in seed.get("sources") or []:
                if s not in merged_sources:
                    merged_sources.append(s)
            dt = str(seed.get("earliest_date") or "").strip()
            if dt:
                dates.append(dt)
            sm = str(seed.get("summary") or "").strip()
            if sm and sm not in summaries:
                summaries.append(sm)

        # Crossref updated-by signals
        if doi and doi in crossref_by_doi:
            # A single updated-by edge can be misdirected. Require an independent
            # article-level retraction or a curated record of the target DOI.
            notices = [n for n in crossref_by_doi[doi] if
                       str(n.get("type","")).lower() not in ("retraction","withdrawal","retracted")
                       or any(s.get("verified_retraction_target") == doi for s in seeds if isinstance(s,dict))
                       or "retraction" in merged_kinds]
            cr = parse_crossref_updated_by(notices, audit_published_date=pub_date)
            for k in cr["kinds"]:
                if k not in merged_kinds:
                    merged_kinds.append(k)
            for s in cr["sources"]:
                if s not in merged_sources:
                    merged_sources.append(s)
            if cr["earliest_date"]:
                dates.append(cr["earliest_date"])
            if cr["summary"] and cr["summary"] not in summaries:
                summaries.append(cr["summary"])

        # PubPeer v3 publication comments & update signals
        if doi and doi in pubpeer_by_doi:
            pp = parse_pubpeer_feedback(pubpeer_by_doi[doi], audit_published_date=pub_date)
            if pp["kinds"]:
                pubpeer_hits += 1
            for k in pp["kinds"]:
                if k not in merged_kinds:
                    merged_kinds.append(k)
            for s in pp["sources"]:
                if s not in merged_sources:
                    merged_sources.append(s)
            if pp["earliest_date"]:
                dates.append(pp["earliest_date"])
            if pp["summary"] and pp["summary"] not in summaries:
                summaries.append(pp["summary"])

        # Cached JATS XML <related-article> check (worktree or main repo cache)
        for cbase in (root / ".desk" / "cache" / wid, EXTRA_XML_CACHE_ROOT / wid):
            if not cbase.is_dir():
                continue
            xfs = sorted(cbase.glob("*_fullText.xml"))
            if not xfs:
                continue
            try:
                head_txt = xfs[0].read_text(encoding="utf-8", errors="replace")[:20000]
            except OSError:
                break
            jats = extract_jats_prior_notices(head_txt)
            for k in jats["kinds"]:
                if k not in merged_kinds:
                    merged_kinds.append(k)
            for s in jats["sources"]:
                if s not in merged_sources:
                    merged_sources.append(s)
            if jats["summary"] and not summaries:
                summaries.append(jats["summary"])
            break

        summary_joined = summaries[0] if (wid in CURATED_PUBLIC_SCRUTINY and summaries) else "; ".join(summaries[:2])
        if len(summary_joined) > 280:
            summary_joined = summary_joined[:277].rstrip() + "..."
        candidate_entry = {
            "doi": doi,
            "kinds": merged_kinds,
            "earliest_date": min(dates) if dates else "",
            "summary": summary_joined,
            "sources": merged_sources,
        }
        resolved = resolve_prior_scrutiny(
            rec["proof"],
            rec["manifest"],
            registry_entry=candidate_entry,
            work_meta=wm,
        )
        if resolved["flagged"]:
            entries_out[wid] = {
                "status": resolved["status"],
                "kinds": resolved["kinds"],
                "earliest_date": resolved["earliest_date"],
                "doi": doi,
                "audit_published_date": pub_date,
                "summary": resolved["summary"],
                "sources": resolved["sources"],
            }
            status_counts[resolved["status"]] += 1
            for k in resolved["kinds"]:
                kind_counts[k] += 1

    payload = {
        "schema": "academic-audit-prior-scrutiny.v1",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_audited": len(records),
        "flagged_total": len(entries_out),
        "by_status": dict(status_counts),
        "by_kind": dict(kind_counts),
        "entries": entries_out,
    }
    reg_path.parent.mkdir(parents=True, exist_ok=True)
    reg_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    return {
        "total_audited": len(records),
        "unique_dois_queried": len(unique_dois) if not offline else 0,
        "crossref_batches_ok": batches_ok,
        "crossref_batches_err": batches_err,
        "pubpeer_batches_ok": pubpeer_batches_ok,
        "pubpeer_batches_err": pubpeer_batches_err,
        "pubpeer_hits": pubpeer_hits,
        "flagged_total": len(entries_out),
        "by_status": dict(status_counts),
        "by_kind": dict(kind_counts),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync catalog/prior_scrutiny.json across published audits.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--offline", action="store_true", help="Skip live Crossref updated-by queries.")
    parser.add_argument("--batch-size", type=int, default=30)
    parser.add_argument("--pubpeer-batch-size", type=int, default=200)
    args = parser.parse_args(argv)
    stats = sync_prior_scrutiny_registry(
        Path(args.root),
        offline=bool(args.offline),
        batch_size=int(args.batch_size),
        pubpeer_batch_size=int(args.pubpeer_batch_size),
    )
    print(json.dumps(stats, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
