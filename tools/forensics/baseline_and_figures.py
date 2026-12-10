#!/usr/bin/env python3
"""Correlation-aware Carlisle-Stouffer baseline forensics and pure-NumPy/SciPy/Pillow D4 figure duplication verifier."""
from __future__ import annotations

import base64
import html as html_lib
import io
import math
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image
from scipy import ndimage, stats

# Precomputed 16x16 sampling grid and 4x4 cell indices for vectorized RootSIFT extraction
_SIFT_U, _SIFT_V = np.meshgrid(np.linspace(-0.9375, 0.9375, 16), np.linspace(-0.9375, 0.9375, 16))
_SIFT_U_FLAT = _SIFT_U.ravel().astype(np.float64)
_SIFT_V_FLAT = _SIFT_V.ravel().astype(np.float64)
_SIFT_WIN_W = np.exp(-0.5 * (_SIFT_U_FLAT ** 2 + _SIFT_V_FLAT ** 2) / (0.60 ** 2))
_CELL_X = np.tile(np.repeat(np.arange(4), 4), (16, 1))
_CELL_Y = np.repeat(np.arange(4), 4)[:, None]
_SIFT_CELL_IDX = (_CELL_Y * 4 + _CELL_X).ravel().astype(np.int64)

_ORI_U, _ORI_V = np.meshgrid(np.linspace(-1.0, 1.0, 9), np.linspace(-1.0, 1.0, 9))
_ORI_U_FLAT = _ORI_U.ravel().astype(np.float64)
_ORI_V_FLAT = _ORI_V.ravel().astype(np.float64)
_ORI_WIN_W = np.exp(-0.5 * (_ORI_U_FLAT ** 2 + _ORI_V_FLAT ** 2) / (0.55 ** 2))


def verify_baseline_table_carlisle(
    variables: list[dict[str, Any]],
    max_corr: float = 0.5,
    alpha_tail: float = 0.001,
) -> dict[str, Any]:
    """Correlation-aware Carlisle-Stouffer baseline table uniformity check for randomized trials.

    Computes two-sample summary p-values per baseline variable, combines via Stouffer Z,
    and evaluates a correlation-adjusted envelope rho in [0, max_corr] so correlated
    baseline measurements do not trigger false hyper-uniformity flags.
    """
    if len(variables) < 4:
        raise ValueError("Carlisle-Stouffer check requires at least 4 baseline variables")

    p_values: list[float] = []
    z_scores: list[float] = []
    details: list[dict[str, Any]] = []

    for idx, var in enumerate(variables):
        vtype = str(var.get("type") or "continuous").lower()
        name = str(var.get("name") or f"var_{idx + 1}")
        if vtype == "continuous":
            n1, m1, s1 = int(var["n1"]), float(var["mean1"]), float(var["sd1"])
            n2, m2, s2 = int(var["n2"]), float(var["mean2"]), float(var["sd2"])
            if n1 < 2 or n2 < 2 or s1 < 0 or s2 < 0:
                raise ValueError(f"Invalid continuous parameters for {name}")
            se = math.sqrt((s1 * s1) / n1 + (s2 * s2) / n2)
            if se <= 1e-12:
                pval = 1.0 if abs(m1 - m2) <= 1e-12 else 1e-12
            else:
                t_stat = abs(m1 - m2) / se
                # Welch-Satterthwaite df
                num = ((s1 * s1) / n1 + (s2 * s2) / n2) ** 2
                den = (((s1 * s1) / n1) ** 2) / (n1 - 1) + (((s2 * s2) / n2) ** 2) / (n2 - 1)
                df = max(1.0, num / max(1e-15, den))
                pval = float(min(1.0, max(1e-12, 2.0 * stats.t.sf(t_stat, df))))
        elif vtype == "categorical":
            table = var["table"]
            _, pval, _, _ = stats.chi2_contingency(table, correction=False)
            pval = float(min(1.0, max(1e-12, pval)))
        else:
            raise ValueError(f"Unsupported baseline variable type: {vtype!r}")

        # Clamp p slightly inside (0, 1) to prevent infinite inverse-normal Z
        p_clip = min(1.0 - 1e-9, max(1e-9, pval))
        # Stouffer direction: very large p (hyper-similar groups) => strongly negative Z; very small p => strongly positive Z
        z_i = float(stats.norm.isf(p_clip))
        p_values.append(pval)
        z_scores.append(z_i)
        details.append({"name": name, "p_value": round(pval, 6), "z_score": round(z_i, 4)})

    k = len(z_scores)
    z_sum = float(sum(z_scores))
    z_indep = z_sum / math.sqrt(k)
    p_two_sided_indep = float(2.0 * stats.norm.sf(abs(z_indep)))

    # Evaluate correlation-adjusted Stouffer Z across rho in [0, max_corr]
    z_corr = z_sum / math.sqrt(k + k * (k - 1) * max(0.0, max_corr))
    p_two_sided_corr = float(2.0 * stats.norm.sf(abs(z_corr)))

    # Fisher combined statistic (sensitive to extreme imbalance / broken randomization)
    fisher_stat = -2.0 * sum(math.log(max(1e-12, p)) for p in p_values)
    fisher_p = float(stats.chi2.sf(fisher_stat, 2 * k))

    # Flag only if two-sided tail remains < alpha_tail even after correlation adjustment
    anomaly = p_two_sided_corr < alpha_tail
    direction = "hyper_uniform_means" if z_sum < 0 else "imbalanced_randomization"

    return {
        "check_type": "baseline_carlisle",
        "variable_count": k,
        "variables": details,
        "stouffer_z_independent": round(z_indep, 4),
        "p_two_sided_independent": round(p_two_sided_indep, 8),
        "max_corr_assumed": max_corr,
        "stouffer_z_corr_adjusted": round(z_corr, 4),
        "p_two_sided_corr_adjusted": round(p_two_sided_corr, 8),
        "fisher_combined_p": round(fisher_p, 8),
        "direction": direction,
        "feasible": not anomaly,
        "verdict_code": "BASELINE_DISTRIBUTION_ANOMALY" if anomaly else "REPRODUCED_CLEAN",
    }


def _box_iou(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> float:
    x1 = max(a[0], b[0])
    y1 = max(a[1], b[1])
    x2 = min(a[2], b[2])
    y2 = min(a[3], b[3])
    inter = max(0, x2 - x1) * max(0, y2 - y1)
    area_a = max(0, a[2] - a[0]) * max(0, a[3] - a[1])
    area_b = max(0, b[2] - b[0]) * max(0, b[3] - b[1])
    union = area_a + area_b - inter
    return (inter / union) if union > 0 else 0.0


def _compute_ssim(a: np.ndarray, b: np.ndarray) -> float:
    """Mean Structural Similarity Index (SSIM) on [0, 1] float arrays using Gaussian local windows."""
    c1 = 0.01 ** 2
    c2 = 0.03 ** 2
    mu1 = ndimage.gaussian_filter(a, sigma=1.5)
    mu2 = ndimage.gaussian_filter(b, sigma=1.5)
    mu1_sq = mu1 * mu1
    mu2_sq = mu2 * mu2
    mu12 = mu1 * mu2
    s1_sq = np.maximum(0.0, ndimage.gaussian_filter(a * a, sigma=1.5) - mu1_sq)
    s2_sq = np.maximum(0.0, ndimage.gaussian_filter(b * b, sigma=1.5) - mu2_sq)
    s12 = ndimage.gaussian_filter(a * b, sigma=1.5) - mu12
    num = (2.0 * mu12 + c1) * (2.0 * s12 + c2)
    den = (mu1_sq + mu2_sq + c1) * (s1_sq + s2_sq + c2)
    return float(np.mean(num / np.maximum(1e-12, den)))


def _compute_ncc(a: np.ndarray, b: np.ndarray, mask: np.ndarray | None = None) -> float:
    if mask is not None:
        a_v = a[mask]
        b_v = b[mask]
    else:
        a_v = a.ravel()
        b_v = b.ravel()
    if a_v.size < 16:
        return 0.0
    a0 = a_v - np.mean(a_v)
    b0 = b_v - np.mean(b_v)
    den = float(np.linalg.norm(a0) * np.linalg.norm(b0))
    if den <= 1e-12:
        return 0.0
    return float(np.sum(a0 * b0) / den)


def _rank_equalize_float(arr: np.ndarray) -> np.ndarray:
    flat = arr.ravel()
    order = np.argsort(flat, kind="mergesort")
    ranks = np.empty_like(order, dtype=np.float64)
    ranks[order] = np.linspace(0.0, 1.0, flat.size, dtype=np.float64)
    return ranks.reshape(arr.shape)


def compute_highpass_ncc_vs_shifted(
    arr_a: np.ndarray,
    arr_b: np.ndarray,
    mask: np.ndarray | None = None,
    already_highpass: bool = False,
) -> dict[str, float]:
    """Compute dual-band high-pass NCC against a four-way shifted control null."""
    a = np.asarray(arr_a, dtype=np.float64)
    b = np.asarray(arr_b, dtype=np.float64)
    if a.shape != b.shape or a.size < 64:
        return {"highpass_ncc": 0.0, "shifted_control_ncc": 0.0, "highpass_ncc_margin": 0.0}

    valid = np.isfinite(a) & np.isfinite(b)
    if mask is not None:
        valid &= np.asarray(mask, dtype=bool)
    if float(np.mean(valid)) < 0.22:
        return {"highpass_ncc": 0.0, "shifted_control_ncc": 0.0, "highpass_ncc_margin": 0.0}

    a_fill = np.where(valid, a, float(np.mean(a[valid])))
    b_fill = np.where(valid, b, float(np.mean(b[valid])))
    if already_highpass:
        hp_a = a_fill
        hp_b = b_fill
    else:
        hp_a = (a_fill - ndimage.gaussian_filter(a_fill, sigma=2.0)) + 0.5 * (
            a_fill - ndimage.gaussian_filter(a_fill, sigma=4.0)
        )
        hp_b = (b_fill - ndimage.gaussian_filter(b_fill, sigma=2.0)) + 0.5 * (
            b_fill - ndimage.gaussian_filter(b_fill, sigma=4.0)
        )

    hp_ncc = _compute_ncc(hp_a, hp_b, mask=valid)
    h, w = a.shape
    dy = max(6, min(16, h // 4))
    dx = max(6, min(16, w // 4))
    shifts = ((dy, dx), (-dy, dx), (dy, -dx), (0, max(8, min(20, w // 3))))
    ctrl_vals: list[float] = []
    for sy, sx in shifts:
        rolled = np.roll(np.roll(hp_b, sy, axis=0), sx, axis=1)
        ctrl_vals.append(abs(_compute_ncc(hp_a, rolled, mask=valid)))
    ctrl_ncc = max(ctrl_vals) if ctrl_vals else 0.0
    return {
        "highpass_ncc": round(float(hp_ncc), 4),
        "shifted_control_ncc": round(float(ctrl_ncc), 4),
        "highpass_ncc_margin": round(float(hp_ncc - ctrl_ncc), 4),
    }


def _build_curve_ink_channel(gray: np.ndarray) -> np.ndarray:
    """Extract bidirectional interior curve-ink intensity while zeroing outer 8% plot-axis margins."""
    bg = ndimage.gaussian_filter(gray, sigma=5.0)
    ink = np.abs(bg - gray)
    ink = ndimage.gaussian_filter(ink, sigma=0.75)
    h, w = ink.shape
    my = max(4, int(round(0.08 * h)))
    mx = max(4, int(round(0.08 * w)))
    if h > 2 * my + 8 and w > 2 * mx + 8:
        ink[:my, :] = 0.0
        ink[-my:, :] = 0.0
        ink[:, :mx] = 0.0
        ink[:, -mx:] = 0.0
    peak = float(np.max(ink))
    if peak > 1e-6:
        ink = np.clip(ink / peak, 0.0, 1.0)
    return ink


def extract_multiscale_rootsift(
    gray: np.ndarray,
    max_keypoints: int = 320,
    channel: str = "texture",
) -> tuple[np.ndarray, np.ndarray]:
    """Vectorized pure-NumPy/SciPy multi-scale oriented RootSIFT (128-D) for texture or plot-curve channels."""
    arr = np.asarray(gray, dtype=np.float64)
    if arr.ndim != 2 or min(arr.shape) < 24:
        return np.zeros((0, 2), dtype=float), np.zeros((0, 128), dtype=float)
    if float(np.max(arr)) > 1.5:
        arr = arr / 255.0

    orig_h, orig_w = arr.shape
    max_side = max(orig_h, orig_w)
    if max_side > 768:
        ratio = 768.0 / float(max_side)
        new_w = max(24, int(round(orig_w * ratio)))
        new_h = max(24, int(round(orig_h * ratio)))
        pil = Image.fromarray(np.clip(arr * 255.0, 0, 255).astype(np.uint8), mode="L")
        work = np.asarray(pil.resize((new_w, new_h), Image.Resampling.BILINEAR), dtype=np.float64) / 255.0
        sx_back = orig_w / float(new_w)
        sy_back = orig_h / float(new_h)
    else:
        work = arr
        sx_back = 1.0
        sy_back = 1.0

    is_plot = str(channel or "texture").strip().lower() == "plot_curve"
    base_img = _build_curve_ink_channel(work) if is_plot else work

    sigmas = (1.1, 1.6, 2.3, 3.3)
    octaves: list[tuple[float, np.ndarray]] = [(1.0, base_img)]
    if min(base_img.shape) >= 64:
        half_w = max(24, base_img.shape[1] // 2)
        half_h = max(24, base_img.shape[0] // 2)
        pil_h = Image.fromarray(np.clip(base_img * 255.0, 0, 255).astype(np.uint8), mode="L")
        oct_half = np.asarray(pil_h.resize((half_w, half_h), Image.Resampling.BILINEAR), dtype=np.float64) / 255.0
        octaves.append((2.0, oct_half))

    all_pts: list[np.ndarray] = []
    all_descs: list[np.ndarray] = []
    all_scores: list[np.ndarray] = []
    per_oct_cap = max(80, int(max_keypoints * 0.8))

    for oct_scale, oct_img in octaves:
        oh, ow = oct_img.shape
        if min(oh, ow) < 20:
            continue
        blurred = [ndimage.gaussian_filter(oct_img, sigma=s) for s in sigmas]
        dogs = [blurred[i + 1] - blurred[i] for i in range(len(sigmas) - 1)]

        # Local contrast map to reject flat regions
        loc_mean = ndimage.uniform_filter(oct_img, size=7)
        loc_sq = ndimage.uniform_filter(oct_img * oct_img, size=7)
        loc_std = np.sqrt(np.maximum(0.0, loc_sq - loc_mean * loc_mean))
        std_floor = 0.015 if is_plot else 0.022

        oct_kps: list[tuple[float, float, float, int, float]] = []
        for lvl, dog in enumerate(dogs):
            abs_dog = np.abs(dog)
            local_max = abs_dog == ndimage.maximum_filter(abs_dog, size=5)
            # Hessian edge rejection (classic SIFT r=10 -> (r+1)^2/r = 12.1)
            dxx = ndimage.sobel(ndimage.sobel(dog, axis=1), axis=1)
            dyy = ndimage.sobel(ndimage.sobel(dog, axis=0), axis=0)
            dxy = ndimage.sobel(ndimage.sobel(dog, axis=1), axis=0)
            tr = dxx + dyy
            det = dxx * dyy - dxy * dxy
            not_edge = (det > 1e-10) & ((tr * tr) <= (14.0 if is_plot else 12.1) * det)

            border = max(6, int(round(3.5 * sigmas[lvl + 1])))
            if oh <= 2 * border + 2 or ow <= 2 * border + 2:
                continue
            valid_mask = np.zeros_like(local_max)
            valid_mask[border:-border, border:-border] = True
            if is_plot:
                my = max(border, int(round(0.08 * oh)))
                mx = max(border, int(round(0.08 * ow)))
                if oh > 2 * my + 4 and ow > 2 * mx + 4:
                    valid_mask[:, :] = False
                    valid_mask[my:-my, mx:-mx] = True

            thresh = max(0.008 if is_plot else 0.012, float(np.percentile(abs_dog[valid_mask], 88)))
            ys, xs = np.where(local_max & valid_mask & not_edge & (loc_std >= std_floor) & (abs_dog >= thresh))
            if ys.size == 0:
                continue
            sc = abs_dog[ys, xs]
            order = np.argsort(sc)[::-1][: max(40, per_oct_cap // max(1, len(dogs)))]
            for idx_k in order:
                oct_kps.append((float(xs[idx_k]), float(ys[idx_k]), float(sigmas[lvl + 1]), lvl + 1, float(sc[idx_k])))

        if not oct_kps:
            continue

        # Sort and keep top keypoints in this octave
        oct_kps.sort(key=lambda t: -t[4])
        oct_kps = oct_kps[:per_oct_cap]

        # Precompute gradients per Gaussian level in this octave
        grads = [np.gradient(b_img) for b_img in blurred]
        for lvl_idx in sorted({kp[3] for kp in oct_kps}):
            sub = [kp for kp in oct_kps if kp[3] == lvl_idx]
            k_n = len(sub)
            xs_k = np.array([kp[0] for kp in sub], dtype=np.float64)
            ys_k = np.array([kp[1] for kp in sub], dtype=np.float64)
            sig_k = np.array([kp[2] for kp in sub], dtype=np.float64)
            sc_k = np.array([kp[4] for kp in sub], dtype=np.float64)

            gy_img, gx_img = grads[lvl_idx]

            # 1. Vectorized dominant orientation estimation (36 bins)
            ori_r = 3.0 * sig_k[:, None]
            ox = xs_k[:, None] + ori_r * _ORI_U_FLAT[None, :]
            oy = ys_k[:, None] + ori_r * _ORI_V_FLAT[None, :]
            ogx = ndimage.map_coordinates(gx_img, [oy, ox], order=1, mode="nearest")
            ogy = ndimage.map_coordinates(gy_img, [oy, ox], order=1, mode="nearest")
            omag = np.hypot(ogx, ogy) * _ORI_WIN_W[None, :]
            oang = np.mod(np.arctan2(ogy, ogx), 2.0 * math.pi)
            obins = np.minimum(35, np.floor(oang / (2.0 * math.pi / 36.0)).astype(np.int64))
            flat_o = (np.arange(k_n, dtype=np.int64)[:, None] * 36 + obins).ravel()
            ohist = np.bincount(flat_o, weights=omag.ravel(), minlength=k_n * 36).reshape(k_n, 36)
            # 3-tap circular smooth
            ohist_s = (np.roll(ohist, -1, axis=1) + 2.0 * ohist + np.roll(ohist, 1, axis=1)) * 0.25
            best_bin = np.argmax(ohist_s, axis=1)
            theta = (best_bin.astype(np.float64) + 0.5) * (2.0 * math.pi / 36.0)

            # 2. Vectorized rotated 4x4x8 = 128-D RootSIFT descriptor extraction
            patch_r = 6.0 * sig_k[:, None]
            cos_t = np.cos(theta)[:, None]
            sin_t = np.sin(theta)[:, None]
            rx = cos_t * _SIFT_U_FLAT[None, :] - sin_t * _SIFT_V_FLAT[None, :]
            ry = sin_t * _SIFT_U_FLAT[None, :] + cos_t * _SIFT_V_FLAT[None, :]
            sx_grid = xs_k[:, None] + patch_r * rx
            sy_grid = ys_k[:, None] + patch_r * ry
            pgx = ndimage.map_coordinates(gx_img, [sy_grid, sx_grid], order=1, mode="nearest")
            pgy = ndimage.map_coordinates(gy_img, [sy_grid, sx_grid], order=1, mode="nearest")
            pmag = np.hypot(pgx, pgy) * _SIFT_WIN_W[None, :]
            pang = np.mod(np.arctan2(pgy, pgx) - theta[:, None], 2.0 * math.pi)
            pbins = np.minimum(7, np.floor(pang / (2.0 * math.pi / 8.0)).astype(np.int64))
            flat_d = (
                np.arange(k_n, dtype=np.int64)[:, None] * 128
                + _SIFT_CELL_IDX[None, :] * 8
                + pbins
            ).ravel()
            desc = np.bincount(flat_d, weights=pmag.ravel(), minlength=k_n * 128).reshape(k_n, 128)

            # Classic SIFT clamp + RootSIFT L1-sqrt Hellinger normalization
            l2 = np.linalg.norm(desc, axis=1, keepdims=True)
            desc = np.where(l2 > 1e-9, desc / np.maximum(1e-9, l2), 0.0)
            desc = np.minimum(desc, 0.2)
            l1 = np.sum(np.abs(desc), axis=1, keepdims=True)
            desc = np.sqrt(np.where(l1 > 1e-9, np.maximum(0.0, desc) / np.maximum(1e-9, l1), 0.0))
            l2_root = np.linalg.norm(desc, axis=1, keepdims=True)
            desc = np.where(l2_root > 1e-9, desc / np.maximum(1e-9, l2_root), 0.0)

            pts_crop = np.column_stack([xs_k * oct_scale * sx_back, ys_k * oct_scale * sy_back])
            all_pts.append(pts_crop)
            all_descs.append(desc)
            all_scores.append(sc_k)

    if not all_pts:
        return np.zeros((0, 2), dtype=float), np.zeros((0, 128), dtype=float)

    pts_cat = np.vstack(all_pts)
    descs_cat = np.vstack(all_descs)
    scores_cat = np.concatenate(all_scores)
    if len(scores_cat) > max_keypoints:
        top_idx = np.argsort(scores_cat)[::-1][:max_keypoints]
        pts_cat = pts_cat[top_idx]
        descs_cat = descs_cat[top_idx]
    return pts_cat, descs_cat


def _fit_ransac_affine_warp(
    pts_a: np.ndarray,
    desc_a: np.ndarray,
    pts_b: np.ndarray,
    desc_b: np.ndarray,
    arr_a: np.ndarray,
    arr_b: np.ndarray,
    reproj_tol: float = 4.5,
    ratio_thresh: float = 0.82,
    require_upright: bool = False,
    seed: int = 20261210,
) -> dict[str, Any]:
    """Match RootSIFT descriptors with Lowe ratio test, fit 0.2x-5x RANSAC affine warp B->A, and warp arr_b."""
    empty = {
        "ok": False,
        "inliers": 0,
        "pairs": [],
        "scale_ratio": 1.0,
        "span_ratio": 0.0,
        "warped_b": None,
        "valid_mask": None,
    }
    if len(pts_a) < 6 or len(pts_b) < 6:
        return empty

    sim = desc_a @ desc_b.T
    # Top-2 per row for Lowe distance ratio on unit RootSIFT vectors (d^2 = 2 - 2*sim)
    if sim.shape[1] < 2:
        return empty
    part = np.argpartition(sim, -2, axis=1)[:, -2:]
    matches: list[tuple[int, int]] = []
    best_a_for_b = np.argmax(sim, axis=0)
    for i in range(sim.shape[0]):
        j1, j2 = int(part[i, 0]), int(part[i, 1])
        if sim[i, j2] > sim[i, j1]:
            j1, j2 = j2, j1
        s1, s2 = float(sim[i, j1]), float(sim[i, j2])
        if s1 < 0.68:
            continue
        d1 = math.sqrt(max(0.0, 2.0 - 2.0 * s1))
        d2 = math.sqrt(max(1e-9, 2.0 - 2.0 * s2))
        if d1 <= ratio_thresh * d2 and int(best_a_for_b[j1]) == i:
            matches.append((i, j1))

    if len(matches) < 6:
        return empty

    src_b = np.array([pts_b[j] for _, j in matches], dtype=np.float64)
    dst_a = np.array([pts_a[i] for i, _ in matches], dtype=np.float64)
    ones = np.ones((len(matches), 1), dtype=np.float64)
    src_b_h = np.hstack([src_b, ones])

    rng = np.random.default_rng(seed)
    n_iter = min(320, max(60, len(matches) * 5))
    best_inliers = np.zeros(len(matches), dtype=bool)
    best_aff: np.ndarray | None = None
    best_scale = 1.0
    h_a, w_a = arr_a.shape

    for _ in range(n_iter):
        idx = rng.choice(len(matches), size=3, replace=False)
        sub_b = src_b_h[idx]
        if abs(np.linalg.det(sub_b)) < 1e-4:
            continue
        try:
            aff, _, _, _ = np.linalg.lstsq(sub_b, dst_a[idx], rcond=None)
        except np.linalg.LinAlgError:
            continue
        lin = aff[:2, :].T
        if require_upright:
            # Plots/curves must remain upright (no upside-down flip or >15 deg rotation)
            if np.linalg.det(lin) <= 0.0 or lin[0, 0] <= 0.15 or lin[1, 1] <= 0.15:
                continue
            if abs(math.atan2(lin[1, 0], lin[0, 0])) > math.radians(15.0):
                continue
        sv = np.linalg.svd(lin, compute_uv=False)
        if sv[1] <= 1e-6:
            continue
        scale_est = math.sqrt(float(sv[0] * sv[1]))
        if not (0.20 <= scale_est <= 5.0):
            continue
        if (sv[0] / sv[1]) > 2.8:
            continue
        pred_a = src_b_h @ aff
        err = np.linalg.norm(pred_a - dst_a, axis=1)
        inl = err <= reproj_tol
        if int(np.sum(inl)) > int(np.sum(best_inliers)):
            best_inliers = inl
            best_aff = aff
            best_scale = scale_est

    n_inl = int(np.sum(best_inliers))
    if n_inl < 6 or best_aff is None:
        return empty

    # Refine affine model via least squares over all inliers
    try:
        refined_aff, _, _, _ = np.linalg.lstsq(src_b_h[best_inliers], dst_a[best_inliers], rcond=None)
    except np.linalg.LinAlgError:
        refined_aff = best_aff

    lin_r = refined_aff[:2, :].T
    sv_r = np.linalg.svd(lin_r, compute_uv=False)
    if sv_r[1] <= 1e-6:
        return empty
    scale_r = math.sqrt(float(sv_r[0] * sv_r[1]))
    if not (0.20 <= scale_r <= 5.0) or (sv_r[0] / sv_r[1]) > 2.8:
        return empty

    inl_a = dst_a[best_inliers]
    inl_b = src_b[best_inliers]
    # Reject collinear matches (scale bars, single axis ticks) via 2D PCA singular values
    centered_a = inl_a - np.mean(inl_a, axis=0, keepdims=True)
    pca_sv = np.linalg.svd(centered_a, compute_uv=False)
    if len(pca_sv) < 2 or float(pca_sv[1]) < 6.0:
        return empty

    min_x, max_x = float(np.min(inl_a[:, 0])), float(np.max(inl_a[:, 0]))
    min_y, max_y = float(np.min(inl_a[:, 1])), float(np.max(inl_a[:, 1]))
    roi_w = max_x - min_x
    roi_h = max_y - min_y
    if roi_w < 40.0 or roi_h < 40.0:
        return empty
    span_x = roi_w / max(1.0, float(w_a))
    span_y = roi_h / max(1.0, float(h_a))
    span_ratio = min(span_x, span_y)
    if span_ratio < 0.12:
        return empty

    pad_x = max(6.0, 0.08 * roi_w)
    pad_y = max(6.0, 0.08 * roi_h)
    r_x0 = max(0, int(math.floor(min_x - pad_x)))
    r_y0 = max(0, int(math.floor(min_y - pad_y)))
    r_x1 = min(w_a, int(math.ceil(max_x + pad_x)))
    r_y1 = min(h_a, int(math.ceil(max_y + pad_y)))
    inlier_roi_a = (r_x0, r_y0, r_x1, r_y1)

    # Invert affine mapping A -> B for scipy.ndimage.affine_transform (which operates in (row=y, col=x))
    m_xy = np.eye(3, dtype=np.float64)
    m_xy[:2, :2] = refined_aff[:2, :].T
    m_xy[:2, 2] = refined_aff[2, :]
    try:
        inv_xy = np.linalg.inv(m_xy)
    except np.linalg.LinAlgError:
        return empty

    # Convert (x, y) affine matrix to (y, x) order for ndimage.affine_transform
    swap = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.float64)
    mat_yx = swap @ inv_xy[:2, :2] @ swap
    off_yx = np.array([inv_xy[1, 2], inv_xy[0, 2]], dtype=np.float64)

    warped_b = ndimage.affine_transform(
        arr_b,
        matrix=mat_yx,
        offset=off_yx,
        output_shape=arr_a.shape,
        order=1,
        mode="constant",
        cval=np.nan,
    )
    valid_mask = np.isfinite(warped_b)
    if float(np.mean(valid_mask)) < 0.22:
        return empty

    pairs = [
        ((float(inl_a[k, 0]), float(inl_a[k, 1])), (float(inl_b[k, 0]), float(inl_b[k, 1])))
        for k in range(len(inl_a))
    ]
    return {
        "ok": True,
        "inliers": n_inl,
        "pairs": pairs,
        "scale_ratio": round(scale_r, 3),
        "span_ratio": round(span_ratio, 3),
        "inlier_roi_a": inlier_roi_a,
        "warped_b": warped_b,
        "valid_mask": valid_mask,
    }


def _harris_keypoints(gray: np.ndarray, max_points: int = 80, patch_r: int = 4) -> tuple[np.ndarray, np.ndarray]:
    """Extract Harris corner keypoints and normalized local patch descriptors using SciPy only."""
    iy, ix = np.gradient(gray)
    ixx = ndimage.gaussian_filter(ix * ix, sigma=1.2)
    iyy = ndimage.gaussian_filter(iy * iy, sigma=1.2)
    ixy = ndimage.gaussian_filter(ix * iy, sigma=1.2)
    det = ixx * iyy - ixy * ixy
    trace = ixx + iyy
    resp = det - 0.04 * (trace * trace)

    # Local non-maximum suppression
    local_max = resp == ndimage.maximum_filter(resp, size=5)
    border = patch_r + 2
    mask = np.zeros_like(local_max)
    mask[border:-border, border:-border] = True
    ys, xs = np.where(local_max & mask & (resp > np.percentile(resp, 80)))
    if len(ys) == 0:
        return np.zeros((0, 2), dtype=float), np.zeros((0, (2 * patch_r + 1) ** 2), dtype=float)

    scores = resp[ys, xs]
    order = np.argsort(scores)[::-1][:max_points]
    ys, xs = ys[order], xs[order]

    pts = np.column_stack([xs.astype(float), ys.astype(float)])
    descs = []
    for y, x in zip(ys, xs):
        patch = gray[y - patch_r : y + patch_r + 1, x - patch_r : x + patch_r + 1].ravel()
        patch = patch - np.mean(patch)
        norm = np.linalg.norm(patch)
        descs.append(patch / norm if norm > 1e-8 else patch)
    return pts, np.vstack(descs)


def _ransac_affine_inliers(
    pts_a: np.ndarray,
    desc_a: np.ndarray,
    pts_b: np.ndarray,
    desc_b: np.ndarray,
    reproj_tol: float = 3.5,
    seed: int = 20261209,
) -> tuple[int, list[tuple[tuple[float, float], tuple[float, float]]]]:
    """Match normalized patch descriptors and count deterministic RANSAC affine inliers."""
    if len(pts_a) < 4 or len(pts_b) < 4:
        return 0, []
    sim = desc_a @ desc_b.T
    best_b = np.argmax(sim, axis=1)
    best_a = np.argmax(sim, axis=0)
    matches: list[tuple[int, int]] = []
    for i, j in enumerate(best_b):
        if best_a[j] == i and sim[i, j] >= 0.72:
            matches.append((i, int(j)))
    if len(matches) < 3:
        return 0, []

    src = np.array([pts_a[i] for i, _ in matches], dtype=float)
    dst = np.array([pts_b[j] for _, j in matches], dtype=float)
    rng = np.random.default_rng(seed)

    best_inliers: np.ndarray = np.zeros(len(matches), dtype=bool)
    n_iter = min(150, max(20, len(matches) * 3))
    ones = np.ones((len(matches), 1), dtype=float)
    src_h = np.hstack([src, ones])

    for _ in range(n_iter):
        idx = rng.choice(len(matches), size=3, replace=False)
        a_sub = src_h[idx]
        if abs(np.linalg.det(a_sub)) < 1e-6:
            continue
        try:
            aff, _, _, _ = np.linalg.lstsq(a_sub, dst[idx], rcond=None)
        except np.linalg.LinAlgError:
            continue
        pred = src_h @ aff
        err = np.linalg.norm(pred - dst, axis=1)
        inliers = err <= reproj_tol
        if int(np.sum(inliers)) > int(np.sum(best_inliers)):
            best_inliers = inliers

    matched_pairs = [
        ((float(src[k, 0]), float(src[k, 1])), (float(dst[k, 0]), float(dst[k, 1])))
        for k in range(len(matches))
        if best_inliers[k]
    ]
    return int(np.sum(best_inliers)), matched_pairs


def render_ab_overlay_svg(
    crop_a: Image.Image,
    crop_b_aligned: Image.Image,
    transform_label: str,
    ssim_val: float,
    ncc_val: float,
    inlier_pairs: list[tuple[tuple[float, float], tuple[float, float]]],
    output_svg_path: Path,
    highpass_ncc: float = 0.0,
    shifted_control_ncc: float = 0.0,
    scale_ratio: float = 1.0,
    channel_matched: str = "texture",
    label_a: str = "Panel A",
    label_b: str = "Panel B aligned",
) -> None:
    """Write a self-contained 3-panel SVG: Panel A | Panel B (aligned) | Green-Magenta Overlay."""
    size = 192
    a_gray = crop_a.convert("L").resize((size, size), Image.Resampling.BILINEAR)
    b_gray = crop_b_aligned.convert("L").resize((size, size), Image.Resampling.BILINEAR)

    a_u8 = np.asarray(a_gray, dtype=np.uint8)
    b_u8 = np.asarray(b_gray, dtype=np.uint8)
    # Green = Panel A, Magenta (R+B) = Panel B aligned -> identical pixels merge to neutral grey/white
    overlay_rgb = np.stack([b_u8, a_u8, b_u8], axis=-1)
    overlay_img = Image.fromarray(overlay_rgb, mode="RGB")

    def _to_b64(img: Image.Image) -> str:
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        return base64.b64encode(buf.getvalue()).decode("ascii")

    b64_a = _to_b64(a_gray)
    b64_b = _to_b64(b_gray)
    b64_ov = _to_b64(overlay_img)

    safe_t = html_lib.escape(transform_label)
    safe_ch = html_lib.escape(channel_matched)
    safe_la = html_lib.escape(label_a[:34])
    safe_lb = html_lib.escape(f"{label_b[:22]} ({transform_label})")

    scale_ax = size / max(1.0, float(crop_a.width))
    scale_ay = size / max(1.0, float(crop_a.height))
    lines_svg = []
    for (xa, ya), _ in inlier_pairs[:24]:
        x1 = 24 + min(size - 1, max(1, xa * scale_ax))
        y1 = 52 + min(size - 1, max(1, ya * scale_ay))
        x2 = 240 + min(size - 1, max(1, xa * scale_ax))
        y2 = 52 + min(size - 1, max(1, ya * scale_ay))
        lines_svg.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="#d93025" stroke-width="1.0" stroke-opacity="0.62" />'
            f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.2" fill="#00acc1" />'
            f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="2.2" fill="#d93025" />'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 672 284" width="672" height="284">
  <rect x="0" y="0" width="672" height="284" fill="#ffffff" stroke="#cbd5e1" />
  <text x="24" y="24" font-family="system-ui, -apple-system, Arial, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Alignment &amp; Green-Magenta Overlay Proof ({safe_t}, {safe_ch})</text>
  <text x="24" y="42" font-family="monospace" font-size="11" fill="#334155">SSIM={ssim_val:.3f} | HP-NCC={highpass_ncc:.3f} (ctrl={shifted_control_ncc:.3f}) | NCC={ncc_val:.3f} | scale={scale_ratio:.2f}x | inliers={len(inlier_pairs)}</text>
  <image x="24" y="52" width="{size}" height="{size}" href="data:image/png;base64,{b64_a}" />
  <image x="240" y="52" width="{size}" height="{size}" href="data:image/png;base64,{b64_b}" />
  <image x="456" y="52" width="{size}" height="{size}" href="data:image/png;base64,{b64_ov}" />
  <rect x="24" y="52" width="{size}" height="{size}" fill="none" stroke="#00acc1" stroke-width="1.5" />
  <rect x="240" y="52" width="{size}" height="{size}" fill="none" stroke="#d93025" stroke-width="1.5" />
  <rect x="456" y="52" width="{size}" height="{size}" fill="none" stroke="#64748b" stroke-width="1.5" />
  {"".join(lines_svg)}
  <text x="24" y="264" font-family="system-ui, Arial, sans-serif" font-size="11" fill="#1e293b">{safe_la}</text>
  <text x="240" y="264" font-family="system-ui, Arial, sans-serif" font-size="11" fill="#1e293b">{safe_lb}</text>
  <text x="456" y="264" font-family="system-ui, Arial, sans-serif" font-size="11" fill="#1e293b">Overlay (Green=A, Magenta=B)</text>
</svg>
"""
    output_svg_path.parent.mkdir(parents=True, exist_ok=True)
    output_svg_path.write_text(svg, encoding="utf-8", newline="\n")


def _render_alignment_svg(
    crop_a: Image.Image,
    crop_b_aligned: Image.Image,
    transform_label: str,
    ssim_val: float,
    ncc_val: float,
    inlier_pairs: list[tuple[tuple[float, float], tuple[float, float]]],
    output_svg_path: Path,
) -> None:
    render_ab_overlay_svg(
        crop_a=crop_a,
        crop_b_aligned=crop_b_aligned,
        transform_label=transform_label,
        ssim_val=ssim_val,
        ncc_val=ncc_val,
        inlier_pairs=inlier_pairs,
        output_svg_path=output_svg_path,
    )


def verify_subpanel_duplication(
    img_a_path: Path,
    box_a: tuple[int, int, int, int] | None = None,
    img_b_path: Path | None = None,
    box_b: tuple[int, int, int, int] | None = None,
    output_svg_path: Path | None = None,
    ssim_threshold: float = 0.82,
    min_inliers: int = 12,
    allow_inversion: bool = True,
    allow_scale_warp: bool = True,
    channel_mode: str = "auto",
    hp_ncc_threshold: float = 0.58,
) -> dict[str, Any]:
    """Verify D4 dihedral, contrast-inverted, multi-scale RootSIFT, or plot-curve duplication between two sub-panels."""
    target_b_path = img_b_path or img_a_path
    with Image.open(img_a_path) as full_a:
        full_a_l = full_a.convert("L")
        resolved_box_a = tuple(int(v) for v in box_a) if box_a else (0, 0, full_a_l.width, full_a_l.height)
        im_a = full_a_l.crop(resolved_box_a)
    with Image.open(target_b_path) as full_b:
        full_b_l = full_b.convert("L")
        resolved_box_b = tuple(int(v) for v in box_b) if box_b else (0, 0, full_b_l.width, full_b_l.height)
        im_b = full_b_l.crop(resolved_box_b)

    if img_a_path.resolve() == target_b_path.resolve():
        iou = _box_iou(resolved_box_a, resolved_box_b)
        if iou >= 0.05:
            return {
                "check_type": "subpanel_duplication",
                "feasible": True,
                "error": f"Overlapping boxes in same image (IoU={iou:.3f} >= 0.05); must be distinct sub-panels",
                "verdict_code": "REPRODUCED_CLEAN",
            }

    arr_a_128 = np.asarray(im_a.resize((128, 128), Image.Resampling.BILINEAR), dtype=np.float64) / 255.0
    arr_b_128 = np.asarray(im_b.resize((128, 128), Image.Resampling.BILINEAR), dtype=np.float64) / 255.0

    # Reject uniform/blank crops
    if float(np.std(arr_a_128)) < 0.02 or float(np.std(arr_b_128)) < 0.02:
        return {
            "check_type": "subpanel_duplication",
            "feasible": True,
            "error": "Crop variance too low (blank or uniform background)",
            "verdict_code": "REPRODUCED_CLEAN",
        }

    # --- Pass 1: Fixed-frame D4 dihedral (direct + optional 255-gray contrast inversion) ---
    cmode = str(channel_mode or "auto").strip().lower()
    pts_a_h, desc_a_h = _harris_keypoints(arr_a_128)
    arr_a_eq = _rank_equalize_float(arr_a_128)

    best_score = -1.0
    best_meta: dict[str, Any] = {
        "transform": "rot0",
        "ssim": 0.0,
        "rank_ssim": 0.0,
        "ncc": 0.0,
        "highpass_ncc": 0.0,
        "shifted_control_ncc": 0.0,
        "highpass_ncc_margin": 0.0,
        "ransac_inliers": 0,
        "is_contrast_inverted": False,
        "estimated_scale_ratio": 1.0,
        "channel_matched": "plot_curve" if cmode == "plot_curve" else "texture",
        "confirmed": False,
    }
    best_arr_b_vis = arr_b_128
    best_pairs: list[tuple[tuple[float, float], tuple[float, float]]] = []
    best_a_for_svg = im_a

    if cmode != "plot_curve":
        inv_choices = (False, True) if allow_inversion else (False,)
        for inv in inv_choices:
            src_b_inv = (1.0 - arr_b_128) if inv else arr_b_128
            for flip in (False, True):
                base = np.fliplr(src_b_inv) if flip else src_b_inv
                for k_rot in range(4):
                    cand = np.rot90(base, k=k_rot)
                    label = ("inv_" if inv else "") + f"rot{k_rot * 90}" + ("_hflip" if flip else "")
                    ssim_v = _compute_ssim(arr_a_128, cand)
                    rank_ssim_v = _compute_ssim(arr_a_eq, _rank_equalize_float(cand))
                    eff_ssim = max(ssim_v, rank_ssim_v if ssim_v >= 0.40 else ssim_v)
                    if eff_ssim > best_score:
                        ncc_v = _compute_ncc(arr_a_128, cand)
                        hp_stats = compute_highpass_ncc_vs_shifted(arr_a_128, cand)
                        pts_b_h, desc_b_h = _harris_keypoints(cand)
                        inliers, pairs = _ransac_affine_inliers(pts_a_h, desc_a_h, pts_b_h, desc_b_h)
                        d4_ok = (
                            (ssim_v >= ssim_threshold or (rank_ssim_v >= max(0.85, ssim_threshold) and hp_stats["highpass_ncc"] >= 0.52))
                            and inliers >= min_inliers
                            and hp_stats["highpass_ncc_margin"] >= 0.30
                        )
                        best_score = eff_ssim
                        best_arr_b_vis = cand
                        best_pairs = [
                            ((pa[0] * im_a.width / 128.0, pa[1] * im_a.height / 128.0), (pb[0], pb[1]))
                            for pa, pb in pairs
                        ]
                        best_meta = {
                            "transform": label,
                            "ssim": round(ssim_v, 6),
                            "rank_ssim": round(rank_ssim_v, 6),
                            "ncc": round(ncc_v, 6),
                            "highpass_ncc": hp_stats["highpass_ncc"],
                            "shifted_control_ncc": hp_stats["shifted_control_ncc"],
                            "highpass_ncc_margin": hp_stats["highpass_ncc_margin"],
                            "ransac_inliers": inliers,
                            "is_contrast_inverted": inv,
                            "estimated_scale_ratio": 1.0,
                            "channel_matched": "texture",
                            "confirmed": d4_ok,
                        }

    # --- Pass 2: Multi-scale oriented RootSIFT (0.2x-5x scale, 4 variants, texture + plot_curve channels) ---
    if allow_scale_warp and not best_meta["confirmed"]:
        arr_a_full = np.asarray(im_a, dtype=np.float64) / 255.0
        arr_b_full = np.asarray(im_b, dtype=np.float64) / 255.0
        # Cap working arrays to <= 768px for high-resolution composite sub-panel matching
        def _cap_img(img_f: np.ndarray, cap: int = 768) -> np.ndarray:
            mh = max(img_f.shape)
            if mh <= cap:
                return img_f
            r = cap / float(mh)
            nw, nh = max(32, int(round(img_f.shape[1] * r))), max(32, int(round(img_f.shape[0] * r)))
            p = Image.fromarray(np.clip(img_f * 255.0, 0, 255).astype(np.uint8), mode="L")
            return np.asarray(p.resize((nw, nh), Image.Resampling.BILINEAR), dtype=np.float64) / 255.0

        a_work = _cap_img(arr_a_full)
        b_work = _cap_img(arr_b_full)
        kp_cap = 480 if max(a_work.shape + b_work.shape) >= 360 else 320

        channels_to_try = ["texture", "plot_curve"] if cmode == "auto" else [cmode]
        variants: list[tuple[str, bool, bool]] = [("orig", False, False), ("hflip", True, False)]
        if allow_inversion:
            variants.extend([("inv", False, True), ("inv_hflip", True, True)])

        for ch in channels_to_try:
            pts_a_rs, desc_a_rs = extract_multiscale_rootsift(a_work, max_keypoints=kp_cap, channel=ch)
            if len(pts_a_rs) < 8:
                continue
            eval_a = _build_curve_ink_channel(a_work) if ch == "plot_curve" else a_work

            for v_label, do_flip, do_inv in variants:
                if ch == "plot_curve" and (do_inv or do_flip):
                    # Curve-ink channel is polarity-agnostic and curves must remain upright (non-mirrored)
                    continue
                b_var = (1.0 - b_work) if do_inv else b_work
                if do_flip:
                    b_var = np.fliplr(b_var)
                pts_b_rs, desc_b_rs = extract_multiscale_rootsift(b_var, max_keypoints=kp_cap, channel=ch)
                if len(pts_b_rs) < 8:
                    continue
                fit = _fit_ransac_affine_warp(
                    pts_a_rs,
                    desc_a_rs,
                    pts_b_rs,
                    desc_b_rs,
                    a_work,
                    b_var,
                    require_upright=(ch == "plot_curve"),
                )
                if not fit["ok"]:
                    continue

                warped_b = fit["warped_b"]
                vmask = fit["valid_mask"]
                rx0, ry0, rx1, ry1 = fit["inlier_roi_a"]

                if ch == "plot_curve":
                    h_e, w_e = eval_a.shape
                    my, mx = max(4, int(round(0.08 * h_e))), max(4, int(round(0.08 * w_e)))
                    inner_mask = np.zeros_like(vmask)
                    if h_e > 2 * my + 8 and w_e > 2 * mx + 8:
                        inner_mask[my:-my, mx:-mx] = True
                    else:
                        inner_mask[:, :] = True
                    wb_fill = np.where(vmask, warped_b, float(np.nanmedian(warped_b)))
                    eval_b_full = _build_curve_ink_channel(wb_fill)
                    eval_mask_full = vmask & inner_mask
                else:
                    eval_b_full = warped_b
                    eval_mask_full = vmask

                # Slice strictly to the matched inlier ROI so unrelated composite panels never dilute HP-NCC
                roi_a = eval_a[ry0:ry1, rx0:rx1]
                roi_b = eval_b_full[ry0:ry1, rx0:rx1]
                roi_mask = eval_mask_full[ry0:ry1, rx0:rx1]

                hp_stats = compute_highpass_ncc_vs_shifted(
                    roi_a,
                    roi_b,
                    mask=roi_mask,
                    already_highpass=(ch == "plot_curve"),
                )
                ncc_v = _compute_ncc(roi_a, roi_b, mask=roi_mask)
                wb_clean = np.where(roi_mask, roi_b, roi_a)
                ssim_v = _compute_ssim(roi_a, wb_clean)
                rank_ssim_v = _compute_ssim(_rank_equalize_float(roi_a), _rank_equalize_float(wb_clean))

                req_inl = max(16, min_inliers) if ch == "plot_curve" else max(14, min_inliers)
                req_hp = max(0.62, hp_ncc_threshold) if ch == "plot_curve" else hp_ncc_threshold
                rs_ok = (
                    fit["inliers"] >= req_inl
                    and hp_stats["highpass_ncc"] >= req_hp
                    and hp_stats["highpass_ncc_margin"] >= 0.35
                )

                cand_rank = (1.0 if rs_ok else 0.0) * 10.0 + hp_stats["highpass_ncc"]
                cur_rank = (1.0 if best_meta["confirmed"] else 0.0) * 10.0 + float(best_meta["highpass_ncc"])
                if rs_ok or (not best_meta["confirmed"] and cand_rank > cur_rank):
                    best_meta = {
                        "transform": f"affine_{v_label}",
                        "ssim": round(ssim_v, 6),
                        "rank_ssim": round(rank_ssim_v, 6),
                        "ncc": round(ncc_v, 6),
                        "highpass_ncc": hp_stats["highpass_ncc"],
                        "shifted_control_ncc": hp_stats["shifted_control_ncc"],
                        "highpass_ncc_margin": hp_stats["highpass_ncc_margin"],
                        "ransac_inliers": int(fit["inliers"]),
                        "is_contrast_inverted": do_inv,
                        "estimated_scale_ratio": float(fit["scale_ratio"]),
                        "channel_matched": ch,
                        "matched_roi_a": [rx0, ry0, rx1, ry1],
                        "confirmed": rs_ok,
                    }
                    vis_fill = float(np.nanmedian(warped_b)) if np.any(vmask) else 0.5
                    vis_b_full = np.where(vmask, warped_b, vis_fill)
                    roi_area_frac = ((rx1 - rx0) * (ry1 - ry0)) / max(1.0, float(a_work.shape[0] * a_work.shape[1]))
                    if rs_ok and roi_area_frac < 0.65:
                        # Zoom the 3-panel A | B | Green-Magenta overlay directly onto the matched sub-panel ROI
                        best_arr_b_vis = vis_b_full[ry0:ry1, rx0:rx1]
                        best_a_for_svg = Image.fromarray(
                            np.clip(a_work[ry0:ry1, rx0:rx1] * 255.0, 0, 255).astype(np.uint8), mode="L"
                        )
                        best_pairs = [
                            ((pa[0] - rx0, pa[1] - ry0), pb)
                            for pa, pb in fit["pairs"]
                            if rx0 <= pa[0] <= rx1 and ry0 <= pa[1] <= ry1
                        ]
                    else:
                        best_arr_b_vis = vis_b_full
                        best_a_for_svg = Image.fromarray(np.clip(a_work * 255.0, 0, 255).astype(np.uint8), mode="L")
                        best_pairs = fit["pairs"]
                    if rs_ok:
                        break
            if best_meta["confirmed"]:
                break

    confirmed = bool(best_meta["confirmed"])

    if output_svg_path is not None:
        aligned_img = Image.fromarray(np.clip(best_arr_b_vis * 255.0, 0, 255).astype(np.uint8), mode="L")
        render_ab_overlay_svg(
            crop_a=best_a_for_svg,
            crop_b_aligned=aligned_img,
            transform_label=str(best_meta.get("transform") or "rot0"),
            ssim_val=float(best_meta.get("ssim") or 0.0),
            ncc_val=float(best_meta.get("ncc") or 0.0),
            inlier_pairs=best_pairs,
            output_svg_path=output_svg_path,
            highpass_ncc=float(best_meta.get("highpass_ncc") or 0.0),
            shifted_control_ncc=float(best_meta.get("shifted_control_ncc") or 0.0),
            scale_ratio=float(best_meta.get("estimated_scale_ratio") or 1.0),
            channel_matched=str(best_meta.get("channel_matched") or "texture"),
        )

    return {
        "check_type": "subpanel_duplication",
        "box_a": list(resolved_box_a),
        "box_b": list(resolved_box_b),
        "best_transform": best_meta.get("transform"),
        "is_contrast_inverted": bool(best_meta.get("is_contrast_inverted", False)),
        "estimated_scale_ratio": float(best_meta.get("estimated_scale_ratio", 1.0)),
        "channel_matched": str(best_meta.get("channel_matched") or "texture"),
        "ssim": best_meta.get("ssim"),
        "ncc": best_meta.get("ncc"),
        "highpass_ncc": best_meta.get("highpass_ncc"),
        "shifted_control_ncc": best_meta.get("shifted_control_ncc"),
        "highpass_ncc_margin": best_meta.get("highpass_ncc_margin"),
        "ransac_inliers": best_meta.get("ransac_inliers"),
        "ssim_threshold": ssim_threshold,
        "min_inliers": min_inliers,
        "feasible": not confirmed,
        "verdict_code": "SUBPANEL_DUPLICATION_MATCH" if confirmed else "REPRODUCED_CLEAN",
    }


def _load_gray_float(
    img_path: Path | str,
    box: tuple[int, int, int, int] | list[int] | None = None,
) -> np.ndarray:
    """Load an image or sub-box as a float64 grayscale array in [0, 1]."""
    p = Path(img_path)
    with Image.open(p) as im:
        gray = im.convert("L")
        if box is not None:
            if len(box) != 4:
                raise ValueError("Crop box must have 4 integer coordinates [x0, y0, x1, y1]")
            x0, y0, x1, y1 = [int(v) for v in box]
            gray = gray.crop((x0, y0, x1, y1))
        return np.asarray(gray, dtype=np.float64) / 255.0


def verify_blot_splice_and_scale_bar(
    mode: str,
    img_path: Path | str | None = None,
    box: tuple[int, int, int, int] | list[int] | None = None,
    img_a_path: Path | str | None = None,
    img_b_path: Path | str | None = None,
    box_a: tuple[int, int, int, int] | list[int] | None = None,
    box_b: tuple[int, int, int, int] | list[int] | None = None,
    uncredited_or_distinct_conditions: bool = True,
    hp_ncc_threshold: float = 0.78,
    ssim_threshold: float = 0.88,
    min_margin_over_shifted: float = 0.25,
    allow_inversion: bool = True,
    discloses_splice_line: bool = False,
    min_z_score: float = 5.5,
    min_row_agreement: float = 0.65,
    min_step_gray: float = 10.0,
    scale_bar_px: float | None = None,
    scale_bar_um: float | None = None,
    panel_b_scale_bar_px: float | None = None,
    panel_b_scale_bar_um: float | None = None,
    claimed_magnification_ratio: float = 1.0,
    measured_object_px: float | None = None,
    claimed_object_um_min: float | None = None,
    claimed_object_um_max: float | None = None,
    panel_width_px: float | None = None,
    claimed_fov_um: float | None = None,
    ratio_tol: float = 0.25,
    min_factor_contradiction: float = 2.0,
) -> dict[str, Any]:
    """Detect Western blot loading-control strip reuse, undisclosed vertical gel splices, and scale-bar magnification contradictions."""
    mode_norm = str(mode or "").strip().lower()

    if mode_norm == "loading_control_strip_reuse":
        if img_a_path is None or img_b_path is None:
            raise ValueError("loading_control_strip_reuse requires img_a_path and img_b_path")
        arr_a = _load_gray_float(img_a_path, box_a)
        arr_b = _load_gray_float(img_b_path, box_b)
        if min(arr_a.shape) < 12 or min(arr_b.shape) < 12:
            raise ValueError("Loading control strips must be at least 12 px on each side")
        if float(np.std(arr_a) * 255.0) < 4.5 or float(np.std(arr_b) * 255.0) < 4.5:
            return {
                "check_type": "blot_splice_and_scale_bar",
                "mode": mode_norm,
                "reason": "near_flat_strip_rejected",
                "feasible": True,
                "verdict_code": "REPRODUCED_CLEAN",
            }
        # Resize B to match A's dimensions when aspect ratios are comparable
        ha, wa = arr_a.shape
        hb, wb = arr_b.shape
        if (ha, wa) != (hb, wb):
            pil_b = Image.fromarray(np.clip(arr_b * 255.0, 0, 255).astype(np.uint8), mode="L")
            arr_b = np.asarray(pil_b.resize((wa, ha), Image.Resampling.BILINEAR), dtype=np.float64) / 255.0

        variants: list[tuple[str, np.ndarray]] = [
            ("rot0", arr_b),
            ("fliph", np.fliplr(arr_b)),
            ("flipv", np.flipud(arr_b)),
            ("rot180", np.rot90(arr_b, 2)),
        ]
        inv_opts = (False, True) if allow_inversion else (False,)
        fine_a = arr_a - ndimage.gaussian_filter(arr_a, sigma=1.1)
        best: dict[str, Any] = {
            "transform": "rot0",
            "inverted": False,
            "highpass_ncc": 0.0,
            "fine_highpass_ncc": 0.0,
            "shifted_control_ncc": 0.0,
            "highpass_ncc_margin": 0.0,
            "ssim": 0.0,
            "matched": False,
        }
        for inv in inv_opts:
            for tname, tarr in variants:
                cand = (1.0 - tarr) if inv else tarr
                hp = compute_highpass_ncc_vs_shifted(arr_a, cand, already_highpass=False)
                fine_cand = cand - ndimage.gaussian_filter(cand, sigma=1.1)
                fine_hp_v = _compute_ncc(fine_a, fine_cand)
                ssim_v = _compute_ssim(arr_a, cand)
                hp_v = float(hp["highpass_ncc"])
                margin_v = float(hp["highpass_ncc_margin"])
                ok = fine_hp_v >= 0.62 and (
                    (hp_v >= float(hp_ncc_threshold) and margin_v >= float(min_margin_over_shifted) and ssim_v >= 0.72)
                    or (ssim_v >= float(ssim_threshold) and hp_v >= 0.65 and margin_v >= 0.20)
                )
                score = fine_hp_v + hp_v + 0.5 * ssim_v + (2.0 if ok else 0.0)
                best_score = (
                    float(best["fine_highpass_ncc"])
                    + float(best["highpass_ncc"])
                    + 0.5 * float(best["ssim"])
                    + (2.0 if best["matched"] else 0.0)
                )
                if score > best_score:
                    best = {
                        "transform": tname,
                        "inverted": inv,
                        "highpass_ncc": round(hp_v, 4),
                        "fine_highpass_ncc": round(float(fine_hp_v), 4),
                        "shifted_control_ncc": round(float(hp["shifted_control_ncc"]), 4),
                        "highpass_ncc_margin": round(margin_v, 4),
                        "ssim": round(float(ssim_v), 4),
                        "matched": ok,
                    }
        confirmed = bool(best["matched"]) and bool(uncredited_or_distinct_conditions)
        return {
            "check_type": "blot_splice_and_scale_bar",
            "mode": mode_norm,
            "uncredited_or_distinct_conditions": bool(uncredited_or_distinct_conditions),
            **best,
            "feasible": not confirmed,
            "verdict_code": "BLOT_SPLICE_OR_SCALE_CONTRADICTION" if confirmed else "REPRODUCED_CLEAN",
        }

    if mode_norm == "vertical_splice_discontinuity":
        if img_path is None:
            raise ValueError("vertical_splice_discontinuity requires img_path")
        arr_255 = _load_gray_float(img_path, box) * 255.0
        h, w = arr_255.shape
        if h < 16 or w < 24:
            raise ValueError("Gel strip crop must be at least 16x24 px for splice discontinuity check")

        # Column-to-column unsigned and signed jumps on interior columns
        diff_x = arr_255[:, 1:] - arr_255[:, :-1]  # shape (h, w-1), index c corresponds to boundary x=c+1
        col_mean_abs = np.mean(np.abs(diff_x), axis=0)
        border = max(3, int(round(0.08 * w)))
        interior_idx = np.arange(border, max(border + 1, (w - 1) - border))

        # Mask explicit white/black divider lines that researchers add to disclose splices
        explicit_divider = np.zeros(w - 1, dtype=bool)
        for c in range(w - 1):
            col_l = arr_255[:, c]
            col_r = arr_255[:, c + 1]
            if (
                float(np.mean(col_l >= 245.0)) >= 0.85
                or float(np.mean(col_r >= 245.0)) >= 0.85
                or float(np.mean(col_l <= 10.0)) >= 0.85
                or float(np.mean(col_r <= 10.0)) >= 0.85
            ):
                explicit_divider[c] = True

        # Zero out columns adjacent to explicit divider seams so honest splice markers are never flagged
        near_divider = explicit_divider.copy()
        for shift in (-2, -1, 1, 2):
            near_divider |= np.roll(explicit_divider, shift)

        valid_cols = [int(c) for c in interior_idx if not near_divider[c]]
        if len(valid_cols) < 8:
            return {
                "check_type": "blot_splice_and_scale_bar",
                "mode": mode_norm,
                "explicit_divider_columns": int(np.sum(explicit_divider)),
                "discloses_splice_line": True,
                "feasible": True,
                "verdict_code": "REPRODUCED_CLEAN",
            }

        bg_vals = col_mean_abs[valid_cols]
        med = float(np.median(bg_vals))
        mad = max(0.5, float(np.median(np.abs(bg_vals - med))) * 1.4826)

        best_col = max(valid_cols, key=lambda c: float(col_mean_abs[c]))
        peak_step = float(col_mean_abs[best_col])
        z_score = (peak_step - med) / mad

        row_med = np.median(np.abs(diff_x[:, valid_cols]), axis=1)
        row_thresh = np.maximum(6.0, 2.5 * row_med)
        row_agreement = float(np.mean(np.abs(diff_x[:, best_col]) > row_thresh))

        edge_rows = max(2, int(round(0.20 * h)))
        bg_diff_top_bot = np.concatenate([diff_x[:edge_rows, best_col], diff_x[-edge_rows:, best_col]])
        bg_shift = abs(float(np.mean(bg_diff_top_bot)))

        nbr_l = float(col_mean_abs[max(0, best_col - 2)])
        nbr_r = float(col_mean_abs[min(w - 2, best_col + 2)])
        nbr_ratio = peak_step / max(1.0, 0.5 * (nbr_l + nbr_r))

        seam_detected = (
            z_score >= float(min_z_score)
            and row_agreement >= float(min_row_agreement)
            and (peak_step >= float(min_step_gray) or bg_shift >= float(min_step_gray))
            and nbr_ratio >= 3.0
        )
        confirmed = seam_detected and (not bool(discloses_splice_line))
        return {
            "check_type": "blot_splice_and_scale_bar",
            "mode": mode_norm,
            "peak_boundary_x": int(best_col + 1),
            "peak_step_gray": round(peak_step, 3),
            "background_shift_gray": round(bg_shift, 3),
            "median_col_step": round(med, 3),
            "z_score": round(z_score, 3),
            "row_agreement": round(row_agreement, 4),
            "neighbor_ratio": round(nbr_ratio, 3),
            "explicit_divider_columns": int(np.sum(explicit_divider)),
            "discloses_splice_line": bool(discloses_splice_line),
            "feasible": not confirmed,
            "verdict_code": "BLOT_SPLICE_OR_SCALE_CONTRADICTION" if confirmed else "REPRODUCED_CLEAN",
        }

    if mode_norm == "scale_bar_magnification_contradiction":
        if scale_bar_px is None or scale_bar_um is None or float(scale_bar_px) <= 0 or float(scale_bar_um) <= 0:
            raise ValueError("scale_bar_magnification_contradiction requires positive scale_bar_px and scale_bar_um")
        um_per_px = float(scale_bar_um) / float(scale_bar_px)
        contradictions: list[dict[str, Any]] = []

        if panel_b_scale_bar_px is not None and panel_b_scale_bar_um is not None:
            if float(panel_b_scale_bar_px) <= 0 or float(panel_b_scale_bar_um) <= 0:
                raise ValueError("panel_b scale bar pixel and micron lengths must be positive")
            um_per_px_b = float(panel_b_scale_bar_um) / float(panel_b_scale_bar_px)
            observed_scale_ratio = um_per_px / max(1e-12, um_per_px_b)
            expected_ratio = max(1e-12, float(claimed_magnification_ratio))
            rel_err = abs(observed_scale_ratio - expected_ratio) / expected_ratio
            if rel_err > float(ratio_tol):
                contradictions.append(
                    {
                        "kind": "cross_panel_scale_ratio_mismatch",
                        "um_per_px_a": round(um_per_px, 6),
                        "um_per_px_b": round(um_per_px_b, 6),
                        "observed_um_per_px_ratio": round(observed_scale_ratio, 4),
                        "claimed_magnification_ratio": round(expected_ratio, 4),
                        "rel_discrepancy": round(rel_err, 4),
                    }
                )

        if measured_object_px is not None and float(measured_object_px) > 0:
            implied_um = float(measured_object_px) * um_per_px
            too_small = (
                claimed_object_um_min is not None
                and implied_um < float(claimed_object_um_min) / max(1.01, float(min_factor_contradiction))
            )
            too_large = (
                claimed_object_um_max is not None
                and implied_um > float(claimed_object_um_max) * max(1.01, float(min_factor_contradiction))
            )
            if too_small or too_large:
                contradictions.append(
                    {
                        "kind": "implied_biological_structure_size_impossible",
                        "measured_object_px": float(measured_object_px),
                        "implied_um": round(implied_um, 4),
                        "claimed_object_um_range": [claimed_object_um_min, claimed_object_um_max],
                    }
                )

        if panel_width_px is not None and claimed_fov_um is not None and float(panel_width_px) > 0 and float(claimed_fov_um) > 0:
            implied_fov = float(panel_width_px) * um_per_px
            fov_err = abs(implied_fov - float(claimed_fov_um)) / float(claimed_fov_um)
            if fov_err > float(ratio_tol):
                contradictions.append(
                    {
                        "kind": "field_of_view_contradiction",
                        "implied_fov_um": round(implied_fov, 4),
                        "claimed_fov_um": float(claimed_fov_um),
                        "rel_discrepancy": round(fov_err, 4),
                    }
                )

        confirmed = bool(contradictions)
        return {
            "check_type": "blot_splice_and_scale_bar",
            "mode": mode_norm,
            "um_per_px": round(um_per_px, 6),
            "contradictions": contradictions,
            "feasible": not confirmed,
            "verdict_code": "BLOT_SPLICE_OR_SCALE_CONTRADICTION" if confirmed else "REPRODUCED_CLEAN",
        }

    raise ValueError(f"Unsupported blot_splice_and_scale_bar mode: {mode!r}")
