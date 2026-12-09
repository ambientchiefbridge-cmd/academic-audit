#!/usr/bin/env python3
"""Unified crowdsourced CLI desk for ambientchiefbridge-cmd/academic-audit.

Coordinates GitHub Issue leases ([CLAIM] <work-id>), canonical Europe PMC / OpenAlex /
ClinicalTrials.gov caching, automated precheck lead screening, [REBUTTAL] scaffolding,
static rendering, RFC 3161 timestamping, 3-stage verification, and PR submission.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any

from lxml import etree

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.source_anchor import (  # noqa: E402
    extract_jats_editorial_metadata,
    extract_pdf_pages_text,
    fetch_clinicaltrials_study,
    fetch_jats_xml,
    fetch_oa_pdf,
    fetch_openalex_work,
)
from forensics.stat_consistency import verify_nhst  # noqa: E402
from render_audit import PAGES_BASE_URL, render_audit  # noqa: E402
from render_site import render_site  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256, request_timestamp  # noqa: E402
from verify_audit import verify_audit  # noqa: E402
from verify_rebuttal import verify_rebuttal  # noqa: E402

UPSTREAM_REPO = os.environ.get("ACADEMIC_AUDIT_UPSTREAM", "ambientchiefbridge-cmd/academic-audit")
STATE_DIR = ROOT / ".desk"

NHST_T_RE = re.compile(
    r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*([-+]?\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=])\s*(0?\.\d+)",
    re.IGNORECASE,
)
NHST_F_RE = re.compile(
    r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=])\s*(0?\.\d+)",
    re.IGNORECASE,
)
NHST_CHI2_RE = re.compile(
    r"(?:chi2|χ2|X2)\s*\(\s*(\d+(?:\.\d+)?)(?:\s*,\s*N\s*=\s*\d+)?\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=])\s*(0?\.\d+)",
    re.IGNORECASE,
)


def _tool_env() -> dict[str, str]:
    env = dict(os.environ)
    personal_gh = Path.home() / ".config" / "gh-personal"
    if personal_gh.is_dir() and not env.get("GH_CONFIG_DIR"):
        env["GH_CONFIG_DIR"] = str(personal_gh)
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def _run(cmd: list[str], cwd: Path = ROOT, check: bool = True, timeout: int = 120) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=cwd,
        env=_tool_env(),
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=timeout,
        check=check,
    )


def _gh(args: list[str], check: bool = False) -> subprocess.CompletedProcess[str]:
    return _run(["gh", *args], cwd=ROOT, check=check)


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _load_works() -> list[dict[str, Any]]:
    path = ROOT / "catalog" / "works.json"
    if not path.is_file():
        return []
    return list(json.loads(path.read_text(encoding="utf-8")).get("works") or [])


def _work_by_id(work_id: str) -> dict[str, Any]:
    for w in _load_works():
        if w["id"] == work_id:
            return w
    raise KeyError(f"Work ID not found in catalog/works.json: {work_id}")


def _completed_ids() -> set[str]:
    audits_dir = ROOT / "audits"
    if not audits_dir.is_dir():
        return set()
    return {d.name for d in audits_dir.iterdir() if d.is_dir() and (d / "manifest.json").is_file()}


def _open_remote_claims() -> set[str]:
    claimed: set[str] = set()
    res = _gh(["issue", "list", "--repo", UPSTREAM_REPO, "--state", "open", "--label", "claimed", "--limit", "100", "--json", "title,updatedAt"])
    if res.returncode == 0 and res.stdout.strip():
        cutoff = datetime.now(timezone.utc) - timedelta(hours=6)
        try:
            for iss in json.loads(res.stdout):
                upd = str(iss.get("updatedAt") or "")
                try:
                    dt = datetime.fromisoformat(upd.replace("Z", "+00:00"))
                    if dt < cutoff:
                        continue  # Lease expired (> 6 hours)
                except ValueError:
                    pass
                m = re.search(r"\[CLAIM\]\s+([a-z0-9-]+)", iss.get("title", ""))
                if m:
                    claimed.add(m.group(1))
        except json.JSONDecodeError:
            pass
    pr_res = _gh(["pr", "list", "--repo", UPSTREAM_REPO, "--state", "open", "--limit", "100", "--json", "files"])
    if pr_res.returncode == 0 and pr_res.stdout.strip():
        try:
            for pr in json.loads(pr_res.stdout):
                for f in pr.get("files") or []:
                    m = re.match(r"^audits/([a-z0-9-]+)/", f.get("path", ""))
                    if m:
                        claimed.add(m.group(1))
        except json.JSONDecodeError:
            pass
    return claimed


def cmd_sync(args: argparse.Namespace) -> int:
    res = _run(["git", "pull", "--ff-only", "origin", "main"], check=False)
    if res.returncode == 0:
        print(res.stdout.strip() or "Synced with origin/main.")
    else:
        print("Local-only repo or remote unreachable; skipped git pull.")
    return 0


def _load_law_review_authors() -> list[dict[str, Any]]:
    path = ROOT / "catalog" / "law_review_authors.json"
    if not path.is_file():
        return []
    return list(json.loads(path.read_text(encoding="utf-8")).get("authors") or [])


def _matches_filters(work: dict[str, Any], track: str = "", affiliation: str = "", role: str = "") -> bool:
    if track and str(work.get("track") or "").lower() != track.lower():
        return False
    if affiliation and str(work.get("political_affiliation") or "").lower() != affiliation.lower():
        return False
    if role and str(work.get("author_role") or "").lower() != role.lower():
        return False
    return True


def cmd_authors(args: argparse.Namespace) -> int:
    authors = _load_law_review_authors()
    works = [w for w in _load_works() if w.get("track") == "law-reviews"]
    by_author_total: dict[str, int] = {}
    by_author_pdf: dict[str, int] = {}
    for w in works:
        aid = str(w.get("roster_author_id") or "")
        if not aid:
            continue
        by_author_total[aid] = by_author_total.get(aid, 0) + 1
        if w.get("oa_pdf_url"):
            by_author_pdf[aid] = by_author_pdf.get(aid, 0) + 1

    aff_f = str(getattr(args, "affiliation", "") or "").strip().lower()
    role_f = str(getattr(args, "role", "") or "").strip().lower()
    filtered = [
        a for a in authors
        if (not aff_f or str(a.get("political_affiliation") or "").lower() == aff_f)
        and (not role_f or str(a.get("role") or "").lower() == role_f)
    ]
    print(f"{'AUTHOR_ID':20s} | {'NAME':22s} | {'ROLE':13s} | {'AFFILIATION':12s} | {'<=2015':6s} | {'PDF':3s} | BASIS")
    print("-" * 124)
    for a in filtered:
        aid = str(a.get("author_id") or "")
        print(
            f"{aid:20s} | {str(a.get('name') or '')[:22]:22s} | {str(a.get('role') or ''):13s} | "
            f"{str(a.get('political_affiliation') or ''):12s} | {by_author_total.get(aid, 0):6d} | "
            f"{by_author_pdf.get(aid, 0):3d} | {str(a.get('affiliation_basis') or '')[:58]}"
        )
    aff_counts: dict[str, int] = {}
    role_counts: dict[str, int] = {}
    for a in filtered:
        af = str(a.get("political_affiliation") or "Unknown")
        rl = str(a.get("role") or "unknown")
        aff_counts[af] = aff_counts.get(af, 0) + 1
        role_counts[rl] = role_counts.get(rl, 0) + 1
    print(f"Total authors shown: {len(filtered)} | By affiliation: {aff_counts} | By role: {role_counts}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    works = _load_works()
    done = _completed_ids()
    claimed = set() if args.local_only else _open_remote_claims()
    aff_f = str(getattr(args, "affiliation", "") or "").strip()
    role_f = str(getattr(args, "role", "") or "").strip()
    filtered = [
        w for w in works
        if w["id"] not in done
        and w["id"] not in claimed
        and _matches_filters(w, track=args.track, affiliation=aff_f, role=role_f)
    ]
    filtered.sort(key=lambda w: (-int(w.get("score", 0)), w["id"]))
    for w in filtered[: args.top]:
        ident = w.get("pmcid") or (f"pdf/{w.get('pub_year', '')}" if w.get("oa_pdf_url") else f"yr/{w.get('pub_year', '')}")
        aff_tag = f" [{w.get('political_affiliation')}/{w.get('author_role')}]" if w.get("political_affiliation") else ""
        print(f"{w['id']:26s} | {w['track']:14s} | score={w.get('score', 0):3d} | {ident:11s} | {(w.get('title', '') + aff_tag)[:74]}")
    print(f"Total available: {len(filtered)} (completed: {len(done)}, active claims: {len(claimed)})")
    return 0


def _close_claim_issues(wid: str, comment: str) -> None:
    res = _gh(["issue", "list", "--repo", UPSTREAM_REPO, "--state", "open", "--label", "claimed", "--json", "number,title"])
    if res.returncode == 0 and res.stdout.strip():
        for iss in json.loads(res.stdout):
            if f"[CLAIM] {wid}" in str(iss.get("title") or ""):
                _gh(["issue", "close", str(iss["number"]), "--repo", UPSTREAM_REPO, "--comment", comment])


def cmd_next(args: argparse.Namespace) -> int:
    works = _load_works()
    done = _completed_ids()
    claimed = set() if args.local_only else _open_remote_claims()
    if getattr(args, "work_id", ""):
        work = _work_by_id(args.work_id)
        if work["id"] in done:
            print(f"Work {work['id']} is already audited.")
            return 1
    else:
        aff_f = str(getattr(args, "affiliation", "") or "").strip()
        role_f = str(getattr(args, "role", "") or "").strip()
        candidates = [
            w for w in works
            if w["id"] not in done
            and w["id"] not in claimed
            and _matches_filters(w, track=args.track, affiliation=aff_f, role=role_f)
        ]
        if not candidates:
            print("No unclaimed works available.")
            return 1
        work = candidates[0]
    wid = work["id"]
    cache_dir = STATE_DIR / "cache" / wid
    cache_dir.mkdir(parents=True, exist_ok=True)

    # Fetch canonical NCBI PMC JATS XML + NCT records into local cache
    sources: list[dict[str, Any]] = []
    if work.get("pmcid"):
        xml_bytes, xml_path, xml_sha, used_url = fetch_jats_xml(work["pmcid"], cache_dir)
        jats_meta = extract_jats_editorial_metadata(xml_bytes)
        sources.append(
            {
                "id": f"pmc_{work['pmcid'].lower()}",
                "kind": "jats_xml",
                "pmcid": work["pmcid"],
                "url": used_url,
                "sha256": xml_sha,
            }
        )
        for nct in jats_meta.get("nct_ids") or []:
            try:
                nct_data = fetch_clinicaltrials_study(nct, cache_dir)
                nct_raw = (json.dumps(nct_data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
                import hashlib
                sources.append(
                    {
                        "id": f"ctgov_{nct.lower()}",
                        "kind": "clinicaltrials_json",
                        "nct_id": nct,
                        "url": f"https://clinicaltrials.gov/api/v2/studies/{nct}",
                        "sha256": hashlib.sha256(nct_raw).hexdigest(),
                    }
                )
            except Exception:
                pass
        (cache_dir / "jats_editorial_meta.json").write_text(
            json.dumps(jats_meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
        )
    elif work.get("oa_pdf_url"):
        mirrors = [work["original_pdf_url"]] if work.get("original_pdf_url") and work["original_pdf_url"] != work["oa_pdf_url"] else []
        _, _, pdf_sha, used_url = fetch_oa_pdf(
            work["oa_pdf_url"],
            cache_dir=cache_dir,
            source_id=f"pdf_{wid}",
            mirror_urls=mirrors,
        )
        src_entry: dict[str, Any] = {
            "id": f"pdf_{wid}",
            "kind": "oa_pdf",
            "url": used_url,
            "sha256": pdf_sha,
        }
        if mirrors:
            src_entry["mirror_urls"] = mirrors
        sources.append(src_entry)

    if not args.local_only:
        _gh(
            [
                "issue", "create", "--repo", UPSTREAM_REPO,
                "--title", f"[CLAIM] {wid}",
                "--label", "claimed",
                "--body", f"Claimed by `{args.model}` at `{_now_utc_iso()}` (6-hour lease).\nDOI: `{work.get('doi')}` | PMCID: `{work.get('pmcid')}`",
            ]
        )

    bundle_dir = ROOT / "audits" / wid
    bundle_dir.mkdir(parents=True, exist_ok=True)
    snap_path = bundle_dir / "source_snapshot.json"
    if not snap_path.is_file():
        snap = {
            "schema": "academic-audit-snapshot.v1",
            "work_id": wid,
            "retrieved_at_utc": _now_utc_iso(),
            "sources": sources,
        }
        snap_path.write_text(json.dumps(snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    print(f"CLAIMED {wid} ({work['track']}) | PMCID={work.get('pmcid')} | DOI={work.get('doi')}")
    print(f"Cached {len(sources)} canonical source(s) in {cache_dir}")
    return 0


def cmd_precheck(args: argparse.Namespace) -> int:
    wid = args.work_id
    cache_dir = STATE_DIR / "cache" / wid
    xml_files = sorted(cache_dir.glob("*_fullText.xml"))
    pdf_files = sorted(cache_dir.glob("*.pdf"))
    if not xml_files and not pdf_files:
        work = _work_by_id(wid)
        if work.get("pmcid"):
            _, xml_path, _, _ = fetch_jats_xml(work["pmcid"], cache_dir)
            xml_files = [xml_path]
        elif work.get("oa_pdf_url"):
            mirrors = [work["original_pdf_url"]] if work.get("original_pdf_url") and work["original_pdf_url"] != work["oa_pdf_url"] else []
            _, pdf_path, _, _ = fetch_oa_pdf(work["oa_pdf_url"], cache_dir, source_id=f"pdf_{wid}", mirror_urls=mirrors)
            pdf_files = [pdf_path]
        else:
            print(f"No JATS XML or OA PDF found for {wid}")
            return 1

    if not xml_files and pdf_files:
        pdf_bytes = pdf_files[0].read_bytes()
        pages = extract_pdf_pages_text(pdf_bytes)
        full_text = " ".join(pages)
        words = re.findall(r"[A-Za-z0-9']+", full_text)
        quoted_spans = re.findall(r'"[^"]{25,400}"', full_text)
        candidates: list[dict[str, Any]] = []
        for idx, ptxt in enumerate(pages, start=1):
            sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", ptxt) if len(s.split()) >= 22]
            for s in sents:
                if '"' in s or "U.S.C." in s or "F.2d" in s or "F.3d" in s:
                    continue
                candidates.append({"page": idx, "word_count": len(s.split()), "excerpt": s[:240]})
                if len(candidates) >= 25:
                    break
            if len(candidates) >= 25:
                break
        leads = {
            "work_id": wid,
            "source_kind": "oa_pdf",
            "pdf_file": pdf_files[0].name,
            "page_count": len(pages),
            "word_count": len(words),
            "quoted_spans_detected": len(quoted_spans),
            "unquoted_analytical_candidates": candidates,
        }
        out_path = cache_dir / "precheck_leads.json"
        out_path.write_text(json.dumps(leads, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(
            f"Precheck {wid} (oa_pdf): pages={len(pages)}, words={len(words)}, "
            f"quoted_spans={len(quoted_spans)}, unquoted_candidates={len(candidates)}"
        )
        print(f"Saved leads to {out_path}")
        return 0

    raw = xml_files[0].read_bytes()
    jats_meta = extract_jats_editorial_metadata(raw)
    root = etree.fromstring(raw, parser=etree.XMLParser(recover=True))
    full_text = " ".join(" ".join(root.itertext()).replace("\u2212", "-").split())

    nhst_leads: list[dict[str, Any]] = []
    for m in NHST_T_RE.finditer(full_text):
        df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        res = verify_nhst("t", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))
        nhst_leads.append({"quote": m.group(0), **res})
    for m in NHST_F_RE.finditer(full_text):
        df1, df2, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), m.group(5)
        res = verify_nhst("f", stat_v, float(p_str), op, df1=df1, df2=df2, p_decimals=max(2, len(p_str) - 1))
        nhst_leads.append({"quote": m.group(0), **res})
    for m in NHST_CHI2_RE.finditer(full_text):
        df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        res = verify_nhst("chi2", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))
        nhst_leads.append({"quote": m.group(0), **res})

    leads = {
        "work_id": wid,
        "editorial_metadata": jats_meta,
        "nhst_candidates_scanned": len(nhst_leads),
        "nhst_flagged": [x for x in nhst_leads if x["verdict_code"] != "REPRODUCED_CLEAN"],
        "nhst_clean_sample": [x for x in nhst_leads if x["verdict_code"] == "REPRODUCED_CLEAN"][:10],
    }
    out_path = cache_dir / "precheck_leads.json"
    out_path.write_text(json.dumps(leads, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(
        f"Precheck {wid}: tables={jats_meta['table_count']}, figures={jats_meta['figure_count']}, "
        f"editors={len(jats_meta['editors'])}, ncts={len(jats_meta['nct_ids'])}, "
        f"nhst_scanned={len(nhst_leads)}, nhst_flagged={len(leads['nhst_flagged'])}"
    )
    print(f"Saved leads to {out_path}")
    return 0


def cmd_rebuttal(args: argparse.Namespace) -> int:
    wid = args.work_id
    rid = args.id
    reb_dir = ROOT / "audits" / wid / "rebuttals" / rid
    reb_dir.mkdir(parents=True, exist_ok=True)
    rjson = {
        "schema": "academic-audit-rebuttal.v1",
        "work_id": wid,
        "rebuttal_id": rid,
        "rebuttal_type": args.type,
        "claimed_outcome": "ERRATUM_OR_RETRACTION_LOGGED" if args.type in ("erratum_issued", "retraction_logged") else "AUTHOR_CONTEXT_RECORDED_FINDING_STANDS",
        "submitted_by": args.author or "author-or-replicator",
        "submitted_at_utc": _now_utc_iso(),
        "evidence": {},
    }
    (reb_dir / "rebuttal.json").write_text(json.dumps(rjson, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (reb_dir / "rebuttal.md").write_text(
        f"# Rebuttal {rid} for {wid}\n\nProvide at least 80 words of factual explanation anchored to public raw data, erratum notices, or deterministic counter-proof parameters.\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Scaffolded rebuttal at {reb_dir}")
    return 0


def cmd_render(args: argparse.Namespace) -> int:
    out_path = render_audit(ROOT, args.work_id, model_name=args.model)
    print(f"Rendered {out_path}")
    return 0


def cmd_timestamp(args: argparse.Namespace) -> int:
    if args.rebuttal:
        bdir = ROOT / "audits" / args.work_id / "rebuttals" / args.rebuttal
        proof = request_timestamp(bdir, required_files=("rebuttal.md", "rebuttal.json"))
    else:
        bdir = ROOT / "audits" / args.work_id
        proof = request_timestamp(bdir, required_files=("report.md", "proof.json", "source_snapshot.json"))
    print(f"Timestamped {bdir} via {proof['tsa_url']} (payload={proof['payload_sha256'][:16]}...)")
    return 0


def cmd_manifest(args: argparse.Namespace) -> int:
    if args.rebuttal:
        bdir = ROOT / "audits" / args.work_id / "rebuttals" / args.rebuttal
        rdata = json.loads((bdir / "rebuttal.json").read_text(encoding="utf-8"))
        payload_sha, entries = compute_bundle_payload_sha256(bdir)
        files_map = {rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size} for rel, sha in entries.items()}
        mf = {
            "schema": "academic-audit-rebuttal-manifest.v1",
            "work_id": args.work_id,
            "rebuttal_id": args.rebuttal,
            "rebuttal_type": rdata.get("rebuttal_type"),
            "claimed_outcome": rdata.get("claimed_outcome"),
            "published_at_utc": _now_utc_iso(),
            "payload_sha256": payload_sha,
            "files": files_map,
        }
        (bdir / "manifest.json").write_text(json.dumps(mf, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"Wrote rebuttal manifest {bdir / 'manifest.json'}")
        return 0

    bdir = ROOT / "audits" / args.work_id
    proof = json.loads((bdir / "proof.json").read_text(encoding="utf-8"))
    payload_sha, entries = compute_bundle_payload_sha256(bdir)
    files_map = {rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size} for rel, sha in entries.items()}
    mf = {
        "schema": "academic-audit-manifest.v1",
        "work_id": args.work_id,
        "track": proof.get("track"),
        "overall_verdict": proof.get("overall_verdict"),
        "verdict_codes": sorted({str(c.get("claimed_verdict") or "") for c in (proof.get("checks") or []) if c.get("claimed_verdict")}),
        "contributor_model": args.model or "",
        "published_at_utc": _now_utc_iso(),
        "payload_sha256": payload_sha,
        "work_meta": proof.get("work_meta") or {},
        "files": files_map,
    }
    (bdir / "manifest.json").write_text(json.dumps(mf, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote manifest {bdir / 'manifest.json'}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    if args.rebuttal:
        ok, errors, meta = verify_rebuttal(ROOT, args.work_id, args.rebuttal)
        if ok:
            print(f"ACCEPTED REBUTTAL ({args.work_id}/{args.rebuttal}): {meta.get('outcome')}")
            return 0
        print(f"REJECTED REBUTTAL ({args.work_id}/{args.rebuttal}):")
        for err in errors:
            print(f"  - {err}")
        return 1

    ok, errors, meta = verify_audit(ROOT, args.work_id, live_fetch=args.live_fetch)
    if ok:
        print(f"ACCEPTED ({args.work_id}): {meta.get('verdict')} [{','.join(meta.get('verdict_codes') or [])}]")
        return 0
    print(f"REJECTED ({args.work_id}):")
    for err in errors:
        print(f"  - {err}")
    return 1


def cmd_submit(args: argparse.Namespace) -> int:
    wid = args.work_id
    rc = cmd_check(args)
    if rc != 0:
        return rc
    branch = f"rebuttal/{wid}-{args.rebuttal}" if args.rebuttal else f"audit/{wid}"
    _run(["git", "checkout", "-B", branch, "main"])
    if args.rebuttal:
        _run(["git", "add", f"audits/{wid}/rebuttals/{args.rebuttal}", f"docs/audits/{wid}/index.html"])
        msg = f"Add rebuttal {args.rebuttal} for {wid}"
        pr_title = f"[REBUTTAL] {wid}/{args.rebuttal}"
        pr_body = f"Verified rebuttal `{args.rebuttal}` for audited work `{wid}`."
    else:
        mf = json.loads((ROOT / "audits" / wid / "manifest.json").read_text(encoding="utf-8"))
        wm = mf.get("work_meta") or {}
        _run(["git", "add", f"audits/{wid}", f"docs/audits/{wid}/index.html"])
        msg = f"Add verified audit {wid}"
        pr_title = f"[AUDIT] {wid}: {str(wm.get('title') or wid)[:72]}"
        pr_body = "\n".join([
            f"Machine-verified computational audit `{wid}` (`{mf.get('track', '')}`).",
            "",
            f"- Verdict: `{mf.get('overall_verdict', '')}` (`{', '.join(mf.get('verdict_codes') or [])}`)",
            f"- DOI / PMCID: `{wm.get('doi', '')}` / `{wm.get('pmcid', '')}`",
            f"- Journal: {wm.get('journal_name', '')}",
            f"- Bundle Payload SHA-256: `{mf.get('payload_sha256', '')}`",
            "- Licenses: `CC0-1.0` (audit record/diagrams), `Apache-2.0` (verification code)",
        ])

    diff = _run(["git", "diff", "--cached", "--name-only"]).stdout.strip()
    if not diff:
        print(f"Nothing staged for {wid}")
        return 1
    _run(["git", "commit", "-m", msg])
    _run(["git", "push", "-u", "origin", branch, "--force-with-lease"])

    pr_res = _gh([
        "pr", "create", "--repo", UPSTREAM_REPO,
        "--base", "main", "--head", branch,
        "--title", pr_title, "--body", pr_body,
    ])
    if pr_res.returncode != 0:
        view = _gh(["pr", "view", branch, "--repo", UPSTREAM_REPO, "--json", "url,number"], check=True)
        pr_info = json.loads(view.stdout)
        pr_url = pr_info["url"]
        pr_num = str(pr_info["number"])
    else:
        pr_url = pr_res.stdout.strip().splitlines()[-1].strip()
        pr_num = pr_url.rstrip("/").rsplit("/", 1)[-1]

    merged = False
    if not getattr(args, "no_wait", False):
        deadline = time.time() + 240
        while time.time() < deadline:
            st = _gh(["pr", "view", pr_num, "--repo", UPSTREAM_REPO, "--json", "state,statusCheckRollup"])
            if st.returncode == 0 and st.stdout.strip():
                pdata = json.loads(st.stdout)
                if pdata.get("state") == "MERGED":
                    merged = True
                    break
                checks = pdata.get("statusCheckRollup") or []
                verify_checks = [c for c in checks if "verify" in str(c.get("name", "")).lower()]
                if verify_checks:
                    concl = [str(c.get("conclusion") or "").upper() for c in verify_checks]
                    if any(c in ("FAILURE", "CANCELLED", "TIMED_OUT") for c in concl):
                        print(f"CI_FAILED for PR #{pr_num}: {concl}")
                        return 1
                    if all(c == "SUCCESS" for c in concl):
                        # Give workflow_run Auto-Merge Verified Audit 30s to comment and squash-merge
                        for _ in range(6):
                            time.sleep(5)
                            st2 = _gh(["pr", "view", pr_num, "--repo", UPSTREAM_REPO, "--json", "state"])
                            if st2.returncode == 0 and json.loads(st2.stdout).get("state") == "MERGED":
                                merged = True
                                break
                        if merged:
                            break
                        mres = _gh(["pr", "merge", pr_num, "--repo", UPSTREAM_REPO, "--squash", "--delete-branch"])
                        if mres.returncode == 0:
                            merged = True
                            break
            time.sleep(8)

    _run(["git", "checkout", "main"])
    _run(["git", "fetch", "origin", "main"])
    _run(["git", "reset", "--hard", "origin/main"])

    if merged:
        # Wait briefly for Auto-Merge bot to push its Pages rebuild commit, then sync
        time.sleep(6)
        _run(["git", "fetch", "origin", "main"])
        _run(["git", "reset", "--hard", "origin/main"])
        if not args.rebuttal:
            _close_claim_issues(wid, f"Published and merged in {pr_url}.")

    result = {
        "work_id": wid,
        "pr_url": pr_url,
        "merged": merged,
        "pages_url": f"{PAGES_BASE_URL}/audits/{wid}/",
    }
    print(json.dumps(result, indent=2))
    return 0


def cmd_release(args: argparse.Namespace) -> int:
    wid = args.work_id
    res = _gh(["issue", "list", "--repo", UPSTREAM_REPO, "--state", "open", "--label", "claimed", "--json", "number,title"])
    if res.returncode == 0 and res.stdout.strip():
        for iss in json.loads(res.stdout):
            if f"[CLAIM] {wid}" in str(iss.get("title") or ""):
                _gh(["issue", "close", str(iss["number"]), "--repo", UPSTREAM_REPO, "--comment", f"Released lease: `{args.reason}`"])
                print(f"Closed claim issue #{iss['number']} for {wid} ({args.reason})")
                return 0
    print(f"No open remote claim issue found for {wid} (reason={args.reason}).")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Crowdsourced desk CLI for academic-audit.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("sync").set_defaults(func=cmd_sync)

    p_auth = sub.add_parser("authors")
    p_auth.add_argument("--affiliation", default="")
    p_auth.add_argument("--role", default="")
    p_auth.set_defaults(func=cmd_authors)

    p_list = sub.add_parser("list")
    p_list.add_argument("--track", default="")
    p_list.add_argument("--affiliation", default="")
    p_list.add_argument("--role", default="")
    p_list.add_argument("--top", type=int, default=12)
    p_list.add_argument("--local-only", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_next = sub.add_parser("next")
    p_next.add_argument("--track", default="")
    p_next.add_argument("--affiliation", default="")
    p_next.add_argument("--role", default="")
    p_next.add_argument("--work-id", default="")
    p_next.add_argument("--model", default="local-agent")
    p_next.add_argument("--local-only", action="store_true")
    p_next.set_defaults(func=cmd_next)

    p_pre = sub.add_parser("precheck")
    p_pre.add_argument("work_id")
    p_pre.set_defaults(func=cmd_precheck)

    p_reb = sub.add_parser("rebuttal")
    p_reb.add_argument("work_id")
    p_reb.add_argument("--id", required=True)
    p_reb.add_argument("--type", required=True, choices=["erratum_issued", "retraction_logged", "raw_data_deposit", "counter_proof", "author_reply"])
    p_reb.add_argument("--author", default="")
    p_reb.set_defaults(func=cmd_rebuttal)

    p_ren = sub.add_parser("render")
    p_ren.add_argument("work_id")
    p_ren.add_argument("--model", default="")
    p_ren.set_defaults(func=cmd_render)

    p_ts = sub.add_parser("timestamp")
    p_ts.add_argument("work_id")
    p_ts.add_argument("--rebuttal", default="")
    p_ts.set_defaults(func=cmd_timestamp)

    p_mf = sub.add_parser("manifest")
    p_mf.add_argument("work_id")
    p_mf.add_argument("--model", default="")
    p_mf.add_argument("--rebuttal", default="")
    p_mf.set_defaults(func=cmd_manifest)

    p_chk = sub.add_parser("check")
    p_chk.add_argument("work_id")
    p_chk.add_argument("--rebuttal", default="")
    p_chk.add_argument("--live-fetch", action="store_true")
    p_chk.set_defaults(func=cmd_check)

    p_sub = sub.add_parser("submit")
    p_sub.add_argument("work_id")
    p_sub.add_argument("--rebuttal", default="")
    p_sub.add_argument("--live-fetch", action="store_true")
    p_sub.add_argument("--no-wait", action="store_true")
    p_sub.set_defaults(func=cmd_submit)

    p_rel = sub.add_parser("release")
    p_rel.add_argument("work_id")
    p_rel.add_argument("reason", choices=["paywalled_supplement", "ambiguous_methods", "needs_domain_specialist", "out_of_time", "submitted"])
    p_rel.set_defaults(func=cmd_release)

    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
