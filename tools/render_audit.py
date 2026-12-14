#!/usr/bin/env python3
"""Render an academic-audit report.md + proof.json + SVG diagrams + rebuttals to readable static HTML."""
from __future__ import annotations

from datetime import datetime, timezone
import difflib
import html
import json
from pathlib import Path
import re
import sys
from typing import Any
import urllib.parse

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from plain_summary import resolve_plain_summary  # noqa: E402
from scope_metadata import infer_examination_scope  # noqa: E402

PAGES_BASE_URL = "https://academicaudit.site"
REPO_URL = "https://github.com/ambientchiefbridge-cmd/academic-audit"

_HEAD = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
_FENCE = re.compile(r"^\s{0,3}(```+|~~~+)(.*)$")
_SVG_IMG = re.compile(r"^!\[([^\]]*)\]\((diagrams/[A-Za-z0-9._-]+\.svg)\)\s*$")
_ITEM = re.compile(r"^(\s*)([-*]|\d+[.)])\s+(.*)$")

_DROP_SECTION_RE = re.compile(
    r"^\s*license\s*(?:&|and)\s*ai[- ]assistance\s+disclosure\s*$",
    re.IGNORECASE,
)
_BOILERPLATE_SENTENCE_RE = re.compile(
    r"(?:verify_rebuttal\.py|\[REBUTTAL\]|counter-proof under the repository|"
    r"^(?:This\s+finding\s+documents.*?;\s*)?it\s+(?:makes\s+no\s+(?:claim|assertion)|does\s+not\s+(?:assert|allege|infer)\s+(?:author\s+|personal\s+)?intent)\b|"
    r"^\s*(?:Authors|Editors|Journal\s+editors|If\s+(?:the\s+authors|a\s+contributor)|Any\s+contributor)\b.*?(?:rebuttal|counter-?proof|corrigendum|erratum))",
    re.IGNORECASE,
)
_TRAILING_INTENT_CLAUSE_RE = re.compile(
    r"(?:,\s*and\s+(?:it\s+)?(?:makes\s+no\s+(?:claim|assertion)\s+(?:about|of|regarding)\s+(?:author|personal)\s+intent|"
    r"alleges\s+no\s+(?:author|personal)\s+intent|does\s+not\s+(?:assert|infer|allege)\s+(?:author\s+|personal\s+)?intent)|"
    r"\s+without\s+inferring\s+(?:author\s+|personal\s+|how\s+the\s+table\s+assembly\s+error\s+occurred|intent)[^.]*|"
    r"\s+or\s+(?:allege|infer)\s+(?:author\s+|personal\s+)?intent|"
    r";\s*it\s+does\s+not\s+assert\s+intent)",
    re.IGNORECASE,
)


def sanitize_svg(svg_text: str) -> str:
    if "<svg" not in svg_text.lower():
        raise ValueError("SVG missing <svg root")
    cleaned = re.sub(r"<script\b[^>]*>.*?</script>", "", svg_text, flags=re.I | re.S)
    cleaned = re.sub(r"\son[a-z]+\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s>]+)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\b(?:xlink:)?href\s*=\s*\"https?://[^\"]*\"", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\b(?:xlink:)?href\s*=\s*'https?://[^']*'", "", cleaned, flags=re.I)
    return cleaned.strip()


def _strip_boilerplate_sentences(paragraph: str) -> str:
    """Remove repetitive per-audit legal/intent/rebuttal disclaimer sentences while keeping real scope notes."""
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'`(])", paragraph.strip())
    kept: list[str] = []
    for sent in sentences:
        s = sent.strip()
        if not s:
            continue
        if _BOILERPLATE_SENTENCE_RE.search(s):
            continue
        s = _TRAILING_INTENT_CLAUSE_RE.sub("", s).strip()
        s = re.sub(r"\s+([.,;:])", r"\1", s)
        s = re.sub(r",\s*\.", ".", s)
        if s and s[-1] not in ".!?":
            s += "."
        if s and len(s) > 3:
            kept.append(s)
    return " ".join(kept).strip()


def _clean_report_markdown_for_reading(md_text: str) -> str:
    """Drop per-audit License & AI-Assistance sections and repetitive disclaimer sentences for clean reading."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    skip_section = False
    section_heading_idx: int | None = None
    section_has_body = False

    def flush_empty_heading() -> None:
        nonlocal section_heading_idx, section_has_body
        if section_heading_idx is not None and not section_has_body:
            del out[section_heading_idx:]
        section_heading_idx = None
        section_has_body = False

    for line in lines:
        if _FENCE.match(line):
            if not skip_section:
                in_code = not in_code
                out.append(line)
                section_has_body = True
            continue
        if in_code:
            out.append(line)
            continue

        m_head = _HEAD.match(line)
        if m_head:
            lvl = len(m_head.group(1))
            htitle = m_head.group(2).strip()
            if lvl <= 2:
                flush_empty_heading()
                if _DROP_SECTION_RE.match(htitle):
                    skip_section = True
                    continue
                skip_section = False
                section_heading_idx = len(out)
                section_has_body = False
                out.append(line)
                continue
            if not skip_section:
                out.append(line)
                section_has_body = True
            continue

        if skip_section:
            continue

        stripped = line.strip()
        if not stripped:
            out.append("")
            continue
        if _SVG_IMG.match(stripped) or _ITEM.match(line):
            out.append(line)
            section_has_body = True
            continue

        cleaned_para = _strip_boilerplate_sentences(stripped)
        if cleaned_para:
            out.append(cleaned_para)
            section_has_body = True

    flush_empty_heading()
    return "\n".join(out).strip() + "\n"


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
                continue  # Title rendered in article header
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


def _format_authors_line(authors: list[dict[str, Any]]) -> str:
    names = [str(a.get("name") or "").strip() for a in authors if str(a.get("name") or "").strip()]
    if not names:
        return ""
    if len(names) <= 6:
        return ", ".join(names)
    return ", ".join(names[:6]) + ", et al."


_SBS_TOKEN_RE = re.compile(r"[A-Za-z0-9']+|\s+|[^A-Za-z0-9'\s]+")
_SBS_WORD_RE = re.compile(r"^[A-Za-z0-9']+$")


def _highlight_shared_runs(left_text: str, right_text: str, min_run: int = 4) -> tuple[str, str]:
    """Return HTML-escaped (left_html, right_html) with shared contiguous word runs wrapped in <mark class=\"overlap-hl\">."""
    l_tokens = _SBS_TOKEN_RE.findall(left_text)
    r_tokens = _SBS_TOKEN_RE.findall(right_text)

    l_word_pos: list[int] = []
    l_words: list[str] = []
    for idx, tok in enumerate(l_tokens):
        if _SBS_WORD_RE.match(tok):
            l_word_pos.append(idx)
            l_words.append(tok.lower())

    r_word_pos: list[int] = []
    r_words: list[str] = []
    for idx, tok in enumerate(r_tokens):
        if _SBS_WORD_RE.match(tok):
            r_word_pos.append(idx)
            r_words.append(tok.lower())

    l_marks = [False] * len(l_tokens)
    r_marks = [False] * len(r_tokens)

    if l_words and r_words:
        sm = difflib.SequenceMatcher(None, l_words, r_words, autojunk=False)
        for blk in sm.get_matching_blocks():
            if blk.size < max(1, int(min_run)):
                continue
            l_start = l_word_pos[blk.a]
            l_end = l_word_pos[blk.a + blk.size - 1]
            for ti in range(l_start, l_end + 1):
                l_marks[ti] = True
            r_start = r_word_pos[blk.b]
            r_end = r_word_pos[blk.b + blk.size - 1]
            for ti in range(r_start, r_end + 1):
                r_marks[ti] = True

    def _render_marked(tokens: list[str], marks: list[bool]) -> str:
        out: list[str] = []
        in_mark = False
        for tok, flag in zip(tokens, marks):
            if flag and not in_mark:
                out.append('<mark class="overlap-hl">')
                in_mark = True
            elif not flag and in_mark:
                out.append("</mark>")
                in_mark = False
            out.append(html.escape(tok))
        if in_mark:
            out.append("</mark>")
        return "".join(out)

    return _render_marked(l_tokens, l_marks), _render_marked(r_tokens, r_marks)


_ELEM_MENTION_RE = re.compile(
    r"\b(?:(?P<pre_s>S\d+[a-z]?)\s+(?P<pre_kind>Table|Figure|Fig\.?)\b|"
    r"(?P<supp>Supplementary\s+)?(?P<kind>Table|Figure|Fig\.?)\s+(?P<num>S?\d{1,2}[a-z]?)\b)",
    re.IGNORECASE,
)


def _extract_affected_elements(proof: dict[str, Any], plain_summary: str = "") -> list[str]:
    """Return deduplicated affected figures/tables (e.g. 'Figure 1f', 'Table 1') for confirmed discrepancies."""
    if str(proof.get("overall_verdict") or "") == "REPRODUCED_CLEAN":
        return []
    seen: set[str] = set()
    ordered: list[str] = []

    def _add(raw: str) -> None:
        lbl = " ".join(str(raw or "").split()).strip()
        if not lbl:
            return
        key = lbl.lower()
        if key not in seen:
            seen.add(key)
            ordered.append(lbl)

    def _scan_text(blob: str) -> None:
        for m in _ELEM_MENTION_RE.finditer(blob or ""):
            if m.group("pre_s"):
                kind = "Table" if "table" in m.group("pre_kind").lower() else "Figure"
                _add(f"{kind} {m.group('pre_s').upper()}")
                continue
            num_part = m.group("num") or ""
            digits = re.match(r"S?(\d+)", num_part, re.IGNORECASE)
            if digits and int(digits.group(1)) > 30:
                continue
            is_supp = bool(m.group("supp"))
            kind = "Table" if "table" in (m.group("kind") or "").lower() else "Figure"
            norm = f"{'Supplementary ' if is_supp else ''}{kind} {num_part}"
            _add(norm)

    for el in proof.get("affected_elements") or []:
        _add(str(el))

    for chk in proof.get("checks") or []:
        if not isinstance(chk, dict):
            continue
        if str(chk.get("claimed_verdict") or "") in ("", "REPRODUCED_CLEAN"):
            continue
        for el in chk.get("affected_elements") or []:
            _add(str(el))
        loc = chk.get("source_locator") or {}
        _scan_text(str(loc.get("verbatim_quote") or ""))
        _scan_text(str(chk.get("counterfactual_summary") or ""))
        xp = str(loc.get("xpath") or "")
        m_tw = re.search(r"table-wrap\[@id=['\"](?:tbl|table|t)[-_]?(\d{1,2}[a-z]?)['\"]\]", xp, flags=re.IGNORECASE)
        if m_tw:
            _add(f"Table {m_tw.group(1)}")
        m_fg = re.search(r"fig\[@id=['\"](?:fig|f)[-_]?(\d{1,2}[a-z]?)['\"]\]", xp, flags=re.IGNORECASE)
        if m_fg:
            _add(f"Figure {m_fg.group(1)}")

    if not ordered and plain_summary:
        _scan_text(plain_summary)

    return ordered[:10]


def _render_numbered_code_html(code_text: str, line_start: int | None, highlight_terms: list[str] | None = None) -> str:
    """Render monospace line-numbered repository code snippet with optional matched-term highlighting."""
    lines = str(code_text or "").replace("\r\n", "\n").splitlines()
    start_n = int(line_start) if line_start is not None else 1
    terms = [str(t).strip() for t in (highlight_terms or []) if str(t).strip()]
    rendered_lines: list[str] = []
    for idx, ln in enumerate(lines, start=start_n):
        esc_ln = html.escape(ln)
        for term in terms:
            esc_term = html.escape(term)
            if esc_term and esc_term in esc_ln:
                esc_ln = esc_ln.replace(esc_term, f'<mark class="overlap-hl">{esc_term}</mark>')
        rendered_lines.append(f'<span class="sbs-ln">{idx:>4}</span> {esc_ln}')
    return "\n".join(rendered_lines)


def _build_side_by_side_exhibits(
    proof: dict[str, Any],
    snapshot: dict[str, Any] | None = None,
    cache_dir: Path | None = None,
) -> str:
    """Build deterministic two-column side-by-side comparison exhibits for textual/legal/citation/code checks."""
    snap_by_id = {
        str(s.get("id") or ""): s
        for s in ((snapshot or {}).get("sources") or [])
        if isinstance(s, dict) and s.get("id")
    }
    cards: list[str] = []
    for idx, chk in enumerate(proof.get("checks") or [], start=1):
        if not isinstance(chk, dict):
            continue
        ctype = str(chk.get("check_type") or "").strip().lower()
        if ctype not in {
            "law_review_overlap",
            "bluebook_footnote_laundering",
            "legal_authority_misquotation",
            "spinbot_plagiarism",
            "citation_claim_integrity",
            "legal_coi_and_recycling",
            "paper_code_drift",
        }:
            continue
        loc = chk.get("source_locator") or {}
        params = chk.get("params") or {}
        falsif = chk.get("falsification_checks") or {}
        cid = str(chk.get("id") or f"check_{idx}")
        verdict_code = str(chk.get("claimed_verdict") or "")

        if ctype == "paper_code_drift":
            left_text = str(loc.get("verbatim_quote") or params.get("paper_quote") or "").strip()
            repo = str(params.get("repo") or "").strip()
            sha = str(params.get("commit_sha") or "").strip().lower()
            fpath = str(params.get("file_path") or params.get("script_path") or "").strip().lstrip("/")
            ls = params.get("line_start")
            le = params.get("line_end")
            code_snip = str(params.get("code_snippet") or falsif.get("code_snippet") or "").strip()
            if not code_snip and cache_dir is not None:
                csid = str(params.get("code_source_id") or "")
                s_entry = snap_by_id.get(csid) or {}
                lfile = str(s_entry.get("local_file") or "")
                if lfile and (cache_dir / lfile).is_file():
                    raw_lines = (cache_dir / lfile).read_text(encoding="utf-8", errors="replace").splitlines()
                    l0 = max(1, int(ls)) if ls is not None else 1
                    l1 = min(len(raw_lines), int(le)) if le is not None else min(len(raw_lines), l0 + 25)
                    code_snip = "\n".join(raw_lines[l0 - 1 : l1])
            if not code_snip and str(params.get("mode") or "").lower() == "missing_release_artifact":
                globs = ", ".join(str(g) for g in (params.get("expected_artifact_globs") or []))
                code_snip = f"Script present: {fpath}\nExpected artifact globs absent at commit {sha[:10]}: {globs}"
            if len(left_text) < 10 or not code_snip:
                continue
            permalink = ""
            if repo and len(sha) == 40 and fpath:
                base_url = f"https://github.com/{repo}/blob/{sha}/{fpath}"
                if ls is not None:
                    l_frag = f"#L{int(ls)}" if (le is None or int(le) == int(ls)) else f"#L{int(ls)}-L{int(le)}"
                    permalink = base_url + l_frag
                else:
                    permalink = base_url
            hl_terms = list(params.get("present_excluded_items") or params.get("paper_excluded_items") or []) + list(
                params.get("required_code_substrings") or []
            )
            code_html = _render_numbered_code_html(code_snip, ls, highlight_terms=hl_terms)
            line_tag = f":L{int(ls)}-L{int(le)}" if (ls is not None and le is not None) else (f":L{int(ls)}" if ls is not None else "")
            right_head_lbl = f"{fpath}{line_tag}" if fpath else "Pinned repository code"
            if permalink:
                right_head_html = (
                    f'{html.escape(right_head_lbl)} &middot; '
                    f'<a href="{html.escape(permalink, quote=True)}" rel="noopener noreferrer">'
                    f'{html.escape(repo)}@{html.escape(sha[:10])}</a>'
                )
            else:
                right_head_html = html.escape(right_head_lbl)
            summary_note = str(chk.get("counterfactual_summary") or "").strip()
            note_html = f'<p class="sbs-note">{html.escape(summary_note)}</p>' if summary_note else ""
            cards.append(
                '<div class="sbs-card">'
                f'<div class="sbs-card-head"><span>Exhibit {len(cards) + 1} &middot; <code>{html.escape(cid)}</code></span>'
                f'<code>{html.escape(verdict_code or ctype)}</code></div>'
                '<div class="sbs-grid">'
                f'<div class="sbs-col"><div class="sbs-col-head">Audited paper claim</div><div class="sbs-text">{html.escape(left_text)}</div></div>'
                f'<div class="sbs-col"><div class="sbs-col-head">{right_head_html}</div><pre class="sbs-code">{code_html}</pre></div>'
                "</div>"
                f"{note_html}"
                "</div>"
            )
            continue

        left_label = "Audited work passage"
        right_label = "Comparator source passage"
        min_run = 4
        left_text = str(loc.get("verbatim_quote") or "").strip()
        right_text = ""

        if ctype == "law_review_overlap":
            right_label = "Earlier comparator passage"
            right_text = str(params.get("prior_passage_quote") or falsif.get("prior_passage_quote") or "").strip()
        elif ctype == "bluebook_footnote_laundering":
            left_label = "Audited work footnote"
            right_label = "Earlier comparator footnote"
            min_run = 3
            right_text = str(
                params.get("prior_footnote_quote")
                or params.get("prior_passage_quote")
                or falsif.get("prior_footnote_quote")
                or ""
            ).strip()
        elif ctype == "legal_authority_misquotation":
            left_label = "Article quotation and citation"
            right_label = "Canonical judicial opinion"
            min_run = 3
            claimed_q = str(params.get("claimed_case_quote") or "").strip()
            if claimed_q and claimed_q not in left_text:
                left_text = f'{left_text}\n\nQuoted text: "{claimed_q}"'.strip()
            right_text = str(falsif.get("opinion_passage_quote") or "").strip()
        elif ctype == "spinbot_plagiarism":
            right_label = "Earlier source passage"
            min_run = 3
            right_text = str(falsif.get("prior_passage_quote") or "").strip()
        elif ctype == "citation_claim_integrity":
            left_label = "In-text citation claim"
            right_label = "Canonical cited work passage"
            min_run = 3
            right_text = str(params.get("cited_verbatim_quote") or falsif.get("cited_work_quote") or "").strip()
        elif ctype == "legal_coi_and_recycling":
            mode = str(params.get("mode") or "").strip().lower()
            if mode == "undisclosed_duplicate_or_brief_recycling":
                left_label = "Audited article text"
                right_label = "Earlier author work or brief"
                right_text = str(falsif.get("prior_work_quote") or "").strip()
            else:
                left_label = "Article case discussion"
                right_label = "Canonical opinion counsel record"
                min_run = 2
                right_text = str(falsif.get("canonical_attorneys_quote") or "").strip()

        if len(left_text) < 15 or len(right_text) < 15:
            continue

        left_html, right_html = _highlight_shared_runs(left_text, right_text, min_run=min_run)
        summary_note = str(chk.get("counterfactual_summary") or "").strip()
        note_html = f'<p class="sbs-note">{html.escape(summary_note)}</p>' if summary_note else ""
        cards.append(
            '<div class="sbs-card">'
            f'<div class="sbs-card-head"><span>Exhibit {len(cards) + 1} &middot; <code>{html.escape(cid)}</code></span>'
            f'<code>{html.escape(verdict_code or ctype)}</code></div>'
            '<div class="sbs-grid">'
            f'<div class="sbs-col"><div class="sbs-col-head">{html.escape(left_label)}</div><div class="sbs-text">{left_html}</div></div>'
            f'<div class="sbs-col"><div class="sbs-col-head">{html.escape(right_label)}</div><div class="sbs-text">{right_html}</div></div>'
            "</div>"
            f"{note_html}"
            "</div>"
        )

    if not cards:
        return ""
    return (
        '<section class="side-by-side-exhibit" aria-label="Side-by-side source comparison">'
        '<h2>Side-by-side source exhibits</h2>'
        '<p class="sbs-intro">Anchored side-by-side comparison of audited paper passages against canonical comparator sources or pinned repository code.</p>'
        + "".join(cards)
        + "</section>"
    )


def _load_latest_notification(root: Path, work_id: str) -> dict[str, Any] | None:
    log_path = root / "catalog" / "notifications_log.json"
    if not log_path.is_file():
        return None
    try:
        data = json.loads(log_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    latest: dict[str, Any] | None = None
    for ev in data.get("events") or []:
        if isinstance(ev, dict) and str(ev.get("work_id") or "") == work_id:
            latest = ev
    return latest


def render_audit(root: Path, work_id: str, model_name: str = "") -> Path:
    bundle_dir = root / "audits" / work_id
    proof = json.loads((bundle_dir / "proof.json").read_text(encoding="utf-8"))
    snapshot = json.loads((bundle_dir / "source_snapshot.json").read_text(encoding="utf-8"))
    report_md = (bundle_dir / "report.md").read_text(encoding="utf-8")
    work_meta = proof.get("work_meta") or {}

    title = str(work_meta.get("title") or work_id)
    doi = str(work_meta.get("doi") or "").strip()
    pmcid = str(work_meta.get("pmcid") or "").strip()
    external_url = str(work_meta.get("external_url") or "").strip()
    if not external_url:
        for src_entry in snapshot.get("sources") or []:
            if isinstance(src_entry, dict) and str(src_entry.get("kind") or "").lower() == "linked_external_source":
                cand_u = str(src_entry.get("url") or "").strip()
                if cand_u.startswith("https://"):
                    external_url = cand_u
                    break
    journal = str(work_meta.get("journal_name") or "").strip()
    pub_year = work_meta.get("pub_year")
    track = str(proof.get("track") or "")
    verdict = str(proof.get("overall_verdict") or "")
    codes = sorted({str(c.get("claimed_verdict") or "") for c in (proof.get("checks") or []) if c.get("claimed_verdict")})

    mf_path = bundle_dir / "manifest.json"
    manifest: dict[str, Any] = {}
    pub_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if mf_path.is_file():
        try:
            manifest = json.loads(mf_path.read_text(encoding="utf-8"))
            mf_pub = str(manifest.get("published_at_utc") or "")
            if len(mf_pub) >= 10:
                pub_date = mf_pub[:10]
        except (OSError, json.JSONDecodeError):
            manifest = {}

    plain_summary = resolve_plain_summary(proof, manifest)
    summary_lines = [ln.strip() for ln in plain_summary.splitlines() if ln.strip()]
    scope_info = manifest.get("examination_scope") if isinstance(manifest.get("examination_scope"), dict) else infer_examination_scope(proof, snapshot)
    examined_labels = list(scope_info.get("examined_labels") or [])
    examined_layers = list(scope_info.get("examined_layers") or [])
    verifier_commit = str(manifest.get("verifier_git_commit") or "").strip()
    if len(verifier_commit) == 40:
        verifier_commit_html = (
            f'<code><a href="{REPO_URL}/commit/{html.escape(verifier_commit)}" '
            f'rel="noopener noreferrer">{html.escape(verifier_commit[:12])}</a></code>'
        )
    else:
        verifier_commit_html = "<code>base-branch deterministic kernel</code>"

    exam_chips = "".join(f'<span class="scope-chip is-examined">{html.escape(lbl)}</span>' for lbl in examined_labels)
    corroborations = [c for c in (manifest.get("corroborations") or proof.get("corroborations") or []) if isinstance(c, dict)]
    if corroborations:
        distinct_models = {str(c.get("model") or "").strip() for c in corroborations if str(c.get("model") or "").strip()}
        primary_model = str(manifest.get("contributor_model") or "").strip()
        if primary_model:
            distinct_models.add(primary_model)
        corr_n = max(len(corroborations) + 1, len(distinct_models))
        exam_chips += f'<span class="scope-chip is-examined">Independently corroborated ({corr_n} runs)</span>'
    affected_elems = _extract_affected_elements(proof, plain_summary=plain_summary)
    affected_chips = "".join(f'<span class="scope-chip is-affected">{html.escape(el)}</span>' for el in affected_elems)
    scope_strip_html = (
        '<div class="scope-strip" aria-label="Scope of examination">'
        f'<div class="scope-row"><span class="scope-key">Examined:</span> {exam_chips or "<span>none recorded</span>"}</div>'
        + (f'<div class="scope-row"><span class="scope-key">Affects:</span> {affected_chips}</div>' if affected_chips else "")
        + "</div>"
    )

    version_strip_html = ""
    vlinks = work_meta.get("version_links")
    if isinstance(vlinks, dict):
        stage = str(vlinks.get("current_version_stage") or "").strip().lower()
        linked_items = [v for v in (vlinks.get("linked_versions") or []) if isinstance(v, dict)]
        if linked_items or stage in ("preprint", "published"):
            stage_label = "Preprint" if stage == "preprint" else ("Published article" if stage == "published" else "Version record")
            rel_bits: list[str] = []
            for lv in linked_items[:3]:
                lv_val = str(lv.get("value") or "").strip()
                lv_url = str(lv.get("url") or "").strip()
                lv_rel = str(lv.get("relation") or "linked_version").replace("_", " ")
                lv_venue = str(lv.get("venue") or "").strip()
                label_txt = f"{lv_rel}: {lv_val}" + (f" ({lv_venue})" if lv_venue else "")
                if lv_url and lv_url.startswith("https://"):
                    rel_bits.append(f'<a href="{html.escape(lv_url, quote=True)}" rel="noopener noreferrer">{html.escape(label_txt)}</a>')
                elif lv_val:
                    rel_bits.append(f"<code>{html.escape(label_txt)}</code>")
            if rel_bits:
                version_strip_html = (
                    '<div class="version-strip" aria-label="Linked versions">'
                    f'<span class="scope-key">Version audited:</span> {html.escape(stage_label)} &middot; '
                    + " &middot; ".join(rel_bits)
                    + "</div>"
                )

    notify_strip_html = ""
    latest_notice = _load_latest_notification(root, work_id)
    if latest_notice:
        n_status = str(latest_notice.get("status") or "").strip()
        n_office = str(latest_notice.get("office_name") or "").strip() or "Editorial office"
        n_date = str(latest_notice.get("recorded_at_utc") or "")[:10]
        n_form = str(latest_notice.get("web_form_url") or "").strip()
        if n_status == "sent":
            date_suffix = f" on {html.escape(n_date)}" if len(n_date) == 10 else ""
            notify_strip_html = (
                '<div class="notify-strip" aria-label="Editorial notification">'
                f'<span class="scope-key">Editorial notice:</span> Sent to {html.escape(n_office)}{date_suffix}'
                "</div>"
            )
        elif n_status == "manual_form_only" and n_form.startswith("https://"):
            notify_strip_html = (
                '<div class="notify-strip" aria-label="Editorial notification">'
                '<span class="scope-key">Editorial notice:</span> '
                f'<a href="{html.escape(n_form, quote=True)}" rel="noopener noreferrer">{html.escape(n_office)} integrity portal</a>'
                "</div>"
            )

    editors = work_meta.get("editors") or []
    editor_str = ", ".join(str(e.get("name") or "") for e in editors if e.get("name")) or "Not listed in JATS XML"
    timeline = work_meta.get("review_timeline") or {}
    turnaround = timeline.get("turnaround_days")
    turnaround_str = f"{turnaround} days" if turnaround is not None else "Not listed"

    tproof_path = bundle_dir / "timestamp_proof.json"
    ts_sha = ""
    if tproof_path.is_file():
        try:
            tproof = json.loads(tproof_path.read_text(encoding="utf-8"))
            ts_sha = str(tproof.get("payload_sha256") or "")
        except (OSError, json.JSONDecodeError):
            ts_sha = ""

    # Build checks summary table (rendered cleanly in bottom technical appendix)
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
    superseded = any(r.get("claimed_outcome") == "AUDIT_SUPERSEDED_BY_COUNTERPROOF" for r in rebuttals)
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

    cleaned_md = _clean_report_markdown_for_reading(report_md)
    body_html = _markdown_to_html(cleaned_md, bundle_dir)
    exhibits_html = _build_side_by_side_exhibits(proof, snapshot=snapshot, cache_dir=root / ".desk" / "cache" / work_id)

    is_clean = verdict == "REPRODUCED_CLEAN" or superseded
    badge_class = "badge-clean" if is_clean else "badge-finding"
    if superseded:
        verdict_eyebrow = "Superseded by counter-proof"
        summary_heading = "What this audit verified"
    elif is_clean:
        verdict_eyebrow = "Reproduced clean"
        summary_heading = "What this audit verified"
    else:
        verdict_eyebrow = "Confirmed discrepancy"
        summary_heading = "What this finding means"

    summary_paras = "".join(f"<p>{html.escape(ln)}</p>" for ln in summary_lines)
    plain_box_cls = "plain-summary is-clean" if is_clean else "plain-summary"

    # Build readable paper citation line
    authors_str = _format_authors_line(work_meta.get("authors") or [])
    cite_parts: list[str] = []
    if authors_str:
        cite_parts.append(html.escape(authors_str))
    if journal:
        yr_s = f" ({html.escape(str(pub_year))})" if pub_year else ""
        cite_parts.append(f"<em>{html.escape(journal)}</em>{yr_s}")
    elif pub_year:
        cite_parts.append(html.escape(str(pub_year)))
    if doi:
        clean_doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", doi, flags=re.I).strip()
        cite_parts.append(
            f'<a href="https://doi.org/{html.escape(clean_doi, quote=True)}" rel="noopener noreferrer">DOI: {html.escape(clean_doi)}</a>'
        )
    if pmcid:
        clean_pmc = pmcid.upper()
        cite_parts.append(
            f'<a href="https://pmc.ncbi.nlm.nih.gov/articles/{html.escape(clean_pmc, quote=True)}/" rel="noopener noreferrer">{html.escape(clean_pmc)}</a>'
        )
    if external_url.startswith("https://"):
        cite_parts.append(
            f'<a href="{html.escape(external_url, quote=True)}" rel="noopener noreferrer">Article link</a>'
        )
    citation_html = " &middot; ".join(cite_parts)

    verdict_label = "Reproduced Clean" if is_clean else "Finding Confirmed"
    social_title = f"{verdict_label}: {title}"
    flat_summary = " ".join(summary_lines)
    social_desc = flat_summary if len(flat_summary) <= 240 else flat_summary[:237].rsplit(" ", 1)[0] + "..."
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
    elif external_url.startswith("https://"):
        about_work["url"] = external_url
        about_work["sameAs"] = external_url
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
<title>{html.escape(title)} | Academic Audit</title>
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
:root {{
  --paper: #faf8f3;
  --paper-tint: #f2efe6;
  --ink: #141413;
  --muted: #57564f;
  --rule: #d5d0c3;
  --link: #173b6c;
  --crimson: #961b14;
  --forest: #165b33;
  --serif: Georgia, 'Iowan Old Style', 'Charter', 'Palatino Linotype', 'Book Antiqua', serif;
  --mono: ui-monospace, 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace;
}}
* {{ box-sizing: border-box; }}
body {{ font: 16.5px/1.64 var(--serif); color: var(--ink); margin: 0; background: var(--paper); }}
a {{ color: var(--link); text-decoration-thickness: 1px; text-underline-offset: 2px; }}
a:hover {{ color: var(--ink); }}
header.site-header {{ background: var(--paper); border-bottom: 2px solid var(--ink); }}
.header-inner {{ max-width: 1120px; margin: 0 auto; padding: 14px clamp(16px, 2.5vw, 32px) 11px; display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px; }}
.brand {{ color: var(--ink); text-decoration: none; font: 700 22px/1.1 var(--serif); letter-spacing: -0.015em; }}
.header-actions {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
a.nav-btn {{ display: inline-block; padding: 6px 11px; text-decoration: none; font: 12px/1.2 var(--mono); border: 1px solid var(--ink); }}
a.nav-btn-primary {{ background: var(--ink); color: var(--paper); }}
a.nav-btn-primary:hover {{ background: var(--link); border-color: var(--link); color: var(--paper); }}
a.nav-btn-donate {{ background: var(--paper); color: var(--ink); border-color: var(--rule); }}
a.nav-btn-donate:hover {{ border-color: var(--ink); }}
nav.top {{ background: var(--paper); border-bottom: 1px solid var(--rule); }}
.nav-inner {{ max-width: 1120px; margin: 0 auto; padding: 8px clamp(16px, 2.5vw, 32px); display: flex; flex-wrap: wrap; gap: 18px; font: 12.5px/1.3 var(--mono); }}
nav.top a {{ color: var(--muted); text-decoration: none; }}
nav.top a:hover {{ color: var(--ink); text-decoration: underline; }}
main {{ max-width: 820px; margin: 0 auto; padding: 26px clamp(16px, 3vw, 28px) 44px; }}
.audit-head {{ margin-bottom: 24px; padding-bottom: 18px; border-bottom: 1px solid var(--rule); }}
.badge {{ display: inline-block; font: 700 11.5px/1.2 var(--mono); letter-spacing: 0.05em; text-transform: uppercase; padding: 3px 8px; border: 1px solid currentColor; margin-bottom: 10px; }}
.badge-finding {{ color: var(--crimson); background: #fdf3f2; }}
.badge-clean {{ color: var(--forest); background: #f0f8f3; }}
.audit-head h1 {{ font: 700 clamp(24px, 3vw, 32px)/1.2 var(--serif); letter-spacing: -0.015em; margin: 0 0 10px; color: var(--ink); }}
.citation-line {{ font: 14.5px/1.5 var(--serif); color: var(--muted); margin: 0 0 18px; }}
.plain-summary {{ margin: 0; padding: 15px 18px; background: var(--paper-tint); border: 1px solid var(--rule); border-left: 4px solid var(--crimson); }}
.plain-summary.is-clean {{ border-left-color: var(--forest); }}
.plain-summary-label {{ font: 700 11.5px/1.2 var(--mono); text-transform: uppercase; letter-spacing: 0.06em; color: var(--crimson); margin: 0 0 8px; }}
.plain-summary.is-clean .plain-summary-label {{ color: var(--forest); }}
.plain-summary p {{ margin: 0 0 8px; font: 16.5px/1.58 var(--serif); color: var(--ink); }}
.plain-summary p:last-child {{ margin-bottom: 0; }}
.scope-strip, .version-strip, .notify-strip {{ margin-top: 12px; padding: 10px 13px; background: var(--paper); border: 1px solid var(--rule); font: 12.5px/1.5 var(--mono); color: var(--muted); }}
.scope-row {{ margin: 0 0 5px; display: flex; flex-wrap: wrap; align-items: center; gap: 5px; }}
.scope-row:last-child {{ margin-bottom: 0; }}
.scope-key {{ font-weight: 700; color: var(--ink); margin-right: 3px; }}
.scope-chip {{ display: inline-block; padding: 1px 6px; border: 1px solid var(--rule); font-size: 11.5px; line-height: 1.35; }}
.scope-chip.is-examined {{ color: var(--forest); background: #f0f8f3; border-color: #b7d8c4; }}
.scope-chip.is-affected {{ color: var(--crimson); background: #fdf3f2; border-color: #e6b8b5; }}
article.audit-body h2 {{ font: 700 20px/1.25 var(--serif); color: var(--ink); margin: 28px 0 10px; padding-bottom: 5px; border-bottom: 1px solid var(--rule); }}
article.audit-body h3 {{ font: 700 17px/1.3 var(--serif); color: var(--ink); margin: 20px 0 8px; }}
article.audit-body p {{ margin: 0 0 14px; }}
article.audit-body ul {{ margin: 0 0 16px; padding-left: 22px; }}
article.audit-body li {{ margin: 0 0 8px; }}
code {{ font: 13.5px/1.4 var(--mono); background: var(--paper-tint); padding: 1px 4px; border-radius: 2px; word-break: break-word; }}
pre {{ background: var(--paper-tint); border: 1px solid var(--rule); padding: 12px 14px; overflow-x: auto; font: 12.5px/1.5 var(--mono); }}
figure.diagram {{ margin: 20px 0; padding: 14px; border: 1px solid var(--rule); background: #fff; text-align: center; }}
figure.diagram svg {{ max-width: 100%; height: auto; }}
figure.diagram figcaption {{ font: 13px/1.45 var(--mono); color: var(--muted); margin-top: 10px; }}
.rebuttals-banner {{ border: 1px solid var(--rule); border-left: 4px solid var(--link); background: var(--paper-tint); padding: 14px 16px; margin: 18px 0; }}
.rebuttal-card {{ background: var(--paper); border: 1px solid var(--rule); padding: 12px 14px; margin-top: 10px; }}
.side-by-side-exhibit {{ margin: 22px 0 26px; }}
.side-by-side-exhibit h2 {{ font: 700 19px/1.25 var(--serif); margin: 0 0 6px; padding-bottom: 5px; border-bottom: 1px solid var(--rule); }}
.sbs-intro {{ font: 13.5px/1.5 var(--serif); color: var(--muted); margin: 0 0 12px; }}
.sbs-card {{ border: 1px solid var(--rule); background: #fff; margin: 0 0 14px; }}
.sbs-card-head {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px; padding: 7px 12px; background: var(--paper-tint); border-bottom: 1px solid var(--rule); font: 12px/1.3 var(--mono); color: var(--muted); }}
.sbs-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0; }}
.sbs-col {{ padding: 12px 14px; border-right: 1px solid var(--rule); }}
.sbs-col:last-child {{ border-right: none; }}
.sbs-col-head {{ font: 700 11.5px/1.25 var(--mono); text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); margin-bottom: 8px; }}
.sbs-text {{ font: 14.5px/1.58 var(--serif); color: var(--ink); white-space: pre-wrap; word-break: break-word; }}
pre.sbs-code {{ margin: 0; padding: 8px 10px; background: var(--paper-tint); border: 1px solid var(--rule); font: 12px/1.5 var(--mono); color: var(--ink); overflow-x: auto; white-space: pre; }}
.sbs-ln {{ color: var(--muted); user-select: none; margin-right: 6px; }}
mark.overlap-hl {{ background: #fde68a; color: var(--ink); padding: 0 2px; border-radius: 2px; }}
.sbs-note {{ margin: 0; padding: 8px 12px; border-top: 1px solid var(--rule); background: var(--paper); font: 12.5px/1.45 var(--mono); color: var(--muted); }}
@media (max-width: 680px) {{ .sbs-grid {{ grid-template-columns: 1fr; }} .sbs-col {{ border-right: none; border-bottom: 1px solid var(--rule); }} .sbs-col:last-child {{ border-bottom: none; }} }}
details.tech-appendix {{ margin-top: 32px; border-top: 1px solid var(--ink); padding-top: 14px; }}
details.tech-appendix summary {{ cursor: pointer; font: 700 14px/1.4 var(--mono); color: var(--ink); padding: 4px 0; }}
details.tech-appendix summary:hover {{ color: var(--link); }}
.tech-content {{ margin-top: 14px; }}
table.meta, table.checks {{ border-collapse: collapse; width: 100%; font: 13px/1.45 var(--mono); margin: 12px 0 18px; background: #fff; }}
table.meta th, table.meta td, table.checks th, table.checks td {{ border: 1px solid var(--rule); padding: 7px 9px; text-align: left; vertical-align: top; word-break: break-word; }}
table.meta th, table.checks th {{ background: var(--paper-tint); color: var(--ink); font-weight: 700; }}
.checks-wrap {{ overflow-x: auto; }}
footer {{ max-width: 820px; margin: 8px auto 0; padding: 14px clamp(16px, 3vw, 28px) 32px; border-top: 1px solid var(--rule); font: 12.5px/1.5 var(--mono); color: var(--muted); }}
</style>
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="../../index.html">Academic Audit</a>
    <div class="header-actions">
      <a href="../../help/index.html" class="nav-btn nav-btn-primary">Point your agent</a>
      <a href="../../donate/index.html" class="nav-btn nav-btn-donate">Donate</a>
    </div>
  </div>
</header>
<nav class="top"><div class="nav-inner">
  <a href="../../index.html">Overview</a>
  <a href="../../about/index.html">About</a>
  <a href="../../network/index.html">Audit Map</a>
  <a href="../../audits/index.html">Completed Audits</a>
  <a href="../../queue/index.html">Priority Queue</a>
  <a href="../../journals/index.html">Journals</a>
  <a href="../../subfields/index.html">Subfields</a>
  <a href="../../institutions/index.html">Institutions</a>
  <a href="../../methods/index.html">Taxonomy</a>
  <a href="../../authors/index.html">Authors (ORCID)</a>
  <a href="../../editors/index.html">Editors (JATS)</a>
  <a href="../../roster/index.html">Law Review Roster</a>
  <a href="../../contributors/index.html">Contributors</a>
  <a href="{REPO_URL}" rel="noopener noreferrer">GitHub</a>
</div></nav>
<main>
<header class="audit-head">
  <span class="badge {badge_class}">{html.escape(verdict_eyebrow)}</span>
  <h1>{html.escape(title)}</h1>
  <p class="citation-line">{citation_html}</p>
  <section class="{plain_box_cls}" aria-label="{html.escape(summary_heading)}">
    <div class="plain-summary-label">{html.escape(summary_heading)}</div>
    {summary_paras}
  </section>
  {scope_strip_html}
  {version_strip_html}
  {notify_strip_html}
</header>
{rebuttal_html}
{exhibits_html}
<article class="audit-body">
{body_html}
</article>
<details class="tech-appendix">
  <summary>Technical verification table &amp; cryptographic provenance ({len(check_rows)} check{'s' if len(check_rows) != 1 else ''})</summary>
  <div class="tech-content">
    <table class="meta">
      <tr><th>Work ID</th><td><code>{html.escape(work_id)}</code></td><th>Track</th><td><code>{html.escape(track)}</code></td></tr>
      <tr><th>Verdict codes</th><td><code>{html.escape(", ".join(codes))}</code></td><th>Handling editor</th><td>{html.escape(editor_str)}</td></tr>
      <tr><th>Review turnaround</th><td>{html.escape(turnaround_str)}</td><th>Canonical sources</th><td>{len(snapshot.get("sources") or [])}</td></tr>
      <tr><th>Verifier kernel</th><td>{verifier_commit_html}</td><th>Examined layers</th><td><code>{html.escape(", ".join(examined_layers) or "none")}</code></td></tr>
      <tr><th>RFC 3161 SHA-256</th><td colspan="3"><code>{html.escape(ts_sha or "pending timestamp")}</code></td></tr>
    </table>
    <div class="checks-wrap">
      <table class="checks">
        <thead><tr><th>Check ID</th><th>Kernel engine</th><th>Verdict</th><th>Canonical quote anchor</th><th>Counterfactual / summary</th></tr></thead>
        <tbody>{"".join(check_rows)}</tbody>
      </table>
    </div>
  </div>
</details>
</main>
<footer>
  Academic Audit &middot;
  <a href="../../about/index.html">About &amp; methodology</a> &middot;
  <a href="{rebuttal_issue_url}" rel="noopener noreferrer">Submit a correction or rebuttal</a> &middot;
  <a href="{REPO_URL}/tree/main/audits/{html.escape(work_id)}" rel="noopener noreferrer">Source bundle</a>
</footer>
</body>
</html>
"""
    out_dir = root / "docs" / "audits" / work_id
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "index.html"
    out_path.write_text(page_html, encoding="utf-8", newline="\n")
    return out_path
