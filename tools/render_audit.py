#!/usr/bin/env python3
"""Render an academic-audit report.md + proof.json + SVG diagrams + rebuttals to static GitHub Pages HTML."""
from __future__ import annotations

from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
from typing import Any
import urllib.parse

PAGES_BASE_URL = "https://academicaudit.site"
REPO_URL = "https://github.com/ambientchiefbridge-cmd/academic-audit"

_HEAD = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
_FENCE = re.compile(r"^\s{0,3}(```+|~~~+)(.*)$")
_SVG_IMG = re.compile(r"^!\[([^\]]*)\]\((diagrams/[A-Za-z0-9._-]+\.svg)\)\s*$")
_ITEM = re.compile(r"^(\s*)([-*]|\d+[.)])\s+(.*)$")


def sanitize_svg(svg_text: str) -> str:
    if "<svg" not in svg_text.lower():
        raise ValueError("SVG missing <svg root")
    cleaned = re.sub(r"<script\b[^>]*>.*?</script>", "", svg_text, flags=re.I | re.S)
    cleaned = re.sub(r"\son[a-z]+\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s>]+)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\b(?:xlink:)?href\s*=\s*\"https?://[^\"]*\"", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\b(?:xlink:)?href\s*=\s*'https?://[^']*'", "", cleaned, flags=re.I)
    return cleaned.strip()


def _inline_md(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", lambda m: f"<code>{m.group(1)}</code>", escaped)
    escaped = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        lambda m: f'<a href="{m.group(2)}" rel="noopener noreferrer">{m.group(1)}</a>',
        escaped,
    )
    return escaped


def _markdown_to_html(md_text: str, bundle_dir: Path) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    code_buf: list[str] = []
    in_ul = False

    def close_list() -> None:
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    for line in lines:
        if _FENCE.match(line):
            close_list()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                out.append(f"<pre><code>{html.escape(chr(10).join(code_buf))}</code></pre>")
                in_code = False
            continue
        if in_code:
            code_buf.append(line)
            continue

        stripped = line.strip()
        if not stripped:
            close_list()
            continue

        m_svg = _SVG_IMG.match(stripped)
        if m_svg:
            close_list()
            alt_text, rel_svg = m_svg.group(1), m_svg.group(2)
            svg_file = bundle_dir / rel_svg
            if svg_file.is_file():
                svg_clean = sanitize_svg(svg_file.read_text(encoding="utf-8"))
                out.append(
                    f'<figure class="diagram">{svg_clean}<figcaption>{html.escape(alt_text)}</figcaption></figure>'
                )
            continue

        m_head = _HEAD.match(line)
        if m_head:
            close_list()
            lvl = min(6, len(m_head.group(1)))
            if lvl == 1:
                continue  # Title rendered in header card
            out.append(f"<h{lvl}>{_inline_md(m_head.group(2))}</h{lvl}>")
            continue

        m_item = _ITEM.match(line)
        if m_item:
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{_inline_md(m_item.group(3))}</li>")
            continue

        close_list()
        out.append(f"<p>{_inline_md(stripped)}</p>")

    close_list()
    if in_code:
        out.append(f"<pre><code>{html.escape(chr(10).join(code_buf))}</code></pre>")
    return "\n".join(out)


def _load_rebuttals(bundle_dir: Path) -> list[dict[str, Any]]:
    reb_root = bundle_dir / "rebuttals"
    items: list[dict[str, Any]] = []
    if not reb_root.is_dir():
        return items
    for d in sorted(reb_root.iterdir()):
        rj = d / "rebuttal.json"
        rm = d / "rebuttal.md"
        if d.is_dir() and rj.is_file():
            try:
                data = json.loads(rj.read_text(encoding="utf-8"))
                data["_md_text"] = rm.read_text(encoding="utf-8") if rm.is_file() else ""
                items.append(data)
            except (OSError, json.JSONDecodeError):
                continue
    return items


def render_audit(root: Path, work_id: str, model_name: str = "") -> Path:
    bundle_dir = root / "audits" / work_id
    proof = json.loads((bundle_dir / "proof.json").read_text(encoding="utf-8"))
    snapshot = json.loads((bundle_dir / "source_snapshot.json").read_text(encoding="utf-8"))
    report_md = (bundle_dir / "report.md").read_text(encoding="utf-8")
    work_meta = proof.get("work_meta") or {}

    title = str(work_meta.get("title") or work_id)
    doi = str(work_meta.get("doi") or "")
    pmcid = str(work_meta.get("pmcid") or "")
    journal = str(work_meta.get("journal_name") or "")
    track = str(proof.get("track") or "")
    verdict = str(proof.get("overall_verdict") or "")
    codes = sorted({str(c.get("claimed_verdict") or "") for c in (proof.get("checks") or []) if c.get("claimed_verdict")})
    mf_path = bundle_dir / "manifest.json"
    pub_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if mf_path.is_file():
        try:
            mf_pub = str(json.loads(mf_path.read_text(encoding="utf-8")).get("published_at_utc") or "")
            if len(mf_pub) >= 10:
                pub_date = mf_pub[:10]
        except (OSError, json.JSONDecodeError):
            pass

    editors = work_meta.get("editors") or []
    editor_str = ", ".join(str(e.get("name") or "") for e in editors if e.get("name")) or "Not listed in JATS XML"
    timeline = work_meta.get("review_timeline") or {}
    turnaround = timeline.get("turnaround_days")
    turnaround_str = f"{turnaround} days" if turnaround is not None else "Not listed"

    tproof_path = bundle_dir / "timestamp_proof.json"
    ts_sha = ""
    if tproof_path.is_file():
        tproof = json.loads(tproof_path.read_text(encoding="utf-8"))
        ts_sha = str(tproof.get("payload_sha256") or "")

    # Build checks summary table
    check_rows: list[str] = []
    for chk in proof.get("checks") or []:
        cid = html.escape(str(chk.get("id") or ""))
        ctype = html.escape(str(chk.get("check_type") or ""))
        cv = html.escape(str(chk.get("claimed_verdict") or ""))
        loc = chk.get("source_locator") or {}
        quote = html.escape(str(loc.get("verbatim_quote") or "")[:180])
        summary = html.escape(str(chk.get("counterfactual_summary") or ""))
        check_rows.append(
            f"<tr><td><code>{cid}</code></td><td><code>{ctype}</code></td>"
            f"<td><code>{cv}</code></td><td>{quote}</td><td>{summary}</td></tr>"
        )

    rebuttals = _load_rebuttals(bundle_dir)
    rebuttal_html = ""
    if rebuttals:
        cards = []
        for rb in rebuttals:
            rid = html.escape(str(rb.get("rebuttal_id") or ""))
            rtype = html.escape(str(rb.get("rebuttal_type") or ""))
            outc = html.escape(str(rb.get("claimed_outcome") or ""))
            body = _markdown_to_html(str(rb.get("_md_text") or ""), bundle_dir)
            cards.append(
                f'<section class="rebuttal-card"><h3>Rebuttal <code>{rid}</code> ({rtype}): <code>{outc}</code></h3>{body}</section>'
            )
        rebuttal_html = '<div class="rebuttals-banner"><h2>Verified author and third-party rebuttals</h2>' + "".join(cards) + "</div>"

    rebuttal_issue_url = (
        f"{REPO_URL}/issues/new?template=rebuttal.yml&title="
        + urllib.parse.quote(f"[REBUTTAL] {work_id}")
    )

    body_html = _markdown_to_html(report_md, bundle_dir)
    badge_class = "badge-clean" if verdict == "REPRODUCED_CLEAN" else "badge-finding"
    verdict_label = "Reproduced Clean" if verdict == "REPRODUCED_CLEAN" else "Finding Confirmed"
    social_title = f"{verdict_label}: {title}"
    codes_join = ", ".join(codes) if codes else verdict
    social_desc = (
        f"Machine-verified computational audit ({work_id}, {track})"
        + (f" in {journal}" if journal else "")
        + f". Verdict codes: {codes_join}. Checked against canonical public sources under CC0-1.0."
    )
    social_img_url = f"{PAGES_BASE_URL}/assets/audits/{work_id}.png?v=1"
    social_img_alt = f"Academic Audit {verdict_label} card for {work_id}: {title}"

    canonical_url = f"{PAGES_BASE_URL}/audits/{work_id}/"
    about_work: dict[str, Any] = {
        "@type": "ScholarlyArticle",
        "name": title,
    }
    if doi:
        about_work["identifier"] = f"https://doi.org/{doi}"
        about_work["sameAs"] = f"https://doi.org/{doi}"
    if journal:
        about_work["isPartOf"] = {"@type": "Periodical", "name": journal}

    json_ld = json.dumps(
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "TechArticle",
                    "headline": f"Computational audit: {title}",
                    "description": social_desc,
                    "identifier": work_id,
                    "datePublished": pub_date,
                    "url": canonical_url,
                    "mainEntityOfPage": canonical_url,
                    "image": social_img_url,
                    "isAccessibleForFree": True,
                    "license": "https://creativecommons.org/publicdomain/zero/1.0/",
                    "author": {"@type": "Organization", "name": "Academic Audit", "url": f"{PAGES_BASE_URL}/"},
                    "about": about_work,
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {
                            "@type": "ListItem",
                            "position": 1,
                            "name": "Academic Audit",
                            "item": f"{PAGES_BASE_URL}/",
                        },
                        {
                            "@type": "ListItem",
                            "position": 2,
                            "name": f"Audit {work_id}",
                            "item": canonical_url,
                        },
                    ],
                },
            ],
        },
        ensure_ascii=False,
    )

    page_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Audit {html.escape(work_id)} | Academic Audit</title>
<link rel="canonical" href="{html.escape(canonical_url, quote=True)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="sitemap" type="application/xml" title="Sitemap" href="{PAGES_BASE_URL}/sitemap.xml">
<link rel="alternate" type="application/atom+xml" title="Academic Audit Feed" href="{PAGES_BASE_URL}/feed.xml">
<meta name="citation_title" content="Computational audit: {html.escape(title)}">
<meta name="citation_author" content="Academic Audit">
<meta name="citation_publication_date" content="{pub_date}">
<meta name="citation_public_url" content="{html.escape(canonical_url, quote=True)}">
<meta name="description" content="{html.escape(social_desc, quote=True)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Academic Audit">
<meta property="og:title" content="{html.escape(social_title, quote=True)}">
<meta property="og:description" content="{html.escape(social_desc, quote=True)}">
<meta property="og:url" content="{PAGES_BASE_URL}/audits/{html.escape(work_id)}/">
<meta property="og:image" content="{html.escape(social_img_url, quote=True)}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(social_img_alt, quote=True)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(social_title, quote=True)}">
<meta name="twitter:description" content="{html.escape(social_desc, quote=True)}">
<meta name="twitter:image" content="{html.escape(social_img_url, quote=True)}">
<meta name="twitter:image:alt" content="{html.escape(social_img_alt, quote=True)}">
<script type="application/ld+json">{json_ld}</script>
<style>
body {{ font: 15px/1.55 Georgia, 'Times New Roman', serif; color: #16181a; max-width: 920px; margin: 0 auto; padding: 24px 18px; background: #fcfcfd; }}
nav.crumb {{ font: 13px/1.6 'Segoe UI', Arial, sans-serif; margin-bottom: 14px; color: #555; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; padding-bottom: 10px; border-bottom: 1px solid #d0d7de; }}
nav.crumb a {{ color: #0b4a8f; text-decoration: none; }}
nav.crumb .nav-actions {{ display: flex; gap: 8px; flex-wrap: wrap; }}
nav.crumb a.pill {{ background: #0f2744; color: #fff; padding: 4px 10px; border-radius: 4px; font-size: 12.5px; }}
nav.crumb a.pill-donate {{ background: #fff; color: #0f2744; border: 1px solid #0f2744; }}
header.cover {{ border: 1px solid #cfd8dc; background: #f4f7f9; padding: 16px 18px; border-radius: 4px; margin-bottom: 20px; }}
header.cover h1 {{ font: 22px/1.28 'Segoe UI', Arial, sans-serif; margin: 0 0 10px; }}
.center-cta-wrap {{ text-align: center; margin: 18px auto 22px; padding: 4px 0; font-family: 'Segoe UI', Arial, sans-serif; }}
a.cta-mega {{ display: inline-block; background: #0b4a8f; color: #ffffff; font: 18px/1.3 'Segoe UI', system-ui, -apple-system, Arial, sans-serif; padding: 14px 28px; border-radius: 7px; border: 2px solid #08376b; text-decoration: none; box-shadow: 0 3px 10px rgba(15, 39, 68, 0.16); }}
a.cta-mega:hover, a.cta-mega:focus {{ background: #0f2744; border-color: #0f2744; }}
.cta-sub {{ display: block; font-size: 12.5px; color: #52606d; margin-top: 7px; }}
.badge {{ display: inline-block; font: 12px/1 'Segoe UI', Arial, sans-serif; padding: 4px 8px; border-radius: 3px; letter-spacing: 0.03em; }}
.badge-finding {{ background: #fdecea; color: #8c1d18; border: 1px solid #f5c2c0; }}
.badge-clean {{ background: #e6f4ea; color: #137333; border: 1px solid #b7e1cd; }}
table.meta, table.checks {{ border-collapse: collapse; width: 100%; font: 13px/1.4 'Segoe UI', Arial, sans-serif; margin: 12px 0; }}
table.meta th, table.meta td, table.checks th, table.checks td {{ border: 1px solid #d0d7de; padding: 6px 8px; text-align: left; vertical-align: top; }}
table.meta th, table.checks th {{ background: #eef2f5; }}
h2, h3 {{ font-family: 'Segoe UI', Arial, sans-serif; color: #111; margin-top: 22px; }}
h2 {{ font-size: 18px; border-bottom: 1px solid #d0d7de; padding-bottom: 4px; }}
code {{ font: 13px Consolas, 'Courier New', monospace; background: #f0f2f4; padding: 1px 4px; border-radius: 2px; }}
pre {{ background: #f6f8fa; border: 1px solid #d0d7de; padding: 10px 12px; overflow-x: auto; font-size: 12.5px; }}
figure.diagram {{ margin: 16px 0; padding: 12px; border: 1px solid #d0d7de; background: #fff; text-align: center; }}
figure.diagram svg {{ max-width: 100%; height: auto; }}
figure.diagram figcaption {{ font: 12.5px/1.4 'Segoe UI', Arial, sans-serif; color: #444; margin-top: 8px; }}
.rebuttals-banner {{ border: 1px solid #90caf9; background: #e3f2fd; padding: 12px 16px; border-radius: 4px; margin: 16px 0; }}
.rebuttal-card {{ background: #fff; border: 1px solid #bbdefb; padding: 10px 14px; margin-top: 10px; }}
footer {{ margin-top: 28px; padding-top: 12px; border-top: 1px solid #d0d7de; font: 12.5px/1.5 'Segoe UI', Arial, sans-serif; color: #444; }}
</style>
</head>
<body>
<nav class="crumb">
  <div><a href="../../index.html">Academic Audit</a> / <a href="../../journals/index.html">Journals</a> / <a href="../../authors/index.html">Authors</a> / <a href="../../editors/index.html">Editors</a> / <a href="../../roster/index.html">Law Review Roster</a> / <a href="../../contributors/index.html">Contributors</a> / <code>{html.escape(work_id)}</code></div>
  <div class="nav-actions"><a class="pill" href="../../help/index.html">Point your agent</a><a class="pill pill-donate" href="../../donate/index.html">Donate</a></div>
</nav>
<header class="cover">
  <span class="badge {badge_class}">{html.escape(verdict)}</span>
  <h1>{html.escape(title)}</h1>
  <table class="meta">
    <tr><th>Work ID</th><td><code>{html.escape(work_id)}</code></td><th>Track</th><td><code>{html.escape(track)}</code></td></tr>
    <tr><th>DOI / PMCID</th><td><code>{html.escape(doi)}</code> / <code>{html.escape(pmcid)}</code></td><th>Journal</th><td>{html.escape(journal)}</td></tr>
    <tr><th>Verdict codes</th><td><code>{html.escape(", ".join(codes))}</code></td><th>JATS handling editor</th><td>{html.escape(editor_str)}</td></tr>
    <tr><th>Review turnaround</th><td>{html.escape(turnaround_str)}</td><th>RFC 3161 bundle SHA-256</th><td><code>{html.escape(ts_sha or "pending timestamp")}</code></td></tr>
  </table>
  <p style="font: 12.5px/1.4 'Segoe UI', Arial, sans-serif; margin: 8px 0 0;">
    This record reports deterministic computational checks against canonical public sources and alleges no personal intent.
    <a href="{rebuttal_issue_url}" rel="noopener noreferrer">Submit an author rebuttal, raw data, or erratum notice</a>.
  </p>
</header>
<div class="center-cta-wrap">
  <a class="cta-mega" href="../../help/index.html">Click here to help with spare agent usage</a>
  <span class="cta-sub">Point Claude Code, Codex, Antigravity, or Cursor at the open queue, add open-access papers to the repo, or check any paper you hold rights to.</span>
</div>
{rebuttal_html}
<h2>Machine-verified check summary</h2>
<table class="checks">
  <thead><tr><th>Check ID</th><th>Kernel engine</th><th>Verdict</th><th>Canonical quote anchor</th><th>Counterfactual / summary</th></tr></thead>
  <tbody>{"".join(check_rows)}</tbody>
</table>
{body_html}
<footer>
  Generated by <code>academic-audit</code> ({html.escape(model_name or "local")}). Audit record and diagrams dedicated under CC0-1.0; verification kernel and scripts licensed under Apache-2.0.
  Canonical sources captured: {len(snapshot.get("sources") or [])}.
</footer>
</body>
</html>
"""
    out_dir = root / "docs" / "audits" / work_id
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "index.html"
    out_path.write_text(page_html, encoding="utf-8", newline="\n")
    return out_path
