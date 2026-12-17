"""Generate crisp, deterministic author and institution word clouds for the homepage.

Aggregates deduplicated confirmed-discrepancy paper counts per ORCID/name author and
ROR/normalized institution, and packs bold typography onto 2x retina PNG canvases using
only Python stdlib, NumPy, and Pillow (no native C compiler dependencies).
"""
from __future__ import annotations

from collections import defaultdict
import hashlib
import math
from pathlib import Path
import random
import re
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

WC_WIDTH = 1600
WC_HEIGHT = 840
WC_PAD = 6  # margin around container edges (at 2x)
OCC_PAD = 2  # clearance in 1x occupancy cells (~4px at 2x)

PALETTE: tuple[tuple[int, int, int], ...] = (
    (150, 27, 20),   # crimson (#961b14)
    (23, 59, 108),   # navy (#173b6c)
    (22, 91, 51),    # forest (#165b33)
    (180, 83, 9),    # amber (#b45309)
    (101, 40, 95),   # plum (#65285f)
    (19, 47, 66),    # deep ink (#132f42)
)

FONT_BOLD_CANDIDATES: tuple[str, ...] = (
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\seguisb.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
)

GENERIC_DEPT_RE = re.compile(
    r"^(?:department|dept\.?|division|school|college|faculty|center|centre|institute|"
    r"section|unit|program|laboratory|lab)\s+of\b|"
    r"^(?:school of medicine|school of public health|college of medicine|medical school|"
    r"graduate school|faculty of medicine|faculty of science|graduate institute)$",
    re.IGNORECASE,
)

FRAGMENT_PREFIX_RE = re.compile(r"^(?:and|or|of|for|in|at|by|with)\b", re.IGNORECASE)
LEADING_MARKER_RE = re.compile(r"^[\s*†‡¶§•\d.\)\(]+")
INST_PART_RE = re.compile(
    r"\b(?:university|college|institute|hospital|clinic|medical\s+center|medical\s+school|"
    r"school\s+of\s+public\s+health|cochrane|mayo\s+clinic|broad\s+institute)\b",
    re.IGNORECASE,
)
UNICODE_HYPHENS_RE = re.compile(r"[\u2010\u2011\u2012\u2013\u2014]")


def _load_bold_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for cand in FONT_BOLD_CANDIDATES:
        if Path(cand).is_file():
            try:
                return ImageFont.truetype(cand, size=size)
            except OSError:
                continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def _clean_label(raw: str) -> str:
    txt = UNICODE_HYPHENS_RE.sub("-", str(raw or ""))
    return " ".join(txt.split()).strip()


def _clean_institution_name(raw: str) -> str:
    nm = LEADING_MARKER_RE.sub("", _clean_label(raw)).rstrip(".").strip()
    if not nm or len(nm) < 3 or nm[0].islower() or FRAGMENT_PREFIX_RE.match(nm):
        return ""
    if "," in nm and (len(nm) > 45 or re.search(r"\b\d{5}\b", nm)):
        parts = [p.strip() for p in nm.split(",") if p.strip()]
        for part in parts:
            if not GENERIC_DEPT_RE.match(part) and INST_PART_RE.search(part):
                nm = part
                break
    if GENERIC_DEPT_RE.match(nm) or len(nm) < 3:
        return ""
    return nm


def _normalize_institution_key(name: str) -> str:
    low = _clean_label(name).lower()
    low = re.sub(r"^the\s+", "", low).strip()
    low = re.sub(r"\s+", " ", low)
    return low


def _normalize_title_key(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(title or "").lower()).strip()[:72]


def _author_fields(au: Any) -> tuple[str, str]:
    if isinstance(au, str):
        return _clean_label(au), ""
    if isinstance(au, dict):
        return _clean_label(str(au.get("name") or "")), str(au.get("orcid") or "").strip()
    return "", ""


def _inst_fields(inst: Any) -> tuple[str, str]:
    if isinstance(inst, str):
        return inst.strip(), ""
    if isinstance(inst, dict):
        return str(inst.get("name") or "").strip(), str(inst.get("ror") or "").strip()
    return "", ""


def collect_wordcloud_counts(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate deduplicated headline-affected counts and per-work entity keys for authors and institutions."""
    name_to_orcids: dict[str, set[str]] = defaultdict(set)
    for rec in records:
        for au in rec.get("authors") or []:
            nm, orc = _author_fields(au)
            if nm and orc:
                name_to_orcids[nm.lower()].add(orc)

    auth_find_wids: dict[str, set[str]] = defaultdict(set)
    auth_all_wids: dict[str, set[str]] = defaultdict(set)
    auth_labels: dict[str, str] = {}
    record_author_keys: dict[str, set[str]] = defaultdict(set)

    inst_find_wids: dict[str, set[str]] = defaultdict(set)
    inst_all_wids: dict[str, set[str]] = defaultdict(set)
    inst_labels: dict[str, str] = {}
    record_institution_keys: dict[str, set[str]] = defaultdict(set)

    seen_copubs: dict[tuple[str, frozenset[str]], str] = {}
    headline_affected_canon_wids: set[str] = set()
    copub_duplicates_collapsed = 0

    for rec in records:
        wid = str(rec.get("work_id") or "").strip()
        if not wid:
            continue
        is_headline_affected = (
            str(rec.get("effective_verdict") or "") == "FINDING_CONFIRMED"
            and str(rec.get("headline_finding_impact") or "") == "affects_headline"
        )

        rec_authors: list[tuple[str, str]] = []
        seen_authors: set[str] = set()
        for au in rec.get("authors") or []:
            nm, orc = _author_fields(au)
            if len(nm) < 3:
                continue
            if not orc and len(name_to_orcids.get(nm.lower(), ())) == 1:
                orc = next(iter(name_to_orcids[nm.lower()]))
            key = (orc or f"name:{nm.lower()}").lower().replace("|", "")
            record_author_keys[wid].add(key)
            if key in seen_authors:
                continue
            seen_authors.add(key)
            rec_authors.append((key, nm))

        rec_insts: list[tuple[str, str]] = []
        seen_insts: set[str] = set()
        for inst in rec.get("institutions") or []:
            inst_nm, inst_ror = _inst_fields(inst)
            raw_name = inst_nm.lower().replace("|", "")
            raw_ror = inst_ror.lower().replace("|", "")
            if raw_ror:
                record_institution_keys[wid].add(raw_ror)
            if raw_name:
                record_institution_keys[wid].add(raw_name)
            nm = _clean_institution_name(inst_nm)
            if not nm:
                continue
            key = _normalize_institution_key(nm).lower().replace("|", "")
            if key:
                record_institution_keys[wid].add(key)
            if not key or key in seen_insts:
                continue
            seen_insts.add(key)
            rec_insts.append((key, nm))

        tkey = _normalize_title_key(str(rec.get("title") or ""))
        canonical_author_set = frozenset(record_author_keys[wid])
        canon_wid = wid
        if len(tkey) >= 25 and canonical_author_set:
            copub_key = (tkey, canonical_author_set)
            if copub_key in seen_copubs:
                copub_duplicates_collapsed += 1
                canon_wid = seen_copubs[copub_key]
            else:
                seen_copubs[copub_key] = wid

        if is_headline_affected:
            headline_affected_canon_wids.add(canon_wid)

        for key, nm in rec_authors:
            if len(nm) > len(auth_labels.get(key, "")):
                auth_labels[key] = nm
            auth_all_wids[key].add(canon_wid)
            if is_headline_affected:
                auth_find_wids[key].add(canon_wid)

        for key, nm in rec_insts:
            prev = inst_labels.get(key, "")
            if not prev or (nm[0].isupper() and not prev[0].isupper()):
                inst_labels[key] = nm
            inst_all_wids[key].add(canon_wid)
            if is_headline_affected:
                inst_find_wids[key].add(canon_wid)

    finding_papers_total = len(headline_affected_canon_wids)

    def _build_bucket(
        find_map: dict[str, set[str]],
        all_map: dict[str, set[str]],
        labels: dict[str, str],
    ) -> dict[str, Any]:
        items: list[dict[str, Any]] = []
        total_mentions = 0
        for key, wids in find_map.items():
            cnt = len(wids)
            if cnt <= 0:
                continue
            total_mentions += cnt
            items.append(
                {
                    "key": key,
                    "label": labels[key],
                    "finding_count": cnt,
                    "audited_count": len(all_map[key]),
                }
            )
        items.sort(key=lambda x: (-x["finding_count"], -x["audited_count"], x["label"].lower()))
        multi = sum(1 for x in items if x["finding_count"] >= 2)
        return {
            "finding_papers": finding_papers_total,
            "total_mentions": total_mentions,
            "unique_entities": len(items),
            "multi_paper_entities": multi,
            "items": items,
        }

    return {
        "authors": _build_bucket(auth_find_wids, auth_all_wids, auth_labels),
        "institutions": _build_bucket(inst_find_wids, inst_all_wids, inst_labels),
        "record_author_keys": {wid: sorted(keys) for wid, keys in record_author_keys.items()},
        "record_institution_keys": {wid: sorted(keys) for wid, keys in record_institution_keys.items()},
        "copub_duplicates_collapsed": copub_duplicates_collapsed,
    }


def _dilate_mask(mask: np.ndarray, pad: int) -> np.ndarray:
    """Fast pure-NumPy binary dilation with square radius `pad`."""
    if pad <= 0:
        return mask
    h, w = mask.shape
    out = np.zeros((h + 2 * pad, w + 2 * pad), dtype=bool)
    for dy in range(2 * pad + 1):
        for dx in range(2 * pad + 1):
            out[dy : dy + h, dx : dx + w] |= mask
    return out


def _render_glyph_rgba(text: str, font_px: int, color: tuple[int, int, int], vertical: bool) -> Image.Image | None:
    font = _load_bold_font(font_px)
    scratch = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    draw = ImageDraw.Draw(scratch)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = max(1, bbox[2] - bbox[0])
    th = max(1, bbox[3] - bbox[1])
    img = Image.new("RGBA", (tw + 4, th + 4), (0, 0, 0, 0))
    idraw = ImageDraw.Draw(img)
    idraw.text((2 - bbox[0], 2 - bbox[1]), text, font=font, fill=(color[0], color[1], color[2], 255))
    alpha_box = img.getbbox()
    if not alpha_box:
        return None
    cropped = img.crop(alpha_box)
    if vertical:
        cropped = cropped.rotate(90, expand=True)
    return cropped


def render_wordcloud_png(
    items: list[dict[str, Any]],
    out_path: Path,
    *,
    width: int = WC_WIDTH,
    height: int = WC_HEIGHT,
    seed: int = 20261214,
    max_words: int = 165,
    empty_label: str = "No confirmed discrepancies recorded yet.",
) -> dict[str, Any]:
    """Pack and render a deterministic white-background PNG word cloud cleanly with Pillow+NumPy."""
    canvas = Image.new("RGB", (width, height), (255, 255, 255))
    out_path.parent.mkdir(parents=True, exist_ok=True)

    subset = list(items[:max_words])
    if not subset:
        draw = ImageDraw.Draw(canvas)
        fnt = _load_bold_font(28)
        bbox = draw.textbbox((0, 0), empty_label, font=fnt)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        draw.text(((width - tw) // 2, (height - th) // 2), empty_label, font=fnt, fill=(80, 97, 107))
        canvas.save(out_path, format="PNG", optimize=True)
        sha8 = hashlib.sha256(out_path.read_bytes()).hexdigest()[:8]
        return {"placed_count": 0, "sha8": sha8, "top_items": []}

    rng = random.Random(seed)
    gw = width // 2
    gh = height // 2
    occ = np.zeros((gh, gw), dtype=bool)
    max_occ_w = gw - 4
    max_occ_h = gh - 4

    counts = [int(x["finding_count"]) for x in subset]
    c_max = max(counts)
    c_min = min(counts)
    span = max(c_max - c_min, 1)

    max_font_px = 78
    min_font_px = 14

    placed_items: list[dict[str, Any]] = []
    # Elliptical Archimedean spiral matches 1600x840 aspect ratio cleanly
    aspect = float(width) / float(height)
    cx = gw / 2.0
    cy = gh / 2.0

    for rank, item in enumerate(subset):
        label = str(item["label"])
        cnt = int(item["finding_count"])
        norm = (cnt - c_min) / span if c_max > c_min else (1.0 - rank / max(len(subset), 1))
        base_px = int(round(min_font_px + (max_font_px - min_font_px) * (norm ** 0.72)))
        color = PALETTE[(rank + rng.randint(0, len(PALETTE) - 1)) % len(PALETTE)]
        vertical = rank >= 5 and rng.random() < 0.16 and len(label) <= 32

        # Try base font size, stepping down slightly only if collision fails
        step_candidates = [base_px]
        if rank < 25:
            step_candidates.extend([max(min_font_px, int(base_px * 0.86)), max(min_font_px, int(base_px * 0.74))])
        elif base_px >= 24:
            step_candidates.append(max(min_font_px, int(base_px * 0.84)))

        placed_this = False
        for try_px in step_candidates:
            glyph = _render_glyph_rgba(label, try_px, color, vertical=vertical)
            if glyph is None:
                continue
            rw, rh = glyph.size
            # Clamp overly long labels cleanly to <= 76% of canvas width (or 88% height if vertical)
            limit_w = int(width * 0.76)
            limit_h = int(height * 0.86)
            if rw > limit_w or rh > limit_h:
                scale = min(limit_w / max(rw, 1), limit_h / max(rh, 1))
                clamped_px = max(min_font_px, int(math.floor(try_px * scale)))
                glyph = _render_glyph_rgba(label, clamped_px, color, vertical=vertical)
                if glyph is None:
                    continue
                rw, rh = glyph.size

            ow = max(1, (rw + 1) // 2)
            oh = max(1, (rh + 1) // 2)
            alpha_1x = np.asarray(glyph.getchannel("A").resize((ow, oh), resample=Image.BILINEAR)) > 10
            if not alpha_1x.any():
                continue
            dmask = _dilate_mask(alpha_1x, OCC_PAD)
            dh, dw = dmask.shape
            if dw > max_occ_w or dh > max_occ_h:
                continue

            # Place center-first for top ranks; bias edges/gaps gently later
            theta0 = rng.uniform(0.0, 2.0 * math.pi)
            max_r = math.hypot(gw * 0.55, gh * 0.55)
            d_theta = 0.24
            r_step = 1.65
            t = 0.0
            found_xy: tuple[int, int] | None = None
            while True:
                r = r_step * (t / (2.0 * math.pi)) * 3.8
                if r > max_r:
                    break
                ox = int(round(cx + r * math.cos(theta0 + t) * aspect * 0.62 - dw / 2.0))
                oy = int(round(cy + r * math.sin(theta0 + t) - dh / 2.0))
                if 1 <= ox and 1 <= oy and ox + dw <= gw - 1 and oy + dh <= gh - 1:
                    if not (occ[oy : oy + dh, ox : ox + dw] & dmask).any():
                        found_xy = (ox, oy)
                        break
                t += d_theta

            if found_xy is not None:
                ox, oy = found_xy
                occ[oy : oy + dh, ox : ox + dw] |= dmask
                px = min(width - rw - WC_PAD, max(WC_PAD, (ox + OCC_PAD) * 2))
                py = min(height - rh - WC_PAD, max(WC_PAD, (oy + OCC_PAD) * 2))
                canvas.paste(glyph, (px, py), glyph)
                placed_items.append(
                    {
                        "label": label,
                        "finding_count": cnt,
                        "audited_count": int(item.get("audited_count") or cnt),
                    }
                )
                placed_this = True
                break
        if not placed_this and len(placed_items) >= 120:
            # Stop late low-count tail attempts once frame is densely populated
            continue

    canvas.save(out_path, format="PNG", optimize=True)
    sha8 = hashlib.sha256(out_path.read_bytes()).hexdigest()[:8]
    return {
        "placed_count": len(placed_items),
        "sha8": sha8,
        "top_items": items[:15],
    }


def render_site_wordclouds(records: list[dict[str, Any]], assets_dir: Path) -> dict[str, Any]:
    """Aggregate records and write author and institution homepage word-cloud PNGs."""
    counts = collect_wordcloud_counts(records)

    authors_path = assets_dir / "wordcloud-authors.png"
    authors_render = render_wordcloud_png(
        counts["authors"]["items"],
        authors_path,
        seed=20261214,
        max_words=165,
        empty_label="No headline-affected author findings yet.",
    )
    insts_path = assets_dir / "wordcloud-institutions.png"
    insts_render = render_wordcloud_png(
        counts["institutions"]["items"],
        insts_path,
        seed=20261215,
        max_words=175,
        empty_label="No headline-affected institution findings yet.",
    )

    return {
        "authors": {
            "filename": authors_path.name,
            "sha8": authors_render["sha8"],
            "placed_count": authors_render["placed_count"],
            "finding_papers": counts["authors"]["finding_papers"],
            "total_mentions": counts["authors"]["total_mentions"],
            "unique_entities": counts["authors"]["unique_entities"],
            "multi_paper_entities": counts["authors"]["multi_paper_entities"],
            "top_items": authors_render["top_items"],
        },
        "institutions": {
            "filename": insts_path.name,
            "sha8": insts_render["sha8"],
            "placed_count": insts_render["placed_count"],
            "finding_papers": counts["institutions"]["finding_papers"],
            "total_mentions": counts["institutions"]["total_mentions"],
            "unique_entities": counts["institutions"]["unique_entities"],
            "multi_paper_entities": counts["institutions"]["multi_paper_entities"],
            "top_items": insts_render["top_items"],
        },
        "record_author_keys": counts["record_author_keys"],
        "record_institution_keys": counts["record_institution_keys"],
        "copub_duplicates_collapsed": counts["copub_duplicates_collapsed"],
    }
