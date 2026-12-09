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

PAGES_BASE_URL = "https://ambientchiefbridge-cmd.github.io/academic-audit"
REPO_URL = "https://github.com/ambientchiefbridge-cmd/academic-audit"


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
                "stratum": str(work_meta.get("stratum") or "stratified_random"),
                "overall_verdict": verdict,
                "effective_verdict": effective_verdict,
                "superseded_by_rebuttal": superseded,
                "rebuttal_count": len(rebuttals),
                "verdict_codes": codes,
                "published_at_utc": str(manifest.get("published_at_utc") or ""),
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


def _base_html(title: str, active_nav: str, body: str, depth: int = 0) -> str:
    prefix = "../" * depth
    nav_links = [
        ("index.html", "Overview"),
        ("journals/index.html", "Journals"),
        ("subfields/index.html", "Subfields"),
        ("institutions/index.html", "Institutions"),
        ("methods/index.html", "Taxonomy"),
        ("authors/index.html", "Authors (ORCID)"),
        ("editors/index.html", "Editors (JATS)"),
        ("roster/index.html", "Law Review Roster"),
    ]
    nav_html = " | ".join(
        f'<a href="{prefix}{href}"' + (' style="font-weight:bold;"' if name == active_nav else "") + f">{name}</a>"
        for href, name in nav_links
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Academic Audit</title>
<style>
body {{ font: 14.5px/1.55 'Segoe UI', Arial, sans-serif; color: #16181a; max-width: 1080px; margin: 0 auto; padding: 22px 18px; background: #fcfcfd; }}
nav.top {{ padding-bottom: 10px; border-bottom: 1px solid #d0d7de; margin-bottom: 18px; font-size: 13.5px; }}
nav.top a {{ color: #0b4a8f; text-decoration: none; }}
h1 {{ font-size: 24px; margin: 0 0 8px; }}
h2 {{ font-size: 18px; margin: 22px 0 8px; border-bottom: 1px solid #e1e4e8; padding-bottom: 4px; }}
.kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin: 14px 0 20px; }}
.kpi {{ border: 1px solid #d0d7de; background: #f6f8fa; padding: 12px 14px; border-radius: 4px; }}
.kpi .val {{ font-size: 24px; color: #0b4a8f; }}
.kpi .lbl {{ font-size: 12px; color: #555; }}
table {{ border-collapse: collapse; width: 100%; font-size: 13px; margin: 10px 0 18px; }}
th, td {{ border: 1px solid #d0d7de; padding: 6px 8px; text-align: left; vertical-align: top; }}
th {{ background: #eef2f5; }}
code {{ font: 12.5px Consolas, 'Courier New', monospace; background: #f0f2f4; padding: 1px 4px; }}
.note {{ background: #f4f7f9; border-left: 3px solid #0b4a8f; padding: 10px 12px; font-size: 13px; margin: 12px 0; }}
footer {{ margin-top: 28px; padding-top: 12px; border-top: 1px solid #d0d7de; font-size: 12px; color: #555; }}
</style>
</head>
<body>
<nav class="top">{nav_html}</nav>
{body}
<footer>
  Academic Audit static archive. Data and reports dedicated under CC0-1.0; verification kernel under Apache-2.0.
  All counts are strictly factual deterministic checks and carry audited denominators with Wilson 95% confidence intervals.
  Downloadable open data: <a href="{prefix}data/audits.jsonl">audits.jsonl</a>,
  <a href="{prefix}data/by_journal.csv">by_journal.csv</a>,
  <a href="{prefix}data/by_author_orcid.csv">by_author_orcid.csv</a>,
  <a href="{prefix}data/by_editor.csv">by_editor.csv</a>,
  <a href="{prefix}data/law_review_authors.csv">law_review_authors.csv</a>.
</footer>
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

    # 3. CATALOG.md
    total_n = len(records)
    finding_n = sum(1 for r in records if r["effective_verdict"] == "FINDING_CONFIRMED")
    clean_n = sum(1 for r in records if r["effective_verdict"] == "REPRODUCED_CLEAN")
    open_backlog = [w for w in works if w["id"] not in done_ids]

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
            "## Open stratified cohort backlog",
            "",
            "| Work ID | Track | Score | PMCID | Journal | Title |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    )
    for w in open_backlog[:60]:
        cat_lines.append(
            f"| `{w['id']}` | `{w['track']}` | {w.get('score', 0)} | `{w.get('pmcid', '')}` | "
            f"{str(w.get('journal_name', '')).replace('|', ' ')} | {str(w.get('title', '')).replace('|', ' ')[:95]} |"
        )
    (root / "CATALOG.md").write_text("\n".join(cat_lines) + "\n", encoding="utf-8", newline="\n")

    # 4. HTML pages
    ci_lo, ci_hi = wilson_ci(finding_n, total_n)
    audit_rows_html = []
    for r in records:
        wid = html.escape(r["work_id"])
        audit_rows_html.append(
            f"<tr><td><a href=\"audits/{wid}/index.html\"><code>{wid}</code></a></td>"
            f"<td><code>{html.escape(r['track'])}</code></td>"
            f"<td><code>{html.escape(r['effective_verdict'])}</code></td>"
            f"<td><code>{html.escape(', '.join(r['verdict_codes']))}</code></td>"
            f"<td>{html.escape(r['journal_name'])}</td>"
            f"<td><a href=\"audits/{wid}/index.html\">{html.escape(r['title'])}</a></td></tr>"
        )
    index_body = f"""<h1>Academic audit</h1>
<p>Crowdsourced, deterministic computational audits across seven open-access research tracks, including a &gt;10-year historical law review cohort (published 2015 or earlier). Every merged finding and clean control is independently verified by the base-branch forensic kernel against canonical public XML, archival PDFs, trial registries, or SHA-256 datasets and timestamped via RFC 3161.</p>
<div class="kpi-grid">
  <div class="kpi"><div class="val">{total_n}</div><div class="lbl">Verified audits (denominator)</div></div>
  <div class="kpi"><div class="val">{finding_n}</div><div class="lbl">Confirmed discrepancies</div></div>
  <div class="kpi"><div class="val">{clean_n}</div><div class="lbl">Clean reproduction controls</div></div>
  <div class="kpi"><div class="val">{100.0 * (finding_n / total_n) if total_n else 0.0:.1f}%</div><div class="lbl">Overall rate (95% CI {100.0 * ci_lo:.1f}%&ndash;{100.0 * ci_hi:.1f}%)</div></div>
  <div class="kpi"><div class="val">{len(open_backlog)}</div><div class="lbl">Open cohort queue</div></div>
</div>
<h2>Published audits</h2>
<table><thead><tr><th>Work ID</th><th>Track</th><th>Verdict</th><th>Codes</th><th>Journal</th><th>Title</th></tr></thead>
<tbody>{"".join(audit_rows_html) if audit_rows_html else '<tr><td colspan="6">No published audits yet.</td></tr>'}</tbody></table>
"""
    (docs_dir / "index.html").write_text(_base_html("Overview", "Overview", index_body, depth=0), encoding="utf-8", newline="\n")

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
        (pdir / "index.html").write_text(_base_html(nav_name, nav_name, body, depth=1), encoding="utf-8", newline="\n")

    # Methods / taxonomy page
    tax_trs = "".join(f"<tr><td><code>{html.escape(r['verdict_code'])}</code></td><td>{r['paper_count']}</td></tr>" for r in taxonomy_rows)
    methods_body = (
        f"<h1>Verdict taxonomy counts</h1><p>Distribution of deterministic kernel verdict codes across all verified audits. <a href=\"../data/by_taxonomy.csv\">Download CSV</a>.</p>"
        f"<table><thead><tr><th>Verdict code</th><th>Audited papers</th></tr></thead><tbody>{tax_trs or '<tr><td colspan=\"2\">No records yet.</td></tr>'}</tbody></table>"
    )
    (docs_dir / "methods").mkdir(parents=True, exist_ok=True)
    (docs_dir / "methods" / "index.html").write_text(_base_html("Taxonomy", "Taxonomy", methods_body, depth=1), encoding="utf-8", newline="\n")

    # Law Review Roster & >10-Year Historical Catalog page
    role_labels = {
        "sitting_judge": "Sitting judge",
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
  Political affiliation tags record verifiable public-record facts only: official congressional ballot party for sitting politicians, appointing executive party from Federal Judicial Center or state executive records for sitting judges (reflecting appointment history rather than judicial rulings), and confirmed partisan presidential administration service or primary ballot candidacy for professors. Career scholars with no partisan office or administration appointment are labeled <code>Unclassified</code>. Every cataloged article satisfies <code>pub_year &lt;= 2015</code> (&gt;10 years old). Download <a href="../data/law_review_authors.csv">law_review_authors.csv</a>.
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
      <option value="sitting_judge">Sitting judge</option>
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
    (docs_dir / "roster" / "index.html").write_text(_base_html("Law Review Roster", "Law Review Roster", roster_body, depth=1), encoding="utf-8", newline="\n")

    # 5. Sitemap and Atom feed
    urls = [
        f"{PAGES_BASE_URL}/",
        f"{PAGES_BASE_URL}/journals/",
        f"{PAGES_BASE_URL}/subfields/",
        f"{PAGES_BASE_URL}/institutions/",
        f"{PAGES_BASE_URL}/methods/",
        f"{PAGES_BASE_URL}/authors/",
        f"{PAGES_BASE_URL}/editors/",
        f"{PAGES_BASE_URL}/roster/",
    ] + [f"{PAGES_BASE_URL}/audits/{r['work_id']}/" for r in records]
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{html.escape(u)}</loc></url>\n" for u in urls)
        + "</urlset>\n"
    )
    (docs_dir / "sitemap.xml").write_text(sitemap, encoding="utf-8", newline="\n")

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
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
