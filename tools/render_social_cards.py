#!/usr/bin/env python3
"""Generate 1200x630 OpenGraph / X (summary_large_image) PNG social preview cards.

Renders at 2x resolution (2400x1260) and downsamples with Lanczos for crisp anti-aliased
typography across Windows and Linux CI runners. All text and visual controls stay above
y=548 (1x) so X.com's bottom-left domain badge never overlaps card content.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

W2, H2 = 2400, 1260
W1, H1 = 1200, 630
AUDIT_CARD_STYLE_VER = "4"

FONT_CANDIDATES: dict[str, tuple[str, ...]] = {
    "sans": (
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ),
    "sans_semi": (
        r"C:\Windows\Fonts\seguisb.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ),
    "mono": (
        r"C:\Windows\Fonts\consola.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    ),
}


def _load_font(kind: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for cand in FONT_CANDIDATES.get(kind, ()):
        if Path(cand).is_file():
            try:
                return ImageFont.truetype(cand, size=size)
            except OSError:
                continue
    if kind != "sans":
        for cand in FONT_CANDIDATES["sans"]:
            if Path(cand).is_file():
                try:
                    return ImageFont.truetype(cand, size=size)
                except OSError:
                    continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def _truncate_text(draw: ImageDraw.ImageDraw, text: str, font: Any, max_width: float) -> str:
    clean = " ".join(str(text or "").split())
    if draw.textlength(clean, font=font) <= max_width:
        return clean
    ell = "..."
    lo, hi = 0, len(clean)
    best = ell
    while lo <= hi:
        mid = (lo + hi) // 2
        cand = clean[:mid].rstrip() + ell
        if draw.textlength(cand, font=font) <= max_width:
            best = cand
            lo = mid + 1
        else:
            hi = mid - 1
    return best


def _wrap_lines(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: Any,
    max_width: float,
    max_lines: int,
) -> list[str]:
    words = " ".join(str(text or "").split()).split()
    if not words:
        return []
    lines: list[str] = []
    cur = ""
    idx = 0
    while idx < len(words):
        word = words[idx]
        cand = f"{cur} {word}".strip() if cur else word
        if draw.textlength(cand, font=font) <= max_width:
            cur = cand
            idx += 1
        else:
            if not cur:
                lines.append(_truncate_text(draw, word, font, max_width))
                idx += 1
            else:
                if len(lines) + 1 == max_lines:
                    rem = " ".join([cur] + words[idx:])
                    lines.append(_truncate_text(draw, rem, font, max_width))
                    return lines
                lines.append(cur)
                cur = ""
    if cur:
        if len(lines) < max_lines:
            lines.append(cur)
        else:
            lines[-1] = _truncate_text(draw, f"{lines[-1]} {cur}", font, max_width)
    return lines


def _draw_pill(
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    text: str,
    font: Any,
    fill: str,
    text_color: str,
    outline: str | None = None,
    pad_x: int = 28,
    height: int = 62,
    radius: int = 14,
) -> int:
    tw = int(draw.textlength(text, font=font))
    box = (x, y, x + tw + 2 * pad_x, y + height)
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=3 if outline else 0)
    bbox = draw.textbbox((0, 0), text, font=font)
    th = bbox[3] - bbox[1]
    ty = y + (height - th) // 2 - bbox[1]
    draw.text((x + pad_x, ty), text, font=font, fill=text_color)
    return box[2]


def _make_base_canvas(accent_color: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W2, H2), "#0b1d35")
    draw = ImageDraw.Draw(img)

    # Subtle architectural forensic grid
    for gx in range(80, W2, 80):
        draw.line([(gx, 0), (gx, H2)], fill="#112745", width=2)
    for gy in range(80, H2, 80):
        draw.line([(0, gy), (W2, gy)], fill="#112745", width=2)

    # Top accent rule
    draw.rectangle((0, 0, W2, 18), fill=accent_color)

    # Main framed card staying comfortably above X.com's bottom-left badge overlay (y <= 1096 -> 548px at 1x)
    draw.rounded_rectangle(
        (76, 66, 2324, 1096),
        radius=32,
        fill="#102848",
        outline="#284c7a",
        width=4,
    )
    # Subtle vertical accent stripe inside left edge
    draw.rounded_rectangle((100, 96, 114, 1066), radius=7, fill=accent_color)
    return img, draw


def _save_card(img: Image.Image, out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    small = img.resize((W1, H1), Image.Resampling.LANCZOS)
    small.save(out_path, format="PNG", optimize=True)
    return out_path


def _render_help_card(out_path: Path, stats: dict[str, int]) -> Path:
    img, draw = _make_base_canvas("#1d74d8")
    f_eyebrow = _load_font("sans_semi", 32)
    f_mono_sm = _load_font("mono", 32)
    f_h1 = _load_font("sans_semi", 84)
    f_term_hdr = _load_font("mono", 34)
    f_term_cmd = _load_font("mono", 40)
    f_term_sub = _load_font("sans", 34)
    f_cta = _load_font("sans_semi", 42)
    f_meta = _load_font("sans", 32)

    # Eyebrow row
    x_end = _draw_pill(draw, 152, 118, "ACADEMIC AUDIT", f_eyebrow, "#1b4b8a", "#ffffff", outline="#4a8fe7", height=62)
    draw.text((x_end + 28, 130), "HOW YOU CAN HELP", font=f_eyebrow, fill="#9cc2eb")
    dom = "academicaudit.site/help"
    dom_w = int(draw.textlength(dom, font=f_mono_sm))
    draw.text((2256 - dom_w, 130), dom, font=f_mono_sm, fill="#9cc2eb")

    # Headline
    h_lines = _wrap_lines(
        draw,
        "Put spare coding-agent usage to work on open research",
        f_h1,
        2080,
        2,
    )
    hy = 230
    for ln in h_lines:
        draw.text((152, hy), ln, font=f_h1, fill="#ffffff")
        hy += 104

    # Terminal prompt preview box
    draw.rounded_rectangle((152, 480, 2256, 816), radius=22, fill="#081526", outline="#2b5588", width=4)
    # Window dots
    for idx, col in enumerate(("#e06c75", "#e5c07b", "#98c379")):
        cx = 194 + idx * 34
        draw.ellipse((cx - 10, 514 - 10, cx + 10, 514 + 10), fill=col)
    draw.text((312, 496), "Paste into Claude Code, Codex, Antigravity, or Cursor", font=f_term_hdr, fill="#7cc0ff")
    draw.line([(154, 554), (2254, 554)], fill="#1c3b63", width=2)

    cmd_txt = _truncate_text(
        draw,
        "> Read https://academicaudit.site/join.txt and run setup.",
        f_term_cmd,
        2030,
    )
    draw.text((194, 594), cmd_txt, font=f_term_cmd, fill="#f8fafc")
    sub_txt = _truncate_text(
        draw,
        "Audit queued papers  |  Add open-access papers to the repo  |  Check private drafts",
        f_term_sub,
        2030,
    )
    draw.text((194, 686), sub_txt, font=f_term_sub, fill="#a9c0d9")
    stat_line = (
        f"{stats.get('audits', 0)} verified audits   •   "
        f"{stats.get('open_queue', 0):,} open queue papers   •   "
        f"{stats.get('active_tracks', 10)} active tracks (expanding)"
    )
    draw.text((194, 748), stat_line, font=f_meta, fill="#6ea8e5")

    # Bottom CTA button pill + meta
    _draw_pill(
        draw,
        152,
        884,
        "Click here to help with spare agent usage",
        f_cta,
        "#0b5cab",
        "#ffffff",
        outline="#6bb0ff",
        pad_x=44,
        height=112,
        radius=20,
    )
    right_meta = "CC0-1.0  |  RFC 3161 Verified"
    rm_w = int(draw.textlength(right_meta, font=f_meta))
    draw.text((2256 - rm_w, 922), right_meta, font=f_meta, fill="#b7cde4")

    return _save_card(img, out_path)


def _render_main_card(out_path: Path, stats: dict[str, int]) -> Path:
    img, draw = _make_base_canvas("#1d74d8")
    f_eyebrow = _load_font("sans_semi", 32)
    f_mono_sm = _load_font("mono", 32)
    f_h1 = _load_font("sans_semi", 82)
    f_val = _load_font("sans_semi", 88)
    f_lbl = _load_font("sans", 32)
    f_cta = _load_font("sans_semi", 40)
    f_meta = _load_font("sans", 30)

    x_end = _draw_pill(draw, 152, 118, "ACADEMIC AUDIT", f_eyebrow, "#1b4b8a", "#ffffff", outline="#4a8fe7", height=62)
    draw.text((x_end + 28, 130), "OPEN COMPUTATIONAL FORENSICS", font=f_eyebrow, fill="#9cc2eb")
    dom = "academicaudit.site"
    dom_w = int(draw.textlength(dom, font=f_mono_sm))
    draw.text((2256 - dom_w, 130), dom, font=f_mono_sm, fill="#9cc2eb")

    h_lines = _wrap_lines(
        draw,
        "Machine-Verified Audits of Academia",
        f_h1,
        2080,
        2,
    )
    hy = 230
    for ln in h_lines:
        draw.text((152, hy), ln, font=f_h1, fill="#ffffff")
        hy += 104

    # 4 KPI metric cards
    kpis = [
        (str(stats.get("audits", 0)), "Verified audits", "#6bb0ff"),
        (str(stats.get("findings", 0)), "Discrepancies", "#f89687"),
        (str(stats.get("clean", 0)), "Clean controls", "#6ce0a7"),
        (str(stats.get("open_queue", 0)), "Open queue", "#d6e4f0"),
    ]
    gap = 36
    card_w = (2256 - 152 - 3 * gap) // 4
    for idx, (val, lbl, accent) in enumerate(kpis):
        x0 = 152 + idx * (card_w + gap)
        x1 = x0 + card_w
        draw.rounded_rectangle((x0, 500, x1, 796), radius=20, fill="#09182c", outline="#284c7a", width=3)
        draw.rounded_rectangle((x0 + 24, 524, x0 + 104, 534), radius=5, fill=accent)
        draw.text((x0 + 30, 566), val, font=f_val, fill="#ffffff")
        draw.text((x0 + 30, 698), lbl, font=f_lbl, fill="#a9c0d9")

    # Bottom CTA + canonical sources note
    _draw_pill(
        draw,
        152,
        884,
        "Click here to help with spare agent usage",
        f_cta,
        "#0b5cab",
        "#ffffff",
        outline="#6bb0ff",
        pad_x=40,
        height=110,
        radius=20,
    )
    src_meta = "Europe PMC  |  ClinicalTrials.gov  |  OpenAlex  |  RFC 3161"
    sm_w = int(draw.textlength(src_meta, font=f_meta))
    draw.text((2256 - sm_w, 922), src_meta, font=f_meta, fill="#a9c0d9")

    return _save_card(img, out_path)


def _render_donate_card(out_path: Path) -> Path:
    img, draw = _make_base_canvas("#1f8a58")
    f_eyebrow = _load_font("sans_semi", 32)
    f_mono_sm = _load_font("mono", 32)
    f_h1 = _load_font("sans_semi", 84)
    f_body = _load_font("sans", 40)
    f_cta = _load_font("sans_semi", 42)
    f_meta = _load_font("sans", 32)

    x_end = _draw_pill(draw, 152, 118, "ACADEMIC AUDIT", f_eyebrow, "#16653e", "#ffffff", outline="#48b87d", height=62)
    draw.text((x_end + 28, 130), "SUPPORT OPEN VERIFICATION", font=f_eyebrow, fill="#9be3be")
    dom = "academicaudit.site/donate"
    dom_w = int(draw.textlength(dom, font=f_mono_sm))
    draw.text((2256 - dom_w, 130), dom, font=f_mono_sm, fill="#9be3be")

    h_lines = _wrap_lines(
        draw,
        "Support open-access computational verification",
        f_h1,
        2080,
        2,
    )
    hy = 240
    for ln in h_lines:
        draw.text((152, hy), ln, font=f_h1, fill="#ffffff")
        hy += 106

    draw.rounded_rectangle((152, 510, 2256, 790), radius=22, fill="#091a2d", outline="#285947", width=4)
    b_lines = _wrap_lines(
        draw,
        "Donate spare coding-agent usage or help cover API credits, archival storage, and deterministic verification runs. Every published audit is CC0-1.0 public domain.",
        f_body,
        2020,
        3,
    )
    by = 560
    for ln in b_lines:
        draw.text((196, by), ln, font=f_body, fill="#d4e5f7")
        by += 64

    _draw_pill(
        draw,
        152,
        884,
        "Support on Ko-fi or donate agent compute",
        f_cta,
        "#1f8a58",
        "#ffffff",
        outline="#68d69c",
        pad_x=44,
        height=110,
        radius=20,
    )
    right_meta = "CC0-1.0  |  Zero Paywalls"
    rm_w = int(draw.textlength(right_meta, font=f_meta))
    draw.text((2256 - rm_w, 922), right_meta, font=f_meta, fill="#a9d4be")

    return _save_card(img, out_path)


def _render_network_card(out_path: Path, stats: dict[str, int]) -> Path:
    img, draw = _make_base_canvas("#c93b2b")
    f_eyebrow = _load_font("sans_semi", 32)
    f_mono_sm = _load_font("mono", 32)
    f_h1 = _load_font("sans_semi", 80)
    f_val = _load_font("sans_semi", 82)
    f_lbl = _load_font("sans", 30)
    f_cta = _load_font("sans_semi", 38)
    f_meta = _load_font("sans", 30)

    # Subtle decorative node-link constellation in the upper-right header band
    hub_pts = [
        (1890, 265, 22, "#c93b2b"),
        (2060, 215, 16, "#e59a4b"),
        (2165, 315, 18, "#c93b2b"),
        (1995, 385, 16, "#53cf91"),
        (1775, 355, 14, "#6bb0ff"),
        (2115, 425, 13, "#e59a4b"),
    ]
    edge_pairs = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 5), (3, 5), (4, 3)]
    for a_idx, b_idx in edge_pairs:
        ax, ay = hub_pts[a_idx][0], hub_pts[a_idx][1]
        bx, by = hub_pts[b_idx][0], hub_pts[b_idx][1]
        draw.line([(ax, ay), (bx, by)], fill="#355d8f", width=4)
    # Soft concentric halo around main discrepancy hub
    draw.ellipse((1890 - 76, 265 - 76, 1890 + 76, 265 + 76), outline="#8e2c2a", width=3)
    draw.ellipse((1890 - 48, 265 - 48, 1890 + 48, 265 + 48), outline="#b53b34", width=3)
    for px, py, rad, col in hub_pts:
        draw.ellipse((px - rad, py - rad, px + rad, py + rad), fill=col, outline="#ffffff", width=3)

    x_end = _draw_pill(draw, 152, 118, "ACADEMIC AUDIT", f_eyebrow, "#8e2018", "#ffffff", outline="#f07b72", height=62)
    draw.text((x_end + 28, 130), "AUDIT MAP", font=f_eyebrow, fill="#f5b8b2")
    dom = "academicaudit.site/network"
    dom_w = int(draw.textlength(dom, font=f_mono_sm))
    draw.text((2256 - dom_w, 130), dom, font=f_mono_sm, fill="#9cc2eb")

    h_lines = _wrap_lines(
        draw,
        "Where Research Discrepancies Cluster",
        f_h1,
        1560,
        2,
    )
    hy = 230
    for ln in h_lines:
        draw.text((152, hy), ln, font=f_h1, fill="#ffffff")
        hy += 100

    kpis = [
        (str(stats.get("network_nodes", 0)), "Mapped nodes", "#6bb0ff"),
        (str(stats.get("findings", 0)), "Confirmed findings", "#f89687"),
        (str(stats.get("clean", 0)), "Clean controls", "#6ce0a7"),
        (str(stats.get("network_queued", 0)), "Linked queue leads", "#f0b768"),
    ]
    gap = 36
    card_w = (2256 - 152 - 3 * gap) // 4
    for idx, (val, lbl, accent) in enumerate(kpis):
        x0 = 152 + idx * (card_w + gap)
        x1 = x0 + card_w
        draw.rounded_rectangle((x0, 504, x1, 792), radius=20, fill="#09182c", outline="#284c7a", width=3)
        draw.rounded_rectangle((x0 + 24, 528, x0 + 104, 538), radius=5, fill=accent)
        draw.text((x0 + 30, 570), val, font=f_val, fill="#ffffff")
        draw.text((x0 + 30, 696), lbl, font=f_lbl, fill="#a9c0d9")

    _draw_pill(
        draw,
        152,
        884,
        "Explore articles, researchers, and institutions",
        f_cta,
        "#8e2018",
        "#ffffff",
        outline="#f07b72",
        pad_x=40,
        height=110,
        radius=20,
    )
    src_meta = "ORCID  |  ROR  |  JATS  |  CC0-1.0"
    sm_w = int(draw.textlength(src_meta, font=f_meta))
    draw.text((2256 - sm_w, 922), src_meta, font=f_meta, fill="#a9c0d9")

    return _save_card(img, out_path)


_FINDING_CARD_LABELS: dict[str, str] = {
    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY": "Correlation / OLS mismatch",
    "ARITHMETIC_IMPOSSIBILITY": "Arithmetic impossibility",
    "DECISION_P_MISMATCH": "Decision-flipping p-value error",
    "MINOR_NHST_DRIFT": "Statistical reporting drift",
    "CONTINGENCY_MARGIN_IMPOSSIBILITY": "Table count / margin error",
    "BASELINE_DISTRIBUTION_ANOMALY": "Baseline randomization anomaly",
    "TRIAL_REGISTRY_MISMATCH": "Trial registry discrepancy",
    "RETROSPECTIVE_REGISTRATION": "Trial registry discrepancy",
    "IMAGE_DUPLICATION_OR_SPLICE": "Figure / image anomaly",
    "FIGURE_DATA_MISMATCH": "Figure / image anomaly",
    "SEEDED_RNG_DATA_GENERATION": "Raw data anomaly",
    "MICRODATA_ANOMALY": "Raw data anomaly",
    "PHANTOM_OR_MISMATCHED_CITATION": "Citation discrepancy",
    "UNDISCLOSED_FUNDING_OR_COI": "Undisclosed COI / funding",
}


def _extract_lead_author_line(record: dict[str, Any]) -> str:
    authors = [a for a in (record.get("authors") or []) if isinstance(a, dict) and str(a.get("name") or "").strip()]
    if authors:
        first = next((a for a in authors if str(a.get("position") or "").strip().lower() == "first"), authors[0])
        first_name = " ".join(str(first.get("name") or "").split())
        if len(authors) > 1 or bool(record.get("authors_truncated")):
            return f"Lead author: {first_name} et al."
        return f"Lead author: {first_name}"
    insts = [i for i in (record.get("institutions") or []) if isinstance(i, dict) and str(i.get("name") or "").strip()]
    if insts:
        inst_name = " ".join(str(insts[0].get("name") or "").split())
        return f"Institution: {inst_name}"
    wid = str(record.get("work_id") or "audit").strip()
    return f"Audit ID: {wid}"


def _format_finding_badge_line(record: dict[str, Any], is_clean: bool) -> str:
    if is_clean:
        return "Selected checks passed"
    seen: list[str] = []
    for raw in record.get("verdict_codes") or []:
        c = str(raw or "").strip()
        if c and c != "REPRODUCED_CLEAN" and c not in seen:
            seen.append(c)
    if not seen:
        return "Verified statistical or source discrepancy"
    primary = seen[0]
    label = _FINDING_CARD_LABELS.get(primary)
    if not label:
        words = primary.replace("_", " ").capitalize()
        for low, acr in (("Nhst", "NHST"), ("nhst", "NHST"), ("ols", "OLS"), ("coi", "COI"), ("rng", "RNG")):
            words = words.replace(low, acr)
        words = words.replace(" p ", " p-")
        label = words
    if len(seen) > 1:
        label = f"{label} (+{len(seen) - 1} more)"
    return label


def render_audit_social_card(docs_dir: Path, record: dict[str, Any]) -> Path:
    """Render a 1200x630 PNG verdict card for an individual verified audit."""
    wid = str(record.get("work_id") or "audit")
    verdict = str(record.get("effective_verdict") or record.get("overall_verdict") or "FINDING_CONFIRMED")
    title = str(record.get("title") or wid)
    journal = str(record.get("journal_name") or "")
    pub_year = record.get("pub_year")

    is_clean = verdict == "REPRODUCED_CLEAN"
    accent = "#16a34a" if is_clean else "#dc2626"
    pill_fill = "#15803d" if is_clean else "#b91c1c"
    pill_outline = "#86efac" if is_clean else "#fca5a5"
    if verdict in {"REVIEW_REQUIRED", "INCONCLUSIVE"}:
        accent, pill_fill, pill_outline = "#f59e0b", "#92400e", "#fcd34d"
    verdict_label = "SELECTED CHECKS PASSED" if is_clean else (verdict.replace("_"," ") if verdict in {"REVIEW_REQUIRED","INCONCLUSIVE"} else "FINDING CONFIRMED")

    img = Image.new("RGB", (W2, H2), "#091526")
    draw = ImageDraw.Draw(img)

    # Top accent strip and main full-width card frame above X's bottom-left overlay (y <= 1114)
    draw.rectangle((0, 0, W2, 22), fill=accent)
    draw.rounded_rectangle((44, 46, 2356, 1114), radius=28, fill="#0f2340", outline="#31588a", width=4)
    draw.rounded_rectangle((68, 70, 86, 1090), radius=9, fill=accent)

    f_brand = _load_font("sans_semi", 62)
    f_dom_hdr = _load_font("sans_semi", 44)
    f_pill = _load_font("sans_semi", 50)
    f_title_lg = _load_font("sans_semi", 88)
    f_title_md = _load_font("sans_semi", 76)
    f_author = _load_font("sans_semi", 58)
    f_journal = _load_font("sans_semi", 48)
    f_finding = _load_font("sans_semi", 48)
    f_dom_btm = _load_font("mono", 46)

    # Header row: ACADEMIC AUDIT · academicaudit.site  |  [VERDICT PILL]
    draw.text((122, 92), "ACADEMIC AUDIT", font=f_brand, fill="#ffffff")
    brand_w = int(draw.textlength("ACADEMIC AUDIT", font=f_brand))
    draw.text((122 + brand_w, 106), "  \u00b7  academicaudit.site", font=f_dom_hdr, fill="#7cc8ff")

    pill_tw = int(draw.textlength(verdict_label, font=f_pill))
    pill_w = pill_tw + 2 * 38
    _draw_pill(
        draw,
        2292 - pill_w,
        84,
        verdict_label,
        f_pill,
        pill_fill,
        "#ffffff",
        outline=pill_outline,
        pad_x=38,
        height=88,
        radius=18,
    )
    draw.line([(122, 200), (2292, 200)], fill="#2c5282", width=3)

    # Paper title: prefer 88px (3 lines), drop to 76px if 88px truncates
    t_lines = _wrap_lines(draw, title, f_title_lg, 2160, 3)
    f_title_used = f_title_lg
    line_step = 104
    if t_lines and len(t_lines) >= 3 and t_lines[-1].endswith("...") and not title.rstrip().endswith("..."):
        t_lines_md = _wrap_lines(draw, title, f_title_md, 2160, 3)
        if sum(len(x) for x in t_lines_md) > sum(len(x) for x in t_lines):
            t_lines = t_lines_md
            f_title_used = f_title_md
            line_step = 92
    ty = 232 if len(t_lines) >= 3 else 264
    for ln in t_lines:
        draw.text((122, ty), ln, font=f_title_used, fill="#ffffff")
        ty += line_step

    # Lead author & journal box (y=636..920)
    draw.rounded_rectangle((118, 636, 2292, 920), radius=22, fill="#0a192f", outline="#3b6ca8", width=4)
    lead_line = _truncate_text(draw, _extract_lead_author_line(record), f_author, 2090)
    draw.text((158, 674), lead_line, font=f_author, fill="#ffffff")

    venue_parts: list[str] = []
    if journal:
        venue_parts.append(f"{journal} ({pub_year})" if pub_year else journal)
    elif pub_year:
        venue_parts.append(str(pub_year))
    if record.get("prior_scrutiny_flagged"):
        prior_short = str(record.get("prior_scrutiny_short_label") or "Prior scrutiny").strip()
        if prior_short:
            venue_parts.append(prior_short)
    venue_txt = "  |  ".join(venue_parts) if venue_parts else wid
    venue_line = _truncate_text(draw, venue_txt, f_journal, 2090)
    draw.text((158, 786), venue_line, font=f_journal, fill="#bddbff")

    # Bottom row (y=974..1074, safely above X bottom-left overlay)
    dom = "academicaudit.site"
    dom_w = int(draw.textlength(dom, font=f_dom_btm))
    draw.text((2292 - dom_w, 986), dom, font=f_dom_btm, fill="#7cc8ff")

    finding_color = "#86efac" if is_clean else "#ffd166"
    max_finding_w = (2292 - dom_w - 48) - 122
    detail = "Review complete / Evidence insufficient" if verdict=="INCONCLUSIVE" else "Reassessment pending review" if verdict=="REVIEW_REQUIRED" else _format_finding_badge_line(record,is_clean)
    if record.get("is_retracted"):
        detail = "Retracted · " + detail
    finding_line = _truncate_text(draw, detail, f_finding, max_finding_w)
    draw.text((122, 984), finding_line, font=f_finding, fill=finding_color)

    return _save_card(img, docs_dir / "assets" / "audits" / f"{wid}.png")


def render_site_social_cards(docs_dir: Path, stats: dict[str, int]) -> dict[str, Path]:
    """Generate og-main.png, og-help.png, og-donate.png, and og-network.png in docs/assets/."""
    assets_dir = docs_dir / "assets"
    return {
        "main": _render_main_card(assets_dir / "og-main.png", stats),
        "help": _render_help_card(assets_dir / "og-help.png", stats),
        "donate": _render_donate_card(assets_dir / "og-donate.png"),
        "network": _render_network_card(assets_dir / "og-network.png", stats),
    }
