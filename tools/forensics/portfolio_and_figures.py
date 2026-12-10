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

from forensics.baseline_and_figures import verify_subpanel_duplication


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


def verify_portfolio_reuse(mode: str = "cross_paper_summary_reuse", **params: Any) -> dict[str, Any]:
    """Unified dispatcher for portfolio_reuse kernel checks."""
    m = str(mode or "cross_paper_summary_reuse").strip().lower()
    if m == "cross_paper_summary_reuse":
        return verify_cross_paper_summary_reuse(**params)
    if m == "portfolio_carlisle_meta":
        return verify_portfolio_carlisle_meta(**params)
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


def segment_figure_subpanels(img_path: Path, min_side: int = 64) -> list[tuple[int, int, int, int]]:
    """Segment a composite scientific figure into candidate high-entropy rectangular sub-panels."""
    with Image.open(img_path) as im:
        gray_u8 = np.asarray(im.convert("L"), dtype=np.uint8)
    h, w = gray_u8.shape
    if h < min_side or w < min_side:
        return []

    # Detect non-white foreground regions (blots, microscopy panels, plots)
    fg = gray_u8 < 242
    # Close tiny gaps inside panels without bridging wide inter-panel gutters
    fg_closed = ndimage.binary_closing(fg, structure=np.ones((5, 5), dtype=bool))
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
        # Reject full-page border frames covering >92% of image
        if (bw * bh) > 0.92 * (w * h) and n_comp > 1:
            continue
        aspect = bw / max(1.0, float(bh))
        if aspect < 0.30 or aspect > 3.30:
            continue
        crop = gray_u8[y1:y2, x1:x2]
        # Reject uniform blank or pure black/white line-art boxes (require photo/blot/gradient entropy)
        if _image_entropy(crop) < 4.2:
            continue
        boxes.append((int(x1), int(y1), int(x2), int(y2)))

    # Keep up to 16 largest candidate subpanels per figure
    boxes.sort(key=lambda b: (b[2] - b[0]) * (b[3] - b[1]), reverse=True)
    return boxes[:16]


def scan_pmc_figure_set(
    image_paths: list[Path],
    hamming_threshold: int = 10,
    ssim_threshold: float = 0.85,
    min_inliers: int = 12,
) -> dict[str, Any]:
    """Scan a set of PMC figure images for intra-image and cross-image D4-invariant sub-panel clones."""
    panels: list[dict[str, Any]] = []
    for p in image_paths:
        if not p.is_file():
            continue
        try:
            with Image.open(p) as im:
                gray_u8 = np.asarray(im.convert("L"), dtype=np.uint8)
        except Exception:
            continue
        boxes = segment_figure_subpanels(p)
        for box in boxes:
            x1, y1, x2, y2 = box
            crop = gray_u8[y1:y2, x1:x2]
            eq = _rank_equalize(crop)
            base_hash = _phash64(eq)
            d4_hashes = {name: _phash64(arr) for name, arr in _d4_transforms(eq).items()}
            panels.append(
                {
                    "path": p,
                    "filename": p.name,
                    "box": box,
                    "base_hash": base_hash,
                    "d4_hashes": d4_hashes,
                    "entropy": round(_image_entropy(crop), 3),
                }
            )

    candidate_pairs: list[tuple[int, int, str, int]] = []
    for i in range(len(panels)):
        for j in range(i + 1, len(panels)):
            pa, pb = panels[i], panels[j]
            # Skip overlapping boxes inside the same image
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
                candidate_pairs.append((i, j, best_t, best_h))

    confirmed_matches: list[dict[str, Any]] = []
    for i, j, tname, hd in candidate_pairs[:20]:
        pa, pb = panels[i], panels[j]
        try:
            vres = verify_subpanel_duplication(
                img_a_path=pa["path"],
                box_a=pa["box"],
                img_b_path=pb["path"],
                box_b=pb["box"],
                ssim_threshold=ssim_threshold,
                min_inliers=min_inliers,
            )
            if vres.get("verdict_code") == "SUBPANEL_DUPLICATION_MATCH":
                confirmed_matches.append(
                    {
                        "img_a": pa["filename"],
                        "box_a": list(pa["box"]),
                        "img_b": pb["filename"],
                        "box_b": list(pb["box"]),
                        "phash_hamming": hd,
                        "phash_transform": tname,
                        "ssim": vres.get("ssim"),
                        "ncc": vres.get("ncc"),
                        "ransac_inliers": vres.get("ransac_inliers"),
                        "verified_transform": vres.get("best_transform"),
                    }
                )
        except Exception:
            continue

    return {
        "images_scanned": len(image_paths),
        "subpanels_segmented": len(panels),
        "phash_candidate_pairs": len(candidate_pairs),
        "confirmed_duplications": confirmed_matches,
        "anomaly_detected": bool(confirmed_matches),
    }
