#!/usr/bin/env python3
"""Unified crowdsourced CLI desk for ambientchiefbridge-cmd/academic-audit.

Coordinates GitHub Issue leases ([CLAIM] <work-id>), canonical Europe PMC / OpenAlex /
ClinicalTrials.gov caching, automated precheck lead screening, [REBUTTAL] scaffolding,
static rendering, RFC 3161 timestamping, 3-stage verification, and PR submission.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Any
import urllib.parse

from lxml import etree

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from checkout_leases import (  # noqa: E402
    DEFAULT_LEASE_HOURS,
    acquire_remote_checkout,
    fetch_active_checkouts,
    format_lease_conflict_message,
)
from forensics.correlation_and_matrix import (  # noqa: E402
    extract_jats_correlation_matrices,
    verify_correlation_matrix_psd,
)
from forensics.fabrication_indicators import (  # noqa: E402
    MEAN_SD_PM_RE,
    extract_jats_table_forensic_leads,
    verify_synthetic_data_forensics,
)
from forensics.registry_diff import analyze_registry_timeline  # noqa: E402
from forensics.reproducibility_crisis import extract_evidential_fragility_leads  # noqa: E402
from forensics.source_anchor import (  # noqa: E402
    _http_get,
    extract_jats_editorial_metadata,
    extract_pdf_pages_text,
    fetch_clinicaltrials_study,
    fetch_jats_xml,
    fetch_oa_pdf,
    fetch_openalex_work,
    fetch_pmc_media_manifest,
    resolve_doi_open_access,
    sha256_bytes,
)
from forensics.stat_consistency import verify_nhst  # noqa: E402
from forensics.structural_isomorphism import (  # noqa: E402
    extract_jats_reference_dois,
    extract_jats_table_skeletons,
)
from plain_summary import resolve_plain_summary  # noqa: E402
from priority_scorer import score_catalog_works, summarize_adaptive_priors  # noqa: E402
from render_audit import PAGES_BASE_URL, render_audit  # noqa: E402
from render_site import render_site  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256, request_timestamp  # noqa: E402
from verify_audit import (  # noqa: E402
    ALLOWED_BUNDLE_LICENSES,
    ALLOWED_BUNDLE_TEXT_EXTS,
    MAX_AUTHORIZED_TEXT_BYTES,
    verify_audit,
)
from verify_queue import is_public_https_url, normalize_doi, verify_queue_additions  # noqa: E402
from verify_rebuttal import verify_rebuttal  # noqa: E402

UPSTREAM_REPO = os.environ.get("ACADEMIC_AUDIT_UPSTREAM", "ambientchiefbridge-cmd/academic-audit")
UPSTREAM_GIT_URL = f"https://github.com/{UPSTREAM_REPO}.git"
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
SPINBOT_TELLS: tuple[str, ...] = (
    "screen perusers",
    "occupation fulfillment",
    "client surveys",
    "ocular exterior",
    "profound learning",
    "counterfeit consciousness",
    "arbitrary timberland",
    "guileless bayes",
    "bosom malignancy",
    "vitality utilization",
    "fluffy logic",
    "hereditary calculation",
    "help vector machine",
    "mean square mistake",
    "flag to commotion",
    "innate calculation",
)
PDF_DISCLOSURE_RE = re.compile(
    r"\b(?:thank|funded|funding|grant|support(?:ed)?\s+by|counsel|amicus|amici|represented|"
    r"retained|consultant|consulting|client|fellow|foundation|institute|disclos\w+|conflict)\b",
    re.IGNORECASE,
)
COI_SNIPPET_RE = re.compile(r"\b(?:conflict|competing\s+interest|disclos\w+)\b", re.IGNORECASE)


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
    try:
        return _run(["gh", *args], cwd=ROOT, check=check)
    except FileNotFoundError:
        return subprocess.CompletedProcess(["gh", *args], returncode=127, stdout="", stderr="gh CLI not found")


def _gh_login() -> str:
    res = _gh(["api", "user", "--jq", ".login"], check=False)
    if res.returncode == 0 and res.stdout.strip():
        return res.stdout.strip().splitlines()[0].strip()
    return ""


def _sanitize_x_handle(raw: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "", str(raw or "").strip().lstrip("@"))[:15]
    return f"@{cleaned}" if cleaned else ""


def _remote_points_to_upstream(remote_name: str = "origin") -> bool:
    res = _run(["git", "remote", "get-url", remote_name], check=False)
    if res.returncode != 0:
        return False
    return UPSTREAM_REPO.lower() in res.stdout.strip().lower().rstrip("/")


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
    custom_meta = STATE_DIR / "cache" / work_id / "work_meta.json"
    if custom_meta.is_file():
        return json.loads(custom_meta.read_text(encoding="utf-8"))
    proof_path = ROOT / "audits" / work_id / "proof.json"
    if proof_path.is_file():
        pdata = json.loads(proof_path.read_text(encoding="utf-8"))
        wm = dict(pdata.get("work_meta") or {})
        wm.setdefault("id", work_id)
        wm.setdefault("track", pdata.get("track", ""))
        return wm
    raise KeyError(f"Work ID not found in catalog/works.json or local custom cache: {work_id}")


def _completed_ids() -> set[str]:
    audits_dir = ROOT / "audits"
    if not audits_dir.is_dir():
        return set()
    return {d.name for d in audits_dir.iterdir() if d.is_dir() and (d / "manifest.json").is_file()}


def _active_checkouts_map() -> dict[str, dict[str, Any]]:
    return fetch_active_checkouts(UPSTREAM_REPO, gh_fn=_gh, lease_hours=DEFAULT_LEASE_HOURS)


def _open_remote_claims() -> set[str]:
    return set(_active_checkouts_map().keys())


def cmd_setup(args: argparse.Namespace) -> int:
    if sys.version_info < (3, 10):
        print(json.dumps({"ok": False, "error": f"Python 3.10+ required, found {sys.version.split()[0]}"}))
        return 1

    required_mods = [
        ("numpy", "numpy"),
        ("scipy", "scipy"),
        ("lxml", "lxml"),
        ("PIL", "Pillow"),
        ("pypdf", "pypdf"),
    ]
    missing_pkgs = [pkg for mod, pkg in required_mods if importlib.util.find_spec(mod) is None]
    if missing_pkgs:
        inst = _run([sys.executable, "-m", "pip", "install", *missing_pkgs], check=False, timeout=180)
        if inst.returncode != 0:
            print(json.dumps({"ok": False, "error": f"Failed installing dependencies: {missing_pkgs}", "stderr": inst.stderr.strip()[-500:]}, indent=2))
            return 1

    if getattr(args, "local_only", False):
        print(
            json.dumps(
                {
                    "ok": True,
                    "mode": "local_only_ready",
                    "python": sys.version.split()[0],
                    "installed_missing": missing_pkgs,
                    "hint": "Use `python tools/desk.py custom --file <path> --local-only` or `next --local-only`.",
                },
                indent=2,
            )
        )
        return 0

    auth = _gh(["auth", "status"], check=False)
    login = _gh_login() if auth.returncode == 0 else ""
    if not login:
        print(
            json.dumps(
                {
                    "ok": True,
                    "mode": "local_only_ready",
                    "gh_authenticated": False,
                    "python": sys.version.split()[0],
                    "installed_missing": missing_pkgs,
                    "hint": "Run `gh auth login` to submit public PRs, or pass `--local-only` to audit papers privately on your machine.",
                },
                indent=2,
            )
        )
        return 0

    owner = UPSTREAM_REPO.split("/")[0]
    forked_remote = False
    if login.lower() != owner.lower() and _remote_points_to_upstream("origin"):
        fres = _gh(["repo", "fork", UPSTREAM_REPO, "--remote", "--remote-name", "origin"], check=False)
        if fres.returncode == 0:
            forked_remote = True

    _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    print(
        json.dumps(
            {
                "ok": True,
                "mode": "public_pr_ready",
                "gh_authenticated": True,
                "github_user": login,
                "upstream": UPSTREAM_REPO,
                "forked_remote": forked_remote,
                "installed_missing": missing_pkgs,
            },
            indent=2,
        )
    )
    return 0


def cmd_sync(args: argparse.Namespace) -> int:
    fetch_res = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    if fetch_res.returncode != 0:
        print("Local-only repo or upstream remote unreachable; skipped git sync.")
        return 0
    branch_res = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"], check=False)
    dirty_res = _run(["git", "status", "--porcelain"], check=False)
    if branch_res.stdout.strip() == "main" and not dirty_res.stdout.strip():
        merge_res = _run(["git", "merge", "--ff-only", "FETCH_HEAD"], check=False)
        if merge_res.returncode == 0:
            print(merge_res.stdout.strip() or f"Synced main with {UPSTREAM_REPO}@main.")
            return 0
    print(f"Fetched {UPSTREAM_REPO}@main (FETCH_HEAD updated; local branch not fast-forwarded).")
    return 0


def _load_law_review_authors() -> list[dict[str, Any]]:
    path = ROOT / "catalog" / "law_review_authors.json"
    if not path.is_file():
        return []
    return list(json.loads(path.read_text(encoding="utf-8")).get("authors") or [])


def _role_matches(actual_role: str, requested_role: str) -> bool:
    rf = requested_role.strip().lower()
    if not rf:
        return True
    ar = str(actual_role or "").strip().lower()
    if rf == "all_judges":
        return ar in ("sitting_judge", "federal_district_judge", "state_lower_judge")
    return ar == rf


def _matches_filters(
    work: dict[str, Any],
    track: str = "",
    affiliation: str = "",
    role: str = "",
    exclude_track: str = "",
) -> bool:
    w_track = str(work.get("track") or "").lower()
    if track and w_track != track.lower():
        return False
    if exclude_track:
        excluded = {t.strip().lower() for t in str(exclude_track).split(",") if t.strip()}
        if w_track in excluded:
            return False
    if affiliation and str(work.get("political_affiliation") or "").lower() != affiliation.lower():
        return False
    if role and not _role_matches(str(work.get("author_role") or ""), role):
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
        and _role_matches(str(a.get("role") or ""), role_f)
    ]
    print(f"{'AUTHOR_ID':20s} | {'NAME':22s} | {'ROLE':22s} | {'AFFILIATION':12s} | {'<=2015':6s} | {'PDF':3s} | BASIS")
    print("-" * 132)
    for a in filtered:
        aid = str(a.get("author_id") or "")
        print(
            f"{aid:20s} | {str(a.get('name') or '')[:22]:22s} | {str(a.get('role') or ''):22s} | "
            f"{str(a.get('political_affiliation') or ''):12s} | {by_author_total.get(aid, 0):6d} | "
            f"{by_author_pdf.get(aid, 0):3d} | {str(a.get('affiliation_basis') or '')[:55]}"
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


def _weighted_sample_without_replacement(
    candidates: list[dict[str, Any]],
    scored_by_id: dict[str, dict[str, Any]],
    k: int = 5,
    power: float = 3.0,
) -> list[dict[str, Any]]:
    pool = list(candidates)
    chosen: list[dict[str, Any]] = []
    limit = min(k, len(pool))
    for _ in range(limit):
        weights = [max(1.0, float((scored_by_id.get(w["id"]) or {}).get("priority_score", 1.0))) ** power for w in pool]
        pick = random.choices(pool, weights=weights, k=1)[0]
        chosen.append(pick)
        pool.remove(pick)
    return chosen


def cmd_list(args: argparse.Namespace) -> int:
    works = _load_works()
    done = _completed_ids()
    claimed = set() if args.local_only else _open_remote_claims()
    aff_f = str(getattr(args, "affiliation", "") or "").strip()
    role_f = str(getattr(args, "role", "") or "").strip()
    excl_f = str(getattr(args, "exclude_track", "") or "").strip()
    ft_only = bool(getattr(args, "full_text_only", False))
    only_assoc = bool(getattr(args, "only_associated", False))
    scored_list = score_catalog_works(ROOT, works=works)
    scored_by_id = {x["work_id"]: x for x in scored_list}
    filtered = [
        w for w in works
        if w["id"] not in done
        and w["id"] not in claimed
        and (not ft_only or bool(w.get("pmcid") or w.get("oa_pdf_url")))
        and _matches_filters(w, track=args.track, affiliation=aff_f, role=role_f, exclude_track=excl_f)
        and (
            not only_assoc
            or bool(((scored_by_id.get(w["id"]) or {}).get("associations") or {}).get("confirmed_links"))
            or float((scored_by_id.get(w["id"]) or {}).get("association_score", 0.0)) >= 3.0
        )
    ]
    filtered.sort(key=lambda w: (-float((scored_by_id.get(w["id"]) or {}).get("priority_score", 0.0)), w["id"]))
    for w in filtered[: args.top]:
        sc = scored_by_id.get(w["id"]) or {}
        ident = w.get("pmcid") or (f"pdf/{w.get('pub_year', '')}" if w.get("oa_pdf_url") else f"yr/{w.get('pub_year', '')}")
        tags = list(((sc.get("associations") or {}).get("association_tags") or [])[:2])
        if w.get("political_affiliation"):
            tags.append(f"{w.get('political_affiliation')}/{w.get('author_role')}")
        tag_s = f" [{'; '.join(tags)}]" if tags else ""
        print(
            f"{w['id']:26s} | {w['track']:14s} | prio={float(sc.get('priority_score', 0.0)):5.1f} "
            f"(I:{float(sc.get('impact_score', 0.0)):4.1f} D:{float(sc.get('detection_score', 0.0)):4.1f} "
            f"A:{float(sc.get('association_score', 0.0)):4.1f}) | {ident:11s} | {(w.get('title', '') + tag_s)[:72]}"
        )
    print(f"Total available: {len(filtered)} (completed: {len(done)}, active claims: {len(claimed)})")
    return 0


def cmd_rank(args: argparse.Namespace) -> int:
    works = _load_works()
    if getattr(args, "priors", False):
        priors = summarize_adaptive_priors(ROOT, works=works)
        if getattr(args, "json", False):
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
    scored_list = score_catalog_works(ROOT, works=works)
    scored_by_id = {x["work_id"]: x for x in scored_list}
    if getattr(args, "work_id", ""):
        item = scored_by_id.get(args.work_id)
        if not item:
            print(f"Work ID not found in catalog/works.json: {args.work_id}")
            return 1
        out_item = dict(item)
        if not getattr(args, "local_only", False):
            active_chk = _active_checkouts_map().get(args.work_id)
            if active_chk:
                out_item["active_checkout"] = active_chk
        print(json.dumps(out_item, indent=2, ensure_ascii=False))
        return 0

    done = _completed_ids()
    claimed = set() if args.local_only else _open_remote_claims()
    aff_f = str(getattr(args, "affiliation", "") or "").strip()
    role_f = str(getattr(args, "role", "") or "").strip()
    excl_f = str(getattr(args, "exclude_track", "") or "").strip()
    only_assoc = bool(getattr(args, "only_associated", False))
    work_by_id = {w["id"]: w for w in works}

    ranked: list[dict[str, Any]] = []
    for item in scored_list:
        wid = item["work_id"]
        w = work_by_id.get(wid) or {}
        if wid in done or wid in claimed or not item.get("has_full_text"):
            continue
        if not _matches_filters(w, track=args.track, affiliation=aff_f, role=role_f, exclude_track=excl_f):
            continue
        if only_assoc and not (item["associations"]["confirmed_links"] or item["association_score"] >= 3.0):
            continue
        ranked.append(item)

    if getattr(args, "json", False):
        print(json.dumps(ranked[: args.top], indent=2, ensure_ascii=False))
        return 0

    for idx, item in enumerate(ranked[: args.top], start=1):
        tags = "; ".join(item["associations"]["association_tags"][:2])
        rel = ", ".join(item["associations"]["related_work_ids"][:3])
        extra = f" | {tags}" if tags else ""
        if rel:
            extra += f" | rel={rel}"
        print(
            f"#{idx:3d} {item['work_id']:26s} | {item['track']:14s} | prio={item['priority_score']:5.1f} "
            f"(I:{item['impact_score']:4.1f} D:{item['detection_score']:4.1f} A:{item['association_score']:4.1f}) | "
            f"{item['title'][:58]}{extra}"
        )
    print(f"Total ranked open full-text works: {len(ranked)} (completed: {len(done)}, active claims: {len(claimed)})")
    return 0


def _close_claim_issues(wid: str, comment: str) -> int:
    login = _gh_login().lower()
    owner = UPSTREAM_REPO.split("/")[0].lower()
    res = _gh(
        [
            "issue",
            "list",
            "--repo",
            UPSTREAM_REPO,
            "--state",
            "open",
            "--search",
            f"[CLAIM] {wid} in:title",
            "--json",
            "number,title,author",
        ]
    )
    closed = 0
    if res.returncode == 0 and res.stdout.strip():
        for iss in json.loads(res.stdout):
            if f"[CLAIM] {wid}" not in str(iss.get("title") or ""):
                continue
            author_login = str((iss.get("author") or {}).get("login") or "").lower()
            if login and (login == owner or login == author_login):
                cres = _gh(["issue", "close", str(iss["number"]), "--repo", UPSTREAM_REPO, "--comment", comment])
                if cres.returncode == 0:
                    closed += 1
    return closed


def cmd_next(args: argparse.Namespace) -> int:
    works = _load_works()
    done = _completed_ids()
    active_map: dict[str, dict[str, Any]] = {} if args.local_only else _active_checkouts_map()
    claimed = set(active_map.keys())
    login = "" if args.local_only else _gh_login()
    scored_list = score_catalog_works(ROOT, works=works)
    scored_by_id = {x["work_id"]: x for x in scored_list}
    explicit_wid = str(getattr(args, "work_id", "") or "").strip()
    if explicit_wid:
        work = _work_by_id(explicit_wid)
        if work["id"] in done:
            print(f"Work {work['id']} is already audited: {PAGES_BASE_URL}/audits/{work['id']}/")
            return 1
        if not args.local_only and work["id"] in active_map:
            existing = active_map[work["id"]]
            if existing.get("status") == "pr_open" or (
                not login or existing.get("claimed_by", "").lower() != login.lower()
            ):
                print(format_lease_conflict_message(work["id"], existing))
                return 1
        ordered = [work]
    else:
        aff_f = str(getattr(args, "affiliation", "") or "").strip()
        role_f = str(getattr(args, "role", "") or "").strip()
        excl_f = str(getattr(args, "exclude_track", "") or "").strip()
        candidates = [
            w for w in works
            if w["id"] not in done
            and w["id"] not in claimed
            and bool(w.get("pmcid") or w.get("oa_pdf_url"))
            and _matches_filters(w, track=args.track, affiliation=aff_f, role=role_f, exclude_track=excl_f)
        ]
        if not candidates:
            print("No unclaimed full-text works available.")
            return 1
        candidates.sort(key=lambda w: (-float((scored_by_id.get(w["id"]) or {}).get("priority_score", 0.0)), w["id"]))
        strategy = str(getattr(args, "strategy", "") or "weighted").strip().lower()
        if getattr(args, "deterministic", False):
            strategy = "priority"
        elif getattr(args, "random", False):
            strategy = "random"
        elif strategy == "deterministic":
            strategy = "priority"

        if strategy == "priority":
            ordered = candidates
        elif strategy == "random":
            ordered = random.sample(candidates, len(candidates))
        else:
            ordered = _weighted_sample_without_replacement(candidates, scored_by_id, k=5, power=3.0)

    chosen_work: dict[str, Any] | None = None
    chosen_lease: dict[str, Any] = {}
    sources: list[dict[str, Any]] = []
    cache_dir = STATE_DIR / "cache"
    last_exc: Exception | None = None

    for cand in ordered[: min(5, len(ordered))]:
        wid_try = cand["id"]
        lease_try: dict[str, Any] = {"ok": True, "renewed": False, "issue_number": 0, "issue_url": ""}
        if not args.local_only:
            lease_try = acquire_remote_checkout(
                wid_try,
                cand,
                model=str(getattr(args, "model", "") or "local-agent"),
                repo=UPSTREAM_REPO,
                gh_fn=_gh,
                login=login,
                lease_hours=DEFAULT_LEASE_HOURS,
            )
            if not lease_try.get("ok"):
                existing = lease_try.get("existing")
                if isinstance(existing, dict):
                    msg = format_lease_conflict_message(wid_try, existing)
                else:
                    msg = f"Could not acquire remote checkout for {wid_try}: {lease_try.get('error') or lease_try.get('reason')}"
                if explicit_wid:
                    print(msg)
                    return 1
                print(f"{msg} Trying next candidate...")
                continue

        cdir_try = STATE_DIR / "cache" / wid_try
        cdir_try.mkdir(parents=True, exist_ok=True)
        sources_try: list[dict[str, Any]] = []
        try:
            # Fetch canonical NCBI PMC JATS XML + NCT records or OA PDF into local cache
            if cand.get("pmcid"):
                xml_bytes, xml_path, xml_sha, used_url = fetch_jats_xml(cand["pmcid"], cdir_try)
                jats_meta = extract_jats_editorial_metadata(xml_bytes)
                sources_try.append(
                    {
                        "id": f"pmc_{cand['pmcid'].lower()}",
                        "kind": "jats_xml",
                        "pmcid": cand["pmcid"],
                        "url": used_url,
                        "sha256": xml_sha,
                    }
                )
                for nct in jats_meta.get("nct_ids") or []:
                    try:
                        nct_data = fetch_clinicaltrials_study(nct, cdir_try)
                        nct_raw = (json.dumps(nct_data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
                        sources_try.append(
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
                (cdir_try / "jats_editorial_meta.json").write_text(
                    json.dumps(jats_meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
                )
            elif cand.get("oa_pdf_url"):
                mirrors = (
                    [cand["original_pdf_url"]]
                    if cand.get("original_pdf_url") and cand["original_pdf_url"] != cand["oa_pdf_url"]
                    else []
                )
                _, _, pdf_sha, used_url = fetch_oa_pdf(
                    cand["oa_pdf_url"],
                    cache_dir=cdir_try,
                    source_id=f"pdf_{wid_try}",
                    mirror_urls=mirrors,
                )
                src_entry: dict[str, Any] = {
                    "id": f"pdf_{wid_try}",
                    "kind": "oa_pdf",
                    "url": used_url,
                    "sha256": pdf_sha,
                }
                if mirrors:
                    src_entry["mirror_urls"] = mirrors
                sources_try.append(src_entry)
            chosen_work = cand
            chosen_lease = lease_try
            sources = sources_try
            cache_dir = cdir_try
            break
        except Exception as exc:
            last_exc = exc
            if not args.local_only and not lease_try.get("renewed") and lease_try.get("issue_number"):
                _close_claim_issues(wid_try, f"Released automatically after canonical source fetch failure: `{exc}`")
            if explicit_wid:
                raise
            print(f"Transient fetch failure for {wid_try} ({exc}); trying next candidate...")

    if chosen_work is None:
        raise RuntimeError(f"Failed to check out or fetch canonical source for selected candidates: {last_exc}")

    work = chosen_work
    wid = work["id"]

    bundle_dir = ROOT / "audits" / wid
    bundle_dir.mkdir(parents=True, exist_ok=True)
    snap_path = bundle_dir / "source_snapshot.json"
    if not snap_path.is_file():
        snap = {
            "schema": "academic-audit-snapshot.v1",
            "work_id": wid,
            "stratum": str(work.get("stratum") or "stratified_random"),
            "retrieved_at_utc": _now_utc_iso(),
            "sources": sources,
        }
        snap_path.write_text(json.dumps(snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    if not args.local_only and chosen_lease.get("issue_number"):
        (cache_dir / "checkout_lease.json").write_text(
            json.dumps(
                {
                    "work_id": wid,
                    "issue_number": chosen_lease.get("issue_number"),
                    "issue_url": chosen_lease.get("issue_url"),
                    "renewed": bool(chosen_lease.get("renewed")),
                    "lease_hours": DEFAULT_LEASE_HOURS,
                    "acquired_at_utc": _now_utc_iso(),
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    profile = scored_by_id.get(wid)
    if profile:
        (cache_dir / "priority_profile.json").write_text(
            json.dumps(profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
        )
    lease_note = ""
    if chosen_lease.get("issue_url"):
        verb = "renewed" if chosen_lease.get("renewed") else "6h lease"
        lease_note = f" | Lease ({verb}): {chosen_lease['issue_url']}"
    print(f"CLAIMED {wid} ({work['track']}) | PMCID={work.get('pmcid')} | DOI={work.get('doi')}{lease_note}")
    if profile:
        assoc = profile.get("associations") or {}
        tags_s = ", ".join((assoc.get("association_tags") or [])[:3]) or "none"
        rel_s = ", ".join((assoc.get("related_work_ids") or [])[:4]) or "none"
        print(
            f"Priority: {profile['priority_score']:.1f} "
            f"(impact={profile['impact_score']:.1f}, detect={profile['detection_score']:.1f}, "
            f"assoc={profile['association_score']:.1f}) | tags={tags_s} | related={rel_s}"
        )
    print(f"Cached {len(sources)} canonical source(s) in {cache_dir}")
    return 0


def cmd_checkout(args: argparse.Namespace) -> int:
    """Explicitly check out a specific queued work_id with a 6-hour remote lease."""
    args.work_id = args.pos_work_id
    args.track = ""
    args.exclude_track = ""
    args.affiliation = ""
    args.role = ""
    args.strategy = "priority"
    args.deterministic = False
    args.random = False
    return cmd_next(args)


def cmd_claims(args: argparse.Namespace) -> int:
    """List all currently checked-out works and open audit pull requests."""
    active = _active_checkouts_map()
    rows = sorted(active.values(), key=lambda r: (0 if r["status"] == "pr_open" else 1, int(r.get("number") or 0)))
    if getattr(args, "json", False):
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0
    if not rows:
        print("No active checkouts or open audit pull requests right now.")
        return 0
    for r in rows:
        who = f"@{r['claimed_by']}" if r.get("claimed_by") else "community"
        if r["status"] == "pr_open":
            st = f"PR #{r['number']} in review"
        else:
            mins = r.get("minutes_remaining")
            rem = f"{mins // 60}h {mins % 60}m left" if isinstance(mins, int) else "active"
            model_s = f" [{r['model']}]" if r.get("model") else ""
            st = f"#{r['number']} ({rem}){model_s}"
        print(f"{r['work_id']:26s} | {who:22s} | {st:34s} | {r.get('url', '')}")
    print(f"Total active checkouts: {len(rows)} (lease TTL: {DEFAULT_LEASE_HOURS}h)")
    return 0


def cmd_renew(args: argparse.Namespace) -> int:
    """Extend an active 6-hour checkout lease on a paper you already hold."""
    wid = str(args.work_id).strip().lower()
    login = _gh_login()
    active = _active_checkouts_map()
    existing = active.get(wid)
    if not existing:
        print(f"No active remote checkout found for {wid}. Run `python tools/desk.py checkout {wid}` to check it out.")
        return 1
    if existing["status"] == "pr_open":
        print(f"Work {wid} already has an open pull request #{existing['number']} ({existing['url']}); no renewal needed.")
        return 0
    if login and existing.get("claimed_by", "").lower() != login.lower():
        print(format_lease_conflict_message(wid, existing))
        return 1
    now_s = _now_utc_iso()
    res = _gh(
        [
            "issue",
            "comment",
            str(existing["number"]),
            "--repo",
            UPSTREAM_REPO,
            "--body",
            f"Renewed {DEFAULT_LEASE_HOURS}-hour checkout lease at `{now_s}`.",
        ]
    )
    if res.returncode != 0:
        print(f"Failed to renew lease #{existing['number']} for {wid}: {res.stderr.strip()}")
        return 1
    print(f"Renewed {DEFAULT_LEASE_HOURS}-hour checkout lease for {wid} (#{existing['number']}, {existing['url']})")
    return 0


def cmd_custom(args: argparse.Namespace) -> int:
    """Initialize a bring-your-own-paper audit bundle (public OA/rightsholder-licensed or --local-only private)."""
    pmcid = str(args.pmcid or "").strip().upper()
    if pmcid and not pmcid.startswith("PMC"):
        pmcid = f"PMC{pmcid}"
    doi = str(args.doi or "").strip()
    pdf_url = str(args.pdf_url or "").strip()
    xml_url = str(args.xml_url or "").strip()
    file_arg = str(args.file or "").strip()

    if not any([pmcid, doi, pdf_url, xml_url, file_arg]):
        print("Provide at least one of --pmcid, --doi, --pdf-url, --xml-url, or --file.")
        return 1

    if not args.local_only and (pmcid or doi):
        norm_d = normalize_doi(doi) if doi else ""
        done_ids = _completed_ids()
        active_map = _active_checkouts_map()
        login = _gh_login()
        for w in _load_works():
            w_pmc = str(w.get("pmcid") or "").strip().upper()
            w_doi = normalize_doi(str(w.get("doi") or "")) if w.get("doi") else ""
            if (pmcid and w_pmc == pmcid) or (norm_d and w_doi == norm_d):
                cat_wid = w["id"]
                if cat_wid in done_ids:
                    print(f"Paper is already audited as {cat_wid}: {PAGES_BASE_URL}/audits/{cat_wid}/")
                    return 1
                if cat_wid in active_map:
                    existing = active_map[cat_wid]
                    if existing.get("status") == "pr_open" or (
                        not login or existing.get("claimed_by", "").lower() != login.lower()
                    ):
                        print(format_lease_conflict_message(cat_wid, existing))
                        return 1
                break

    tmp_cache = STATE_DIR / "cache" / "_custom_lookup"
    resolved_meta: dict[str, Any] = {}
    if doi and (not args.local_only or not any([pmcid, pdf_url, xml_url, file_arg])):
        resolved = resolve_doi_open_access(doi, tmp_cache)
        doi = resolved.get("doi") or doi
        if not pmcid and resolved.get("pmcid"):
            pmcid = resolved["pmcid"]
        if not pdf_url and resolved.get("oa_pdf_url"):
            pdf_url = resolved["oa_pdf_url"]
        resolved_meta = resolved.get("work_meta") or {}

    title = str(args.title or resolved_meta.get("title") or "").strip()
    if not title:
        if file_arg:
            title = Path(file_arg).stem.replace("_", " ").replace("-", " ").strip()
        elif pmcid:
            title = pmcid
        elif doi:
            title = doi
        else:
            title = "Custom paper audit"

    if args.work_id:
        wid = str(args.work_id).strip().lower()
        if not re.fullmatch(r"[a-z0-9-]+", wid):
            print(f"Invalid --work-id {wid!r}: use lowercase letters, digits, and hyphens only.")
            return 1
    elif pmcid:
        wid = f"byop-{pmcid.lower()}"
    else:
        seed = doi or pdf_url or xml_url or (str(Path(file_arg).name) + "|" + title)
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:18] or "paper"
        h6 = hashlib.sha1(seed.encode("utf-8")).hexdigest()[:6]
        wid = f"byop-{slug}-{h6}"

    cache_dir = STATE_DIR / "cache" / wid
    cache_dir.mkdir(parents=True, exist_ok=True)
    bundle_dir = ROOT / "audits" / wid
    bundle_dir.mkdir(parents=True, exist_ok=True)

    sources: list[dict[str, Any]] = []
    jats_meta: dict[str, Any] = {}
    local_only = bool(args.local_only)

    if pmcid or xml_url:
        fetch_id = pmcid or wid.upper()
        xml_bytes, _, xml_sha, used_url = fetch_jats_xml(fetch_id, cache_dir, url_override=xml_url)
        jats_meta = extract_jats_editorial_metadata(xml_bytes)
        sources.append(
            {
                "id": f"pmc_{fetch_id.lower()}",
                "kind": "jats_xml",
                "pmcid": fetch_id,
                "url": used_url,
                "sha256": xml_sha,
            }
        )
        for nct in jats_meta.get("nct_ids") or []:
            try:
                nct_data = fetch_clinicaltrials_study(nct, cache_dir)
                nct_raw = (json.dumps(nct_data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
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
    elif pdf_url:
        _, _, pdf_sha, used_url = fetch_oa_pdf(pdf_url, cache_dir=cache_dir, source_id=f"pdf_{wid}")
        sources.append(
            {
                "id": f"pdf_{wid}",
                "kind": "oa_pdf",
                "url": used_url,
                "sha256": pdf_sha,
            }
        )

    if file_arg:
        src_path = Path(file_arg).expanduser().resolve()
        if not src_path.is_file():
            print(f"File not found: {src_path}")
            return 1
        ext = src_path.suffix.lower()
        safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", src_path.name)
        raw_bytes = src_path.read_bytes()
        fsha = sha256_bytes(raw_bytes)
        if local_only:
            dest_local = cache_dir / safe_name
            shutil.copy2(src_path, dest_local)
            sources.append(
                {
                    "id": "local_source",
                    "kind": "local_private_file",
                    "local_file": safe_name,
                    "file_format": ext.lstrip(".") or "txt",
                    "sha256": fsha,
                }
            )
        else:
            if ext == ".pdf":
                print(
                    "Raw PDF binaries cannot be committed to the public repository. Pass --local-only for a private local PDF audit, "
                    "host the PDF at a public open-access URL (arXiv, bioRxiv, Zenodo, OSF) and pass --pdf-url, or pass an openly licensed text/XML/Markdown/LaTeX file with --rights-license."
                )
                return 1
            if ext not in ALLOWED_BUNDLE_TEXT_EXTS:
                print(f"Unsupported public bundle file extension {ext!r}. Allowed: {sorted(ALLOWED_BUNDLE_TEXT_EXTS)}")
                return 1
            if len(raw_bytes) > MAX_AUTHORIZED_TEXT_BYTES:
                print(f"File exceeds maximum public bundle size of {MAX_AUTHORIZED_TEXT_BYTES} bytes.")
                return 1
            r_lic = str(args.rights_license or "").strip()
            if r_lic.lower() not in ALLOWED_BUNDLE_LICENSES:
                print(
                    f"Public bundle submission of a local file requires --rights-license in {sorted(ALLOWED_BUNDLE_LICENSES)} "
                    "(or pass --local-only for a private local check)."
                )
                return 1
            r_basis = str(args.rights_basis or "author_own_work").strip()
            r_holder = str(args.rights_holder or "contributor").strip()
            src_dir = bundle_dir / "sources"
            src_dir.mkdir(parents=True, exist_ok=True)
            dest_bundle = src_dir / safe_name
            shutil.copy2(src_path, dest_bundle)
            sources.append(
                {
                    "id": "bundle_source",
                    "kind": "authorized_text",
                    "bundle_file": f"sources/{safe_name}",
                    "sha256": fsha,
                    "rights_basis": r_basis,
                    "rights_license": r_lic,
                    "rights_declaration": f"Submitted under {r_lic} ({r_basis}) by {r_holder}",
                }
            )

    if not sources:
        print(
            "Could not resolve an open-access full text (PMCID or OA PDF URL) for that DOI. "
            "Pass --pdf-url with a public open-access PDF, or pass --file with --local-only for a private local audit."
        )
        return 1

    work_meta = {
        "id": wid,
        "track": str(args.track or "psych-behavior"),
        "stratum": "bring_your_own",
        "title": title,
        "doi": doi,
        "pmcid": pmcid,
        "journal_name": str(args.journal or resolved_meta.get("journal_name") or "Preprint / Author Manuscript"),
        "journal_issn": str(resolved_meta.get("journal_issn") or ""),
        "pub_year": int(args.pub_year) if args.pub_year else resolved_meta.get("pub_year"),
        "subfield": str(resolved_meta.get("subfield") or ""),
        "is_retracted": bool(resolved_meta.get("is_retracted", False)),
        "authors": resolved_meta.get("authors") or [],
        "institutions": resolved_meta.get("institutions") or [],
        "funders": resolved_meta.get("funders") or [],
        "editors": jats_meta.get("editors") or [],
        "review_timeline": jats_meta.get("review_timeline") or {},
        "rights_basis": str(args.rights_basis or ("author_own_work" if file_arg else "open_access")),
        "rights_license": str(args.rights_license or ("private-local-only" if local_only else "open-access")),
        "local_only": local_only,
    }
    (cache_dir / "work_meta.json").write_text(
        json.dumps(work_meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )

    snap = {
        "schema": "academic-audit-snapshot.v1",
        "work_id": wid,
        "stratum": "bring_your_own",
        "local_only": local_only,
        "retrieved_at_utc": _now_utc_iso(),
        "sources": sources,
    }
    (bundle_dir / "source_snapshot.json").write_text(
        json.dumps(snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )

    mode_label = "LOCAL_ONLY (private)" if local_only else "PUBLIC_READY"
    print(f"INITIALIZED {wid} [{mode_label}] ({work_meta['track']}) | sources={len(sources)}")
    print(f"Next step: python tools/desk.py precheck {wid}")
    return 0


def cmd_precheck(args: argparse.Namespace) -> int:
    wid = args.work_id
    cache_dir = STATE_DIR / "cache" / wid
    bundle_dir = ROOT / "audits" / wid
    xml_files = sorted(cache_dir.glob("*_fullText.xml")) if cache_dir.is_dir() else []
    pdf_files = sorted(cache_dir.glob("*.pdf")) if cache_dir.is_dir() else []
    bundle_sources = sorted((bundle_dir / "sources").glob("*")) if (bundle_dir / "sources").is_dir() else []
    local_text_files = [
        p
        for p in (sorted(cache_dir.glob("*")) if cache_dir.is_dir() else [])
        if p.is_file()
        and p.suffix.lower() in ALLOWED_BUNDLE_TEXT_EXTS
        and p.name not in ("work_meta.json", "jats_editorial_meta.json", "precheck_leads.json")
        and not p.name.endswith("_fullText.xml")
    ]
    if not xml_files and not pdf_files and not bundle_sources and not local_text_files:
        work = _work_by_id(wid)
        if work.get("pmcid"):
            _, xml_path, _, _ = fetch_jats_xml(work["pmcid"], cache_dir)
            xml_files = [xml_path]
        elif work.get("oa_pdf_url"):
            mirrors = [work["original_pdf_url"]] if work.get("original_pdf_url") and work["original_pdf_url"] != work["oa_pdf_url"] else []
            _, pdf_path, _, _ = fetch_oa_pdf(work["oa_pdf_url"], cache_dir, source_id=f"pdf_{wid}", mirror_urls=mirrors)
            pdf_files = [pdf_path]
        else:
            print(f"No JATS XML, OA PDF, or authorized text source found for {wid}")
            return 1

    if not xml_files and not pdf_files and (bundle_sources or local_text_files):
        text_file = bundle_sources[0] if bundle_sources else local_text_files[0]
        raw_bytes = text_file.read_bytes()
        if text_file.suffix.lower() == ".xml" and raw_bytes.lstrip().startswith(b"<"):
            root = etree.fromstring(raw_bytes, parser=etree.XMLParser(recover=True))
            full_text = " ".join(" ".join(root.itertext()).replace("\u2212", "-").split())
        else:
            full_text = " ".join(raw_bytes.decode("utf-8", errors="replace").replace("\u2212", "-").split())
        nhst_leads: list[dict[str, Any]] = []
        for m in NHST_T_RE.finditer(full_text):
            df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
            nhst_leads.append({"quote": m.group(0), **verify_nhst("t", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))})
        for m in NHST_F_RE.finditer(full_text):
            df1, df2, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), m.group(5)
            nhst_leads.append({"quote": m.group(0), **verify_nhst("f", stat_v, float(p_str), op, df1=df1, df2=df2, p_decimals=max(2, len(p_str) - 1))})
        for m in NHST_CHI2_RE.finditer(full_text):
            df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
            nhst_leads.append({"quote": m.group(0), **verify_nhst("chi2", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))})
        leads = {
            "work_id": wid,
            "source_kind": "authorized_text" if bundle_sources else "local_private_file",
            "source_file": text_file.name,
            "word_count": len(re.findall(r"[A-Za-z0-9']+", full_text)),
            "nhst_candidates_scanned": len(nhst_leads),
            "nhst_flagged": [x for x in nhst_leads if x["verdict_code"] != "REPRODUCED_CLEAN"],
            "nhst_clean_sample": [x for x in nhst_leads if x["verdict_code"] == "REPRODUCED_CLEAN"][:10],
        }
        cache_dir.mkdir(parents=True, exist_ok=True)
        out_path = cache_dir / "precheck_leads.json"
        out_path.write_text(json.dumps(leads, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(
            f"Precheck {wid} ({leads['source_kind']}): words={leads['word_count']}, "
            f"nhst_scanned={len(nhst_leads)}, nhst_flagged={len(leads['nhst_flagged'])}"
        )
        print(f"Saved leads to {out_path}")
        return 0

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
        star_footnote_disclosure_lines: list[dict[str, Any]] = []
        for idx, ptxt in enumerate(pages[:3], start=1):
            for s in re.split(r"(?<=[.!?])\s+", ptxt):
                sc = s.strip()
                if not sc:
                    continue
                if sc.startswith(("*", "\u2020")) or PDF_DISCLOSURE_RE.search(sc):
                    star_footnote_disclosure_lines.append({"page": idx, "excerpt": sc[:300]})
                    if len(star_footnote_disclosure_lines) >= 12:
                        break
            if len(star_footnote_disclosure_lines) >= 12:
                break
        pdf_num_tokens: list[str] = []
        for m_ms in MEAN_SD_PM_RE.finditer(full_text):
            for tok in (m_ms.group(1), m_ms.group(2)):
                if "." in tok and len(tok.split(".", 1)[1]) >= 2:
                    pdf_num_tokens.append(tok)
        pdf_td_leads: list[dict[str, Any]] = []
        if len(pdf_num_tokens) >= 40:
            try:
                td_res = verify_synthetic_data_forensics(mode="terminal_digit_anomaly", values=pdf_num_tokens, min_decimals=2)
                if td_res["verdict_code"] != "REPRODUCED_CLEAN":
                    pdf_td_leads.append(td_res)
            except Exception:
                pass
        pdf_frag_leads = extract_evidential_fragility_leads("\n".join(pages))
        leads = {
            "work_id": wid,
            "source_kind": "oa_pdf",
            "pdf_file": pdf_files[0].name,
            "page_count": len(pages),
            "word_count": len(words),
            "quoted_spans_detected": len(quoted_spans),
            "star_footnote_disclosure_lines": star_footnote_disclosure_lines,
            "unquoted_analytical_candidates": candidates,
            "fabrication_leads": {
                "summary_decimal_tokens_count": len(pdf_num_tokens),
                "terminal_digit_leads": pdf_td_leads,
                "total_flagged": len(pdf_td_leads),
            },
            "fragility_leads": pdf_frag_leads,
        }
        out_path = cache_dir / "precheck_leads.json"
        out_path.write_text(json.dumps(leads, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(
            f"Precheck {wid} (oa_pdf): pages={len(pages)}, words={len(words)}, "
            f"quoted_spans={len(quoted_spans)}, disclosure_lines={len(star_footnote_disclosure_lines)}, "
            f"unquoted_candidates={len(candidates)}"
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

    low_text = full_text.lower()
    spinbot_tells_found = [phrase for phrase in SPINBOT_TELLS if phrase in low_text]
    funding_groups = [
        " ".join(" ".join(fg.itertext()).split())
        for fg in root.xpath(".//funding-group")
        if "".join(fg.itertext()).strip()
    ]
    coi_snippets = [
        s.strip()[:300]
        for s in re.split(r"(?<=[.!?])\s+", full_text)
        if COI_SNIPPET_RE.search(s)
    ][:5]

    fab_leads = extract_jats_table_forensic_leads(raw)
    frag_leads = extract_evidential_fragility_leads(raw)

    # Adversarial concealment local precheck leads (correlation-matrix PSD, table skeletons, refs, NCT timelines)
    corr_mats = extract_jats_correlation_matrices(raw)
    corr_flagged: list[dict[str, Any]] = []
    for cm in corr_mats:
        try:
            psd_res = verify_correlation_matrix_psd(cm["corr_matrix"], decimals=cm["decimals"], labels=cm["variables"])
            if psd_res["verdict_code"] != "REPRODUCED_CLEAN":
                corr_flagged.append({"table_id": cm["table_id"], "label": cm["label"], **psd_res})
        except Exception:
            continue
    ref_dois = extract_jats_reference_dois(raw)
    table_skels = extract_jats_table_skeletons(raw)
    retro_reg_flags: list[dict[str, Any]] = []
    for nct_id in (jats_meta.get("nct_ids") or [])[:3]:
        try:
            ct_json = fetch_clinicaltrials_study(nct_id, cache_dir)
            tl = analyze_registry_timeline(ct_json, paper_received_date=str(jats_meta.get("received_date") or ""))
            if tl.get("retrospective_registration_gt90d") or tl.get("post_completion_update_gt30d"):
                retro_reg_flags.append({"nct_id": nct_id, **tl})
        except Exception:
            continue
    supp_count = 0
    fig_blob_count = 0
    pmcid_match = re.match(r"^(PMC\d+)_fullText\.xml$", xml_files[0].name, re.IGNORECASE)
    if pmcid_match:
        try:
            mm = fetch_pmc_media_manifest(pmcid_match.group(1), cache_dir)
            supp_count = len(mm.get("supplements") or [])
            fig_blob_count = len(mm.get("figures") or [])
        except Exception:
            pass
    concealment_leads = {
        "correlation_matrices_scanned": len(corr_mats),
        "correlation_matrices_flagged": corr_flagged,
        "reference_dois_extracted": len(ref_dois),
        "table_skeletons_extracted": len(table_skels),
        "retrospective_registration_flagged": retro_reg_flags,
        "supplement_files_found": supp_count,
        "figure_blobs_found": fig_blob_count,
    }

    leads = {
        "work_id": wid,
        "editorial_metadata": jats_meta,
        "spinbot_tells_found": spinbot_tells_found,
        "funding_groups": funding_groups,
        "coi_snippets": coi_snippets,
        "nhst_candidates_scanned": len(nhst_leads),
        "nhst_flagged": [x for x in nhst_leads if x["verdict_code"] != "REPRODUCED_CLEAN"],
        "nhst_clean_sample": [x for x in nhst_leads if x["verdict_code"] == "REPRODUCED_CLEAN"][:10],
        "fabrication_leads": fab_leads,
        "fragility_leads": frag_leads,
        "concealment_leads": concealment_leads,
    }
    out_path = cache_dir / "precheck_leads.json"
    out_path.write_text(json.dumps(leads, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(
        f"Precheck {wid}: tables={jats_meta['table_count']}, figures={jats_meta['figure_count']}, "
        f"editors={len(jats_meta['editors'])}, ncts={len(jats_meta['nct_ids'])}, "
        f"spinbot_tells={len(spinbot_tells_found)}, funding_groups={len(funding_groups)}, "
        f"nhst_scanned={len(nhst_leads)}, nhst_flagged={len(leads['nhst_flagged'])}, "
        f"fab_flagged={fab_leads['total_flagged']}, frag_flagged={frag_leads['total_flagged']}, "
        f"corr_non_psd={len(corr_flagged)}, supplements={supp_count}"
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
    snap_path = bdir / "source_snapshot.json"
    snap = json.loads(snap_path.read_text(encoding="utf-8")) if snap_path.is_file() else {}
    payload_sha, entries = compute_bundle_payload_sha256(bdir)
    files_map = {rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size} for rel, sha in entries.items()}
    contrib_gh = str(getattr(args, "contributor", "") or os.environ.get("ACADEMIC_AUDIT_CONTRIBUTOR") or "").strip()
    if not contrib_gh:
        contrib_gh = _gh_login()
    contrib_x = _sanitize_x_handle(getattr(args, "x_handle", "") or os.environ.get("ACADEMIC_AUDIT_X", ""))
    work_meta = proof.get("work_meta") or {}
    stratum = str(work_meta.get("stratum") or snap.get("stratum") or "stratified_random")
    existing_mf: dict[str, Any] = {}
    existing_mf_path = bdir / "manifest.json"
    if existing_mf_path.is_file():
        try:
            existing_mf = json.loads(existing_mf_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            existing_mf = {}
    plain_summary = resolve_plain_summary(proof, existing_mf)
    mf = {
        "schema": "academic-audit-manifest.v1",
        "work_id": args.work_id,
        "track": proof.get("track"),
        "stratum": stratum,
        "overall_verdict": proof.get("overall_verdict"),
        "verdict_codes": sorted({str(c.get("claimed_verdict") or "") for c in (proof.get("checks") or []) if c.get("claimed_verdict")}),
        "plain_summary": plain_summary,
        "contributor_model": args.model or "",
        "contributor_github": contrib_gh,
        "contributor_x": contrib_x,
        "published_at_utc": _now_utc_iso(),
        "payload_sha256": payload_sha,
        "work_meta": work_meta,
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


def _resolve_push_remote_and_head(branch: str, login: str) -> tuple[str, str]:
    owner = UPSTREAM_REPO.split("/")[0]
    if login and login.lower() != owner.lower():
        if _remote_points_to_upstream("origin"):
            has_fork = _run(["git", "remote", "get-url", "fork"], check=False).returncode == 0
            if not has_fork:
                _gh(["repo", "fork", UPSTREAM_REPO, "--remote", "--remote-name", "fork"], check=True)
            return "fork", f"{login}:{branch}"
        return "origin", f"{login}:{branch}"
    return "origin", branch


def cmd_submit(args: argparse.Namespace) -> int:
    wid = args.work_id
    snap_path = ROOT / "audits" / wid / "source_snapshot.json"
    if not args.rebuttal and snap_path.is_file():
        snap = json.loads(snap_path.read_text(encoding="utf-8"))
        if snap.get("local_only") is True or any(
            str(s.get("kind") or "").lower() == "local_private_file" for s in (snap.get("sources") or [])
        ):
            print("Refusing public submit: bundle was created with --local-only for private local inspection.")
            return 1

    rc = cmd_check(args)
    if rc != 0:
        return rc
    branch = f"rebuttal/{wid}-{args.rebuttal}" if args.rebuttal else f"audit/{wid}"
    login = _gh_login()
    owner = UPSTREAM_REPO.split("/")[0]
    is_owner = bool(login) and login.lower() == owner.lower()

    tmp_stage = Path(tempfile.mkdtemp(prefix="aca-submit-"))
    try:
        src_audit = ROOT / "audits" / wid
        src_html = ROOT / "docs" / "audits" / wid / "index.html"
        shutil.copytree(src_audit, tmp_stage / "audit_dir")
        if src_html.is_file():
            shutil.copy2(src_html, tmp_stage / "index.html")
        fetch_res = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
        base_ref = "FETCH_HEAD" if fetch_res.returncode == 0 else "main"
        _run(["git", "checkout", "-B", branch, base_ref])
        if src_audit.exists():
            shutil.rmtree(src_audit)
        shutil.copytree(tmp_stage / "audit_dir", src_audit)
        if (tmp_stage / "index.html").is_file():
            src_html.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(tmp_stage / "index.html", src_html)
    finally:
        shutil.rmtree(tmp_stage, ignore_errors=True)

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
            f"- Contributor / Model: `{mf.get('contributor_github') or login or 'community'}` / `{mf.get('contributor_model') or 'agent'}`",
            f"- Bundle Payload SHA-256: `{mf.get('payload_sha256', '')}`",
            "- Licenses: `CC0-1.0` (audit record/diagrams), `Apache-2.0` (verification code)",
        ])

    diff = _run(["git", "diff", "--cached", "--name-only"]).stdout.strip()
    if not diff:
        print(f"Nothing staged for {wid}")
        return 1
    _run(["git", "commit", "-m", msg])
    push_remote, head_arg = _resolve_push_remote_and_head(branch, login)
    _run(["git", "push", "-u", push_remote, branch, "--force-with-lease"])

    pr_res = _gh([
        "pr", "create", "--repo", UPSTREAM_REPO,
        "--base", "main", "--head", head_arg,
        "--title", pr_title, "--body", pr_body,
    ])
    if pr_res.returncode != 0:
        view = _gh(["pr", "view", head_arg, "--repo", UPSTREAM_REPO, "--json", "url,number"], check=True)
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
                        for _ in range(6):
                            time.sleep(5)
                            st2 = _gh(["pr", "view", pr_num, "--repo", UPSTREAM_REPO, "--json", "state"])
                            if st2.returncode == 0 and json.loads(st2.stdout).get("state") == "MERGED":
                                merged = True
                                break
                        if merged:
                            break
                        if is_owner:
                            mres = _gh(["pr", "merge", pr_num, "--repo", UPSTREAM_REPO, "--squash", "--delete-branch"])
                            if mres.returncode == 0:
                                merged = True
                                break
            time.sleep(8)

    _run(["git", "checkout", "main"], check=False)
    fetch_after = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    if fetch_after.returncode == 0 and not _run(["git", "status", "--porcelain"], check=False).stdout.strip():
        _run(["git", "reset", "--hard", "FETCH_HEAD"], check=False)

    if merged:
        time.sleep(6)
        fetch_final = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
        if fetch_final.returncode == 0 and not _run(["git", "status", "--porcelain"], check=False).stdout.strip():
            _run(["git", "reset", "--hard", "FETCH_HEAD"], check=False)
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


def _extract_basic_jats_meta(xml_bytes: bytes) -> dict[str, Any]:
    meta: dict[str, Any] = {"title": "", "journal_name": "", "pub_year": None, "doi": ""}
    try:
        parser = etree.XMLParser(recover=True)
        root = etree.fromstring(xml_bytes, parser=parser)
    except Exception:
        return meta
    title_nodes = root.xpath(".//article-meta//title-group/article-title")
    if title_nodes:
        meta["title"] = " ".join(" ".join(title_nodes[0].itertext()).split())[:380]
    j_nodes = root.xpath(".//journal-meta//journal-title")
    if j_nodes:
        meta["journal_name"] = " ".join(" ".join(j_nodes[0].itertext()).split())[:190]
    for node in root.xpath(".//article-meta/article-id[@pub-id-type='doi']"):
        txt = "".join(node.itertext()).strip()
        if txt:
            meta["doi"] = txt
            break
    for node in root.xpath(".//article-meta/pub-date/year"):
        txt = "".join(node.itertext()).strip()
        if txt.isdigit():
            yr = int(txt)
            if 1800 <= yr <= 2100:
                meta["pub_year"] = yr
                break
    return meta


def _split_tokens(values: list[str] | None) -> list[str]:
    out: list[str] = []
    for v in values or []:
        for tok in re.split(r"[\s,;]+", str(v or "").strip()):
            tok = tok.strip()
            if tok and tok not in out:
                out.append(tok)
    return out


def cmd_enqueue(args: argparse.Namespace) -> int:
    """Resolve and append open-access candidate papers to catalog/works.json with stratum='community_added'."""
    tracks_path = ROOT / "catalog" / "tracks.json"
    tracks_data = json.loads(tracks_path.read_text(encoding="utf-8")) if tracks_path.is_file() else {"tracks": []}
    valid_tracks = {str(t.get("id") or "") for t in (tracks_data.get("tracks") or []) if t.get("id")}
    track = str(args.track or "psych-behavior").strip()
    if valid_tracks and track not in valid_tracks:
        print(f"Invalid --track {track!r}. Choose one of: {', '.join(sorted(valid_tracks))}")
        return 1

    pmcids = _split_tokens(args.pmcid)
    dois = _split_tokens(args.doi)
    pdf_url = str(args.pdf_url or "").strip()
    query = str(args.query or "").strip()
    if not any([pmcids, dois, pdf_url, query]):
        print("Provide at least one of --pmcid, --doi, --pdf-url, or --query.")
        return 1

    works_path = ROOT / "catalog" / "works.json"
    old_data = json.loads(works_path.read_text(encoding="utf-8")) if works_path.is_file() else {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": _now_utc_iso(),
        "works": [],
    }
    existing_works = list(old_data.get("works") or [])
    existing_ids = {str(w.get("id") or "") for w in existing_works}
    existing_pmcids = {str(w.get("pmcid") or "").strip().upper() for w in existing_works if w.get("pmcid")}
    existing_dois = {normalize_doi(str(w.get("doi") or "")) for w in existing_works if w.get("doi")}
    done_ids = _completed_ids()

    prefix = "lawr" if track == "law-reviews" else track.split("-")[0][:4]
    cache_dir = STATE_DIR / "cache" / "_enqueue"
    cache_dir.mkdir(parents=True, exist_ok=True)
    added: list[dict[str, Any]] = []
    limit = min(max(1, int(args.limit or 5)), 15)

    def _register_entry(entry: dict[str, Any]) -> bool:
        wid = str(entry.get("id") or "")
        pmc = str(entry.get("pmcid") or "").strip().upper()
        ndoi = normalize_doi(str(entry.get("doi") or ""))
        if wid in existing_ids or wid in done_ids:
            print(f"SKIP duplicate id: {wid}")
            return False
        if pmc and pmc in existing_pmcids:
            print(f"SKIP duplicate pmcid: {pmc}")
            return False
        if ndoi and ndoi in existing_dois:
            print(f"SKIP duplicate doi: {ndoi}")
            return False
        existing_ids.add(wid)
        if pmc:
            existing_pmcids.add(pmc)
        if ndoi:
            existing_dois.add(ndoi)
        added.append(entry)
        return True

    def _build_from_pmcid(raw_pmc: str, fallback_meta: dict[str, Any] | None = None) -> dict[str, Any] | None:
        pmc = raw_pmc.strip().upper()
        if not pmc.startswith("PMC"):
            pmc = f"PMC{pmc}"
        if pmc in existing_pmcids:
            print(f"SKIP already in catalog: {pmc}")
            return None
        try:
            xml_bytes, _, _, _ = fetch_jats_xml(pmc, cache_dir)
        except Exception as exc:
            print(f"SKIP {pmc}: failed to fetch canonical JATS XML ({exc})")
            return None
        jmeta = _extract_basic_jats_meta(xml_bytes)
        fb = fallback_meta or {}
        doi_val = str(fb.get("doi") or jmeta.get("doi") or "").strip()
        oa_meta: dict[str, Any] = {}
        if doi_val and not fb.get("authors"):
            try:
                oa_meta = resolve_doi_open_access(doi_val, cache_dir).get("work_meta") or {}
            except Exception:
                oa_meta = {}
        title_val = str(args.title or fb.get("title") or oa_meta.get("title") or jmeta.get("title") or pmc).strip()[:380]
        journal_val = str(args.journal or fb.get("journal_name") or oa_meta.get("journal_name") or jmeta.get("journal_name") or "").strip()[:190]
        pub_year = int(args.pub_year) if args.pub_year else (fb.get("pub_year") or oa_meta.get("pub_year") or jmeta.get("pub_year"))
        entry: dict[str, Any] = {
            "id": f"{prefix}-{pmc.lower()}",
            "track": track,
            "stratum": "community_added",
            "score": 85,
            "pmcid": pmc,
            "doi": doi_val,
            "openalex_id": str(fb.get("openalex_id") or oa_meta.get("openalex_id") or ""),
            "title": title_val,
            "pub_year": pub_year,
            "journal_name": journal_val,
            "journal_issn": str(fb.get("journal_issn") or oa_meta.get("journal_issn") or ""),
            "subfield": str(fb.get("subfield") or oa_meta.get("subfield") or ""),
            "is_retracted": bool(fb.get("is_retracted") or oa_meta.get("is_retracted", False)),
            "authors": fb.get("authors") or oa_meta.get("authors") or [],
            "institutions": fb.get("institutions") or oa_meta.get("institutions") or [],
            "funders": fb.get("funders") or oa_meta.get("funders") or [],
        }
        return entry

    for raw_pmc in pmcids:
        entry = _build_from_pmcid(raw_pmc)
        if entry:
            _register_entry(entry)

    for raw_doi in dois:
        resolved = resolve_doi_open_access(raw_doi, cache_dir)
        wmeta = resolved.get("work_meta") or {}
        if resolved.get("pmcid"):
            entry = _build_from_pmcid(str(resolved["pmcid"]), fallback_meta=wmeta)
            if entry:
                _register_entry(entry)
            continue
        cand_pdf = str(resolved.get("oa_pdf_url") or "").strip()
        if cand_pdf and is_public_https_url(cand_pdf):
            title_val = str(args.title or wmeta.get("title") or raw_doi).strip()[:380]
            slug = re.sub(r"[^a-z0-9]+", "-", title_val.lower()).strip("-")[:18] or "paper"
            h6 = hashlib.sha1(f"{raw_doi}|{cand_pdf}".encode("utf-8")).hexdigest()[:6]
            wid = f"{prefix}-{slug}-{h6}"
            try:
                pdf_bytes, _, pdf_sha, used_url = fetch_oa_pdf(cand_pdf, cache_dir=cache_dir, source_id=f"pdf_{wid}")
                pages = extract_pdf_pages_text(pdf_bytes)
                if not pages or not any(p.strip() for p in pages):
                    raise RuntimeError("PDF contained zero extractable text pages")
            except Exception as exc:
                print(f"SKIP DOI {raw_doi}: open-access PDF verification failed ({exc})")
                continue
            entry = {
                "id": wid,
                "track": track,
                "stratum": "community_added",
                "score": 85,
                "pmcid": "",
                "doi": str(resolved.get("doi") or raw_doi),
                "openalex_id": str(wmeta.get("openalex_id") or ""),
                "title": title_val,
                "pub_year": int(args.pub_year) if args.pub_year else wmeta.get("pub_year"),
                "journal_name": str(args.journal or wmeta.get("journal_name") or "").strip()[:190],
                "journal_issn": str(wmeta.get("journal_issn") or ""),
                "subfield": str(wmeta.get("subfield") or ""),
                "is_retracted": bool(wmeta.get("is_retracted", False)),
                "oa_pdf_url": used_url,
                "oa_pdf_sha256": pdf_sha,
                "authors": wmeta.get("authors") or [],
                "institutions": wmeta.get("institutions") or [],
                "funders": wmeta.get("funders") or [],
            }
            _register_entry(entry)
        else:
            print(f"SKIP DOI {raw_doi}: no public Europe PMC PMCID or HTTPS open-access PDF found.")

    if pdf_url:
        if not is_public_https_url(pdf_url):
            print(f"Invalid --pdf-url {pdf_url!r}: must be a public https:// URL.")
            return 1
        title_seed = str(args.title or Path(urllib.parse.urlparse(pdf_url).path).stem or "paper").strip()
        slug = re.sub(r"[^a-z0-9]+", "-", title_seed.lower()).strip("-")[:18] or "paper"
        h6 = hashlib.sha1(pdf_url.encode("utf-8")).hexdigest()[:6]
        wid = f"{prefix}-{slug}-{h6}"
        try:
            pdf_bytes, _, pdf_sha, used_url = fetch_oa_pdf(pdf_url, cache_dir=cache_dir, source_id=f"pdf_{wid}")
            pages = extract_pdf_pages_text(pdf_bytes)
            if not pages or not any(p.strip() for p in pages):
                print("PDF contained zero extractable text pages.")
                return 1
        except Exception as exc:
            print(f"Failed to fetch --pdf-url: {exc}")
            return 1
        title_val = str(args.title or (pages[0].strip()[:120] if pages and pages[0].strip() else title_seed)).strip()[:380]
        entry = {
            "id": wid,
            "track": track,
            "stratum": "community_added",
            "score": 85,
            "pmcid": "",
            "doi": "",
            "title": title_val,
            "pub_year": int(args.pub_year) if args.pub_year else None,
            "journal_name": str(args.journal or "").strip()[:190],
            "oa_pdf_url": used_url,
            "oa_pdf_sha256": pdf_sha,
            "authors": [],
            "institutions": [],
            "funders": [],
        }
        _register_entry(entry)

    if query:
        q_params = urllib.parse.urlencode(
            {
                "query": f"OPEN_ACCESS:y AND IN_EPMC:y AND ({query})",
                "format": "json",
                "resultType": "lite",
                "pageSize": "30",
                "sort": "CITED desc",
            }
        )
        epmc_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{q_params}"
        raw_epmc = _http_get(epmc_url, timeout=25, retries=1)
        results = (json.loads(raw_epmc.decode("utf-8")).get("resultList") or {}).get("result") or []
        q_added = 0
        for rec in results:
            if q_added >= limit:
                break
            cand_pmc = str(rec.get("pmcid") or "").strip().upper()
            if not cand_pmc or cand_pmc in existing_pmcids:
                continue
            py = int(rec["pubYear"]) if str(rec.get("pubYear") or "").isdigit() else None
            if track == "law-reviews" and (py is None or not (1850 <= py <= 2015)):
                continue
            fb = {
                "doi": str(rec.get("doi") or "").strip(),
                "title": " ".join(str(rec.get("title") or "").split()),
                "journal_name": str(rec.get("journalTitle") or "").strip(),
                "pub_year": py,
            }
            entry = _build_from_pmcid(cand_pmc, fallback_meta=fb)
            if entry and _register_entry(entry):
                q_added += 1

    if not added:
        print("No new open-access works were added to catalog/works.json.")
        return 1

    updated_data = {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": _now_utc_iso(),
        "works": existing_works + added,
    }
    ok, errs, _ = verify_queue_additions(ROOT, old_data, updated_data, live_fetch=False)
    if not ok:
        print("Queue validation failed:")
        for e in errs:
            print(f"  - {e}")
        return 1

    works_path.write_text(json.dumps(updated_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"ENQUEUED {len(added)} work(s) into catalog/works.json:")
    for w in added:
        print(f"  - {w['id']} ({w['track']}) | PMCID={w.get('pmcid') or '-'} | {str(w.get('title') or '')[:90]}")
    print("Next: run `python tools/desk.py submit-queue` to open a verified pull request adding these papers to the repo.")
    return 0


def cmd_submit_queue(args: argparse.Namespace) -> int:
    """Submit newly added community_added entries in catalog/works.json as a verified [QUEUE] PR."""
    works_path = ROOT / "catalog" / "works.json"
    if not works_path.is_file():
        print("catalog/works.json not found.")
        return 1
    cur_data = json.loads(works_path.read_text(encoding="utf-8"))
    cur_works = list(cur_data.get("works") or [])

    fetch_res = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    base_ref = "FETCH_HEAD" if fetch_res.returncode == 0 else "HEAD"
    base_raw = _run(["git", "show", f"{base_ref}:catalog/works.json"]).stdout
    base_data = json.loads(base_raw)
    base_works = list(base_data.get("works") or [])
    base_ids = {str(w.get("id") or "") for w in base_works}

    added = [w for w in cur_works if str(w.get("id") or "") not in base_ids]
    if not added:
        print("No new community_added works in catalog/works.json to submit. Run 'python tools/desk.py enqueue ...' first.")
        return 1

    merged_data = {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": _now_utc_iso(),
        "works": base_works + added,
    }
    ok, errs, _ = verify_queue_additions(ROOT, base_data, merged_data, live_fetch=True)
    if not ok:
        print("REJECTED QUEUE ADDITION (local live verification):")
        for err in errs:
            print(f"  - {err}")
        return 1

    first_id = re.sub(r"[^a-z0-9-]+", "-", str(added[0].get("id") or "paper").lower()).strip("-")[:32]
    branch = f"queue/add-{first_id}-{len(added)}"
    login = _gh_login()
    owner = UPSTREAM_REPO.split("/")[0]
    is_owner = bool(login) and login.lower() == owner.lower()

    _run(["git", "checkout", "-B", branch, base_ref])
    works_path.write_text(json.dumps(merged_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    _run(["git", "add", "catalog/works.json"])
    diff = _run(["git", "diff", "--cached", "--name-only"]).stdout.strip()
    if not diff:
        print("Nothing staged for catalog/works.json.")
        return 1

    msg = f"Add {len(added)} open-access paper(s) to queue"
    _run(["git", "commit", "-m", msg])
    push_remote, head_arg = _resolve_push_remote_and_head(branch, login)
    _run(["git", "push", "-u", push_remote, branch, "--force-with-lease"])

    pr_title = f"[QUEUE] Add {len(added)} open-access paper(s) to queue"
    body_lines = [
        f"Adds {len(added)} verified open-access candidate paper(s) (`stratum: community_added`) to `catalog/works.json`.",
        "",
    ]
    for w in added:
        body_lines.append(
            f"- `{w['id']}` (`{w.get('track', '')}`): {str(w.get('title') or '')[:120]} "
            f"(PMCID: `{w.get('pmcid') or '-'}`, DOI: `{w.get('doi') or '-'}`)"
        )
    pr_res = _gh([
        "pr", "create", "--repo", UPSTREAM_REPO,
        "--base", "main", "--head", head_arg,
        "--title", pr_title, "--body", "\n".join(body_lines),
    ])
    if pr_res.returncode != 0:
        view = _gh(["pr", "view", head_arg, "--repo", UPSTREAM_REPO, "--json", "url,number"], check=True)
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
                        for _ in range(6):
                            time.sleep(5)
                            st2 = _gh(["pr", "view", pr_num, "--repo", UPSTREAM_REPO, "--json", "state"])
                            if st2.returncode == 0 and json.loads(st2.stdout).get("state") == "MERGED":
                                merged = True
                                break
                        if merged:
                            break
                        if is_owner:
                            mres = _gh(["pr", "merge", pr_num, "--repo", UPSTREAM_REPO, "--squash", "--delete-branch"])
                            if mres.returncode == 0:
                                merged = True
                                break
            time.sleep(8)

    _run(["git", "checkout", "main"], check=False)
    fetch_after = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    if fetch_after.returncode == 0 and not _run(["git", "status", "--porcelain"], check=False).stdout.strip():
        _run(["git", "reset", "--hard", "FETCH_HEAD"], check=False)

    print(json.dumps({"added_ids": [w["id"] for w in added], "pr_url": pr_url, "merged": merged}, indent=2))
    return 0


def cmd_release(args: argparse.Namespace) -> int:
    wid = args.work_id
    closed = _close_claim_issues(wid, f"Released lease: `{args.reason}`")
    if closed:
        print(f"Closed {closed} claim issue(s) for {wid} ({args.reason})")
        return 0
    print(f"No closable open remote claim issue found for {wid} (reason={args.reason}).")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Crowdsourced desk CLI for academic-audit.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_setup = sub.add_parser("setup")
    p_setup.add_argument("--local-only", action="store_true")
    p_setup.set_defaults(func=cmd_setup)

    sub.add_parser("sync").set_defaults(func=cmd_sync)

    p_auth = sub.add_parser("authors")
    p_auth.add_argument("--affiliation", default="")
    p_auth.add_argument("--role", default="")
    p_auth.set_defaults(func=cmd_authors)

    p_list = sub.add_parser("list")
    p_list.add_argument("--track", default="")
    p_list.add_argument("--exclude-track", default="")
    p_list.add_argument("--affiliation", default="")
    p_list.add_argument("--role", default="")
    p_list.add_argument("--full-text-only", action="store_true")
    p_list.add_argument("--only-associated", action="store_true")
    p_list.add_argument("--top", type=int, default=12)
    p_list.add_argument("--local-only", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_rank = sub.add_parser("rank")
    p_rank.add_argument("--work-id", default="")
    p_rank.add_argument("--track", default="")
    p_rank.add_argument("--exclude-track", default="")
    p_rank.add_argument("--affiliation", default="")
    p_rank.add_argument("--role", default="")
    p_rank.add_argument("--only-associated", action="store_true")
    p_rank.add_argument("--priors", action="store_true")
    p_rank.add_argument("--top", type=int, default=20)
    p_rank.add_argument("--json", action="store_true")
    p_rank.add_argument("--local-only", action="store_true")
    p_rank.set_defaults(func=cmd_rank)

    p_next = sub.add_parser("next")
    p_next.add_argument("--track", default="")
    p_next.add_argument("--exclude-track", default="")
    p_next.add_argument("--affiliation", default="")
    p_next.add_argument("--role", default="")
    p_next.add_argument("--work-id", default="")
    p_next.add_argument("--model", default="local-agent")
    p_next.add_argument("--local-only", action="store_true")
    p_next.add_argument("--strategy", default="weighted", choices=["weighted", "priority", "random", "deterministic"])
    p_next.add_argument("--deterministic", action="store_true")
    p_next.add_argument("--random", action="store_true")
    p_next.set_defaults(func=cmd_next)

    p_co = sub.add_parser("checkout")
    p_co.add_argument("pos_work_id", metavar="work_id")
    p_co.add_argument("--model", default="local-agent")
    p_co.add_argument("--local-only", action="store_true")
    p_co.set_defaults(func=cmd_checkout)

    p_cl = sub.add_parser("claims")
    p_cl.add_argument("--json", action="store_true")
    p_cl.set_defaults(func=cmd_claims)

    p_rn = sub.add_parser("renew")
    p_rn.add_argument("work_id")
    p_rn.set_defaults(func=cmd_renew)

    p_cus = sub.add_parser("custom")
    p_cus.add_argument("--pmcid", default="")
    p_cus.add_argument("--doi", default="")
    p_cus.add_argument("--pdf-url", default="")
    p_cus.add_argument("--xml-url", default="")
    p_cus.add_argument("--file", default="")
    p_cus.add_argument("--title", default="")
    p_cus.add_argument("--journal", default="")
    p_cus.add_argument("--pub-year", type=int, default=0)
    p_cus.add_argument("--track", default="psych-behavior")
    p_cus.add_argument("--work-id", default="")
    p_cus.add_argument(
        "--rights-basis",
        default="",
        choices=["", "open_access", "author_own_work", "open_license", "public_domain", "explicit_permission"],
    )
    p_cus.add_argument("--rights-license", default="")
    p_cus.add_argument("--rights-holder", default="")
    p_cus.add_argument("--model", default="local-agent")
    p_cus.add_argument("--local-only", action="store_true")
    p_cus.set_defaults(func=cmd_custom)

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
    p_ren.add_argument("--contributor", default="")
    p_ren.add_argument("--x-handle", default="")
    p_ren.set_defaults(func=cmd_render)

    p_ts = sub.add_parser("timestamp")
    p_ts.add_argument("work_id")
    p_ts.add_argument("--rebuttal", default="")
    p_ts.set_defaults(func=cmd_timestamp)

    p_mf = sub.add_parser("manifest")
    p_mf.add_argument("work_id")
    p_mf.add_argument("--model", default="")
    p_mf.add_argument("--contributor", default="")
    p_mf.add_argument("--x-handle", default="")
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

    p_enq = sub.add_parser("enqueue")
    p_enq.add_argument("--pmcid", action="append", default=[])
    p_enq.add_argument("--doi", action="append", default=[])
    p_enq.add_argument("--pdf-url", default="")
    p_enq.add_argument("--query", default="")
    p_enq.add_argument("--track", default="psych-behavior")
    p_enq.add_argument("--limit", type=int, default=5)
    p_enq.add_argument("--title", default="")
    p_enq.add_argument("--journal", default="")
    p_enq.add_argument("--pub-year", type=int, default=0)
    p_enq.set_defaults(func=cmd_enqueue)

    p_sq = sub.add_parser("submit-queue")
    p_sq.add_argument("--no-wait", action="store_true")
    p_sq.set_defaults(func=cmd_submit_queue)

    p_rel = sub.add_parser("release")
    p_rel.add_argument("work_id")
    p_rel.add_argument(
        "reason",
        nargs="?",
        default="released_by_user",
        choices=[
            "released_by_user",
            "paywalled_supplement",
            "ambiguous_methods",
            "needs_domain_specialist",
            "out_of_time",
            "submitted",
        ],
    )
    p_rel.set_defaults(func=cmd_release)

    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
