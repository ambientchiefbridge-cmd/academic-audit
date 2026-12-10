#!/usr/bin/env python3
"""Portfolio-wide summary reuse, Carlisle meta-baseline aggregation, and automated D4 figure clone scanner."""
from __future__ import annotations

from collections import defaultdict
import math
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image
from scipy import ndimage, stats

from forensics.baseline_and_figures import (
    extract_multiscale_rootsift,
    verify_subpanel_duplication,
)


def _poisson_tail(lam: float, k: int) -> float:
    """Upper tail P(Poisson(lam) >= k) computed stably."""
    if k <= 0:
        return 1.0
    return float(stats.poisson.sf(k - 1, max(1e-12, lam)))


def verify_cross_paper_summary_reuse(
    paper_a_tuples: list[dict[str, Any]],
    paper_b_tuples: list[dict[str, Any]],
    paper_a_id: str = "paper_a",
    paper_b_id: str = "paper_b",
    disjoint_cohorts_verified: bool = True,
    min_matched_tuples: int = 4,
    alpha_collision: float = 1e-6,
) -> dict[str, Any]:
    """Detect exact or constant-offset (mean_b = mean_a + c, sd_b = sd_a) summary-row reuse across distinct papers."""
    if not paper_a_tuples or not paper_b_tuples:
        raise ValueError("Both paper_a_tuples and paper_b_tuples must be non-empty")

    norm_a = [
        (
            round(float(t["mean"]), 6),
            round(float(t["sd"]), 6),
            int(t.get("decimals", 2)),
            str(t.get("label") or f"a_{i}"),
        )
        for i, t in enumerate(paper_a_tuples)
        if float(t.get("sd", 0.0)) > 0.0
    ]
    norm_b = [
        (
            round(float(t["mean"]), 6),
            round(float(t["sd"]), 6),
            int(t.get("decimals", 2)),
            str(t.get("label") or f"b_{i}"),
        )
        for i, t in enumerate(paper_b_tuples)
        if float(t.get("sd", 0.0)) > 0.0
    ]

    # Group candidate matches by constant mean shift c = round(mean_b - mean_a, 4) with exact SD match
    shift_matches: dict[float, list[dict[str, Any]]] = defaultdict(list)
    used_pairs: set[tuple[float, int, int]] = set()
    for ia, (ma, sa, da, la) in enumerate(norm_a):
        for ib, (mb, sb, db, lb) in enumerate(norm_b):
            d_eff = min(da, db)
            tol = 0.5 * (10.0 ** (-max(1, d_eff))) * 1e-2 + 1e-6
            if abs(sa - sb) <= tol:
                shift = round(mb - ma, 4)
                key = (shift, ia, ib)
                if key not in used_pairs:
                    used_pairs.add(key)
                    shift_matches[shift].append(
                        {
                            "label_a": la,
                            "label_b": lb,
                            "mean_a": ma,
                            "sd_a": sa,
                            "mean_b": mb,
                            "sd_b": sb,
                            "decimals": d_eff,
                            "mean_shift": shift,
                        }
                    )

    best_shift = 0.0
    best_group: list[dict[str, Any]] = []
    for shift, items in shift_matches.items():
        # Count distinct (mean_a, sd_a) pairs matched under this shift
        uniq_a = {(it["mean_a"], it["sd_a"]): it for it in items}
        if len(uniq_a) > len(best_group):
            best_shift = shift
            best_group = list(uniq_a.values())

    k_matched = len(best_group)
    # Conservative Poisson collision upper bound: each independent (mean, sd) pair with d decimals
    # occupies at least 10^(2*d) bins across typical measurement spans (conservative 50*10^d per coordinate)
    if k_matched > 0:
        min_d = min(it["decimals"] for it in best_group)
        # Per-pair collision probability upper bound for exact (shift==0) or fixed shift
        # Exact match requires both mean and SD to match -> p_pair <= 1 / (20 * 10^(2*d))
        # Constant shift fits 1 degree of freedom -> effective matched pairs = k_matched - 1
        p_pair = 1.0 / max(100.0, 20.0 * (10.0 ** (2 * min_d)))
        n_comparisons = len(norm_a) * len(norm_b)
        eff_k = k_matched if abs(best_shift) < 1e-9 else max(0, k_matched - 1)
        lam = n_comparisons * p_pair
        p_collision = _poisson_tail(lam, eff_k) if eff_k >= 2 else 1.0
    else:
        p_collision = 1.0

    confirmed = (
        bool(disjoint_cohorts_verified)
        and k_matched >= int(min_matched_tuples)
        and (p_collision < float(alpha_collision))
    )

    return {
        "check_type": "portfolio_reuse",
        "mode": "cross_paper_summary_reuse",
        "paper_a_id": paper_a_id,
        "paper_b_id": paper_b_id,
        "tuples_in_a": len(norm_a),
        "tuples_in_b": len(norm_b),
        "best_constant_mean_shift": best_shift,
        "matched_unique_tuples": k_matched,
        "matched_examples": best_group[:12],
        "poisson_collision_p": float(f"{p_collision:.3e}"),
        "disjoint_cohorts_verified": disjoint_cohorts_verified,
        "feasible": not confirmed,
        "verdict_code": "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_portfolio_carlisle_meta(
    trial_z_scores: list[dict[str, Any]],
    alpha_meta: float = 0.0005,
) -> dict[str, Any]:
    """Aggregate correlation-adjusted Carlisle-Stouffer Z scores across K >= 3 independent trials by the same author/team."""
    if len(trial_z_scores) < 3:
        raise ValueError("Portfolio Carlisle meta-check requires at least 3 independent trials")

    zs: list[float] = []
    cleaned_trials: list[dict[str, Any]] = []
    for i, item in enumerate(trial_z_scores):
        z_val = float(item["stouffer_z_corr_adjusted"])
        zs.append(z_val)
        cleaned_trials.append(
            {
                "trial_id": str(item.get("trial_id") or f"trial_{i + 1}"),
                "stouffer_z_corr_adjusted": round(z_val, 4),
            }
        )

    k = len(zs)
    z_meta = float(sum(zs) / math.sqrt(k))
    p_meta = float(2.0 * stats.norm.sf(abs(z_meta)))
    direction = "hyper_uniform_means" if z_meta < 0 else "imbalanced_randomization"
    confirmed = p_meta < float(alpha_meta)

    return {
        "check_type": "portfolio_reuse",
        "mode": "portfolio_carlisle_meta",
        "trial_count": k,
        "trials": cleaned_trials,
        "meta_stouffer_z": round(z_meta, 4),
        "meta_p_two_sided": float(f"{p_meta:.3e}"),
        "alpha_meta": alpha_meta,
        "direction": direction,
        "feasible": not confirmed,
        "verdict_code": "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_cross_paper_figure_duplication(
    img_a_path: Path,
    img_b_path: Path,
    paper_a_id: str,
    paper_b_id: str,
    box_a: tuple[int, int, int, int] | None = None,
    box_b: tuple[int, int, int, int] | None = None,
    uncredited_or_contradictory_reuse: bool = True,
    output_svg_path: Path | None = None,
    ssim_threshold: float = 0.82,
    min_inliers: int = 12,
    allow_inversion: bool = True,
    allow_scale_warp: bool = True,
    channel_mode: str = "auto",
    hp_ncc_threshold: float = 0.58,
) -> dict[str, Any]:
    """Verify cross-paper figure or plot reuse across two distinct publications."""
    pa = str(paper_a_id or "").strip()
    pb = str(paper_b_id or "").strip()
    if not pa or not pb:
        raise ValueError("cross_paper_figure_duplication requires non-empty paper_a_id and paper_b_id")
    if pa.lower() == pb.lower():
        raise ValueError("cross_paper_figure_duplication requires two distinct papers (paper_a_id != paper_b_id)")

    sub_res = verify_subpanel_duplication(
        img_a_path=Path(img_a_path),
        box_a=tuple(box_a) if box_a else None,
        img_b_path=Path(img_b_path),
        box_b=tuple(box_b) if box_b else None,
        output_svg_path=Path(output_svg_path) if output_svg_path else None,
        ssim_threshold=float(ssim_threshold),
        min_inliers=int(min_inliers),
        allow_inversion=bool(allow_inversion),
        allow_scale_warp=bool(allow_scale_warp),
        channel_mode=str(channel_mode or "auto"),
        hp_ncc_threshold=float(hp_ncc_threshold),
    )
    matched = sub_res.get("verdict_code") == "SUBPANEL_DUPLICATION_MATCH"
    confirmed = matched and bool(uncredited_or_contradictory_reuse)
    return {
        "check_type": "portfolio_reuse",
        "mode": "cross_paper_figure_duplication",
        "paper_a_id": pa,
        "paper_b_id": pb,
        "uncredited_or_contradictory_reuse": bool(uncredited_or_contradictory_reuse),
        "box_a": sub_res.get("box_a"),
        "box_b": sub_res.get("box_b"),
        "best_transform": sub_res.get("best_transform"),
        "is_contrast_inverted": sub_res.get("is_contrast_inverted", False),
        "estimated_scale_ratio": sub_res.get("estimated_scale_ratio", 1.0),
        "channel_matched": sub_res.get("channel_matched", "texture"),
        "ssim": sub_res.get("ssim"),
        "ncc": sub_res.get("ncc"),
        "highpass_ncc": sub_res.get("highpass_ncc"),
        "shifted_control_ncc": sub_res.get("shifted_control_ncc"),
        "highpass_ncc_margin": sub_res.get("highpass_ncc_margin"),
        "ransac_inliers": sub_res.get("ransac_inliers"),
        "feasible": not confirmed,
        "verdict_code": "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_cross_paper_microdata_reuse(
    dataset_a_bytes: bytes,
    dataset_b_bytes: bytes,
    dataset_a_filename: str = "paper_a.dta",
    dataset_b_filename: str = "paper_b.dta",
    paper_a_id: str = "paper_a",
    paper_b_id: str = "paper_b",
    disjoint_cohorts_verified: bool = True,
    min_shared_rows: int = 20,
    min_distinct_values: int = 8,
    min_r2_affine: float = 0.99998,
) -> dict[str, Any]:
    """Detect exact cloned or affine-rescaled numeric columns across raw .dta/.csv/.xlsx datasets from distinct papers."""
    from forensics.spreadsheet_forensics import FLOAT_RE, extract_tabular_rows

    def _continuous_columns(raw: bytes, fname: str) -> dict[str, np.ndarray]:
        rows = extract_tabular_rows(raw, filename=fname)
        if len(rows) < int(min_shared_rows) + 1:
            return {}
        hdr = [str(c).strip() or f"col_{i}" for i, c in enumerate(rows[0])]
        n_cols = len(hdr)
        out: dict[str, np.ndarray] = {}
        for c_idx in range(n_cols):
            vals: list[float] = []
            for r in rows[1:]:
                if c_idx < len(r) and FLOAT_RE.match(str(r[c_idx]).strip()):
                    vals.append(float(str(r[c_idx]).strip()))
            if len(vals) < int(min_shared_rows):
                continue
            arr = np.array(vals, dtype=float)
            if len({round(float(x), 5) for x in arr}) < int(min_distinct_values):
                continue
            # Exclude trivial sequential IDs or calendar years (step == 1)
            diffs = np.diff(arr)
            if len(diffs) >= 5 and bool(np.all(np.abs(diffs - 1.0) < 1e-9)):
                continue
            out[hdr[c_idx]] = arr
        return out

    cols_a = _continuous_columns(dataset_a_bytes, dataset_a_filename)
    cols_b = _continuous_columns(dataset_b_bytes, dataset_b_filename)
    cloned_columns: list[dict[str, Any]] = []

    for name_a, arr_a in cols_a.items():
        for name_b, arr_b in cols_b.items():
            n_cmp = min(len(arr_a), len(arr_b))
            if n_cmp < int(min_shared_rows):
                continue
            xa = arr_a[:n_cmp]
            xb = arr_b[:n_cmp]
            sa, sb = float(np.std(xa)), float(np.std(xb))
            if sa < 1e-9 or sb < 1e-9:
                continue
            r_val = float(np.corrcoef(xa, xb)[0, 1])
            if not math.isfinite(r_val):
                continue
            r2 = r_val * r_val
            if r2 >= float(min_r2_affine):
                slope = float(np.cov(xa, xb, ddof=0)[0, 1] / max(1e-18, np.var(xa)))
                intercept = float(np.mean(xb) - slope * np.mean(xa))
                exact_frac = float(np.mean(np.abs(xb - xa) < 1e-6))
                cloned_columns.append(
                    {
                        "col_a": name_a,
                        "col_b": name_b,
                        "rows_compared": n_cmp,
                        "r_squared": round(r2, 7),
                        "affine_slope": round(slope, 6),
                        "affine_intercept": round(intercept, 6),
                        "exact_match_fraction": round(exact_frac, 4),
                    }
                )
                if len(cloned_columns) >= 15:
                    break
        if len(cloned_columns) >= 15:
            break

    confirmed = bool(disjoint_cohorts_verified) and bool(cloned_columns)
    return {
        "check_type": "portfolio_reuse",
        "mode": "cross_paper_microdata_reuse",
        "paper_a_id": paper_a_id,
        "paper_b_id": paper_b_id,
        "continuous_cols_a": len(cols_a),
        "continuous_cols_b": len(cols_b),
        "cloned_columns": cloned_columns,
        "disjoint_cohorts_verified": bool(disjoint_cohorts_verified),
        "feasible": not confirmed,
        "verdict_code": "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_portfolio_reuse(mode: str = "cross_paper_summary_reuse", **params: Any) -> dict[str, Any]:
    """Unified dispatcher for portfolio_reuse kernel checks."""
    m = str(mode or "cross_paper_summary_reuse").strip().lower()
    if m == "cross_paper_summary_reuse":
        return verify_cross_paper_summary_reuse(**params)
    if m == "portfolio_carlisle_meta":
        return verify_portfolio_carlisle_meta(**params)
    if m == "cross_paper_figure_duplication":
        return verify_cross_paper_figure_duplication(**params)
    if m == "cross_paper_microdata_reuse":
        return verify_cross_paper_microdata_reuse(**params)
    raise ValueError(f"Unsupported portfolio_reuse mode: {mode!r}")


# ---- Automated PMC Figure Sub-Panel Segmentation & Contrast-Invariant D4 pHash Scanner ----

def _dct_basis(n: int = 32) -> np.ndarray:
    k = np.arange(n)[:, None]
    i = np.arange(n)[None, :]
    c = np.cos(math.pi * (2 * i + 1) * k / (2.0 * n))
    c[0, :] *= math.sqrt(1.0 / n)
    c[1:, :] *= math.sqrt(2.0 / n)
    return c


_DCT32 = _dct_basis(32)


def _rank_equalize(gray: np.ndarray) -> np.ndarray:
    """Rank-based histogram equalization (exact invariance to monotonic brightness/contrast stretching)."""
    flat = gray.ravel()
    order = np.argsort(flat, kind="mergesort")
    ranks = np.empty_like(order, dtype=np.float32)
    ranks[order] = np.linspace(0.0, 1.0, flat.size, dtype=np.float32)
    return ranks.reshape(gray.shape)


def _image_entropy(gray_u8: np.ndarray) -> float:
    hist = np.bincount(gray_u8.ravel(), minlength=256).astype(np.float64)
    p = hist / max(1.0, float(hist.sum()))
    p = p[p > 0]
    return float(-np.sum(p * np.log2(p)))


def _d4_transforms(arr: np.ndarray) -> dict[str, np.ndarray]:
    return {
        "rot0": arr,
        "rot90": np.rot90(arr, 1),
        "rot180": np.rot90(arr, 2),
        "rot270": np.rot90(arr, 3),
        "flipH": np.fliplr(arr),
        "flipV": np.flipud(arr),
        "flipH_rot90": np.rot90(np.fliplr(arr), 1),
        "flipH_rot270": np.rot90(np.fliplr(arr), 3),
    }


def _phash64(gray_norm: np.ndarray) -> int:
    pil = Image.fromarray(np.clip(gray_norm * 255.0, 0, 255).astype(np.uint8), mode="L").resize((32, 32), Image.Resampling.BILINEAR)
    arr = np.asarray(pil, dtype=np.float64)
    dct = _DCT32 @ arr @ _DCT32.T
    low = dct[:8, :8].ravel()
    med = float(np.median(low[1:]))
    bits = 0
    for b_idx, val in enumerate(low):
        if val > med:
            bits |= 1 << b_idx
    return bits


def _hamming64(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def _split_whitespace_gutters(
    gray_u8: np.ndarray,
    box: tuple[int, int, int, int],
    min_side: int = 64,
    depth: int = 0,
) -> list[tuple[int, int, int, int]]:
    """Recursively split a composite figure box along clean horizontal/vertical whitespace gutters."""
    x1, y1, x2, y2 = box
    if depth >= 2 or (x2 - x1) < 2 * min_side and (y2 - y1) < 2 * min_side:
        return [box]
    sub = gray_u8[y1:y2, x1:x2]
    h, w = sub.shape
    # Look for horizontal gutters (>=94% white >=242, at least 2 px tall)
    row_white = np.mean(sub >= 242, axis=1) >= 0.94
    col_white = np.mean(sub >= 242, axis=0) >= 0.94

    def _find_segments(is_gap: np.ndarray, length: int) -> list[tuple[int, int]]:
        segs: list[tuple[int, int]] = []
        in_seg = False
        s0 = 0
        gap_run = 0
        for idx in range(length):
            if not is_gap[idx]:
                if not in_seg:
                    s0 = idx
                    in_seg = True
                gap_run = 0
            else:
                if in_seg:
                    gap_run += 1
                    if gap_run >= 2:
                        e0 = idx - gap_run + 1
                        if e0 - s0 >= min_side:
                            segs.append((s0, e0))
                        in_seg = False
        if in_seg and length - s0 >= min_side:
            segs.append((s0, length))
        return segs

    h_segs = _find_segments(row_white, h)
    if len(h_segs) >= 2:
        out: list[tuple[int, int, int, int]] = []
        for sy1, sy2 in h_segs:
            out.extend(_split_whitespace_gutters(gray_u8, (x1, y1 + sy1, x2, y1 + sy2), min_side, depth + 1))
        return out

    v_segs = _find_segments(col_white, w)
    if len(v_segs) >= 2:
        out = []
        for sx1, sx2 in v_segs:
            out.extend(_split_whitespace_gutters(gray_u8, (x1 + sx1, y1, x1 + sx2, y2), min_side, depth + 1))
        return out

    return [box]


def segment_figure_subpanels(img_path: Path, min_side: int = 64) -> list[tuple[int, int, int, int]]:
    """Segment a composite scientific figure into candidate high-entropy rectangular sub-panels."""
    with Image.open(img_path) as im:
        gray_u8 = np.asarray(im.convert("L"), dtype=np.uint8)
    h, w = gray_u8.shape
    if h < min_side or w < min_side:
        return []

    # 1. Split along clean whitespace gutters first so narrow 2-4px panel separators stay intact
    gutter_boxes = _split_whitespace_gutters(gray_u8, (0, 0, w, h), min_side=min_side, depth=0)

    # 2. Connected-component foreground boxes without bridging narrow gutters (binary_opening 3x3)
    fg = gray_u8 < 242
    fg_clean = ndimage.binary_opening(fg, structure=np.ones((3, 3), dtype=bool))
    labeled, n_comp = ndimage.label(fg_clean)
    slices = ndimage.find_objects(labeled)

    raw_boxes: list[tuple[int, int, int, int]] = list(gutter_boxes)
    for slc in slices:
        if slc is None:
            continue
        raw_boxes.append((int(slc[1].start), int(slc[0].start), int(slc[1].stop), int(slc[0].stop)))

    boxes: list[tuple[int, int, int, int]] = []
    seen: set[tuple[int, int, int, int]] = set()
    for x1, y1, x2, y2 in raw_boxes:
        if (x1, y1, x2, y2) in seen:
            continue
        seen.add((x1, y1, x2, y2))
        bw, bh = x2 - x1, y2 - y1
        if bw < min_side or bh < min_side:
            continue
        if (bw * bh) > 0.92 * (w * h) and (len(gutter_boxes) > 1 or n_comp > 1):
            continue
        aspect = bw / max(1.0, float(bh))
        if aspect < 0.25 or aspect > 4.0:
            continue
        crop = gray_u8[y1:y2, x1:x2]
        if _image_entropy(crop) < 4.2:
            continue
        boxes.append((int(x1), int(y1), int(x2), int(y2)))

    boxes.sort(key=lambda b: (b[2] - b[0]) * (b[3] - b[1]), reverse=True)
    return boxes[:16]


def segment_plot_panels(img_path: Path, min_side: int = 96) -> list[tuple[int, int, int, int]]:
    """Segment line-chart, bar-chart, and learning-curve plot panels (entropy 1.1..4.2 with interior curve ink)."""
    with Image.open(img_path) as im:
        gray_u8 = np.asarray(im.convert("L"), dtype=np.uint8)
    h, w = gray_u8.shape
    if h < min_side or w < min_side:
        return []

    fg = gray_u8 < 238
    fg_closed = ndimage.binary_closing(fg, structure=np.ones((9, 9), dtype=bool))
    labeled, n_comp = ndimage.label(fg_closed)
    slices = ndimage.find_objects(labeled)

    boxes: list[tuple[int, int, int, int]] = []
    for slc in slices:
        if slc is None:
            continue
        y1, y2 = slc[0].start, slc[0].stop
        x1, x2 = slc[1].start, slc[1].stop
        bw, bh = x2 - x1, y2 - y1
        if bw < min_side or bh < min_side:
            continue
        if (bw * bh) > 0.94 * (w * h) and n_comp > 1:
            continue
        aspect = bw / max(1.0, float(bh))
        if aspect < 0.35 or aspect > 3.20:
            continue
        crop = gray_u8[y1:y2, x1:x2]
        ent = _image_entropy(crop)
        if not (1.1 <= ent < 4.2):
            continue
        # Check interior curve ink fraction (excluding outer 8% axis borders)
        my, mx = max(4, int(round(0.08 * bh))), max(4, int(round(0.08 * bw)))
        inner = crop[my:-my, mx:-mx] if (bh > 2 * my + 8 and bw > 2 * mx + 8) else crop
        ink_frac = float(np.mean(inner < 215))
        if not (0.015 <= ink_frac <= 0.38):
            continue
        boxes.append((int(x1), int(y1), int(x2), int(y2)))

    boxes.sort(key=lambda b: (b[2] - b[0]) * (b[3] - b[1]), reverse=True)
    return boxes[:8]


def _vectorized_rootsift_candidate_pairs(
    panels: list[dict[str, Any]],
    cross_paper_only: bool = False,
    sim_thresh: float = 0.78,
    min_votes: int = 10,
) -> dict[tuple[int, int], tuple[int, str]]:
    """Vectorized float32 BLAS kNN keypoint voting across all panels in a corpus (O(1) BLAS vs O(N^2) Python)."""
    if len(panels) < 2:
        return {}
    by_channel: dict[str, list[int]] = defaultdict(list)
    for idx, p in enumerate(panels):
        rs_d = p.get("rs_desc")
        if rs_d is not None and len(rs_d) >= 6:
            by_channel[str(p.get("channel") or "texture")].append(idx)

    pair_votes: dict[tuple[int, int], tuple[int, str]] = {}
    for ch, idxs in by_channel.items():
        if len(idxs) < 2:
            continue
        desc_chunks: list[np.ndarray] = []
        owner_chunks: list[np.ndarray] = []
        inv_chunks: list[np.ndarray] = []
        for pidx in idxs:
            d = np.asarray(panels[pidx]["rs_desc"], dtype=np.float32)
            desc_chunks.append(d)
            owner_chunks.append(np.full(len(d), pidx, dtype=np.int32))
            inv_chunks.append(np.zeros(len(d), dtype=np.int8))
            if ch == "texture":
                d_inv = panels[pidx].get("rs_desc_inv")
                if d_inv is not None and len(d_inv) >= 6:
                    d_i = np.asarray(d_inv, dtype=np.float32)
                    desc_chunks.append(d_i)
                    owner_chunks.append(np.full(len(d_i), pidx, dtype=np.int32))
                    inv_chunks.append(np.ones(len(d_i), dtype=np.int8))

        all_d = np.vstack(desc_chunks)
        owners = np.concatenate(owner_chunks)
        is_inv = np.concatenate(inv_chunks)
        # Only query original (non-inverted) descriptors against all (orig + inv) to avoid double counting
        q_mask = is_inv == 0
        q_d = all_d[q_mask]
        q_owners = owners[q_mask]
        n_q = len(q_d)
        if n_q == 0 or len(all_d) < 12:
            continue

        votes_norm: dict[tuple[int, int], int] = defaultdict(int)
        votes_inv: dict[tuple[int, int], int] = defaultdict(int)
        chunk_sz = 1024
        for start in range(0, n_q, chunk_sz):
            end = min(n_q, start + chunk_sz)
            sim = q_d[start:end] @ all_d.T  # BLAS sgemm
            # Mask out self-panel matches
            q_ow = q_owners[start:end]
            same_panel = q_ow[:, None] == owners[None, :]
            sim[same_panel] = -1.0
            # Top-2 matches per query keypoint (Lowe ratio guard against repetitive textures)
            if sim.shape[1] < 2:
                continue
            top2_idx = np.argpartition(sim, -2, axis=1)[:, -2:]
            rows = np.arange(end - start)
            s_a = sim[rows, top2_idx[:, 0]]
            s_b = sim[rows, top2_idx[:, 1]]
            swap_m = s_b > s_a
            best_j = np.where(swap_m, top2_idx[:, 1], top2_idx[:, 0])
            best_s = np.where(swap_m, s_b, s_a)
            sec_s = np.where(swap_m, s_a, s_b)
            # Distance ratio on unit RootSIFT vectors: d = sqrt(2 - 2*s)
            d1 = np.sqrt(np.maximum(0.0, 2.0 - 2.0 * best_s))
            d2 = np.sqrt(np.maximum(1e-6, 2.0 - 2.0 * sec_s))
            good = (best_s >= sim_thresh) & (d1 <= 0.85 * d2)
            good_rows = np.where(good)[0]
            for r_i in good_rows:
                p_i = int(q_ow[r_i])
                j_col = int(best_j[r_i])
                p_j = int(owners[j_col])
                if p_i == p_j:
                    continue
                if cross_paper_only and panels[p_i]["paper_id"] == panels[p_j]["paper_id"]:
                    continue
                a_i, b_i = (p_i, p_j) if p_i < p_j else (p_j, p_i)
                if int(is_inv[j_col]) == 1:
                    votes_inv[(a_i, b_i)] += 1
                else:
                    votes_norm[(a_i, b_i)] += 1

        for pair_k in set(votes_norm.keys()) | set(votes_inv.keys()):
            vn = votes_norm.get(pair_k, 0)
            vi = votes_inv.get(pair_k, 0)
            best_v = max(vn, vi)
            if best_v >= min_votes:
                tag = f"rootsift_inv_{ch}" if vi > vn else f"rootsift_{ch}"
                prev = pair_votes.get(pair_k)
                if prev is None or best_v > prev[0]:
                    pair_votes[pair_k] = (best_v, tag)
    return pair_votes


def scan_pmc_figure_set(
    image_paths: list[Path],
    hamming_threshold: int = 10,
    ssim_threshold: float = 0.85,
    min_inliers: int = 12,
    paper_ids: dict[Path, str] | None = None,
    cross_paper_only: bool = False,
    include_plots: bool = True,
    max_verify_pairs: int = 24,
) -> dict[str, Any]:
    """Scan PMC figure images for D4, contrast-inverted, cross-scale RootSIFT, and plot-curve clones."""
    panels: list[dict[str, Any]] = []
    for p in image_paths:
        if not p.is_file():
            continue
        try:
            with Image.open(p) as im:
                gray_u8 = np.asarray(im.convert("L"), dtype=np.uint8)
        except Exception:
            continue
        pid = (paper_ids or {}).get(p, p.parent.name)
        h_full, w_full = gray_u8.shape
        tex_boxes = segment_figure_subpanels(p)
        plot_boxes = segment_plot_panels(p) if include_plots else []
        typed_boxes: list[tuple[tuple[int, int, int, int], str]] = [(b, "texture") for b in tex_boxes]
        # Also index the full composite figure so cross-scale sub-panel matches inside unsegmented composites are found
        if max(h_full, w_full) >= 300:
            full_box = (0, 0, w_full, h_full)
            if full_box not in tex_boxes and _image_entropy(gray_u8) >= 3.0:
                typed_boxes.append((full_box, "texture"))
        for pb_box in plot_boxes:
            typed_boxes.append((pb_box, "plot_curve"))

        for box, ch in typed_boxes:
            x1, y1, x2, y2 = box
            crop = gray_u8[y1:y2, x1:x2]
            eq = _rank_equalize(crop)
            base_hash = _phash64(eq)
            d4_hashes = {name: _phash64(arr) for name, arr in _d4_transforms(eq).items()}
            inv_eq = 1.0 - eq
            for name, arr in _d4_transforms(inv_eq).items():
                d4_hashes[f"inv_{name}"] = _phash64(arr)

            crop_f = crop.astype(np.float64) / 255.0
            is_full_comp = (box == (0, 0, w_full, h_full)) and (max(h_full, w_full) >= 300)
            k_cap = 360 if is_full_comp else 140
            _, rs_desc = extract_multiscale_rootsift(crop_f, max_keypoints=k_cap, channel=ch)
            _, rs_desc_inv = (
                extract_multiscale_rootsift(1.0 - crop_f, max_keypoints=k_cap, channel=ch)
                if ch == "texture"
                else (np.zeros((0, 2)), np.zeros((0, 128)))
            )
            panels.append(
                {
                    "path": p,
                    "paper_id": pid,
                    "filename": p.name,
                    "box": box,
                    "channel": ch,
                    "base_hash": base_hash,
                    "d4_hashes": d4_hashes,
                    "rs_desc": rs_desc,
                    "rs_desc_inv": rs_desc_inv,
                    "entropy": round(_image_entropy(crop), 3),
                }
            )

    # 1. Fast vectorized RootSIFT BLAS kNN across all panels
    rs_candidates = _vectorized_rootsift_candidate_pairs(
        panels,
        cross_paper_only=cross_paper_only,
        sim_thresh=0.78,
        min_votes=10,
    )

    # 2. Fast D4 + inverted pHash scan (pure integer bit ops)
    candidate_map: dict[tuple[int, int], tuple[str, int, int]] = {}
    for (i, j), (votes, tag) in rs_candidates.items():
        candidate_map[(i, j)] = (tag, 64, votes)

    for i in range(len(panels)):
        pa = panels[i]
        for j in range(i + 1, len(panels)):
            pb = panels[j]
            if pa["channel"] != pb["channel"]:
                continue
            if cross_paper_only and pa["paper_id"] == pb["paper_id"]:
                continue
            if pa["path"] == pb["path"]:
                ax1, ay1, ax2, ay2 = pa["box"]
                bx1, by1, bx2, by2 = pb["box"]
                inter = max(0, min(ax2, bx2) - max(ax1, bx1)) * max(0, min(ay2, by2) - max(ay1, by1))
                if inter > 0:
                    continue
            best_t = "rot0"
            best_h = 64
            for tname, hval in pb["d4_hashes"].items():
                hd = _hamming64(pa["base_hash"], hval)
                if hd < best_h:
                    best_h = hd
                    best_t = tname
            if best_h <= hamming_threshold:
                prev = candidate_map.get((i, j))
                votes = prev[2] if prev else 0
                candidate_map[(i, j)] = (best_t, best_h, votes)

    candidate_pairs = [(i, j, meta[0], meta[1], meta[2]) for (i, j), meta in candidate_map.items()]
    candidate_pairs.sort(key=lambda item: (0 if item[3] <= hamming_threshold else 1, item[3], -item[4]))

    confirmed_matches: list[dict[str, Any]] = []
    seen_img_pairs: set[tuple[str, str]] = set()
    for i, j, tname, hd, rs_hits in candidate_pairs[:max_verify_pairs]:
        pa, pb = panels[i], panels[j]
        if pa["path"] == pb["path"]:
            ax1, ay1, ax2, ay2 = pa["box"]
            bx1, by1, bx2, by2 = pb["box"]
            inter = max(0, min(ax2, bx2) - max(ax1, bx1)) * max(0, min(ay2, by2) - max(ay1, by1))
            if inter > 0:
                continue
        try:
            vres = verify_subpanel_duplication(
                img_a_path=pa["path"],
                box_a=pa["box"],
                img_b_path=pb["path"],
                box_b=pb["box"],
                ssim_threshold=ssim_threshold,
                min_inliers=min_inliers,
                allow_inversion=True,
                allow_scale_warp=True,
                channel_mode=pa["channel"],
            )
            if vres.get("verdict_code") == "SUBPANEL_DUPLICATION_MATCH":
                sig = (f"{pa['paper_id']}:{pa['filename']}:{pa['box']}", f"{pb['paper_id']}:{pb['filename']}:{pb['box']}")
                if sig in seen_img_pairs:
                    continue
                seen_img_pairs.add(sig)
                confirmed_matches.append(
                    {
                        "paper_a_id": pa["paper_id"],
                        "paper_b_id": pb["paper_id"],
                        "img_a": pa["filename"],
                        "img_a_path": str(pa["path"]),
                        "box_a": list(pa["box"]),
                        "img_b": pb["filename"],
                        "img_b_path": str(pb["path"]),
                        "box_b": list(pb["box"]),
                        "channel": pa["channel"],
                        "phash_hamming": hd,
                        "phash_transform": tname,
                        "rootsift_quick_hits": rs_hits,
                        "ssim": vres.get("ssim"),
                        "ncc": vres.get("ncc"),
                        "highpass_ncc": vres.get("highpass_ncc"),
                        "shifted_control_ncc": vres.get("shifted_control_ncc"),
                        "estimated_scale_ratio": vres.get("estimated_scale_ratio"),
                        "is_contrast_inverted": vres.get("is_contrast_inverted"),
                        "ransac_inliers": vres.get("ransac_inliers"),
                        "verified_transform": vres.get("best_transform"),
                    }
                )
        except Exception:
            continue

    return {
        "images_scanned": len(image_paths),
        "subpanels_segmented": len(panels),
        "plot_panels_segmented": sum(1 for p in panels if p["channel"] == "plot_curve"),
        "phash_candidate_pairs": len(candidate_pairs),
        "confirmed_duplications": confirmed_matches,
        "anomaly_detected": bool(confirmed_matches),
    }
