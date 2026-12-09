#!/usr/bin/env python3
"""Correlation-aware Carlisle-Stouffer baseline forensics and pure-NumPy/SciPy/Pillow D4 figure duplication verifier."""
from __future__ import annotations

import base64
import io
import math
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image
from scipy import ndimage, stats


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


def _compute_ncc(a: np.ndarray, b: np.ndarray) -> float:
    a0 = a - np.mean(a)
    b0 = b - np.mean(b)
    den = float(np.linalg.norm(a0) * np.linalg.norm(b0))
    if den <= 1e-12:
        return 0.0
    return float(np.sum(a0 * b0) / den)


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


def _render_alignment_svg(
    crop_a: Image.Image,
    crop_b_aligned: Image.Image,
    transform_label: str,
    ssim_val: float,
    ncc_val: float,
    inlier_pairs: list[tuple[tuple[float, float], tuple[float, float]]],
    output_svg_path: Path,
) -> None:
    """Write a self-contained SVG showing side-by-side panels and RANSAC matched keypoint links."""
    size = 192
    buf_a = io.BytesIO()
    crop_a.resize((size, size)).save(buf_a, format="PNG")
    b64_a = base64.b64encode(buf_a.getvalue()).decode("ascii")

    buf_b = io.BytesIO()
    crop_b_aligned.resize((size, size)).save(buf_b, format="PNG")
    b64_b = base64.b64encode(buf_b.getvalue()).decode("ascii")

    scale = size / 128.0
    lines_svg = []
    for (xa, ya), (xb, yb) in inlier_pairs[:24]:
        x1 = 24 + xa * scale
        y1 = 44 + ya * scale
        x2 = 248 + xb * scale
        y2 = 44 + yb * scale
        lines_svg.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="#d93025" stroke-width="1.1" stroke-opacity="0.72" />'
            f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.5" fill="#00acc1" />'
            f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="2.5" fill="#d93025" />'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 464 272" width="464" height="272">
  <rect x="0" y="0" width="464" height="272" fill="#ffffff" stroke="#cccccc" />
  <text x="24" y="24" font-family="Arial, sans-serif" font-size="13" fill="#111111">Sub-panel alignment proof ({transform_label})</text>
  <text x="24" y="38" font-family="Arial, sans-serif" font-size="11" fill="#444444">SSIM={ssim_val:.4f} | NCC={ncc_val:.4f} | RANSAC inliers={len(inlier_pairs)}</text>
  <image x="24" y="44" width="{size}" height="{size}" href="data:image/png;base64,{b64_a}" />
  <image x="248" y="44" width="{size}" height="{size}" href="data:image/png;base64,{b64_b}" />
  <rect x="24" y="44" width="{size}" height="{size}" fill="none" stroke="#00acc1" stroke-width="1.5" />
  <rect x="248" y="44" width="{size}" height="{size}" fill="none" stroke="#d93025" stroke-width="1.5" />
  {"".join(lines_svg)}
  <text x="24" y="256" font-family="Arial, sans-serif" font-size="11" fill="#222222">Panel A crop</text>
  <text x="248" y="256" font-family="Arial, sans-serif" font-size="11" fill="#222222">Panel B aligned ({transform_label})</text>
</svg>
"""
    output_svg_path.parent.mkdir(parents=True, exist_ok=True)
    output_svg_path.write_text(svg, encoding="utf-8", newline="\n")


def verify_subpanel_duplication(
    img_a_path: Path,
    box_a: tuple[int, int, int, int],
    img_b_path: Path,
    box_b: tuple[int, int, int, int],
    output_svg_path: Path | None = None,
    ssim_threshold: float = 0.82,
    min_inliers: int = 12,
) -> dict[str, Any]:
    """Verify D4 dihedral transformation duplication between two distinct figure sub-panels."""
    if img_a_path.resolve() == img_b_path.resolve():
        iou = _box_iou(box_a, box_b)
        if iou >= 0.05:
            return {
                "check_type": "subpanel_duplication",
                "feasible": True,
                "error": f"Overlapping boxes in same image (IoU={iou:.3f} >= 0.05); must be distinct sub-panels",
                "verdict_code": "REPRODUCED_CLEAN",
            }

    im_a = Image.open(img_a_path).convert("L").crop(box_a)
    im_b = Image.open(img_b_path).convert("L").crop(box_b)
    arr_a = np.asarray(im_a.resize((128, 128), Image.Resampling.BILINEAR), dtype=float) / 255.0
    arr_b_base = np.asarray(im_b.resize((128, 128), Image.Resampling.BILINEAR), dtype=float) / 255.0

    # Reject uniform/blank crops
    if float(np.std(arr_a)) < 0.03 or float(np.std(arr_b_base)) < 0.03:
        return {
            "check_type": "subpanel_duplication",
            "feasible": True,
            "error": "Crop variance too low (blank or uniform background)",
            "verdict_code": "REPRODUCED_CLEAN",
        }

    pts_a, desc_a = _harris_keypoints(arr_a)

    best_score = -1.0
    best_meta: dict[str, Any] = {}
    best_arr_b = arr_b_base
    best_pairs: list[tuple[tuple[float, float], tuple[float, float]]] = []

    for flip in (False, True):
        base = np.fliplr(arr_b_base) if flip else arr_b_base
        for k_rot in range(4):
            cand = np.rot90(base, k=k_rot)
            label = f"rot{k_rot * 90}" + ("_hflip" if flip else "")
            ssim_v = _compute_ssim(arr_a, cand)
            ncc_v = _compute_ncc(arr_a, cand)
            if ssim_v > best_score:
                pts_b, desc_b = _harris_keypoints(cand)
                inliers, pairs = _ransac_affine_inliers(pts_a, desc_a, pts_b, desc_b)
                best_score = ssim_v
                best_arr_b = cand
                best_pairs = pairs
                best_meta = {
                    "transform": label,
                    "ssim": round(ssim_v, 6),
                    "ncc": round(ncc_v, 6),
                    "ransac_inliers": inliers,
                }

    confirmed = (best_meta.get("ssim", 0.0) >= ssim_threshold) and (best_meta.get("ransac_inliers", 0) >= min_inliers)

    if output_svg_path is not None:
        aligned_img = Image.fromarray(np.clip(best_arr_b * 255.0, 0, 255).astype(np.uint8))
        _render_alignment_svg(
            crop_a=im_a,
            crop_b_aligned=aligned_img,
            transform_label=str(best_meta.get("transform") or "rot0"),
            ssim_val=float(best_meta.get("ssim") or 0.0),
            ncc_val=float(best_meta.get("ncc") or 0.0),
            inlier_pairs=best_pairs,
            output_svg_path=output_svg_path,
        )

    return {
        "check_type": "subpanel_duplication",
        "best_transform": best_meta.get("transform"),
        "ssim": best_meta.get("ssim"),
        "ncc": best_meta.get("ncc"),
        "ransac_inliers": best_meta.get("ransac_inliers"),
        "ssim_threshold": ssim_threshold,
        "min_inliers": min_inliers,
        "feasible": not confirmed,
        "verdict_code": "SUBPANEL_DUPLICATION_MATCH" if confirmed else "REPRODUCED_CLEAN",
    }
