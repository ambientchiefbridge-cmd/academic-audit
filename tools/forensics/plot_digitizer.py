#!/usr/bin/env python3
"""Deterministic vector bar-chart and dot-plot geometry verification."""
from __future__ import annotations

import math
import re
from typing import Any

from lxml import etree
import numpy as np
from pypdf import PdfReader
from scipy import stats


def calibrate_pixels_to_values(
    pixels: list[float],
    y_pixel_min: float,
    y_val_min: float,
    y_pixel_max: float,
    y_val_max: float,
) -> list[float]:
    """Map pixel coordinates linearly to data units using two calibrated axis tick coordinates."""
    if abs(y_pixel_max - y_pixel_min) < 1e-9:
        raise ValueError("Axis calibration pixels y_pixel_min and y_pixel_max must be distinct")
    slope = (float(y_val_max) - float(y_val_min)) / (float(y_pixel_max) - float(y_pixel_min))
    return [float(y_val_min) + (float(px) - float(y_pixel_min)) * slope for px in pixels]


def verify_plot_geometry(
    groups: list[dict[str, Any]],
    claimed_error_bar_type: str = "SD",
    claimed_p_threshold: float | None = None,
    calibration: dict[str, float] | None = None,
    scale_min: float | None = None,
    scale_max: float | None = None,
    sem_sd_rel_tol: float = 0.08,
    p_mismatch_floor: float = 0.08,
) -> dict[str, Any]:
    """Verify plotted dot counts, SD-vs-SEM error-bar geometry, scale bounds, and starred significance claims."""
    if not groups:
        raise ValueError("groups must be a non-empty list of plotted group specifications")

    err_type = str(claimed_error_bar_type or "SD").strip().upper()
    findings: list[dict[str, Any]] = []
    group_summaries: list[dict[str, Any]] = []
    dot_arrays: list[np.ndarray] = []

    for idx, grp in enumerate(groups):
        label = str(grp.get("label") or f"group_{idx + 1}")
        stated_n = int(grp["stated_n"])
        if stated_n < 2:
            raise ValueError(f"stated_n must be >= 2 for {label}")

        dots_raw = grp.get("dot_values")
        if dots_raw is None and grp.get("dot_pixels") is not None and calibration is not None:
            dots_raw = calibrate_pixels_to_values(
                list(grp["dot_pixels"]),
                calibration["y_pixel_min"],
                calibration["y_val_min"],
                calibration["y_pixel_max"],
                calibration["y_val_max"],
            )

        bar_h = grp.get("bar_height")
        err_len = grp.get("error_bar_length")
        if bar_h is None and grp.get("bar_pixel") is not None and calibration is not None:
            bar_h = calibrate_pixels_to_values(
                [float(grp["bar_pixel"])],
                calibration["y_pixel_min"],
                calibration["y_val_min"],
                calibration["y_pixel_max"],
                calibration["y_val_max"],
            )[0]
        if err_len is None and grp.get("error_bar_pixel_length") is not None and calibration is not None:
            scale_px = abs(
                (float(calibration["y_val_max"]) - float(calibration["y_val_min"]))
                / (float(calibration["y_pixel_max"]) - float(calibration["y_pixel_min"]))
            )
            err_len = abs(float(grp["error_bar_pixel_length"])) * scale_px

        g_info: dict[str, Any] = {
            "label": label,
            "stated_n": stated_n,
            "bar_height": round(float(bar_h), 6) if bar_h is not None else None,
            "error_bar_length": round(float(err_len), 6) if err_len is not None else None,
        }

        if dots_raw is not None:
            arr = np.array([float(v) for v in dots_raw], dtype=float)
            dot_arrays.append(arr)
            n_dots = int(arr.size)
            mean_d = float(np.mean(arr))
            sd_d = float(np.std(arr, ddof=1)) if n_dots >= 2 else 0.0
            sem_d = sd_d / math.sqrt(n_dots) if n_dots >= 2 else 0.0
            g_info.update(
                {
                    "plotted_dot_count": n_dots,
                    "dots_mean": round(mean_d, 6),
                    "dots_sd": round(sd_d, 6),
                    "dots_sem": round(sem_d, 6),
                }
            )
            # 1. Plotted dot count mismatch
            if n_dots != stated_n and not bool(grp.get("allow_overlapping_dots", False)):
                findings.append(
                    {
                        "kind": "plotted_dot_count_mismatch",
                        "group": label,
                        "stated_n": stated_n,
                        "plotted_dot_count": n_dots,
                    }
                )
            # 2. SEM mislabeled as SD (when error_bar_length is supplied and matches SEM rather than SD)
            if err_len is not None and err_type == "SD" and sd_d > 1e-9 and n_dots >= 3:
                el = float(err_len)
                rel_to_sem = abs(el - sem_d) / max(1e-9, sem_d)
                rel_to_sd = abs(el - sd_d) / max(1e-9, sd_d)
                if rel_to_sem <= sem_sd_rel_tol and rel_to_sd >= 0.35:
                    findings.append(
                        {
                            "kind": "sem_mislabeled_as_sd",
                            "group": label,
                            "claimed_error_bar_type": "SD",
                            "measured_error_bar": round(el, 6),
                            "dots_true_sd": round(sd_d, 6),
                            "dots_true_sem": round(sem_d, 6),
                            "ratio_sd_to_bar": round(sd_d / max(1e-9, el), 4),
                        }
                    )

        # 3. Bhatia-Davis bounded-scale impossibility on bar height + SD error bar
        if (
            bar_h is not None
            and err_len is not None
            and scale_min is not None
            and scale_max is not None
            and err_type in ("SD", "SEM")
        ):
            mu = float(bar_h)
            sd_imp = float(err_len) * (math.sqrt(stated_n) if err_type == "SEM" else 1.0)
            s_min, s_max = float(scale_min), float(scale_max)
            if mu < s_min - 1e-6 or mu > s_max + 1e-6:
                findings.append(
                    {
                        "kind": "bar_mean_outside_scale_bounds",
                        "group": label,
                        "bar_height": round(mu, 6),
                        "scale_bounds": [s_min, s_max],
                    }
                )
            else:
                max_var_pop = (s_max - mu) * (mu - s_min)
                max_sd_sample = math.sqrt(max(0.0, max_var_pop * stated_n / max(1, stated_n - 1)))
                if sd_imp > max_sd_sample * 1.03 + 1e-6:
                    findings.append(
                        {
                            "kind": "error_bar_exceeds_bhatia_davis_bound",
                            "group": label,
                            "implied_sd": round(sd_imp, 6),
                            "bhatia_davis_max_sd": round(max_sd_sample, 6),
                            "scale_bounds": [s_min, s_max],
                        }
                    )

        group_summaries.append(g_info)

    # 4. Two-group dot-plot starred significance verification
    two_group_stats: dict[str, Any] | None = None
    if len(dot_arrays) == 2 and dot_arrays[0].size >= 3 and dot_arrays[1].size >= 3:
        a, b = dot_arrays[0], dot_arrays[1]
        _, p_student = stats.ttest_ind(a, b, equal_var=True)
        _, p_welch = stats.ttest_ind(a, b, equal_var=False)
        _, p_mwu = stats.mannwhitneyu(a, b, alternative="two-sided")
        min_p = float(min(p_student, p_welch, p_mwu))
        two_group_stats = {
            "p_student_two_sided": round(float(p_student), 6),
            "p_welch_two_sided": round(float(p_welch), 6),
            "p_mann_whitney_two_sided": round(float(p_mwu), 6),
            "min_p_across_tests": round(min_p, 6),
        }
        if claimed_p_threshold is not None:
            thresh = float(claimed_p_threshold)
            # Flag only if even the most permissive standard two-sided test exceeds max(p_mismatch_floor, 1.6 * thresh)
            if min_p > max(float(p_mismatch_floor), 1.6 * thresh):
                findings.append(
                    {
                        "kind": "starred_significance_contradicted_by_plotted_dots",
                        "claimed_p_threshold": thresh,
                        **two_group_stats,
                    }
                )

    confirmed = bool(findings)
    return {
        "check_type": "plot_geometry",
        "claimed_error_bar_type": err_type,
        "claimed_p_threshold": claimed_p_threshold,
        "groups": group_summaries,
        "two_group_tests": two_group_stats,
        "findings": findings,
        "feasible": not confirmed,
        "verdict_code": "PLOT_GEOMETRY_STAT_MISMATCH" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_bar_label_geometry(
    bars: list[dict[str, Any]],
    axis_zero_px: float,
    axis_max_px: float,
    axis_max_value: float,
    axis_zero_value: float = 0.0,
    pixel_tol_px: float = 4.0,
) -> dict[str, Any]:
    """Verify whether plotted bar lengths (pixel coordinates) agree with printed numeric bar labels."""
    if not bars:
        raise ValueError("bars must be a non-empty list of bar specifications")
    span_px = float(axis_max_px) - float(axis_zero_px)
    if abs(span_px) < 1e-6:
        raise ValueError("axis_zero_px and axis_max_px must be distinct")
    span_val = float(axis_max_value) - float(axis_zero_value)
    if abs(span_val) < 1e-9:
        raise ValueError("axis_zero_value and axis_max_value must be distinct")

    px_val_tol = abs(float(pixel_tol_px) / span_px) * abs(span_val)
    findings: list[dict[str, Any]] = []
    bar_summaries: list[dict[str, Any]] = []

    for idx, b in enumerate(bars):
        label = str(b.get("label") or f"bar_{idx + 1}")
        bar_end_px = float(b["bar_end_px"])
        printed_value = float(b["printed_value"])
        dec = int(b.get("reported_decimals", 2))
        implied_value = float(axis_zero_value) + ((bar_end_px - float(axis_zero_px)) / span_px) * span_val
        round_tol = 0.5 * (10.0 ** (-max(0, dec)))
        combined_tol = round_tol + px_val_tol
        abs_delta = abs(implied_value - printed_value)
        mismatch = abs_delta > combined_tol
        rec = {
            "label": label,
            "bar_end_px": round(bar_end_px, 3),
            "printed_value": printed_value,
            "implied_value": round(implied_value, 6),
            "abs_delta": round(abs_delta, 6),
            "combined_tol": round(combined_tol, 6),
            "mismatch": mismatch,
        }
        bar_summaries.append(rec)
        if mismatch:
            findings.append(
                {
                    "kind": "bar_length_label_mismatch",
                    **rec,
                }
            )

    confirmed = bool(findings)
    return {
        "check_type": "plot_geometry",
        "mode": "bar_label_pixel_ratio",
        "axis_zero_px": float(axis_zero_px),
        "axis_max_px": float(axis_max_px),
        "axis_zero_value": float(axis_zero_value),
        "axis_max_value": float(axis_max_value),
        "pixel_tol_px": float(pixel_tol_px),
        "bars": bar_summaries,
        "findings": findings,
        "feasible": not confirmed,
        "verdict_code": "PLOT_GEOMETRY_STAT_MISMATCH" if confirmed else "REPRODUCED_CLEAN",
    }


def extract_pdf_or_svg_vector_bars(raw_bytes: bytes) -> dict[str, Any]:
    """Extract basic vector rectangles and circle markers from SVG files or PDF vector content streams."""
    head = raw_bytes.lstrip()
    rects: list[dict[str, float]] = []
    circles: list[dict[str, float]] = []

    if head.startswith(b"<") and b"<svg" in head[:4096].lower():
        root = etree.fromstring(raw_bytes, parser=etree.XMLParser(recover=True))
        for elem in root.iter():
            tag = elem.tag.split("}", 1)[-1].lower()
            if tag == "rect":
                try:
                    rects.append(
                        {
                            "x": float(elem.get("x") or 0.0),
                            "y": float(elem.get("y") or 0.0),
                            "w": float(elem.get("width") or 0.0),
                            "h": float(elem.get("height") or 0.0),
                        }
                    )
                except ValueError:
                    continue
            elif tag == "circle":
                try:
                    circles.append(
                        {
                            "cx": float(elem.get("cx") or 0.0),
                            "cy": float(elem.get("cy") or 0.0),
                            "r": float(elem.get("r") or 0.0),
                        }
                    )
                except ValueError:
                    continue
        return {"format": "svg", "rect_count": len(rects), "circle_count": len(circles), "rects": rects[:200], "circles": circles[:200]}

    if head.startswith(b"%PDF-"):
        import io
        reader = PdfReader(io.BytesIO(raw_bytes))
        rect_re = re.compile(r"([+-]?\d+(?:\.\d+)?)\s+([+-]?\d+(?:\.\d+)?)\s+([+-]?\d+(?:\.\d+)?)\s+([+-]?\d+(?:\.\d+)?)\s+re\b")
        pages_with_vectors = 0
        for p_idx, page in enumerate(reader.pages[:25], start=1):
            try:
                contents = page.get_contents()
                if contents is None:
                    continue
                data = contents.get_data().decode("latin-1", errors="ignore")
            except Exception:
                continue
            found_p = rect_re.findall(data)
            if found_p:
                pages_with_vectors += 1
                for x, y, w, h in found_p[:50]:
                    fw, fh = abs(float(w)), abs(float(h))
                    if 2.0 <= fw <= 200.0 and 2.0 <= fh <= 500.0:
                        rects.append({"page": p_idx, "x": float(x), "y": float(y), "w": fw, "h": fh})
        return {
            "format": "pdf",
            "pages_scanned": min(len(reader.pages), 25),
            "pages_with_vector_rects": pages_with_vectors,
            "rect_count": len(rects),
            "rects": rects[:200],
        }

    return {"format": "unknown", "rect_count": 0, "circle_count": 0, "rects": [], "circles": []}
