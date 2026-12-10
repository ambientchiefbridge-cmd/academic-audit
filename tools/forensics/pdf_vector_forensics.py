#!/usr/bin/env python3
"""Deterministic PDF vector-curve cloning, XObject/mask tamper, and JCAMP-DX spectral forensics."""
from __future__ import annotations

import hashlib
import io
import math
import re
from typing import Any

import numpy as np
from pypdf import PdfReader

PDF_TOKEN_RE = re.compile(
    rb"[-+]?(?:\d+\.\d*|\.\d+|\d+)|/[A-Za-z0-9._+-]+|\b(?:m|l|c|v|y|h|re|f|f\*|F|S|s|B|B\*|rg|RG|g|G|cm|Do|q|Q)\b"
)
NUM_BYTES_RE = re.compile(rb"^[-+]?(?:\d+\.\d*|\.\d+|\d+)$")


def _detrend_1d(y: np.ndarray) -> np.ndarray:
    """Remove best-fit linear trend so straight axes and monotonic ramps never trigger false clones."""
    n = len(y)
    if n < 3:
        return np.zeros_like(y, dtype=float)
    x = np.linspace(0.0, 1.0, n, dtype=float)
    xm = x - float(np.mean(x))
    ym = y - float(np.mean(y))
    denom = float(np.dot(xm, xm))
    slope = float(np.dot(xm, ym) / denom) if denom > 1e-12 else 0.0
    return ym - slope * xm


def _turning_points(y: np.ndarray) -> int:
    if len(y) < 4:
        return 0
    d = np.diff(y)
    s = np.sign(d)
    nz = s[s != 0]
    if len(nz) < 2:
        return 0
    return int(np.sum(nz[1:] != nz[:-1]))


def _resample_curve(xs: list[float], ys: list[float], m: int = 64) -> np.ndarray:
    x_arr = np.asarray(xs, dtype=float)
    y_arr = np.asarray(ys, dtype=float)
    # Parameterize by arc-length / cumulative index if x is not strictly monotonic
    if len(x_arr) >= 2 and bool(np.all(np.diff(x_arr) > 0)):
        t = (x_arr - x_arr[0]) / max(1e-12, float(x_arr[-1] - x_arr[0]))
    else:
        t = np.linspace(0.0, 1.0, len(y_arr), dtype=float)
    grid = np.linspace(0.0, 1.0, m, dtype=float)
    return np.interp(grid, t, y_arr)


def extract_pdf_vector_polylines(pdf_bytes: bytes, min_vertices: int = 25) -> list[dict[str, Any]]:
    """Extract non-trivial vector polylines (m/l/c paths) directly from PDF content streams."""
    reader = PdfReader(io.BytesIO(pdf_bytes))
    polylines: list[dict[str, Any]] = []

    for page_idx, page in enumerate(reader.pages):
        stream = b""
        try:
            contents = page.get_contents()
            if contents is not None:
                if isinstance(contents, list):
                    stream = b"\n".join(c.get_data() for c in contents if hasattr(c, "get_data"))
                elif hasattr(contents, "get_data"):
                    stream = contents.get_data()
        except Exception:
            continue
        if not stream:
            continue

        cur_xs: list[float] = []
        cur_ys: list[float] = []
        nums: list[float] = []

        def _flush() -> None:
            nonlocal cur_xs, cur_ys
            if len(cur_xs) >= int(min_vertices):
                resamp = _resample_curve(cur_xs, cur_ys, m=64)
                det = _detrend_1d(resamp)
                if float(np.std(det)) > 1e-4 and _turning_points(det) >= 3:
                    polylines.append(
                        {
                            "page": page_idx + 1,
                            "index": len(polylines),
                            "vertex_count": len(cur_xs),
                            "bbox": [
                                round(min(cur_xs), 2),
                                round(min(cur_ys), 2),
                                round(max(cur_xs), 2),
                                round(max(cur_ys), 2),
                            ],
                            "values": resamp.tolist(),
                        }
                    )
            cur_xs = []
            cur_ys = []

        for tok in PDF_TOKEN_RE.findall(stream):
            if NUM_BYTES_RE.match(tok):
                nums.append(float(tok))
                if len(nums) > 12:
                    nums = nums[-12:]
                continue
            if tok == b"m" and len(nums) >= 2:
                _flush()
                cur_xs = [nums[-2]]
                cur_ys = [nums[-1]]
                nums.clear()
            elif tok == b"l" and len(nums) >= 2:
                cur_xs.append(nums[-2])
                cur_ys.append(nums[-1])
                nums.clear()
            elif tok == b"c" and len(nums) >= 6:
                cur_xs.append(nums[-2])
                cur_ys.append(nums[-1])
                nums.clear()
            elif tok in (b"S", b"s", b"f", b"f*", b"F", b"B", b"B*", b"h"):
                _flush()
                nums.clear()
            else:
                nums.clear()
        _flush()
    return polylines


def verify_vector_curve_cloning(
    pdf_bytes: bytes | None = None,
    curves: list[dict[str, Any]] | None = None,
    min_vertices: int = 25,
    min_abs_r: float = 0.999,
    window_size: int = 24,
) -> dict[str, Any]:
    """Detect translated, affine-rescaled, or horizontally mirrored 1D vector curves or repeated noise segments."""
    extracted: list[dict[str, Any]] = []
    if pdf_bytes:
        extracted.extend(extract_pdf_vector_polylines(pdf_bytes, min_vertices=min_vertices))
    if curves:
        for idx, c in enumerate(curves):
            ys = [float(v) for v in (c.get("values") or c.get("y") or [])]
            xs = [float(v) for v in (c.get("x") or list(range(len(ys))))]
            if len(ys) < int(min_vertices):
                continue
            resamp = _resample_curve(xs, ys, m=max(64, min(256, len(ys))))
            det = _detrend_1d(resamp)
            if float(np.std(det)) > 1e-6 and _turning_points(det) >= 3:
                extracted.append(
                    {
                        "label": str(c.get("label") or f"curve_{idx}"),
                        "page": c.get("page"),
                        "vertex_count": len(ys),
                        "values": resamp.tolist(),
                    }
                )

    cloned_pairs: list[dict[str, Any]] = []
    n_c = min(len(extracted), 120)
    for i in range(n_c):
        va = np.asarray(extracted[i]["values"], dtype=float)
        da = _detrend_1d(va)
        if float(np.std(da)) < 1e-6 or _turning_points(da) < 3:
            continue
        for j in range(i + 1, n_c):
            vb = np.asarray(extracted[j]["values"], dtype=float)
            if len(va) != len(vb):
                vb = np.interp(np.linspace(0.0, 1.0, len(va)), np.linspace(0.0, 1.0, len(vb)), vb)
            db = _detrend_1d(vb)
            if float(np.std(db)) < 1e-6 or _turning_points(db) < 3:
                continue
            r_dir = float(np.corrcoef(da, db)[0, 1])
            r_rev = float(np.corrcoef(da, db[::-1])[0, 1])
            best_r = r_dir if abs(r_dir) >= abs(r_rev) else r_rev
            orientation = "direct" if abs(r_dir) >= abs(r_rev) else "mirrored"
            if math.isfinite(best_r) and abs(best_r) >= float(min_abs_r):
                cloned_pairs.append(
                    {
                        "curve_a": extracted[i].get("label") or f"p{extracted[i].get('page')}_idx{extracted[i].get('index')}",
                        "curve_b": extracted[j].get("label") or f"p{extracted[j].get('page')}_idx{extracted[j].get('index')}",
                        "detrended_pearson_r": round(best_r, 6),
                        "orientation": orientation,
                    }
                )
                if len(cloned_pairs) >= 15:
                    break
        if len(cloned_pairs) >= 15:
            break

    # Check intra-curve repeated baseline noise segments (e.g., copy-pasted XRD/XPS noise floor)
    repeated_segments: list[dict[str, Any]] = []
    w = max(16, int(window_size))
    for item in extracted[:40]:
        vals = np.asarray(item["values"], dtype=float)
        if len(vals) < 2 * w + 4:
            continue
        found_in_curve = False
        step = max(2, w // 4)
        for s1 in range(0, len(vals) - 2 * w, step):
            seg1 = _detrend_1d(vals[s1 : s1 + w])
            if float(np.std(seg1)) < 1e-6 or _turning_points(seg1) < 4:
                continue
            for s2 in range(s1 + w, len(vals) - w + 1, 1):
                seg2 = _detrend_1d(vals[s2 : s2 + w])
                if float(np.std(seg2)) < 1e-6 or _turning_points(seg2) < 4:
                    continue
                r_seg = float(np.corrcoef(seg1, seg2)[0, 1])
                if math.isfinite(r_seg) and r_seg >= 0.9995:
                    repeated_segments.append(
                        {
                            "curve": item.get("label") or f"p{item.get('page')}_idx{item.get('index')}",
                            "offset_a": s1,
                            "offset_b": s2,
                            "window_len": w,
                            "detrended_pearson_r": round(r_seg, 6),
                        }
                    )
                    found_in_curve = True
                    break
            if found_in_curve:
                break

    confirmed = bool(cloned_pairs or repeated_segments)
    return {
        "check_type": "pdf_vector_forensics",
        "mode": "vector_curve_cloning",
        "curves_extracted": len(extracted),
        "cloned_curve_pairs": cloned_pairs,
        "repeated_noise_segments": repeated_segments,
        "feasible": not confirmed,
        "verdict_code": "VECTOR_CURVE_OR_MASKING_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_pdf_xobject_or_mask_tamper(
    pdf_bytes: bytes,
    min_xobject_bytes: int = 2048,
) -> dict[str, Any]:
    """Detect duplicated PDF XObject image binaries and opaque white/solid rectangles masking embedded raster images."""
    reader = PdfReader(io.BytesIO(pdf_bytes))
    hash_locations: dict[str, list[dict[str, Any]]] = {}
    masking_overlays: list[dict[str, Any]] = []

    for page_idx, page in enumerate(reader.pages):
        # 1. Inspect embedded raster /XObject images
        try:
            resources = page.get("/Resources")
            if resources and "/XObject" in resources:
                xobjs = resources["/XObject"]
                if hasattr(xobjs, "get_object"):
                    xobjs = xobjs.get_object()
                if isinstance(xobjs, dict):
                    for xname, xref in xobjs.items():
                        xobj = xref.get_object() if hasattr(xref, "get_object") else xref
                        if not isinstance(xobj, dict) or str(xobj.get("/Subtype") or "") != "/Image":
                            continue
                        try:
                            data = xobj.get_data()
                        except Exception:
                            continue
                        if len(data) < int(min_xobject_bytes):
                            continue
                        h = hashlib.sha256(data).hexdigest()
                        hash_locations.setdefault(h, []).append(
                            {
                                "page": page_idx + 1,
                                "xobject_name": str(xname),
                                "byte_len": len(data),
                                "width": int(xobj.get("/Width") or 0),
                                "height": int(xobj.get("/Height") or 0),
                            }
                        )
        except Exception:
            pass

        # 2. Inspect content stream for opaque white/near-white masking rectangles drawn over a raster image box
        stream = b""
        try:
            contents = page.get_contents()
            if contents is not None:
                if isinstance(contents, list):
                    stream = b"\n".join(c.get_data() for c in contents if hasattr(c, "get_data"))
                elif hasattr(contents, "get_data"):
                    stream = contents.get_data()
        except Exception:
            continue

        if not stream:
            continue

        image_boxes: list[tuple[float, float, float, float, str]] = []
        nums: list[float] = []
        last_name = ""
        ctm_stack: list[tuple[float, float, float, float, float, float]] = [(1.0, 0.0, 0.0, 1.0, 0.0, 0.0)]
        fill_is_white = False
        pending_rect: tuple[float, float, float, float] | None = None

        for tok in PDF_TOKEN_RE.findall(stream):
            if NUM_BYTES_RE.match(tok):
                nums.append(float(tok))
                if len(nums) > 8:
                    nums = nums[-8:]
                continue
            if tok.startswith(b"/"):
                last_name = tok.decode("latin-1", errors="replace")
                continue
            if tok == b"q":
                ctm_stack.append(ctm_stack[-1])
                nums.clear()
            elif tok == b"Q":
                if len(ctm_stack) > 1:
                    ctm_stack.pop()
                nums.clear()
            elif tok == b"cm" and len(nums) >= 6:
                a, b, c, d, e, f = nums[-6:]
                ctm_stack[-1] = (a, b, c, d, e, f)
                nums.clear()
            elif tok == b"Do":
                a, _b, _c, d, e, f = ctm_stack[-1]
                x1, x2 = min(e, e + a), max(e, e + a)
                y1, y2 = min(f, f + d), max(f, f + d)
                if (x2 - x1) >= 20.0 and (y2 - y1) >= 20.0:
                    image_boxes.append((x1, y1, x2, y2, last_name))
                nums.clear()
            elif tok == b"rg" and len(nums) >= 3:
                r, g, b_col = nums[-3:]
                fill_is_white = (r >= 0.95 and g >= 0.95 and b_col >= 0.95)
                nums.clear()
            elif tok == b"g" and len(nums) >= 1:
                fill_is_white = nums[-1] >= 0.95
                nums.clear()
            elif tok == b"re" and len(nums) >= 4:
                rx, ry, rw, rh = nums[-4:]
                pending_rect = (min(rx, rx + rw), min(ry, ry + rh), max(rx, rx + rw), max(ry, ry + rh))
                nums.clear()
            elif tok in (b"f", b"f*", b"F", b"B", b"B*"):
                if fill_is_white and pending_rect and image_boxes:
                    rx1, ry1, rx2, ry2 = pending_rect
                    for ix1, iy1, ix2, iy2, iname in image_boxes:
                        ox1, oy1 = max(rx1, ix1), max(ry1, iy1)
                        ox2, oy2 = min(rx2, ix2), min(ry2, iy2)
                        if ox2 > ox1 and oy2 > oy1:
                            ov_area = (ox2 - ox1) * (oy2 - oy1)
                            im_area = max(1.0, (ix2 - ix1) * (iy2 - iy1))
                            frac = ov_area / im_area
                            # Interior mask covering 1% to 65% of an embedded figure panel
                            if 0.01 <= frac <= 0.65:
                                masking_overlays.append(
                                    {
                                        "page": page_idx + 1,
                                        "masked_xobject": iname,
                                        "rect_bbox": [round(rx1, 2), round(ry1, 2), round(rx2, 2), round(ry2, 2)],
                                        "image_bbox": [round(ix1, 2), round(iy1, 2), round(ix2, 2), round(iy2, 2)],
                                        "overlap_fraction": round(frac, 4),
                                    }
                                )
                pending_rect = None
                nums.clear()
            else:
                nums.clear()

    duplicated_xobjects = [
        {"sha256": h, "occurrences": locs}
        for h, locs in hash_locations.items()
        if len(locs) >= 2
    ]
    confirmed = bool(duplicated_xobjects or masking_overlays)
    return {
        "check_type": "pdf_vector_forensics",
        "mode": "pdf_xobject_or_mask_tamper",
        "duplicated_xobjects": duplicated_xobjects[:15],
        "white_masking_rectangles": masking_overlays[:15],
        "feasible": not confirmed,
        "verdict_code": "VECTOR_CURVE_OR_MASKING_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def parse_jcamp_dx_bytes(raw_bytes: bytes) -> tuple[list[float], list[float]]:
    """Pure-Python parser for standard JCAMP-DX (.jdx/.dx) 1D spectral files (XYDATA / PEAK TABLE)."""
    text = raw_bytes.decode("latin-1", errors="replace")
    yfactor = 1.0
    deltax: float | None = None
    in_xy = False
    xs: list[float] = []
    ys: list[float] = []

    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("$$"):
            continue
        if s.startswith("##"):
            up = s.upper()
            if up.startswith("##YFACTOR="):
                try:
                    yfactor = float(s.split("=", 1)[1].strip())
                except ValueError:
                    pass
            elif up.startswith("##DELTAX="):
                try:
                    deltax = float(s.split("=", 1)[1].strip())
                except ValueError:
                    pass
            elif up.startswith("##XYDATA=") or up.startswith("##PEAK TABLE=") or up.startswith("##XYPOINTS="):
                in_xy = True
            elif up.startswith("##END="):
                in_xy = False
            else:
                in_xy = False
            continue
        if in_xy:
            # Parse either (X, Y) pairs or X Y1 Y2 Y3... rows
            if "," in s:
                for pair in re.split(r"[;\s]+", s):
                    if "," in pair:
                        px, py = pair.split(",", 1)
                        try:
                            xs.append(float(px))
                            ys.append(float(py) * yfactor)
                        except ValueError:
                            continue
            else:
                parts = re.findall(r"[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?", s)
                if len(parts) >= 2:
                    x0 = float(parts[0])
                    step = deltax if deltax is not None else 1.0
                    for k, yp in enumerate(parts[1:]):
                        xs.append(x0 + k * step)
                        ys.append(float(yp) * yfactor)
    return xs, ys


def verify_jcamp_spectral_cloning(
    raw_bytes: bytes,
    window_size: int = 30,
    min_flatline_run: int = 40,
) -> dict[str, Any]:
    """Audit JCAMP-DX (.jdx/.dx) 1D spectroscopy data for cloned spectral windows or artificial zero-noise flatlines."""
    xs, ys = parse_jcamp_dx_bytes(raw_bytes)
    if len(ys) < 40:
        raise ValueError("JCAMP-DX spectrum must contain at least 40 data points")

    arr = np.asarray(ys, dtype=float)
    # 1. Artificial zero-variance flatline run (physically impossible in real non-saturated detectors)
    max_flat_run = 1
    cur_run = 1
    for i in range(1, len(arr)):
        if abs(arr[i] - arr[i - 1]) < 1e-12 and abs(arr[i]) > 1e-9:
            cur_run += 1
            if cur_run > max_flat_run:
                max_flat_run = cur_run
        else:
            cur_run = 1

    # 2. Cloned non-overlapping spectral sub-windows
    w = max(20, int(window_size))
    cloned_windows: list[dict[str, Any]] = []
    step = max(2, w // 5)
    for s1 in range(0, len(arr) - 2 * w, step):
        seg1 = _detrend_1d(arr[s1 : s1 + w])
        if float(np.std(seg1)) < 1e-6 or _turning_points(seg1) < 4:
            continue
        for s2 in range(s1 + w, len(arr) - w + 1, 1):
            seg2 = _detrend_1d(arr[s2 : s2 + w])
            if float(np.std(seg2)) < 1e-6 or _turning_points(seg2) < 4:
                continue
            r_val = float(np.corrcoef(seg1, seg2)[0, 1])
            if math.isfinite(r_val) and r_val >= 0.9995:
                cloned_windows.append(
                    {
                        "x_start_a": round(xs[s1], 4),
                        "x_start_b": round(xs[s2], 4),
                        "window_channels": w,
                        "detrended_pearson_r": round(r_val, 6),
                    }
                )
                break
        if len(cloned_windows) >= 10:
            break

    flatline_flag = max_flat_run >= int(min_flatline_run)
    confirmed = bool(cloned_windows) or flatline_flag
    return {
        "check_type": "pdf_vector_forensics",
        "mode": "jcamp_spectral_cloning",
        "point_count": len(arr),
        "max_nonzero_flatline_run": max_flat_run,
        "flatline_anomaly": flatline_flag,
        "cloned_spectral_windows": cloned_windows,
        "feasible": not confirmed,
        "verdict_code": "VECTOR_CURVE_OR_MASKING_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_pdf_vector_forensics(mode: str, **params: Any) -> dict[str, Any]:
    """Unified dispatcher for pdf_vector_forensics kernel checks."""
    m = str(mode or "").strip().lower()
    if m == "vector_curve_cloning":
        return verify_vector_curve_cloning(**params)
    if m == "pdf_xobject_or_mask_tamper":
        return verify_pdf_xobject_or_mask_tamper(**params)
    if m == "jcamp_spectral_cloning":
        return verify_jcamp_spectral_cloning(**params)
    raise ValueError(f"Unsupported pdf_vector_forensics mode: {mode!r}")
