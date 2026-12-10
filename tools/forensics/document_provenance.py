#!/usr/bin/env python3
"""Deterministic PDF and image provenance and typographic-anachronism forensics (stdlib + pypdf + Pillow + numpy)."""
from __future__ import annotations

import io
import re
from typing import Any

import numpy as np
from PIL import Image
from pypdf import PdfReader

DIGITAL_FONT_RELEASE_YEARS: dict[str, int] = {
    "aptos": 2023,
    "inter": 2017,
    "roboto": 2011,
    "opensans": 2011,
    "lato": 2010,
    "calibri": 2007,
    "cambria": 2007,
    "consolas": 2007,
    "candara": 2007,
    "corbel": 2007,
    "constantia": 2007,
    "liberation": 2007,
    "segoe": 2004,
    "dejavu": 2004,
    "minionpro": 2000,
    "myriadpro": 2000,
    "georgia": 1996,
    "verdana": 1996,
    "trebuchet": 1996,
    "tahoma": 1994,
    "timesnewromanpsmt": 1992,
    "timesnewromanps": 1992,
    "arialmt": 1990,
    "helveticaneue": 1983,
    "arial": 1982,
}

MODERN_AUTHORING_CREATOR_RE = re.compile(
    r"\b(?:microsoft\s*(?:word|office|powerpoint|excel)|google\s*docs|libreoffice|openoffice|"
    r"apple\s*pages|adobe\s*(?:indesign|photoshop|illustrator)|canva|figma|gimp|latex|pdftex|xelatex|lualatex)\b",
    re.IGNORECASE,
)
IMAGE_EDITOR_SOFTWARE_RE = re.compile(
    r"\b(?:adobe\s*(?:photoshop|illustrator|indesign)|gimp|canva|figma|affinity\s*photo|pixelmator|"
    r"microsoft\s*(?:word|powerpoint))\b",
    re.IGNORECASE,
)
CURLY_QUOTE_CHARS = ("\u201c", "\u201d", "\u2018", "\u2019")
INVISIBLE_TR_RE = re.compile(rb"\b3\s+Tr\b")
VISIBLE_TR_RE = re.compile(rb"\b[012]\s+Tr\b")
XMP_TAG_RE = re.compile(
    rb"<(?:xmp:CreatorTool|tiff:Software|pdf:Producer|photoshop:History)[^>]*>([^<]{1,200})</",
    re.IGNORECASE,
)


def _normalize_font_name(raw_name: str) -> str:
    s = str(raw_name or "").lstrip("/")
    # Strip 6-letter PDF subset prefix like "ABCDEF+Calibri"
    if "+" in s:
        s = s.split("+", 1)[1]
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def _match_anachronistic_font(raw_font: str, claimed_origin_year: int) -> tuple[str, int] | None:
    norm = _normalize_font_name(raw_font)
    if not norm:
        return None
    for key, rel_year in sorted(DIGITAL_FONT_RELEASE_YEARS.items(), key=lambda x: -len(x[0])):
        if key in norm and rel_year > int(claimed_origin_year):
            return key, rel_year
    return None


def inspect_pdf_provenance(
    pdf_bytes: bytes,
    claimed_origin_year: int | None = None,
) -> dict[str, Any]:
    """Inspect a PDF's embedded fonts, visible vs invisible OCR text layers, curly quotes, and creator metadata."""
    reader = PdfReader(io.BytesIO(pdf_bytes))
    meta = reader.metadata or {}
    producer = str(meta.get("/Producer") or "").strip()
    creator = str(meta.get("/Creator") or "").strip()
    creation_date = str(meta.get("/CreationDate") or "").strip()
    mod_date = str(meta.get("/ModDate") or "").strip()

    raw_fonts: set[str] = set()
    visible_text_pages = 0
    ocr_invisible_pages = 0
    extracted_visible_text: list[str] = []

    for page in reader.pages:
        try:
            resources = page.get("/Resources")
            if resources and "/Font" in resources:
                fonts_obj = resources["/Font"]
                if hasattr(fonts_obj, "get_object"):
                    fonts_obj = fonts_obj.get_object()
                if isinstance(fonts_obj, dict):
                    for f_ref in fonts_obj.values():
                        f_obj = f_ref.get_object() if hasattr(f_ref, "get_object") else f_ref
                        if isinstance(f_obj, dict):
                            bf = f_obj.get("/BaseFont")
                            if bf:
                                raw_fonts.add(str(bf))
        except Exception:
            pass

        stream_bytes = b""
        try:
            contents = page.get_contents()
            if contents is not None:
                if isinstance(contents, list):
                    stream_bytes = b"\n".join(c.get_data() for c in contents if hasattr(c, "get_data"))
                elif hasattr(contents, "get_data"):
                    stream_bytes = contents.get_data()
        except Exception:
            stream_bytes = b""

        has_text_ops = (b"Tj" in stream_bytes) or (b"TJ" in stream_bytes)
        has_inv_tr = bool(INVISIBLE_TR_RE.search(stream_bytes))
        has_vis_tr = bool(VISIBLE_TR_RE.search(stream_bytes))
        is_ocr_only = has_text_ops and has_inv_tr and (not has_vis_tr)
        if is_ocr_only:
            ocr_invisible_pages += 1
        elif has_text_ops:
            visible_text_pages += 1
            try:
                extracted_visible_text.append(page.extract_text() or "")
            except Exception:
                pass

    visible_blob = "\n".join(extracted_visible_text)
    curly_quote_count = sum(visible_blob.count(ch) for ch in CURLY_QUOTE_CHARS)
    em_dash_count = visible_blob.count("\u2014")
    creator_blob = f"{creator} {producer}".strip()
    modern_creator_match = MODERN_AUTHORING_CREATOR_RE.search(creator_blob)

    anachronistic_fonts: list[dict[str, Any]] = []
    if claimed_origin_year is not None and visible_text_pages > 0:
        for rf in sorted(raw_fonts):
            hit = _match_anachronistic_font(rf, int(claimed_origin_year))
            if hit is not None:
                anachronistic_fonts.append(
                    {
                        "raw_font": rf,
                        "matched_family": hit[0],
                        "font_release_year": hit[1],
                        "claimed_origin_year": int(claimed_origin_year),
                    }
                )

    ocr_only_document = (visible_text_pages == 0) and (ocr_invisible_pages > 0 or not raw_fonts)
    pre_digital_claim = claimed_origin_year is not None and int(claimed_origin_year) <= 1985

    reasons: list[str] = []
    if pre_digital_claim and not ocr_only_document:
        if anachronistic_fonts:
            reasons.append("visible_post_dated_digital_font")
        if modern_creator_match and (curly_quote_count >= 2 or visible_text_pages > 0):
            reasons.append("modern_word_processor_creator_on_historical_document")
        if curly_quote_count >= 4 and visible_text_pages > 0:
            reasons.append("visible_typographic_smart_quotes_on_pre_digital_document")

    return {
        "kind": "pdf",
        "page_count": len(reader.pages),
        "producer": producer,
        "creator": creator,
        "creation_date": creation_date,
        "mod_date": mod_date,
        "fonts_detected": sorted(raw_fonts),
        "visible_text_pages": visible_text_pages,
        "ocr_invisible_pages": ocr_invisible_pages,
        "ocr_only_document": ocr_only_document,
        "visible_curly_quote_count": curly_quote_count,
        "visible_em_dash_count": em_dash_count,
        "modern_creator_detected": modern_creator_match.group(0) if modern_creator_match else "",
        "anachronistic_fonts": anachronistic_fonts,
        "anomaly_reasons": reasons,
        "anomaly_detected": bool(reasons),
    }


def _compute_jpeg_ela_ratio(raw_bytes: bytes) -> float | None:
    """Compute diagnostic JPEG ELA 8x8 block max-to-median residual ratio (metadata only)."""
    try:
        im = Image.open(io.BytesIO(raw_bytes))
        if (im.format or "").upper() != "JPEG":
            return None
        rgb = im.convert("RGB")
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=90)
        recomp = Image.open(io.BytesIO(buf.getvalue())).convert("RGB")
        diff = np.abs(np.asarray(rgb, dtype=np.float32) - np.asarray(recomp, dtype=np.float32)).mean(axis=2)
        h, w = diff.shape
        bh, bw = h // 8, w // 8
        if bh < 4 or bw < 4:
            return None
        blocks = diff[: bh * 8, : bw * 8].reshape(bh, 8, bw, 8).mean(axis=(1, 3))
        med = float(np.median(blocks))
        p99 = float(np.percentile(blocks, 99))
        return round(p99 / max(0.25, med), 3)
    except Exception:
        return None


def inspect_image_provenance(
    image_bytes: bytes,
    claimed_origin_year: int | None = None,
    claimed_raw_archival_scan: bool = False,
) -> dict[str, Any]:
    """Inspect image EXIF/PNG/XMP software provenance tags and diagnostic JPEG ELA ratio."""
    im = Image.open(io.BytesIO(image_bytes))
    fmt = str(im.format or "").upper()
    width, height = im.size
    software_tags: list[str] = []

    try:
        exif = im.getexif()
        for tag_id in (305, 315, 270):  # Software, Artist, ImageDescription
            val = exif.get(tag_id)
            if val:
                software_tags.append(str(val).strip())
    except Exception:
        pass

    for k, v in (im.info or {}).items():
        if isinstance(v, str) and str(k).lower() in {"software", "creator", "comment", "author", "source", "description"}:
            software_tags.append(f"{k}:{v.strip()[:120]}")

    for m in XMP_TAG_RE.finditer(image_bytes):
        val = m.group(1).decode("utf-8", errors="replace").strip()
        if val:
            software_tags.append(val)

    dedup_tags = sorted(set(software_tags))
    tag_blob = " ".join(dedup_tags)
    editor_match = IMAGE_EDITOR_SOFTWARE_RE.search(tag_blob)
    ela_ratio = _compute_jpeg_ela_ratio(image_bytes) if fmt == "JPEG" else None

    reasons: list[str] = []
    if editor_match and (claimed_raw_archival_scan or (claimed_origin_year is not None and int(claimed_origin_year) <= 1985)):
        reasons.append("modern_editor_software_metadata_in_claimed_archival_image")

    return {
        "kind": "image",
        "format": fmt,
        "dimensions": [width, height],
        "software_metadata_tags": dedup_tags,
        "editor_software_detected": editor_match.group(0) if editor_match else "",
        "ela_block_p99_to_median_ratio": ela_ratio,
        "anomaly_reasons": reasons,
        "anomaly_detected": bool(reasons),
    }


def inspect_document_provenance(
    raw_bytes: bytes,
    filename: str = "document.pdf",
    claimed_origin_year: int | None = None,
    claimed_raw_archival_scan: bool = False,
) -> dict[str, Any]:
    """Dispatch provenance inspection for a PDF or raster image attachment."""
    ext = ("." + filename.rsplit(".", 1)[-1].lower()) if "." in filename else ""
    if ext == ".pdf" or raw_bytes[:5] == b"%PDF-":
        rep = inspect_pdf_provenance(raw_bytes, claimed_origin_year=claimed_origin_year)
    else:
        rep = inspect_image_provenance(
            raw_bytes,
            claimed_origin_year=claimed_origin_year,
            claimed_raw_archival_scan=claimed_raw_archival_scan,
        )
    rep["filename"] = filename
    return rep


def verify_document_provenance(
    raw_bytes: bytes,
    filename: str = "archival_source.pdf",
    claimed_origin_year: int | None = None,
    claimed_raw_archival_scan: bool = False,
) -> dict[str, Any]:
    """Deterministic Gate A and rebuttal verifier for archival document provenance and typographic anachronisms."""
    rep = inspect_document_provenance(
        raw_bytes=raw_bytes,
        filename=filename,
        claimed_origin_year=claimed_origin_year,
        claimed_raw_archival_scan=claimed_raw_archival_scan,
    )
    confirmed = bool(rep.get("anomaly_detected"))
    return {
        "check_type": "document_provenance",
        "claimed_origin_year": claimed_origin_year,
        "claimed_raw_archival_scan": bool(claimed_raw_archival_scan),
        **rep,
        "feasible": not confirmed,
        "verdict_code": "DOCUMENT_PROVENANCE_ANACHRONISM" if confirmed else "REPRODUCED_CLEAN",
    }
