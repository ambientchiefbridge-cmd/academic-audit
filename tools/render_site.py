#!/usr/bin/env python3
"""Rebuild CATALOG.md, multi-level static GitHub Pages (including factual ORCID author and JATS editor tables),
and machine-readable CSV/JSONL datasets with Wilson 95% confidence intervals."""
from __future__ import annotations

import argparse
from collections import defaultdict
import csv
from datetime import datetime, timezone
import html
import json
import math
from pathlib import Path
from statistics import median
import sys
from typing import Any

PAGES_BASE_URL = "https://academicaudit.site"
REPO_URL = "https://github.com/ambientchiefbridge-cmd/academic-audit"
SOCIAL_CARD_VER = "1"
INDEXNOW_KEY = "8f4c2a9e7b1d6c3f5a0e8d2b4c6f9a1e"

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from priority_scorer import score_catalog_works  # noqa: E402
from render_social_cards import render_audit_social_card, render_site_social_cards  # noqa: E402


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    """Exact Wilson score binomial confidence interval for k successes in n trials."""
    if n <= 0:
        return 0.0, 0.0
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)) / denom
    return round(max(0.0, center - half), 4), round(min(1.0, center + half), 4)


def load_published_audits(root: Path) -> list[dict[str, Any]]:
    audits_dir = root / "audits"
    records: list[dict[str, Any]] = []
    if not audits_dir.is_dir():
        return records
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

        rebuttals: list[dict[str, Any]] = []
        reb_dir = d / "rebuttals"
        if reb_dir.is_dir():
            for rd in sorted(reb_dir.iterdir()):
                rj = rd / "rebuttal.json"
                if rd.is_dir() and rj.is_file():
                    try:
                        rebuttals.append(json.loads(rj.read_text(encoding="utf-8")))
                    except (OSError, json.JSONDecodeError):
                        continue

        superseded = any(r.get("claimed_outcome") == "AUDIT_SUPERSEDED_BY_COUNTERPROOF" for r in rebuttals)
        verdict = str(proof.get("overall_verdict") or manifest.get("overall_verdict") or "")
        effective_verdict = "REPRODUCED_CLEAN" if superseded else verdict
        work_meta = proof.get("work_meta") or manifest.get("work_meta") or {}
        codes = sorted({str(c.get("claimed_verdict") or "") for c in (proof.get("checks") or []) if c.get("claimed_verdict")})

        records.append(
            {
                "work_id": d.name,
                "track": str(proof.get("track") or manifest.get("track") or ""),
                "stratum": str(work_meta.get("stratum") or manifest.get("stratum") or "stratified_random"),
                "overall_verdict": verdict,
                "effective_verdict": effective_verdict,
                "superseded_by_rebuttal": superseded,
                "rebuttal_count": len(rebuttals),
                "verdict_codes": codes,
                "published_at_utc": str(manifest.get("published_at_utc") or ""),
                "contributor_github": str(manifest.get("contributor_github") or ""),
                "contributor_x": str(manifest.get("contributor_x") or ""),
                "contributor_model": str(manifest.get("contributor_model") or ""),
                "doi": str(work_meta.get("doi") or ""),
                "pmcid": str(work_meta.get("pmcid") or ""),
                "title": str(work_meta.get("title") or d.name),
                "pub_year": work_meta.get("pub_year"),
                "journal_name": str(work_meta.get("journal_name") or "Unknown journal"),
                "journal_issn": str(work_meta.get("journal_issn") or ""),
                "subfield": str(work_meta.get("subfield") or "Unspecified subfield"),
                "is_retracted": bool(work_meta.get("is_retracted", False)),
                "authors": work_meta.get("authors") or [],
                "institutions": work_meta.get("institutions") or [],
                "editors": work_meta.get("editors") or [],
                "turnaround_days": (work_meta.get("review_timeline") or {}).get("turnaround_days"),
            }
        )
    records.sort(key=lambda r: (r["published_at_utc"], r["work_id"]), reverse=True)
    return records


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def _aggregate_bucket(
    records: list[dict[str, Any]],
    key_fn,
    label_fn,
    extra_fn=None,
) -> list[dict[str, Any]]:
    buckets: dict[str, dict[str, Any]] = {}
    for rec in records:
        entries = key_fn(rec)
        for key, meta in entries:
            if not key:
                continue
            b = buckets.setdefault(
                key,
                {
                    "key": key,
                    "label": label_fn(key, meta),
                    "audited_papers": 0,
                    "confirmed_finding_papers": 0,
                    "clean_reproduced_papers": 0,
                    "retracted_papers": 0,
                    "turnarounds": [],
                    "meta": meta,
                },
            )
            b["audited_papers"] += 1
            if rec["effective_verdict"] == "FINDING_CONFIRMED":
                b["confirmed_finding_papers"] += 1
            elif rec["effective_verdict"] == "REPRODUCED_CLEAN":
                b["clean_reproduced_papers"] += 1
            if rec.get("is_retracted"):
                b["retracted_papers"] += 1
            if isinstance(rec.get("turnaround_days"), (int, float)):
                b["turnarounds"].append(float(rec["turnaround_days"]))

    rows: list[dict[str, Any]] = []
    for b in buckets.values():
        n = b["audited_papers"]
        k = b["confirmed_finding_papers"]
        lo, hi = wilson_ci(k, n)
        row = {
            "key": b["key"],
            "label": b["label"],
            "audited_papers": n,
            "confirmed_finding_papers": k,
            "clean_reproduced_papers": b["clean_reproduced_papers"],
            "retracted_papers": b["retracted_papers"],
            "finding_rate": round(k / n, 4) if n else 0.0,
            "wilson_ci95_low": lo,
            "wilson_ci95_high": hi,
            "median_turnaround_days": round(median(b["turnarounds"]), 1) if b["turnarounds"] else "",
        }
        if extra_fn:
            row.update(extra_fn(b))
        rows.append(row)
    rows.sort(key=lambda r: (-int(r["audited_papers"]), -int(r["confirmed_finding_papers"]), str(r["label"])))
    return rows


def _social_meta_html(
    title: str,
    description: str,
    page_url: str,
    image_url: str,
    image_alt: str,
    og_type: str = "website",
) -> str:
    et = html.escape(title, quote=True)
    ed = html.escape(description, quote=True)
    eu = html.escape(page_url, quote=True)
    ei = html.escape(image_url, quote=True)
    ea = html.escape(image_alt, quote=True)
    eot = html.escape(og_type, quote=True)
    return "\n".join(
        [
            f'<link rel="canonical" href="{eu}">',
            '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">',
            f'<meta name="description" content="{ed}">',
            f'<meta property="og:type" content="{eot}">',
            '<meta property="og:site_name" content="Academic Audit">',
            f'<meta property="og:title" content="{et}">',
            f'<meta property="og:description" content="{ed}">',
            f'<meta property="og:url" content="{eu}">',
            f'<meta property="og:image" content="{ei}">',
            '<meta property="og:image:type" content="image/png">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            f'<meta property="og:image:alt" content="{ea}">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{et}">',
            f'<meta name="twitter:description" content="{ed}">',
            f'<meta name="twitter:image" content="{ei}">',
            f'<meta name="twitter:image:alt" content="{ea}">',
        ]
    )


def _base_html(
    title: str,
    active_nav: str,
    body: str,
    depth: int = 0,
    extra_head: str = "",
    canonical_path: str = "",
) -> str:
    prefix = "../" * depth
    clean_cpath = canonical_path.lstrip("/")
    page_url = f"{PAGES_BASE_URL}/{clean_cpath}" if clean_cpath else f"{PAGES_BASE_URL}/"
    if "twitter:card" not in extra_head:
        default_social = _social_meta_html(
            title=f"{title} | Academic Audit",
            description="Crowdsourced, machine-verified computational forensics across seven open-access research tracks with RFC 3161 timestamps.",
            page_url=page_url,
            image_url=f"{PAGES_BASE_URL}/assets/og-main.png?v={SOCIAL_CARD_VER}",
            image_alt="Academic Audit open computational forensics preview card",
        )
        extra_head = f"{extra_head}\n{default_social}".strip() if extra_head else default_social
    discovery_links = (
        f'<link rel="sitemap" type="application/xml" title="Sitemap" href="{PAGES_BASE_URL}/sitemap.xml">\n'
        f'<link rel="alternate" type="application/atom+xml" title="Academic Audit Feed" href="{PAGES_BASE_URL}/feed.xml">'
    )
    extra_head = f"{extra_head}\n{discovery_links}".strip()
    nav_links = [
        ("index.html", "Overview"),
        ("queue/index.html", "Priority Queue"),
        ("journals/index.html", "Journals"),
        ("subfields/index.html", "Subfields"),
        ("institutions/index.html", "Institutions"),
        ("methods/index.html", "Taxonomy"),
        ("authors/index.html", "Authors (ORCID)"),
        ("editors/index.html", "Editors (JATS)"),
        ("roster/index.html", "Law Review Roster"),
        ("contributors/index.html", "Contributors"),
    ]
    nav_parts = []
    for href, name in nav_links:
        cls = ' class="active"' if name == active_nav else ""
        nav_parts.append(f'<a href="{prefix}{href}"{cls}>{name}</a>')
    nav_parts.append(f'<a href="{REPO_URL}" rel="noopener noreferrer">GitHub</a>')
    nav_html = "".join(nav_parts)
    help_cls = ' class="nav-btn nav-btn-primary active"' if active_nav == "How you can help" else ' class="nav-btn nav-btn-primary"'
    donate_cls = ' class="nav-btn nav-btn-donate active"' if active_nav == "Donate" else ' class="nav-btn nav-btn-donate"'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Academic Audit</title>
{extra_head}
<style>
:root {{
  --ink: #0b192c;
  --navy: #0f2744;
  --blue: #0b4a8f;
  --paper: #f5f4ef;
  --bg: #f5f4ef;
  --surface: #ffffff;
  --surface-alt: #faf9f5;
  --border: #d6d3c9;
  --border-strong: #b8b4a6;
  --text: #16181a;
  --muted: #525860;
  --finding-fg: #b42318;
  --finding-bg: #fef3f2;
  --finding-bd: #fecdca;
  --clean-fg: #067647;
  --clean-bg: #ecfdf3;
  --clean-bd: #abefc6;
  --assoc-fg: #9a3412;
  --assoc-bg: #fff7ed;
  --assoc-bd: #fed7aa;
  --serif: 'Charter', 'Iowan Old Style', 'Palatino Linotype', 'Book Antiqua', Georgia, serif;
  --sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  --mono: ui-monospace, 'Cascadia Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace;
}}
* {{ box-sizing: border-box; }}
body {{ font: 14.5px/1.55 var(--sans); color: var(--text); margin: 0; background: var(--paper); -webkit-font-smoothing: antialiased; }}
header.site-header {{ background: var(--ink); color: #fff; border-bottom: 2px solid #1e3a5f; }}
.header-inner {{ max-width: 1440px; margin: 0 auto; padding: 12px clamp(14px, 2.2vw, 30px); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; }}
.brand {{ color: #fff; text-decoration: none; font: 600 19px/1.2 var(--serif); letter-spacing: 0.01em; }}
.header-actions {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
a.nav-btn {{ display: inline-block; padding: 6px 12px; border-radius: 3px; text-decoration: none; font: 600 12.5px/1.2 var(--sans); }}
a.nav-btn-primary {{ background: #ffffff; color: var(--ink); }}
a.nav-btn-donate {{ background: #1f7a4c; color: #ffffff; border: 1px solid #2b9460; }}
nav.top {{ background: var(--surface-alt); border-bottom: 1px solid var(--border); }}
.nav-inner {{ max-width: 1440px; margin: 0 auto; padding: 8px clamp(14px, 2.2vw, 30px); display: flex; flex-wrap: wrap; gap: 15px; font-size: 13px; }}
nav.top a {{ color: var(--blue); text-decoration: none; font-weight: 500; }}
nav.top a.active {{ color: var(--ink); text-decoration: underline; text-underline-offset: 4px; font-weight: 600; }}
main {{ max-width: 1440px; margin: 0 auto; padding: 20px clamp(14px, 2.2vw, 30px) 34px; }}
h1 {{ font: 700 clamp(24px, 2.4vw, 33px)/1.18 var(--serif); letter-spacing: -0.015em; margin: 0 0 10px; color: var(--ink); }}
h2 {{ font: 700 19px/1.25 var(--serif); margin: 22px 0 10px; border-bottom: 1px solid var(--border); padding-bottom: 5px; color: var(--ink); }}
h3 {{ font: 600 15.5px/1.3 var(--sans); margin: 0 0 8px; color: var(--ink); }}
.hero {{ background: var(--surface); border: 1px solid var(--border); border-top: 4px solid var(--ink); border-radius: 4px; padding: 20px; margin: 0 0 18px; }}
.hero-split {{ display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 0.95fr); gap: 22px; background: var(--surface); border: 1px solid var(--border); border-top: 4px solid var(--ink); border-radius: 4px; padding: clamp(18px, 2.3vw, 26px); margin: 0 0 16px; box-shadow: 0 1px 2px rgba(11, 25, 44, 0.04); }}
.kicker {{ font: 600 11px/1.3 var(--mono); text-transform: uppercase; letter-spacing: 0.09em; color: var(--blue); margin-bottom: 8px; display: block; }}
.hero-lead {{ font-size: 15px; line-height: 1.58; color: #2b3036; margin: 10px 0 14px; max-width: 64ch; }}
.hero-cta-row {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-top: 14px; }}
.terminal-card {{ background: #0d1b2a; color: #e2e8f0; border: 1px solid #1e334d; border-radius: 4px; display: flex; flex-direction: column; justify-content: space-between; overflow: hidden; }}
.terminal-head {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; padding: 8px 12px; background: #08121e; border-bottom: 1px solid #1e334d; font: 11px/1.2 var(--mono); color: #94a3b8; letter-spacing: 0.04em; }}
.terminal-body {{ font: 12px/1.5 var(--mono); padding: 12px 14px; color: #f1f5f9; white-space: pre-wrap; word-break: break-word; margin: 0; }}
.terminal-foot {{ padding: 8px 12px; background: #102133; border-top: 1px solid #1e334d; font-size: 12px; color: #cbd5e1; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; }}
.btn-term {{ background: #f8fafc; color: #0b192c; border: 1px solid #cbd5e1; font: 600 12px/1 var(--sans); padding: 6px 11px; border-radius: 3px; cursor: pointer; }}
.btn-term:hover {{ background: #e2e8f0; }}
.telemetry-strip {{ background: var(--surface); border: 1px solid var(--border); border-radius: 4px; padding: 14px 18px; margin: 0 0 18px; }}
.kpi-band {{ display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 14px; }}
.kpi-cell {{ border-left: 2px solid var(--border); padding-left: 12px; }}
.kpi-cell.is-finding {{ border-left-color: var(--finding-fg); }}
.kpi-cell.is-clean {{ border-left-color: var(--clean-fg); }}
.kpi-cell.is-queue {{ border-left-color: var(--blue); }}
.kpi-cell .val {{ font: 700 24px/1.15 var(--serif); color: var(--ink); font-variant-numeric: tabular-nums; }}
.kpi-cell .lbl {{ font-size: 12px; color: var(--muted); margin-top: 3px; }}
.ratio-bar-wrap {{ margin-top: 12px; padding-top: 10px; border-top: 1px solid #eceae2; display: flex; flex-wrap: wrap; align-items: center; gap: 12px; font-size: 12.5px; color: var(--muted); }}
.ratio-track {{ flex: 0 1 220px; height: 8px; background: #e5e7eb; border-radius: 2px; overflow: hidden; display: flex; min-width: 150px; }}
.ratio-seg-finding {{ background: var(--finding-fg); height: 100%; }}
.ratio-seg-clean {{ background: var(--clean-fg); height: 100%; }}
.dual-ledger {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 20px; align-items: start; margin: 6px 0 24px; }}
.ledger-pane {{ background: var(--surface); border: 1px solid var(--border); border-top: 3px solid var(--ink); border-radius: 4px; overflow: hidden; display: flex; flex-direction: column; }}
.ledger-pane.pane-queue {{ border-top-color: var(--blue); }}
.pane-head {{ padding: 14px 16px 10px; border-bottom: 1px solid var(--border); background: var(--surface-alt); }}
.pane-head-top {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px; }}
.pane-head h2 {{ font: 700 18px/1.25 var(--serif); margin: 0; border: 0; padding: 0; color: var(--ink); }}
.pane-sub {{ font-size: 12.5px; color: var(--muted); margin: 5px 0 0; line-height: 1.45; }}
.pane-filters {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; padding: 9px 14px; background: #fff; border-bottom: 1px solid var(--border); font-size: 12.5px; }}
.pane-filters select, .pane-filters input {{ padding: 4px 7px; border: 1px solid var(--border); border-radius: 3px; font-size: 12.5px; background: var(--surface-alt); }}
.pane-filters input[type="search"] {{ flex: 1 1 130px; min-width: 110px; }}
.pane-count {{ font: 11.5px/1.2 var(--mono); color: var(--muted); margin-left: auto; }}
.pane-scroll {{ max-height: 780px; overflow-y: auto; overflow-x: auto; -webkit-overflow-scrolling: touch; }}
.pane-scroll table {{ margin: 0; border: 0; font-size: 12.8px; font-variant-numeric: tabular-nums; }}
.pane-scroll th {{ position: sticky; top: 0; z-index: 2; background: #f1efe8; font: 600 11px/1.3 var(--mono); text-transform: uppercase; letter-spacing: 0.05em; color: #3f4650; border-top: 0; border-left: 0; border-right: 0; border-bottom: 1px solid var(--border); }}
.pane-scroll td {{ padding: 9px 10px; border-left: 0; border-right: 0; border-bottom: 1px solid #ebe8df; }}
.pane-scroll tbody tr:hover {{ background: #faf9f4; }}
.verdict-pill {{ display: inline-block; font: 600 10.5px/1.2 var(--mono); padding: 2px 6px; border-radius: 3px; border: 1px solid transparent; letter-spacing: 0.02em; }}
.verdict-finding {{ color: var(--finding-fg); background: var(--finding-bg); border-color: var(--finding-bd); }}
.verdict-clean {{ color: var(--clean-fg); background: var(--clean-bg); border-color: var(--clean-bd); }}
.track-tag {{ display: inline-block; font: 11px/1.2 var(--mono); color: var(--muted); background: #f1efe8; padding: 1px 5px; border-radius: 2px; margin-top: 3px; }}
.code-chip {{ display: inline-block; font: 10.8px/1.25 var(--mono); background: #f4f3ee; border: 1px solid #e2dfd5; color: #262b31; padding: 1px 5px; border-radius: 2px; margin: 1px 2px 1px 0; word-break: break-word; }}
.assoc-chip {{ display: inline-block; font: 10.8px/1.3 var(--mono); color: var(--assoc-fg); background: var(--assoc-bg); border: 1px solid var(--assoc-bd); padding: 2px 5px; border-radius: 2px; margin: 1px 0; }}
.assoc-chip a {{ color: var(--assoc-fg); font-weight: 600; }}
.work-title-link {{ color: var(--ink); text-decoration: none; font-weight: 600; line-height: 1.35; display: block; }}
.work-title-link:hover {{ color: var(--blue); text-decoration: underline; }}
.work-meta-line {{ font-size: 12px; color: var(--muted); margin-top: 2px; line-height: 1.35; }}
.prio-num {{ font: 700 15px/1.1 var(--mono); color: var(--ink); }}
.rnk-lbl {{ font: 11px var(--mono); color: var(--muted); }}
.ida-lbl {{ font: 10.5px var(--mono); color: var(--muted); }}
.q-title {{ font-weight: 600; color: var(--ink); margin-top: 2px; line-height: 1.35; }}
.sparkbar {{ display: flex; width: 76px; height: 5px; background: #e6e4dc; border-radius: 2px; overflow: hidden; margin: 4px 0 3px; }}
.sb-i {{ background: var(--ink); height: 100%; }}
.sb-d {{ background: var(--blue); height: 100%; }}
.sb-a {{ background: #d97706; height: 100%; }}
.kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 12px; margin: 14px 0 18px; }}
.kpi {{ border: 1px solid var(--border); background: var(--surface); padding: 12px 14px; border-radius: 4px; }}
.kpi .val {{ font: 700 24px/1.2 var(--serif); color: var(--blue); font-variant-numeric: tabular-nums; }}
.kpi .lbl {{ font-size: 12px; color: var(--muted); margin-top: 4px; }}
.card-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px; margin: 16px 0 22px; }}
.card {{ border: 1px solid var(--border); background: var(--surface); padding: 16px; border-radius: 4px; display: flex; flex-direction: column; justify-content: space-between; }}
.prompt-box {{ font: 12.5px/1.45 var(--mono); background: #f3f6f9; border: 1px solid var(--border); padding: 10px 12px; border-radius: 4px; white-space: pre-wrap; word-break: break-word; margin: 10px 0; color: #111; }}
.btn-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; align-items: center; }}
button.btn, a.btn {{ display: inline-block; font: 600 13px/1.2 var(--sans); padding: 8px 13px; border-radius: 4px; border: 1px solid var(--ink); background: var(--ink); color: #fff; text-decoration: none; cursor: pointer; }}
button.btn-sec, a.btn-sec {{ background: #fff; color: var(--ink); border-color: var(--border-strong); }}
button.btn-sec:hover, a.btn-sec:hover {{ border-color: var(--ink); }}
a.btn-donate {{ background: #1f7a4c; border-color: #1f7a4c; color: #fff; }}
.center-cta-wrap {{ text-align: center; margin: 22px auto 20px; padding: 6px 0; }}
a.cta-mega {{ display: inline-block; background: var(--ink); color: #ffffff; font: 600 15px/1.25 var(--sans); padding: 11px 20px; border-radius: 4px; border: 1px solid var(--ink); text-decoration: none; transition: background 0.15s ease, border-color 0.15s ease; }}
a.cta-mega:hover, a.cta-mega:focus {{ background: var(--blue); border-color: var(--blue); }}
.cta-sub {{ display: block; font-size: 13px; color: var(--muted); margin-top: 8px; }}
.kofi-wrap {{ display: inline-flex; align-items: center; vertical-align: middle; }}
table {{ border-collapse: collapse; width: 100%; font-size: 13px; margin: 10px 0 18px; background: var(--surface); font-variant-numeric: tabular-nums; }}
th, td {{ border: 1px solid var(--border); padding: 7px 9px; text-align: left; vertical-align: top; }}
th {{ background: #f1efe8; }}
code {{ font: 12px var(--mono); background: #f1efe8; padding: 1px 4px; border-radius: 2px; }}
.note {{ background: var(--surface-alt); border-left: 3px solid var(--blue); padding: 11px 14px; font-size: 13px; margin: 12px 0; border-radius: 0 4px 4px 0; }}
.filter-bar {{ display: flex; flex-wrap: wrap; gap: 12px; align-items: center; margin: 12px 0; padding: 10px 12px; background: var(--surface); border: 1px solid var(--border); border-radius: 4px; font-size: 13px; }}
.filter-bar select, .filter-bar input {{ padding: 4px 7px; border: 1px solid var(--border); border-radius: 3px; font-size: 13px; }}
footer {{ max-width: 1440px; margin: 12px auto 0; padding: 14px clamp(14px, 2.2vw, 30px) 28px; border-top: 1px solid var(--border); font-size: 12px; color: var(--muted); }}
footer a {{ color: var(--blue); text-decoration: none; }}
@media (max-width: 1080px) {{
  .hero-split, .dual-ledger {{ grid-template-columns: 1fr; }}
  .kpi-band {{ grid-template-columns: repeat(auto-fit, minmax(155px, 1fr)); }}
}}
@media (max-width: 640px) {{
  .pane-scroll {{ max-height: 560px; }}
  .hero-cta-row a.cta-mega {{ width: 100%; text-align: center; }}
  .pane-filters {{ gap: 6px; }}
}}
</style>
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{prefix}index.html">Academic Audit</a>
    <div class="header-actions">
      <a href="{prefix}help/index.html"{help_cls}>Point your agent</a>
      <a href="{prefix}donate/index.html"{donate_cls}>Donate</a>
    </div>
  </div>
</header>
<nav class="top"><div class="nav-inner">{nav_html}</div></nav>
<main>
{body}
</main>
<footer>
  Academic Audit open archive ({PAGES_BASE_URL}). Data and reports dedicated under CC0-1.0; verification kernel under Apache-2.0.
  All counts are factual deterministic checks with audited denominators and Wilson 95% confidence intervals.
  Open data: <a href="{prefix}data/audits.jsonl">audits.jsonl</a>,
  <a href="{prefix}data/by_journal.csv">by_journal.csv</a>,
  <a href="{prefix}data/by_contributor.csv">by_contributor.csv</a>,
  <a href="{prefix}data/by_model.csv">by_model.csv</a>,
  <a href="{prefix}data/by_author_orcid.csv">by_author_orcid.csv</a>,
  <a href="{prefix}data/by_editor.csv">by_editor.csv</a>,
  <a href="{prefix}data/law_review_authors.csv">law_review_authors.csv</a>,
  <a href="{prefix}data/priority_queue.csv">priority_queue.csv</a>.
  Agent files: <a href="{prefix}join.txt">join.txt</a>, <a href="{prefix}llms.txt">llms.txt</a>.
</footer>
<script>
(function() {{
  document.addEventListener('click', function(ev) {{
    var btn = ev.target.closest('button[data-copy]');
    if (!btn) return;
    var text = btn.getAttribute('data-copy') || '';
    var orig = btn.textContent;
    function done() {{
      btn.textContent = 'Copied to clipboard';
      setTimeout(function() {{ btn.textContent = orig; }}, 1800);
    }}
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).then(done, function() {{ window.prompt('Copy this prompt:', text); }});
    }} else {{
      window.prompt('Copy this prompt:', text);
    }}
  }});
}})();
</script>
</body>
</html>
"""


def _render_rollup_table(rows: list[dict[str, Any]], col1_header: str, id_header: str = "Identifier") -> str:
    if not rows:
        return "<p>No records meet the current display threshold yet. Full factual counts are exported in the companion CSV file.</p>"
    trs = []
    for r in rows:
        rate_pct = f"{100.0 * float(r['finding_rate']):.1f}%"
        ci_str = f"[{100.0 * float(r['wilson_ci95_low']):.1f}%, {100.0 * float(r['wilson_ci95_high']):.1f}%]"
        trs.append(
            f"<tr><td>{html.escape(str(r['label']))}</td><td><code>{html.escape(str(r['key']))}</code></td>"
            f"<td>{r['audited_papers']}</td><td>{r['confirmed_finding_papers']}</td>"
            f"<td>{r['clean_reproduced_papers']}</td><td>{rate_pct}</td><td>{ci_str}</td>"
            f"<td>{html.escape(str(r.get('median_turnaround_days', '')))}</td></tr>"
        )
    return (
        f"<table><thead><tr><th>{html.escape(col1_header)}</th><th>{html.escape(id_header)}</th>"
        f"<th>Audited N</th><th>Findings</th><th>Clean</th><th>Finding rate</th><th>Wilson 95% CI</th>"
        f"<th>Median turnaround (d)</th></tr></thead><tbody>{''.join(trs)}</tbody></table>"
    )


def render_site(root: Path, min_actor_papers: int = 5) -> dict[str, int]:
    records = load_published_audits(root)
    works_path = root / "catalog" / "works.json"
    works = json.loads(works_path.read_text(encoding="utf-8")).get("works", []) if works_path.is_file() else []
    done_ids = {r["work_id"] for r in records}

    docs_dir = root / "docs"
    data_dir = docs_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (docs_dir / ".nojekyll").write_text("", encoding="utf-8", newline="\n")

    for fname in ("join.txt", "llms.txt"):
        src_doc = root / fname
        if src_doc.is_file():
            (docs_dir / fname).write_text(src_doc.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")

    # 1. Paper-level audits.jsonl
    jsonl_lines = [json.dumps(r, ensure_ascii=False) for r in records]
    (data_dir / "audits.jsonl").write_text("\n".join(jsonl_lines) + ("\n" if jsonl_lines else ""), encoding="utf-8", newline="\n")

    # 2. Multi-level factual aggregations
    journal_rows = _aggregate_bucket(
        records,
        key_fn=lambda r: [(r["journal_issn"] or r["journal_name"].lower(), r["journal_name"])],
        label_fn=lambda k, m: str(m),
    )
    subfield_rows = _aggregate_bucket(
        records,
        key_fn=lambda r: [(r["subfield"].lower(), r["subfield"])],
        label_fn=lambda k, m: str(m),
    )
    institution_rows = _aggregate_bucket(
        records,
        key_fn=lambda r: [
            (str(inst.get("ror") or inst.get("name", "").lower()), str(inst.get("name") or ""))
            for inst in (r.get("institutions") or [])
            if inst.get("name")
        ],
        label_fn=lambda k, m: str(m),
    )

    # Taxonomy counts
    tax_counts: dict[str, int] = defaultdict(int)
    for r in records:
        for code in r["verdict_codes"]:
            tax_counts[code] += 1
    taxonomy_rows = [
        {"verdict_code": code, "paper_count": cnt}
        for code, cnt in sorted(tax_counts.items(), key=lambda x: (-x[1], x[0]))
    ]

    # ORCID-disambiguated author rollups
    author_rows_all = _aggregate_bucket(
        records,
        key_fn=lambda r: [
            (str(a["orcid"]).strip(), str(a.get("name") or a["orcid"]))
            for a in (r.get("authors") or [])
            if a.get("orcid")
        ],
        label_fn=lambda k, m: str(m),
        extra_fn=lambda b: {"meets_display_threshold": b["audited_papers"] >= min_actor_papers},
    )
    author_rows_public = [r for r in author_rows_all if r["audited_papers"] >= min_actor_papers]

    # JATS-listed handling editor rollups
    editor_rows_all = _aggregate_bucket(
        records,
        key_fn=lambda r: [
            (
                str(e.get("orcid") or f"{str(e.get('name') or '').strip().lower()}|{r['journal_issn'] or r['journal_name'].lower()}"),
                f"{e.get('name')} ({r['journal_name']})",
            )
            for e in (r.get("editors") or [])
            if e.get("name")
        ],
        label_fn=lambda k, m: str(m),
        extra_fn=lambda b: {"meets_display_threshold": b["audited_papers"] >= min_actor_papers},
    )
    editor_rows_public = [r for r in editor_rows_all if r["audited_papers"] >= min_actor_papers]

    std_fields = [
        "key", "label", "audited_papers", "confirmed_finding_papers", "clean_reproduced_papers",
        "retracted_papers", "finding_rate", "wilson_ci95_low", "wilson_ci95_high", "median_turnaround_days",
    ]
    actor_fields = std_fields + ["meets_display_threshold"]

    _write_csv(data_dir / "by_journal.csv", std_fields, journal_rows)
    _write_csv(data_dir / "by_subfield.csv", std_fields, subfield_rows)
    _write_csv(data_dir / "by_institution.csv", std_fields, institution_rows)
    _write_csv(data_dir / "by_taxonomy.csv", ["verdict_code", "paper_count"], taxonomy_rows)
    _write_csv(data_dir / "by_author_orcid.csv", actor_fields, author_rows_all)
    _write_csv(data_dir / "by_editor.csv", actor_fields, editor_rows_all)

    # Contributor and agent-model rollups
    contrib_buckets: dict[str, dict[str, Any]] = {}
    model_buckets: dict[str, dict[str, Any]] = {}
    for r in records:
        gh_handle = r["contributor_github"] or "project-seed"
        x_handle = r["contributor_x"] or ""
        cb = contrib_buckets.setdefault(
            gh_handle,
            {"contributor_github": gh_handle, "contributor_x": x_handle, "audited_papers": 0, "confirmed_finding_papers": 0, "clean_reproduced_papers": 0},
        )
        if x_handle and not cb["contributor_x"]:
            cb["contributor_x"] = x_handle
        cb["audited_papers"] += 1
        if r["effective_verdict"] == "FINDING_CONFIRMED":
            cb["confirmed_finding_papers"] += 1
        elif r["effective_verdict"] == "REPRODUCED_CLEAN":
            cb["clean_reproduced_papers"] += 1

        mdl = r["contributor_model"] or "unspecified"
        mb = model_buckets.setdefault(
            mdl,
            {"contributor_model": mdl, "audited_papers": 0, "confirmed_finding_papers": 0, "clean_reproduced_papers": 0},
        )
        mb["audited_papers"] += 1
        if r["effective_verdict"] == "FINDING_CONFIRMED":
            mb["confirmed_finding_papers"] += 1
        elif r["effective_verdict"] == "REPRODUCED_CLEAN":
            mb["clean_reproduced_papers"] += 1

    contributor_rows = sorted(
        contrib_buckets.values(),
        key=lambda x: (-x["audited_papers"], -x["clean_reproduced_papers"], x["contributor_github"].lower()),
    )
    model_rows = sorted(
        model_buckets.values(),
        key=lambda x: (-x["audited_papers"], x["contributor_model"].lower()),
    )
    _write_csv(
        data_dir / "by_contributor.csv",
        ["contributor_github", "contributor_x", "audited_papers", "confirmed_finding_papers", "clean_reproduced_papers"],
        contributor_rows,
    )
    _write_csv(
        data_dir / "by_model.csv",
        ["contributor_model", "audited_papers", "confirmed_finding_papers", "clean_reproduced_papers"],
        model_rows,
    )

    # 2b. Historical law review author roster (>10-year cohort, pub_year <= 2015)
    roster_path = root / "catalog" / "law_review_authors.json"
    roster_authors = (
        json.loads(roster_path.read_text(encoding="utf-8")).get("authors", [])
        if roster_path.is_file()
        else []
    )
    lawr_works = [w for w in works if w.get("track") == "law-reviews"]
    audits_by_wid = {r["work_id"]: r for r in records}
    roster_csv_rows: list[dict[str, Any]] = []
    for a in roster_authors:
        aid = str(a.get("author_id") or "")
        aworks = [w for w in lawr_works if str(w.get("roster_author_id") or "") == aid]
        pdf_cnt = sum(1 for w in aworks if w.get("oa_pdf_url"))
        audited_aw = [audits_by_wid[w["id"]] for w in aworks if w["id"] in audits_by_wid]
        find_cnt = sum(1 for r in audited_aw if r["effective_verdict"] == "FINDING_CONFIRMED")
        clean_cnt = sum(1 for r in audited_aw if r["effective_verdict"] == "REPRODUCED_CLEAN")
        roster_csv_rows.append(
            {
                "author_id": aid,
                "name": str(a.get("name") or ""),
                "role": str(a.get("role") or ""),
                "political_affiliation": str(a.get("political_affiliation") or ""),
                "current_position": str(a.get("current_position") or ""),
                "institution": str(a.get("institution") or ""),
                "affiliation_basis": str(a.get("affiliation_basis") or ""),
                "cataloged_pre2016_articles": len(aworks),
                "pdf_verified_articles": pdf_cnt,
                "audited_papers": len(audited_aw),
                "confirmed_finding_papers": find_cnt,
                "clean_reproduced_papers": clean_cnt,
            }
        )
    roster_fields = [
        "author_id",
        "name",
        "role",
        "political_affiliation",
        "current_position",
        "institution",
        "affiliation_basis",
        "cataloged_pre2016_articles",
        "pdf_verified_articles",
        "audited_papers",
        "confirmed_finding_papers",
        "clean_reproduced_papers",
    ]
    _write_csv(data_dir / "law_review_authors.csv", roster_fields, roster_csv_rows)

    # 2b. Dynamic priority queue & association graph (top 1,000 open full-text works)
    scored_catalog = score_catalog_works(root, works=works, audits=records, check_local_precheck=False)
    ranked_open_ft = [x for x in scored_catalog if x["work_id"] not in done_ids and x["has_full_text"]]
    prio_csv_rows: list[dict[str, Any]] = []
    for rnk, item in enumerate(ranked_open_ft[:1000], start=1):
        assoc = item["associations"]
        cl_str = "; ".join(
            f"{c['relation']}:{c['entity']}->{c['audited_work_id']}"
            for c in assoc["confirmed_links"][:4]
        )
        prio_csv_rows.append(
            {
                "rank": rnk,
                "work_id": item["work_id"],
                "track": item["track"],
                "priority_score": item["priority_score"],
                "impact_score": item["impact_score"],
                "detection_score": item["detection_score"],
                "association_score": item["association_score"],
                "association_tags": "; ".join(assoc["association_tags"]),
                "related_work_ids": "; ".join(assoc["related_work_ids"]),
                "confirmed_finding_links": cl_str,
                "cited_by_count": item["cited_by_count"],
                "pub_year": item["pub_year"],
                "journal_name": item["journal_name"],
                "title": item["title"],
            }
        )
    prio_fields = [
        "rank",
        "work_id",
        "track",
        "priority_score",
        "impact_score",
        "detection_score",
        "association_score",
        "association_tags",
        "related_work_ids",
        "confirmed_finding_links",
        "cited_by_count",
        "pub_year",
        "journal_name",
        "title",
    ]
    _write_csv(data_dir / "priority_queue.csv", prio_fields, prio_csv_rows)

    # 3. CATALOG.md
    total_n = len(records)
    finding_n = sum(1 for r in records if r["effective_verdict"] == "FINDING_CONFIRMED")
    clean_n = sum(1 for r in records if r["effective_verdict"] == "REPRODUCED_CLEAN")
    open_backlog = [w for w in works if w["id"] not in done_ids]
    work_by_id_map = {w["id"]: w for w in works}

    cat_lines = [
        "# Academic audit catalog",
        "",
        f"Verified audits: {total_n} ({finding_n} confirmed findings, {clean_n} clean controls) | Open cohort works in queue: {len(open_backlog)}",
        "",
        "## Published machine-verified audits",
        "",
    ]
    if records:
        cat_lines.append("| Work ID | Track | Verdict | Codes | Journal | Title | Page |")
        cat_lines.append("| --- | --- | --- | --- | --- | --- | --- |")
        for r in records:
            codes_s = ", ".join(r["verdict_codes"])
            title_s = r["title"].replace("|", "\\|")[:100]
            j_s = r["journal_name"].replace("|", "\\|")
            cat_lines.append(
                f"| `{r['work_id']}` | `{r['track']}` | `{r['effective_verdict']}` | `{codes_s}` | {j_s} | {title_s} | [Audit]({PAGES_BASE_URL}/audits/{r['work_id']}/) |"
            )
    else:
        cat_lines.append("No published audits yet.")

    cat_lines.extend(
        [
            "",
            "## Top priority open full-text audit queue",
            "",
            "| Rank | Work ID | Track | Priority (I / D / A) | PMCID / Source | Associations | Title |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for rnk, item in enumerate(ranked_open_ft[:60], start=1):
        w_obj = work_by_id_map.get(item["work_id"]) or {}
        src_tok = w_obj.get("pmcid") or (f"pdf/{w_obj.get('pub_year', '')}" if w_obj.get("oa_pdf_url") else "")
        tags_s = ", ".join(item["associations"]["association_tags"][:2]).replace("|", " ")
        cat_lines.append(
            f"| {rnk} | `{item['work_id']}` | `{item['track']}` | "
            f"{item['priority_score']:.1f} ({item['impact_score']:.1f}/{item['detection_score']:.1f}/{item['association_score']:.1f}) | "
            f"`{src_tok}` | {tags_s} | {item['title'].replace('|', ' ')[:90]} |"
        )
    (root / "CATALOG.md").write_text("\n".join(cat_lines) + "\n", encoding="utf-8", newline="\n")

    # 4. HTML pages
    random_recs = [r for r in records if r["stratum"] == "stratified_random"]
    random_n = len(random_recs)
    random_find_n = sum(1 for r in random_recs if r["effective_verdict"] == "FINDING_CONFIRMED")
    non_random_n = total_n - random_n
    r_ci_lo, r_ci_hi = wilson_ci(random_find_n, random_n)
    ci_lo, ci_hi = wilson_ci(finding_n, total_n)

    queue_prompt = (
        f"Read {PAGES_BASE_URL}/join.txt and run setup. If I included papers, DOIs, PMCIDs, PDF links, or a topic below, "
        "add those open-access papers to the repo queue or audit them directly and open a pull request. "
        "Otherwise claim one open paper from the queue and complete a verified audit pull request from setup to submit."
    )
    enqueue_prompt = (
        f"Read {PAGES_BASE_URL}/join.txt, run setup, and use python tools/desk.py enqueue and submit-queue "
        "to add these open-access papers to catalog/works.json via a verified pull request: "
        "[paste DOIs, PMCIDs, open-access PDF URLs, or a research topic]"
    )
    kofi_url = "https://ko-fi.com/O0G82C50DL"
    kofi_widget_html = (
        '<span class="kofi-wrap">'
        "<script type='text/javascript' src='https://storage.ko-fi.com/cdn/widget/Widget_2.js'></script>"
        "<script type='text/javascript'>kofiwidget2.init('Support me on Ko-fi', '#72a4f2', 'O0G82C50DL');kofiwidget2.draw();</script>"
        f'<noscript><a class="btn btn-donate" href="{kofi_url}" target="_blank" rel="noopener noreferrer">Support me on Ko-fi</a></noscript>'
        "</span>"
    )
    byop_public_prompt = (
        f"Read {PAGES_BASE_URL}/join.txt and use python tools/desk.py custom to audit this open-access or openly licensed "
        "paper and submit a verified pull request: [paste PMCID, DOI, arXiv/bioRxiv/OA PDF URL, or openly licensed file path]"
    )
    byop_private_prompt = (
        f"Read {PAGES_BASE_URL}/join.txt and use python tools/desk.py custom --local-only to run a private pre-submission "
        "forensic check on my local manuscript without uploading anything: [paste local file path]"
    )

    audit_rows_html = []
    present_tracks = sorted({r["track"] for r in records if r["track"]})
    for r in records:
        wid = html.escape(r["work_id"])
        trk = html.escape(r["track"])
        verd = html.escape(r["effective_verdict"])
        pill_cls = "verdict-finding" if r["effective_verdict"] == "FINDING_CONFIRMED" else "verdict-clean"
        yr_s = f" &middot; {r['pub_year']}" if r.get("pub_year") else ""
        codes_html = "".join(f'<span class="code-chip">{html.escape(c)}</span>' for c in r["verdict_codes"])
        audit_rows_html.append(
            f'<tr data-track="{trk}" data-verdict="{verd}">'
            f'<td><span class="verdict-pill {pill_cls}">{verd}</span><br>'
            f'<a href="audits/{wid}/index.html"><code>{wid}</code></a><br>'
            f'<span class="track-tag">{trk}</span></td>'
            f'<td><a class="work-title-link" href="audits/{wid}/index.html">{html.escape(r["title"])}</a>'
            f'<div class="work-meta-line">{html.escape(r["journal_name"])}{yr_s}</div></td>'
            f"<td>{codes_html}</td></tr>"
        )

    track_opts = "".join(f'<option value="{html.escape(t)}">{html.escape(t)}</option>' for t in present_tracks)
    home_queue_trs: list[str] = []
    home_q_tracks = sorted({x["track"] for x in ranked_open_ft[:75] if x["track"]})
    home_q_track_opts = "".join(f'<option value="{html.escape(t)}">{html.escape(t)}</option>' for t in home_q_tracks)
    for rnk, item in enumerate(ranked_open_ft[:75], start=1):
        assoc = item["associations"]
        has_finding_link = "1" if assoc["confirmed_links"] else "0"
        has_cluster = "1" if (assoc["related_catalog_counts"]["same_team"] or assoc["related_catalog_counts"]["same_author"]) else "0"
        wi = min(100, max(0, round(item["impact_score"])))
        wd = min(100 - wi, max(0, round(item["detection_score"])))
        wa = min(100 - wi - wd, max(0, round(item["association_score"])))
        link_bits: list[str] = []
        for cl in assoc["confirmed_links"][:2]:
            aw = html.escape(cl["audited_work_id"])
            link_bits.append(
                f'<span class="assoc-chip">{html.escape(cl["relation"])}: {html.escape(cl["entity"][:22])} '
                f'(<a href="audits/{aw}/index.html">{aw}</a>)</span>'
            )
        if assoc["related_work_ids"]:
            sibs = ", ".join(f"<code>{html.escape(s)}</code>" for s in assoc["related_work_ids"][:3])
            link_bits.append(f'<div class="work-meta-line">Cluster: {sibs}</div>')
        assoc_html = "".join(link_bits) if link_bits else '<span class="rnk-lbl">-</span>'
        home_queue_trs.append(
            f'<tr data-track="{html.escape(item["track"])}" data-finding="{has_finding_link}" data-cluster="{has_cluster}">'
            f'<td><span class="rnk-lbl">#{rnk}</span> '
            f'<span class="prio-num">{item["priority_score"]:.1f}</span>'
            f'<div class="sparkbar" title="Impact {item["impact_score"]:.1f} / Detection {item["detection_score"]:.1f} / Association {item["association_score"]:.1f}">'
            f'<span class="sb-i" style="width:{wi}%"></span><span class="sb-d" style="width:{wd}%"></span><span class="sb-a" style="width:{wa}%"></span></div>'
            f'<div class="ida-lbl">I:{item["impact_score"]:.0f} D:{item["detection_score"]:.0f} A:{item["association_score"]:.0f}</div></td>'
            f'<td><code>{html.escape(item["work_id"])}</code> <span class="track-tag">{html.escape(item["track"])}</span>'
            f'<div class="q-title">{html.escape(item["title"])}</div>'
            f'<div class="work-meta-line">{html.escape(item["journal_name"])} &middot; {item["pub_year"]} &middot; {item["cited_by_count"]:,} cites</div></td>'
            f"<td>{assoc_html}</td>"
            f"</tr>"
        )

    finding_pct = 100.0 * (finding_n / total_n) if total_n else 0.0
    clean_pct = 100.0 * (clean_n / total_n) if total_n else 0.0

    site_json_ld = json.dumps(
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebSite",
                    "@id": f"{PAGES_BASE_URL}/#website",
                    "url": f"{PAGES_BASE_URL}/",
                    "name": "Academic Audit",
                    "description": "Crowdsourced, machine-verified computational forensics for open-access scientific papers and historical law reviews.",
                    "inLanguage": "en",
                },
                {
                    "@type": "Dataset",
                    "@id": f"{PAGES_BASE_URL}/#dataset",
                    "name": "Academic Audit Open Computational Forensics Dataset",
                    "description": "Machine-verified computational audits, statistical consistency checks, trial registry comparisons, and Wilson 95% confidence interval rollups across seven open-access research tracks.",
                    "url": f"{PAGES_BASE_URL}/",
                    "license": "https://creativecommons.org/publicdomain/zero/1.0/",
                    "isAccessibleForFree": True,
                    "keywords": [
                        "computational forensics",
                        "reproducibility",
                        "open science",
                        "statistical consistency",
                        "clinical trials",
                        "meta-science",
                    ],
                    "creator": {
                        "@type": "Organization",
                        "name": "Academic Audit",
                        "url": f"{PAGES_BASE_URL}/",
                        "sameAs": [REPO_URL],
                    },
                    "distribution": [
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "application/x-ndjson",
                            "contentUrl": f"{PAGES_BASE_URL}/data/audits.jsonl",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "text/csv",
                            "contentUrl": f"{PAGES_BASE_URL}/data/by_journal.csv",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "text/csv",
                            "contentUrl": f"{PAGES_BASE_URL}/data/priority_queue.csv",
                        },
                    ],
                },
            ],
        },
        ensure_ascii=False,
    )

    index_extra_head = (
        '<link rel="alternate" type="text/plain" href="join.txt" title="Agent operational runbook">\n'
        + _social_meta_html(
            title="Academic Audit | Machine-Verified Computational Forensics",
            description="Crowdsourced, machine-verified computational forensics for open-access scientific papers and historical law reviews. Point your coding agent at the queue, add open-access papers, or run any paper you hold rights to.",
            page_url=f"{PAGES_BASE_URL}/",
            image_url=f"{PAGES_BASE_URL}/assets/og-main.png?v={SOCIAL_CARD_VER}",
            image_alt="Academic Audit live verified audit statistics and spare coding-agent call to action",
        )
        + f'\n<script type="application/ld+json">{site_json_ld}</script>'
    )

    index_body = f"""<section class="hero-split">
  <div>
    <span class="kicker">Open computational forensics &middot; CC0-1.0 &middot; RFC 3161 timestamped</span>
    <h1>Machine-verified audits of open research and judicial scholarship</h1>
    <p class="hero-lead">Every record is checked deterministically against canonical public XML, trial registries, open datasets, and archival PDFs, then sealed with a cryptographic timestamp. Reports publish exact numbers, equations, and provenance without alleging personal intent.</p>
    <div class="hero-cta-row">
      <a class="cta-mega" href="help/index.html">Click here to help with spare agent usage</a>
      <a class="btn btn-sec" href="help/index.html#byop">Check your own paper</a>
      {kofi_widget_html}
    </div>
  </div>
  <div class="terminal-card">
    <div class="terminal-head">
      <span>AGENT DISPATCH PROMPT &middot; join.txt</span>
      <button type="button" class="btn-term" data-copy="{html.escape(queue_prompt, quote=True)}">Copy prompt</button>
    </div>
    <pre class="terminal-body">{html.escape(queue_prompt)}</pre>
    <div class="terminal-foot">
      <span>Paste into Claude Code, Codex, Antigravity, or Cursor</span>
      <a href="join.txt" style="color:#93c5fd;text-decoration:none;font-family:var(--mono);">join.txt &rarr;</a>
    </div>
  </div>
</section>
<section class="telemetry-strip" aria-label="Archive telemetry">
  <div class="kpi-band">
    <div class="kpi-cell"><div class="val">{total_n}</div><div class="lbl">Completed verified audits</div></div>
    <div class="kpi-cell is-finding"><div class="val">{finding_n}</div><div class="lbl">Confirmed discrepancies</div></div>
    <div class="kpi-cell is-clean"><div class="val">{clean_n}</div><div class="lbl">Clean reproduction controls</div></div>
    <div class="kpi-cell"><div class="val">{100.0 * (random_find_n / random_n) if random_n else 0.0:.1f}%</div><div class="lbl">Stratified cohort rate (N={random_n}, 95% CI {100.0 * r_ci_lo:.1f}%&ndash;{100.0 * r_ci_hi:.1f}%)</div></div>
    <div class="kpi-cell is-queue"><div class="val">{len(ranked_open_ft):,}</div><div class="lbl">Open full-text queue ({len(open_backlog):,} catalog)</div></div>
  </div>
  <div class="ratio-bar-wrap">
    <div class="ratio-track" aria-label="Confirmed discrepancies versus clean controls">
      <span class="ratio-seg-finding" style="width:{finding_pct:.1f}%"></span>
      <span class="ratio-seg-clean" style="width:{clean_pct:.1f}%"></span>
    </div>
    <span>Combined rate: {finding_pct:.1f}% (95% CI {100.0 * ci_lo:.1f}%&ndash;{100.0 * ci_hi:.1f}%). Stratified random cohort ({random_n} audited, {random_find_n} confirmed) is tracked separately from targeted, roster, and bring-your-own-paper audits ({non_random_n}).</span>
  </div>
</section>
<div class="dual-ledger">
  <section class="ledger-pane" aria-labelledby="completed-audits">
    <div class="pane-head">
      <div class="pane-head-top">
        <h2 id="completed-audits">Completed audits ({total_n})</h2>
        <a href="data/audits.jsonl" style="font:12px var(--mono);color:var(--blue);text-decoration:none;">audits.jsonl</a>
      </div>
      <p class="pane-sub">Published bundles reproduced by the base-branch forensic kernel and timestamped via DigiCert RFC 3161.</p>
    </div>
    <div class="pane-filters">
      <select id="audit-track" aria-label="Filter completed audits by track"><option value="">All tracks</option>{track_opts}</select>
      <select id="audit-verdict" aria-label="Filter completed audits by verdict">
        <option value="">All verdicts</option>
        <option value="FINDING_CONFIRMED">FINDING_CONFIRMED</option>
        <option value="REPRODUCED_CLEAN">REPRODUCED_CLEAN</option>
      </select>
      <input id="audit-search" type="search" placeholder="Search completed audits...">
      <span id="audit-count" class="pane-count"></span>
    </div>
    <div class="pane-scroll">
      <table id="audits-table">
        <thead><tr><th style="width:142px;">Verdict &amp; ID</th><th>Work &amp; Venue</th><th style="width:185px;">Verified Codes</th></tr></thead>
        <tbody>{"".join(audit_rows_html) if audit_rows_html else '<tr><td colspan="3">No published audits yet.</td></tr>'}</tbody>
      </table>
    </div>
  </section>
  <section class="ledger-pane pane-queue" aria-labelledby="priority-queue">
    <div class="pane-head">
      <div class="pane-head-top">
        <h2 id="priority-queue">Priority audit queue ({len(ranked_open_ft):,})</h2>
        <span style="font:12px var(--mono);"><a href="queue/index.html" style="color:var(--blue);text-decoration:none;">Top 250</a> &middot; <a href="data/priority_queue.csv" style="color:var(--blue);text-decoration:none;">CSV (1,000)</a></span>
      </div>
      <p class="pane-sub">Top {len(home_queue_trs)} open full-text works scored 0&ndash;100 across Impact (ink), Detection surface (blue), and Association links (amber). Priority reflects audit value and shared metadata links, not a presumption of error.</p>
    </div>
    <div class="pane-filters">
      <select id="hq-track" aria-label="Filter queue by track"><option value="">All tracks</option>{home_q_track_opts}</select>
      <select id="hq-assoc" aria-label="Filter queue by association">
        <option value="">All top {len(home_queue_trs)}</option>
        <option value="finding">Prior-finding link</option>
        <option value="cluster">Author/team cluster</option>
      </select>
      <input id="hq-search" type="search" placeholder="Search queue, author, venue...">
      <span id="hq-summary" class="pane-count"></span>
    </div>
    <div class="pane-scroll">
      <table id="home-queue-table">
        <thead><tr><th style="width:104px;">Priority</th><th>Queued Work &amp; Venue</th><th style="width:190px;">Associations</th></tr></thead>
        <tbody>{"".join(home_queue_trs) if home_queue_trs else '<tr><td colspan="3">No open full-text works queued.</td></tr>'}</tbody>
      </table>
    </div>
  </section>
</div>
<script>
(function() {{
  var tSel = document.getElementById('audit-track');
  var vSel = document.getElementById('audit-verdict');
  var qInp = document.getElementById('audit-search');
  var cnt = document.getElementById('audit-count');
  function applyAudits() {{
    var t = tSel.value, v = vSel.value, q = (qInp.value || '').toLowerCase().trim();
    var rows = document.querySelectorAll('#audits-table tbody tr[data-track]');
    var shown = 0;
    for (var i = 0; i < rows.length; i++) {{
      var r = rows[i];
      var ok = (!t || r.getAttribute('data-track') === t) && (!v || r.getAttribute('data-verdict') === v) && (!q || r.textContent.toLowerCase().indexOf(q) !== -1);
      r.style.display = ok ? '' : 'none';
      if (ok) shown++;
    }}
    cnt.textContent = shown + '/' + rows.length;
  }}
  tSel.addEventListener('change', applyAudits);
  vSel.addEventListener('change', applyAudits);
  qInp.addEventListener('input', applyAudits);
  applyAudits();

  var qtSel = document.getElementById('hq-track');
  var qaSel = document.getElementById('hq-assoc');
  var qqInp = document.getElementById('hq-search');
  var qSum = document.getElementById('hq-summary');
  function applyQueue() {{
    var t = qtSel.value, a = qaSel.value, q = (qqInp.value || '').toLowerCase().trim();
    var rows = document.querySelectorAll('#home-queue-table tbody tr[data-track]');
    var shown = 0;
    for (var i = 0; i < rows.length; i++) {{
      var r = rows[i];
      var okT = !t || r.getAttribute('data-track') === t;
      var okA = !a || (a === 'finding' ? r.getAttribute('data-finding') === '1' : r.getAttribute('data-cluster') === '1');
      var okQ = !q || r.textContent.toLowerCase().indexOf(q) !== -1;
      var vis = okT && okA && okQ;
      r.style.display = vis ? '' : 'none';
      if (vis) shown++;
    }}
    qSum.textContent = shown + '/' + rows.length;
  }}
  qtSel.addEventListener('change', applyQueue);
  qaSel.addEventListener('change', applyQueue);
  qqInp.addEventListener('input', applyQueue);
  applyQueue();
}})();
</script>
"""
    (docs_dir / "index.html").write_text(
        _base_html("Overview", "Overview", index_body, depth=0, extra_head=index_extra_head),
        encoding="utf-8",
        newline="\n",
    )

    # Friendly dual human + agent onboarding page (/help/)
    tracks_path = root / "catalog" / "tracks.json"
    tracks_list = (
        list(json.loads(tracks_path.read_text(encoding="utf-8")).get("tracks") or [])
        if tracks_path.is_file()
        else []
    )
    track_done_counts: dict[str, int] = defaultdict(int)
    for r in records:
        track_done_counts[r["track"]] += 1
    track_open_counts: dict[str, int] = defaultdict(int)
    for w in open_backlog:
        track_open_counts[str(w.get("track") or "")] += 1

    track_rows_html: list[str] = []
    seen_tids: set[str] = set()
    for t in tracks_list:
        tid = str(t.get("id") or "")
        if not tid:
            continue
        seen_tids.add(tid)
        tname = str(t.get("name") or tid)
        t_prompt = (
            f"Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, claim one open paper in track {tid} "
            f"with python tools/desk.py next --track {tid}, and submit a verified pull request."
        )
        track_rows_html.append(
            f"<tr><td><code>{html.escape(tid)}</code></td><td>{html.escape(tname)}</td>"
            f"<td>{track_done_counts.get(tid, 0)}</td><td>{track_open_counts.get(tid, 0)}</td>"
            f'<td><button type="button" class="btn btn-sec" data-copy="{html.escape(t_prompt, quote=True)}">Copy track prompt</button></td></tr>'
        )
    for tid in sorted(set(track_open_counts) | set(track_done_counts)):
        if tid in seen_tids or not tid:
            continue
        t_prompt = (
            f"Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, claim one open paper in track {tid} "
            f"with python tools/desk.py next --track {tid}, and submit a verified pull request."
        )
        track_rows_html.append(
            f"<tr><td><code>{html.escape(tid)}</code></td><td>{html.escape(tid)}</td>"
            f"<td>{track_done_counts.get(tid, 0)}</td><td>{track_open_counts.get(tid, 0)}</td>"
            f'<td><button type="button" class="btn btn-sec" data-copy="{html.escape(t_prompt, quote=True)}">Copy track prompt</button></td></tr>'
        )

    help_extra_head = (
        '<link rel="alternate" type="text/plain" href="../join.txt" title="Agent operational runbook">\n'
        + _social_meta_html(
            title="How You Can Help | Put Spare Coding-Agent Usage to Work",
            description="Paste academicaudit.site/help into Claude Code, Codex, Antigravity, or Cursor to audit queued papers, add open-access papers to the repo, or check your own draft.",
            page_url=f"{PAGES_BASE_URL}/help/",
            image_url=f"{PAGES_BASE_URL}/assets/og-help.png?v={SOCIAL_CARD_VER}",
            image_alt="Put spare coding-agent usage to work on open research at academicaudit.site/help",
        )
    )

    help_body = f"""<h1>How you can help Academic Audit</h1>
<p>You do not need to install packages or edit JSON files by hand. If you use a coding agent, paste this page's link directly into your agent and tell it to run one audit, or copy one of the prompts below. Verified clean reproductions (<code>REPRODUCED_CLEAN</code>) count on equal footing with confirmed discrepancies (<code>FINDING_CONFIRMED</code>).</p>

<div class="card-grid">
  <section class="card">
    <div>
      <h3>1. Point your coding agent at the repo</h3>
      <p>Open Claude Code, OpenAI Codex, Google Antigravity, Cursor, or Windsurf. Paste <code>{PAGES_BASE_URL}/help/</code> directly into your agent, or click Copy below:</p>
      <div class="prompt-box">{html.escape(queue_prompt)}</div>
      <p>Paste this prompt alone to claim and audit one open paper from the queue, or append any DOIs, PMCIDs, open-access PDF links, or research topic underneath to add papers to the repository (or audit them directly). Passing pull requests merge automatically.</p>
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-copy="{html.escape(queue_prompt, quote=True)}">Copy prompt for your agent</button>
    </div>
  </section>

  <section class="card" id="bring-your-own-paper">
    <div>
      <h3>2. Run any paper you want (if you have the rights) or add papers to the repo</h3>
      <p>You can add open-access papers to the repository queue or audit any paper whenever it is open access or you hold the rights:</p>
      <ul>
        <li>Add open-access papers to the repository queue for community agents to audit: pass DOIs, PMCIDs, open-access PDF URLs, or a Europe PMC topic query to <code>python tools/desk.py enqueue</code> and <code>python tools/desk.py submit-queue</code>.</li>
        <li>Audit any specific open-access paper right now and publish the verified audit to the repo: pass a PMCID, DOI, arXiv, bioRxiv, medRxiv, Zenodo, OSF, or archival PDF URL to <code>python tools/desk.py custom</code> and <code>submit</code>.</li>
        <li>Audit your own openly licensed manuscript text, XML, Markdown, or LaTeX (<code>CC0-1.0</code> or <code>CC-BY-4.0</code>): bundle it in <code>sources/</code> via <code>python tools/desk.py custom --file ... --rights-license CC-BY-4.0</code>.</li>
        <li>Private pre-submission check on your own draft manuscript or local PDF: pass <code>--local-only</code> so every file stays on your computer and nothing is uploaded.</li>
      </ul>
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-copy="{html.escape(enqueue_prompt, quote=True)}">Copy add-to-queue prompt</button>
      <button type="button" class="btn btn-sec" data-copy="{html.escape(byop_public_prompt, quote=True)}">Copy open-paper audit prompt</button>
      <button type="button" class="btn btn-sec" data-copy="{html.escape(byop_private_prompt, quote=True)}">Copy private draft prompt</button>
    </div>
  </section>

  <section class="card">
    <div>
      <h3>3. Donate, nominate a paper, or file an author rebuttal</h3>
      <p>No coding agent required. Support verification compute, suggest an open-access paper with a PMCID, NCT trial ID, or public dataset for community agents to check next, or submit a deterministic author rebuttal without altering the original timestamped audit.</p>
    </div>
    <div class="btn-row">
      <a class="btn btn-donate" href="../donate/index.html">Donate</a>
      <a class="btn" href="{REPO_URL}/issues/new?template=nominate.yml" rel="noopener noreferrer">Nominate a paper (60 sec)</a>
      <a class="btn btn-sec" href="{REPO_URL}/issues/new?template=rebuttal.yml" rel="noopener noreferrer">Submit an author rebuttal</a>
    </div>
  </section>
</div>

<h2>Open queue by research track</h2>
<p>Currently {len(open_backlog)} open works wait across active tracks ({total_n} audits verified so far). Pick any track with low coverage to build balanced denominators.</p>
<table>
  <thead><tr><th>Track ID</th><th>Research track</th><th>Verified audits</th><th>Open queue</th><th>Copy agent prompt</th></tr></thead>
  <tbody>{"".join(track_rows_html) if track_rows_html else '<tr><td colspan="5">No tracks configured.</td></tr>'}</tbody>
</table>

<section id="agent-bootstrap" class="note">
  <h2>Instructions for autonomous coding agents</h2>
  <p>If a user pasted this URL into you, start immediately without asking them to run terminal commands manually:</p>
  <ol>
    <li>Fetch the plain-text runbook at <code>{PAGES_BASE_URL}/join.txt</code> (mirror: <code>https://raw.githubusercontent.com/ambientchiefbridge-cmd/academic-audit/main/join.txt</code>).</li>
    <li>If you have shell access: clone <code>{REPO_URL}.git</code> and run <code>python tools/desk.py setup</code> (this checks Python packages, checks <code>gh auth status</code>, and forks the repo if needed).</li>
    <li>If the user asks to add open-access papers or a topic batch to the repository queue, run <code>python tools/desk.py enqueue</code> with <code>--pmcid</code>, <code>--doi</code>, <code>--pdf-url</code>, or <code>--query</code> (plus <code>--track</code> and <code>--limit</code>), then submit the verified queue pull request with <code>python tools/desk.py submit-queue</code>.</li>
    <li>If the user gave you a specific paper to audit right now (PMCID, DOI, OA PDF URL, or local manuscript file they hold rights to), run <code>python tools/desk.py custom</code> with their identifier or file. Add <code>--local-only</code> whenever the user asks for a private check or supplies a non-public local draft.</li>
    <li>Otherwise, claim one open work with <code>python tools/desk.py next --model &lt;your-model&gt;</code>, run <code>precheck</code>, perform deterministic checks and falsification guards, write the bundle, run <code>render</code>, <code>timestamp</code>, <code>manifest</code>, <code>check</code>, and (when not <code>--local-only</code>) <code>submit</code>.</li>
    <li>If you are a browser-only chat assistant without shell access: read <code>{REPO_URL}/blob/main/CATALOG.md</code>, inspect an open-access paper or the user's paper via web reading, check table arithmetic or trial registrations, and give the user a pre-filled link to <code>{REPO_URL}/issues/new?template=nominate.yml</code>.</li>
  </ol>
</section>
"""
    (docs_dir / "help").mkdir(parents=True, exist_ok=True)
    (docs_dir / "help" / "index.html").write_text(
        _base_html("How you can help", "How you can help", help_body, depth=1, extra_head=help_extra_head),
        encoding="utf-8",
        newline="\n",
    )

    # Donate / Support page (/donate/)
    donate_extra_head = _social_meta_html(
        title="Support Academic Audit | Donate Compute or Sponsor Open Verification",
        description="Support Academic Audit on Ko-fi or by donating spare coding-agent usage toward CC0-1.0 machine-verified research audits.",
        page_url=f"{PAGES_BASE_URL}/donate/",
        image_url=f"{PAGES_BASE_URL}/assets/og-donate.png?v={SOCIAL_CARD_VER}",
        image_alt="Support Academic Audit open computational verification on Ko-fi or with agent compute",
    )
    donate_body = f"""<h1>Support Academic Audit</h1>
<p>Every verified audit, SVG diagram, and CSV/JSONL rollup in Academic Audit is dedicated to the public domain under CC0-1.0 with zero paywalls. You can support the archive directly on Ko-fi or by contributing coding-agent compute.</p>
<section class="hero">
  <h2>Donate directly on Ko-fi</h2>
  <p>Contributions help cover model API credits, archival verification runs, and hosting for the open archive.</p>
  <div class="btn-row">
    {kofi_widget_html}
    <a class="btn btn-sec" href="{kofi_url}" target="_blank" rel="noopener noreferrer">Open ko-fi.com/O0G82C50DL directly</a>
  </div>
</section>
<div class="card-grid">
  <section class="card">
    <div>
      <h3>1. Donate coding-agent compute (two minutes)</h3>
      <p>The fastest direct contribution is running one verified audit or clean-control reproduction using your Claude Code, OpenAI Codex, Google Antigravity, or Cursor subscription. Paste this prompt into your agent:</p>
      <div class="prompt-box">{html.escape(queue_prompt)}</div>
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-copy="{html.escape(queue_prompt, quote=True)}">Copy agent prompt</button>
      <a class="btn btn-sec" href="../help/index.html">Full onboarding guide</a>
    </div>
  </section>
  <section class="card">
    <div>
      <h3>2. Sponsor verification compute and infrastructure</h3>
      <p>Organizations, labs, and individuals can sponsor API credits, CI runner capacity, archival storage, or dedicated cohort runs across specific journals or clinical-trial registries. Open a sponsorship pledge on GitHub and we will coordinate billing or compute grants directly.</p>
    </div>
    <div class="btn-row">
      <a class="btn btn-donate" href="{REPO_URL}/issues/new?title=%5BSPONSOR%5D+Academic+Audit+compute+or+funding+support" rel="noopener noreferrer">Pledge compute or sponsorship</a>
      <a class="btn btn-sec" href="{REPO_URL}" rel="noopener noreferrer">View GitHub repository</a>
    </div>
  </section>
</div>
"""
    (docs_dir / "donate").mkdir(parents=True, exist_ok=True)
    (docs_dir / "donate" / "index.html").write_text(
        _base_html("Donate", "Donate", donate_body, depth=1, extra_head=donate_extra_head),
        encoding="utf-8",
        newline="\n",
    )

    # Contributors & models leaderboard page (/contributors/)
    contrib_trs = "".join(
        f"<tr><td><code>{html.escape(r['contributor_github'])}</code></td>"
        f"<td>{html.escape(r['contributor_x'] or '-')}</td>"
        f"<td>{r['audited_papers']}</td><td>{r['confirmed_finding_papers']}</td>"
        f"<td>{r['clean_reproduced_papers']}</td></tr>"
        for r in contributor_rows
    )
    model_trs = "".join(
        f"<tr><td><code>{html.escape(r['contributor_model'])}</code></td>"
        f"<td>{r['audited_papers']}</td><td>{r['confirmed_finding_papers']}</td>"
        f"<td>{r['clean_reproduced_papers']}</td></tr>"
        for r in model_rows
    )
    contributors_body = f"""<h1>Contributors and agent models</h1>
<p>Verified audits merged into the archive by contributor handle and self-reported agent model. Download <a href="../data/by_contributor.csv">by_contributor.csv</a> or <a href="../data/by_model.csv">by_model.csv</a>. Want to appear here? See <a href="../help/index.html">How you can help</a>.</p>
<h2>By contributor</h2>
<table><thead><tr><th>GitHub handle</th><th>X handle</th><th>Verified audits</th><th>Confirmed discrepancies</th><th>Clean controls</th></tr></thead>
<tbody>{contrib_trs or '<tr><td colspan="5">No verified audits yet.</td></tr>'}</tbody></table>
<h2>By agent model</h2>
<table><thead><tr><th>Model</th><th>Verified audits</th><th>Confirmed discrepancies</th><th>Clean controls</th></tr></thead>
<tbody>{model_trs or '<tr><td colspan="4">No verified audits yet.</td></tr>'}</tbody></table>
"""
    (docs_dir / "contributors").mkdir(parents=True, exist_ok=True)
    (docs_dir / "contributors" / "index.html").write_text(
        _base_html("Contributors", "Contributors", contributors_body, depth=1, canonical_path="contributors/"),
        encoding="utf-8",
        newline="\n",
    )

    subpages = [
        (
            "journals",
            "Journals",
            f"<h1>Journal rollups</h1><p>Factual audited counts by journal ISSN with Wilson 95% confidence intervals. <a href=\"../data/by_journal.csv\">Download CSV</a>.</p>"
            + _render_rollup_table(journal_rows, "Journal", "ISSN / key"),
        ),
        (
            "subfields",
            "Subfields",
            f"<h1>Subfield rollups</h1><p>Factual audited counts by OpenAlex subfield with Wilson 95% confidence intervals. <a href=\"../data/by_subfield.csv\">Download CSV</a>.</p>"
            + _render_rollup_table(subfield_rows, "Subfield", "Key"),
        ),
        (
            "institutions",
            "Institutions",
            f"<h1>Institution rollups</h1><p>Factual audited counts by ROR-linked institution. <a href=\"../data/by_institution.csv\">Download CSV</a>.</p>"
            + _render_rollup_table(institution_rows, "Institution", "ROR / key"),
        ),
        (
            "authors",
            "Authors (ORCID)",
            f"<h1>ORCID-disambiguated author rollups</h1>"
            f'<div class="note">Strictly factual counts keyed by ORCID identifier to avoid name collisions. Public HTML displays authors appearing in at least {min_actor_papers} audited papers (currently {len(author_rows_public)} of {len(author_rows_all)} tracked ORCIDs). Full factual counts are available in <a href="../data/by_author_orcid.csv">by_author_orcid.csv</a>.</div>'
            + _render_rollup_table(author_rows_public, "Author name", "ORCID"),
        ),
        (
            "editors",
            "Editors (JATS)",
            f"<h1>JATS-listed handling editor rollups</h1>"
            f'<div class="note">Factual counts extracted verbatim from published JATS XML editorial metadata (including median review turnaround days where published). Public HTML displays editors appearing in at least {min_actor_papers} audited papers (currently {len(editor_rows_public)} of {len(editor_rows_all)} tracked editors). Full factual counts are available in <a href="../data/by_editor.csv">by_editor.csv</a>.</div>'
            + _render_rollup_table(editor_rows_public, "Handling editor (journal)", "ORCID / key"),
        ),
    ]
    for slug, nav_name, body in subpages:
        pdir = docs_dir / slug
        pdir.mkdir(parents=True, exist_ok=True)
        (pdir / "index.html").write_text(_base_html(nav_name, nav_name, body, depth=1, canonical_path=f"{slug}/"), encoding="utf-8", newline="\n")

    # Methods / taxonomy page
    tax_trs = "".join(f"<tr><td><code>{html.escape(r['verdict_code'])}</code></td><td>{r['paper_count']}</td></tr>" for r in taxonomy_rows)
    methods_body = (
        f"<h1>Verdict taxonomy counts</h1><p>Distribution of deterministic kernel verdict codes across all verified audits. <a href=\"../data/by_taxonomy.csv\">Download CSV</a>.</p>"
        f"<table><thead><tr><th>Verdict code</th><th>Audited papers</th></tr></thead><tbody>{tax_trs or '<tr><td colspan=\"2\">No records yet.</td></tr>'}</tbody></table>"
    )
    (docs_dir / "methods").mkdir(parents=True, exist_ok=True)
    (docs_dir / "methods" / "index.html").write_text(_base_html("Taxonomy", "Taxonomy", methods_body, depth=1, canonical_path="methods/"), encoding="utf-8", newline="\n")

    # Law Review Roster & >10-Year Historical Catalog page
    role_labels = {
        "federal_district_judge": "Federal district judge",
        "state_lower_judge": "State lower/appellate judge",
        "sitting_judge": "Federal appellate / supreme judge",
        "politician": "Politician",
        "professor": "Law professor",
    }
    roster_trs: list[str] = []
    for r in roster_csv_rows:
        aff = html.escape(str(r["political_affiliation"]))
        role_k = html.escape(str(r["role"]))
        role_disp = html.escape(role_labels.get(str(r["role"]), str(r["role"])))
        roster_trs.append(
            f'<tr data-affiliation="{aff}" data-role="{role_k}">'
            f'<td><code>{html.escape(str(r["author_id"]))}</code></td>'
            f'<td>{html.escape(str(r["name"]))}</td>'
            f'<td>{role_disp}</td>'
            f'<td><code>{aff}</code></td>'
            f'<td>{html.escape(str(r["current_position"]))}</td>'
            f'<td>{html.escape(str(r["affiliation_basis"]))}</td>'
            f'<td>{r["cataloged_pre2016_articles"]} ({r["pdf_verified_articles"]} PDF)</td>'
            f'<td>{r["audited_papers"]} ({r["confirmed_finding_papers"]} finding / {r["clean_reproduced_papers"]} clean)</td>'
            f"</tr>"
        )
    article_trs: list[str] = []
    for w in sorted(lawr_works, key=lambda x: (str(x.get("roster_author_name") or ""), int(x.get("pub_year") or 0), x["id"])):
        wid = str(w["id"])
        aff = html.escape(str(w.get("political_affiliation") or ""))
        role_k = html.escape(str(w.get("author_role") or ""))
        role_disp = html.escape(role_labels.get(str(w.get("author_role") or ""), str(w.get("author_role") or "")))
        aud = audits_by_wid.get(wid)
        if aud:
            status_html = f'<a href="../audits/{html.escape(wid)}/index.html"><code>{html.escape(aud["effective_verdict"])}</code></a>'
        else:
            status_html = "<code>QUEUED</code>"
        pdf_url = str(w.get("oa_pdf_url") or "")
        doi_str = str(w.get("doi") or "")
        link_parts = []
        if pdf_url:
            link_parts.append(f'<a href="{html.escape(pdf_url)}" rel="noopener noreferrer">Archival PDF</a>')
        if doi_str:
            link_parts.append(f'<a href="https://doi.org/{html.escape(doi_str)}" rel="noopener noreferrer">DOI</a>')
        links_html = " | ".join(link_parts) if link_parts else "Metadata only"
        article_trs.append(
            f'<tr data-affiliation="{aff}" data-role="{role_k}">'
            f'<td><code>{html.escape(wid)}</code></td>'
            f'<td>{html.escape(str(w.get("roster_author_name") or ""))}</td>'
            f'<td>{role_disp}</td>'
            f'<td><code>{aff}</code></td>'
            f'<td>{html.escape(str(w.get("pub_year") or ""))}</td>'
            f'<td>{html.escape(str(w.get("journal_name") or ""))}</td>'
            f'<td>{html.escape(str(w.get("title") or ""))}</td>'
            f'<td>{links_html}</td>'
            f'<td>{status_html}</td>'
            f"</tr>"
        )
    roster_body = f"""<h1>Historical law review author roster and catalog (published 2015 or earlier)</h1>
<div class="note">
  Judicial coverage spans sitting US federal district judges, lower-level state trial and intermediate appellate judges, and federal/state appellate and supreme court judges, with active plagiarism screening focused on federal district and lower-level state judges. Political affiliation tags record verifiable public-record facts only: official congressional ballot party for sitting politicians, appointing executive party or partisan judicial ballot/constitutional seat records for sitting judges (reflecting appointment or election record rather than judicial rulings), and confirmed partisan presidential administration service or primary ballot candidacy for professors. Career scholars with no partisan office or administration appointment are labeled <code>Unclassified</code>. Every cataloged article satisfies <code>pub_year &lt;= 2015</code> (&gt;10 years old). Download <a href="../data/law_review_authors.csv">law_review_authors.csv</a>.
</div>
<div style="display:flex; flex-wrap:wrap; gap:12px; align-items:center; margin:14px 0; padding:10px 12px; background:#f6f8fa; border:1px solid #d0d7de; border-radius:4px;">
  <label for="filter-affiliation">Political affiliation:
    <select id="filter-affiliation">
      <option value="">All affiliations</option>
      <option value="Democratic">Democratic</option>
      <option value="Republican">Republican</option>
      <option value="Unclassified">Unclassified</option>
    </select>
  </label>
  <label for="filter-role">Author role:
    <select id="filter-role">
      <option value="">All roles</option>
      <option value="federal_district_judge">Federal district judge</option>
      <option value="state_lower_judge">State lower/appellate judge</option>
      <option value="sitting_judge">Federal appellate / supreme judge</option>
      <option value="politician">Politician</option>
      <option value="professor">Law professor</option>
    </select>
  </label>
  <label for="filter-search">Search:
    <input id="filter-search" type="search" placeholder="Name, journal, or title..." style="padding:3px 6px;">
  </label>
  <span id="filter-summary" style="font-size:12.5px; color:#444;"></span>
</div>
<h2>Author roster ({len(roster_csv_rows)} authors)</h2>
<table id="roster-table">
  <thead><tr><th>Author ID</th><th>Name</th><th>Role</th><th>Affiliation</th><th>Current position</th><th>Public-record affiliation basis</th><th>Cataloged &le;2015</th><th>Audits</th></tr></thead>
  <tbody>{''.join(roster_trs) if roster_trs else '<tr><td colspan="8">No roster authors configured yet.</td></tr>'}</tbody>
</table>
<h2>Cataloged &gt;10-year-old law review articles ({len(lawr_works)} works)</h2>
<table id="articles-table">
  <thead><tr><th>Work ID</th><th>Author</th><th>Role</th><th>Affiliation</th><th>Year</th><th>Journal</th><th>Title</th><th>Source</th><th>Status</th></tr></thead>
  <tbody>{''.join(article_trs) if article_trs else '<tr><td colspan="9">No law review articles ingested yet.</td></tr>'}</tbody>
</table>
<script>
(function() {{
  var affSel = document.getElementById('filter-affiliation');
  var roleSel = document.getElementById('filter-role');
  var qInp = document.getElementById('filter-search');
  var summary = document.getElementById('filter-summary');
  function applyFilters() {{
    var aff = affSel.value;
    var role = roleSel.value;
    var q = (qInp.value || '').toLowerCase().trim();
    function filterRows(tableId) {{
      var rows = document.querySelectorAll('#' + tableId + ' tbody tr[data-affiliation]');
      var shown = 0;
      for (var i = 0; i < rows.length; i++) {{
        var r = rows[i];
        var okAff = !aff || r.getAttribute('data-affiliation') === aff;
        var okRole = !role || r.getAttribute('data-role') === role;
        var okQ = !q || r.textContent.toLowerCase().indexOf(q) !== -1;
        var vis = okAff && okRole && okQ;
        r.style.display = vis ? '' : 'none';
        if (vis) shown++;
      }}
      return shown;
    }}
    var aCnt = filterRows('roster-table');
    var wCnt = filterRows('articles-table');
    summary.textContent = 'Showing ' + aCnt + ' author(s) and ' + wCnt + ' article(s).';
  }}
  affSel.addEventListener('change', applyFilters);
  roleSel.addEventListener('change', applyFilters);
  qInp.addEventListener('input', applyFilters);
  applyFilters();
}})();
</script>
"""
    (docs_dir / "roster").mkdir(parents=True, exist_ok=True)
    (docs_dir / "roster" / "index.html").write_text(_base_html("Law Review Roster", "Law Review Roster", roster_body, depth=1, canonical_path="roster/"), encoding="utf-8", newline="\n")

    # Priority Queue & Association Graph page
    queue_tracks = sorted({x["track"] for x in ranked_open_ft if x["track"]})
    q_track_opts = "".join(f'<option value="{html.escape(t)}">{html.escape(t)}</option>' for t in queue_tracks)
    q_trs: list[str] = []
    for rnk, item in enumerate(ranked_open_ft[:250], start=1):
        assoc = item["associations"]
        has_finding_link = "1" if assoc["confirmed_links"] else "0"
        has_cluster = "1" if (assoc["related_catalog_counts"]["same_team"] or assoc["related_catalog_counts"]["same_author"]) else "0"
        link_bits: list[str] = []
        for cl in assoc["confirmed_links"][:3]:
            aw = html.escape(cl["audited_work_id"])
            link_bits.append(
                f'<code>{html.escape(cl["relation"])}</code>: {html.escape(cl["entity"])} '
                f'(<a href="../audits/{aw}/index.html"><code>{aw}</code></a>)'
            )
        if assoc["related_work_ids"]:
            sibs = ", ".join(f"<code>{html.escape(s)}</code>" for s in assoc["related_work_ids"][:4])
            link_bits.append(f"Related queued: {sibs}")
        assoc_html = "<br>".join(link_bits) if link_bits else "<span style='color:#666;'>Unlinked</span>"
        q_trs.append(
            f'<tr data-track="{html.escape(item["track"])}" data-finding="{has_finding_link}" data-cluster="{has_cluster}">'
            f"<td>{rnk}</td>"
            f'<td><code>{html.escape(item["work_id"])}</code></td>'
            f'<td><code>{html.escape(item["track"])}</code></td>'
            f'<td><code>{item["priority_score"]:.1f}</code><br><span style="font-size:11.5px;color:#52606d;">I:{item["impact_score"]:.1f} D:{item["detection_score"]:.1f} A:{item["association_score"]:.1f}</span></td>'
            f"<td>{assoc_html}</td>"
            f'<td>{html.escape(item["journal_name"])} ({item["pub_year"]}, {item["cited_by_count"]} cites)</td>'
            f'<td>{html.escape(item["title"])}</td>'
            f"</tr>"
        )
    queue_body = f"""<h1>Audit priority queue and entity association graph</h1>
<div class="note">
  Every open full-text work in the {len(ranked_open_ft):,}-paper queue is dynamically scored from 0 to 100 across three factual pillars without altering <code>catalog/works.json</code>:
  Impact and importance (0&ndash;30: age-normalized citation velocity, total citations, venue tier, public-office authority),
  Detection surface (0&ndash;35: empirical trial, statistical table, regression, ML, and COI checkability plus Empirical Bayes venue base-rate), and
  Relatedness and association risk (0&ndash;35: shared co-author team, author, handling editor, funder, institution, or venue links with prior confirmed findings, dampened by clean controls, plus multi-paper catalog clusters).
  A high priority score reflects audit value, checkability, and shared metadata links; it is not a finding or presumption of error.
  Download top 1,000 ranked works: <a href="../data/priority_queue.csv">priority_queue.csv</a>.
</div>
<div class="filter-bar">
  <label for="q-track">Track:
    <select id="q-track"><option value="">All tracks</option>{q_track_opts}</select>
  </label>
  <label for="q-assoc">Association filter:
    <select id="q-assoc">
      <option value="">All top 250 works</option>
      <option value="finding">Linked to prior confirmed finding</option>
      <option value="cluster">Multi-paper author or team cluster</option>
    </select>
  </label>
  <label for="q-search">Search:
    <input id="q-search" type="search" placeholder="Work ID, author, journal, or title...">
  </label>
  <span id="q-summary" style="color:#52606d;"></span>
</div>
<table id="queue-table">
  <thead><tr><th>#</th><th>Work ID</th><th>Track</th><th>Priority (I/D/A)</th><th>Associations and related works</th><th>Venue (Year, Cites)</th><th>Title</th></tr></thead>
  <tbody>{''.join(q_trs) if q_trs else '<tr><td colspan="7">No open full-text works queued.</td></tr>'}</tbody>
</table>
<script>
(function() {{
  var tSel = document.getElementById('q-track');
  var aSel = document.getElementById('q-assoc');
  var qInp = document.getElementById('q-search');
  var sum = document.getElementById('q-summary');
  function apply() {{
    var t = tSel.value, a = aSel.value, q = (qInp.value || '').toLowerCase().trim();
    var rows = document.querySelectorAll('#queue-table tbody tr[data-track]');
    var shown = 0;
    for (var i = 0; i < rows.length; i++) {{
      var r = rows[i];
      var okT = !t || r.getAttribute('data-track') === t;
      var okA = !a || (a === 'finding' ? r.getAttribute('data-finding') === '1' : r.getAttribute('data-cluster') === '1');
      var okQ = !q || r.textContent.toLowerCase().indexOf(q) !== -1;
      var vis = okT && okA && okQ;
      r.style.display = vis ? '' : 'none';
      if (vis) shown++;
    }}
    sum.textContent = 'Showing ' + shown + ' queued work(s).';
  }}
  tSel.addEventListener('change', apply);
  aSel.addEventListener('change', apply);
  qInp.addEventListener('input', apply);
  apply();
}})();
</script>
"""
    (docs_dir / "queue").mkdir(parents=True, exist_ok=True)
    (docs_dir / "queue" / "index.html").write_text(_base_html("Priority Queue", "Priority Queue", queue_body, depth=1, canonical_path="queue/"), encoding="utf-8", newline="\n")

    assets_dir = docs_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    help_cta_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="500" height="62" viewBox="0 0 500 62" '
        'role="img" aria-label="Click here to help with spare agent usage">\n'
        '  <title>Click here to help with spare agent usage</title>\n'
        '  <rect x="2" y="2" width="496" height="58" rx="8" ry="8" fill="#0b4a8f" stroke="#08376b" stroke-width="2"/>\n'
        '  <text x="250" y="37" fill="#ffffff" font-family="Segoe UI, -apple-system, BlinkMacSystemFont, Arial, sans-serif" '
        'font-size="19" text-anchor="middle">Click here to help with spare agent usage</text>\n'
        '</svg>\n'
    )
    (assets_dir / "help-cta.svg").write_text(help_cta_svg, encoding="utf-8", newline="\n")

    render_site_social_cards(
        docs_dir,
        {
            "audits": total_n,
            "findings": finding_n,
            "clean": clean_n,
            "open_queue": len(open_backlog),
        },
    )
    for rec in records:
        render_audit_social_card(docs_dir, rec)

    (docs_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {PAGES_BASE_URL}/sitemap.xml\n",
        encoding="utf-8",
        newline="\n",
    )
    (docs_dir / f"{INDEXNOW_KEY}.txt").write_text(f"{INDEXNOW_KEY}\n", encoding="utf-8", newline="\n")

    # 5. Sitemap (with accurate ISO-8601 <lastmod>) and Atom feed
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today_ymd = now_iso[:10]
    audit_dates = [str(r.get("published_at_utc") or "")[:10] for r in records if len(str(r.get("published_at_utc") or "")) >= 10]
    latest_ymd = max(audit_dates) if audit_dates else today_ymd
    url_entries: list[tuple[str, str]] = [
        (f"{PAGES_BASE_URL}/", latest_ymd),
        (f"{PAGES_BASE_URL}/queue/", latest_ymd),
        (f"{PAGES_BASE_URL}/help/", latest_ymd),
        (f"{PAGES_BASE_URL}/donate/", latest_ymd),
        (f"{PAGES_BASE_URL}/contributors/", latest_ymd),
        (f"{PAGES_BASE_URL}/journals/", latest_ymd),
        (f"{PAGES_BASE_URL}/subfields/", latest_ymd),
        (f"{PAGES_BASE_URL}/institutions/", latest_ymd),
        (f"{PAGES_BASE_URL}/methods/", latest_ymd),
        (f"{PAGES_BASE_URL}/authors/", latest_ymd),
        (f"{PAGES_BASE_URL}/editors/", latest_ymd),
        (f"{PAGES_BASE_URL}/roster/", latest_ymd),
    ] + [
        (
            f"{PAGES_BASE_URL}/audits/{r['work_id']}/",
            str(r.get("published_at_utc") or "")[:10] or today_ymd,
        )
        for r in records
    ]
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(
            f"  <url><loc>{html.escape(u)}</loc><lastmod>{html.escape(lm)}</lastmod></url>\n"
            for u, lm in url_entries
        )
        + "</urlset>\n"
    )
    (docs_dir / "sitemap.xml").write_text(sitemap, encoding="utf-8", newline="\n")
    feed_entries = []
    for r in records[:30]:
        wid = html.escape(r["work_id"])
        feed_entries.append(
            f"  <entry><id>{PAGES_BASE_URL}/audits/{wid}/</id>"
            f"<title>{html.escape(r['effective_verdict'])}: {html.escape(r['title'])}</title>"
            f"<updated>{html.escape(r['published_at_utc'] or now_iso)}</updated>"
            f"<link href=\"{PAGES_BASE_URL}/audits/{wid}/\"/></entry>\n"
        )
    feed = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        f"  <title>Academic Audit Feed</title>\n  <id>{PAGES_BASE_URL}/</id>\n  <updated>{now_iso}</updated>\n"
        + "".join(feed_entries)
        + "</feed>\n"
    )
    (docs_dir / "feed.xml").write_text(feed, encoding="utf-8", newline="\n")

    return {
        "audits": total_n,
        "findings": finding_n,
        "clean": clean_n,
        "authors_tracked": len(author_rows_all),
        "editors_tracked": len(editor_rows_all),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render academic-audit catalog, static pages, and CSV/JSONL rollups.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--min-actor-papers", type=int, default=5)
    args = parser.parse_args(argv)
    stats_out = render_site(Path(args.root), min_actor_papers=args.min_actor_papers)
    print(json.dumps(stats_out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
