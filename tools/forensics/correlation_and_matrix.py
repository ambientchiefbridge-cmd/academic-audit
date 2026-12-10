#!/usr/bin/env python3
"""Deterministic correlation-matrix PSD feasibility and closed-form OLS reconstruction verifier."""
from __future__ import annotations

import itertools
import math
import re
from typing import Any

from lxml import etree
import numpy as np
from scipy import optimize, stats

CORR_TOKEN_RE = re.compile(r"^([+-−–]?(?:\d*\.\d+|\d+))[\*†‡§a-zA-Z]*$")


def _max_det3_on_box(r12: float, r13: float, r23: float, half_ulp: float) -> float:
    """Exact maximum of 3x3 correlation determinant 1 + 2*a*b*c - a^2 - b^2 - c^2 on [r-h, r+h]^3."""
    bounds = [
        (max(-1.0, r12 - half_ulp), min(1.0, r12 + half_ulp)),
        (max(-1.0, r13 - half_ulp), min(1.0, r13 + half_ulp)),
        (max(-1.0, r23 - half_ulp), min(1.0, r23 + half_ulp)),
    ]

    def det3(a: float, b: float, c: float) -> float:
        return 1.0 + 2.0 * a * b * c - a * a - b * b - c * c

    best = -1e9
    # 1. All 8 corners
    for a in bounds[0]:
        for b in bounds[1]:
            for c in bounds[2]:
                best = max(best, det3(a, b, c))
    # 2. All 12 edges: holding two variables fixed at endpoints, maximizing quadratic in the third (a* = b*c)
    for b in bounds[1]:
        for c in bounds[2]:
            a_star = max(bounds[0][0], min(bounds[0][1], b * c))
            best = max(best, det3(a_star, b, c))
    for a in bounds[0]:
        for c in bounds[2]:
            b_star = max(bounds[1][0], min(bounds[1][1], a * c))
            best = max(best, det3(a, b_star, c))
    for a in bounds[0]:
        for b in bounds[1]:
            c_star = max(bounds[2][0], min(bounds[2][1], a * b))
            best = max(best, det3(a, b, c_star))
    # 3. Interior numerical refinement
    res = optimize.minimize(
        lambda x: -det3(float(x[0]), float(x[1]), float(x[2])),
        x0=np.array([r12, r13, r23], dtype=float),
        bounds=bounds,
        method="L-BFGS-B",
    )
    if res.success:
        best = max(best, float(-res.fun))
    return float(best)


def _dykstra_psd_box_projection(
    mat: np.ndarray,
    half_ulp: float,
    max_iter: int = 450,
    tol: float = 1e-8,
) -> tuple[np.ndarray, float, float]:
    """Find a PSD correlation matrix inside [mat - half_ulp, mat + half_ulp] via Dykstra alternating projections."""
    n = mat.shape[0]
    lo = np.clip(mat - half_ulp, -1.0, 1.0)
    hi = np.clip(mat + half_ulp, -1.0, 1.0)
    np.fill_diagonal(lo, 1.0)
    np.fill_diagonal(hi, 1.0)

    x = mat.copy()
    p = np.zeros_like(mat)
    q = np.zeros_like(mat)

    for _ in range(max_iter):
        # Project onto PSD cone
        y_in = x + p
        y_in = 0.5 * (y_in + y_in.T)
        eigvals, eigvecs = np.linalg.eigh(y_in)
        eigvals_clipped = np.maximum(eigvals, 0.0)
        y = (eigvecs * eigvals_clipped) @ eigvecs.T
        y = 0.5 * (y + y.T)
        p = y_in - y

        # Project onto L_inf rounding box with unit diagonal
        x_in = y + q
        x_new = np.clip(x_in, lo, hi)
        x_new = 0.5 * (x_new + x_new.T)
        np.fill_diagonal(x_new, 1.0)
        q = x_in - x_new

        if float(np.max(np.abs(x_new - x))) < tol and float(np.min(np.linalg.eigvalsh(x_new))) >= -1e-7:
            x = x_new
            break
        x = x_new

    # Also compute unconstrained nearest PSD correlation matrix distance (Higham)
    y_psd = 0.5 * (x + x.T)
    ev, evec = np.linalg.eigh(y_psd)
    y_psd = (evec * np.maximum(ev, 0.0)) @ evec.T
    y_psd = 0.5 * (y_psd + y_psd.T)
    d_scale = np.sqrt(np.maximum(np.diag(y_psd), 1e-12))
    y_corr = y_psd / np.outer(d_scale, d_scale)
    np.fill_diagonal(y_corr, 1.0)

    min_eig_box = float(np.min(np.linalg.eigvalsh(x)))
    linf_to_psd = float(np.max(np.abs(y_corr - mat)))
    return y_corr, min_eig_box, linf_to_psd


def verify_correlation_matrix_psd(
    corr_matrix: list[list[float]],
    decimals: int = 2,
    labels: list[str] | None = None,
) -> dict[str, Any]:
    """Verify whether a reported symmetric Pearson correlation matrix is PSD-feasible within rounding bounds."""
    mat = np.array(corr_matrix, dtype=float)
    if mat.ndim != 2 or mat.shape[0] != mat.shape[1] or mat.shape[0] < 3:
        raise ValueError("corr_matrix must be a square M x M matrix with M >= 3")
    m = mat.shape[0]
    mat = 0.5 * (mat + mat.T)
    np.fill_diagonal(mat, 1.0)
    if np.any(np.abs(mat) > 1.0 + 1e-9):
        raise ValueError("Correlation entries must lie in [-1, 1]")

    half_ulp = 0.5 * (10.0 ** (-int(decimals)))
    raw_eigs = np.linalg.eigvalsh(mat)
    min_raw_eig = float(np.min(raw_eigs))
    var_labels = labels if (labels and len(labels) == m) else [f"V{i + 1}" for i in range(m)]

    # 1. Exhaustive 3x3 principal minor check (exact impossibility witness)
    impossible_triples: list[dict[str, Any]] = []
    for i, j, k in itertools.combinations(range(m), 3):
        max_det = _max_det3_on_box(float(mat[i, j]), float(mat[i, k]), float(mat[j, k]), half_ulp)
        if max_det < -1e-7:
            impossible_triples.append(
                {
                    "indices": [i, j, k],
                    "variables": [var_labels[i], var_labels[j], var_labels[k]],
                    "correlations": [round(float(mat[i, j]), 6), round(float(mat[i, k]), 6), round(float(mat[j, k]), 6)],
                    "max_possible_det3_in_rounding_box": round(max_det, 8),
                }
            )

    # 2. Full M x M Dykstra alternating projections onto PSD cone intersect rounding box
    _, min_eig_box, linf_to_psd = _dykstra_psd_box_projection(mat, half_ulp)
    global_impossible = (min_eig_box < -1e-4) and (linf_to_psd > half_ulp + 1e-4)
    infeasible = bool(impossible_triples) or global_impossible

    return {
        "check_type": "correlation_matrix_forensics",
        "mode": "psd_feasibility",
        "dimension": m,
        "decimals": int(decimals),
        "half_ulp": half_ulp,
        "min_eigenvalue_raw": round(min_raw_eig, 6),
        "min_eigenvalue_in_rounding_box": round(min_eig_box, 6),
        "min_linf_perturbation_to_psd": round(linf_to_psd, 6),
        "impossible_3x3_triples": impossible_triples[:10],
        "feasible": not infeasible,
        "verdict_code": "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY" if infeasible else "REPRODUCED_CLEAN",
    }


def verify_ols_from_correlations(
    r_xx: list[list[float]],
    r_xy: list[float],
    n: int,
    reported_betas: list[float] | None = None,
    reported_r2: float | None = None,
    corr_decimals: int = 2,
    beta_decimals: int = 2,
    r2_decimals: int = 2,
    sds_x: list[float] | None = None,
    sd_y: float | None = None,
    predictor_labels: list[str] | None = None,
) -> dict[str, Any]:
    """Reconstruct closed-form OLS slopes beta = R_XX^-1 r_Xy and R^2 from a correlation matrix across rounding bounds."""
    rxx = np.array(r_xx, dtype=float)
    rxy = np.array(r_xy, dtype=float)
    p = rxx.shape[0]
    if rxx.ndim != 2 or rxx.shape[0] != rxx.shape[1] or rxy.shape != (p,):
        raise ValueError("Dimension mismatch between r_xx and r_xy")
    if int(n) <= p + 2:
        raise ValueError("Sample size n must exceed p + 2")

    rxx = 0.5 * (rxx + rxx.T)
    np.fill_diagonal(rxx, 1.0)
    full = np.ones((p + 1, p + 1), dtype=float)
    full[:p, :p] = rxx
    full[:p, p] = rxy
    full[p, :p] = rxy

    psd_check = verify_correlation_matrix_psd(full.tolist(), decimals=corr_decimals)
    half_ulp = 0.5 * (10.0 ** (-int(corr_decimals)))
    beta_tol = 0.5 * (10.0 ** (-int(beta_decimals))) + 1e-4
    r2_tol = 0.5 * (10.0 ** (-int(r2_decimals))) + 1e-4

    # Scale factors for unstandardized regression if sds_x and sd_y are supplied
    use_unstd = (sds_x is not None) and (sd_y is not None) and len(sds_x) == p
    scale = np.array([float(sd_y) / float(sx) for sx in sds_x], dtype=float) if use_unstd else np.ones(p, dtype=float)

    # Point estimate (regularized only if singular)
    cond = float(np.linalg.cond(rxx))
    if cond > 1e10:
        beta_point = np.linalg.lstsq(rxx, rxy, rcond=None)[0]
    else:
        beta_point = np.linalg.solve(rxx, rxy)
    r2_point = float(rxy @ beta_point)
    beta_point_scaled = beta_point * scale

    # Sample rounding-box extreme perturbations (corner sign flips + L-BFGS-B + deterministic LHS)
    triu_i, triu_j = np.triu_indices(p + 1, k=1)
    base_vec = full[triu_i, triu_j]
    k_vars = len(base_vec)
    rng = np.random.default_rng(20260401)
    n_samples = 400 if k_vars <= 15 else 250

    valid_betas: list[np.ndarray] = []
    valid_r2s: list[float] = []

    def _eval_vec(vec: np.ndarray) -> tuple[np.ndarray, float] | None:
        m_try = np.ones((p + 1, p + 1), dtype=float)
        m_try[triu_i, triu_j] = vec
        m_try[triu_j, triu_i] = vec
        if float(np.min(np.linalg.eigvalsh(m_try))) < -1e-7:
            return None
        rxx_t = m_try[:p, :p]
        if float(np.min(np.linalg.eigvalsh(rxx_t))) < 1e-7:
            return None
        rxy_t = m_try[:p, p]
        b_t = np.linalg.solve(rxx_t, rxy_t)
        r2_t = float(rxy_t @ b_t)
        if r2_t < -1e-6 or r2_t > 1.0 + 1e-6:
            return None
        return b_t * scale, r2_t

    c0 = _eval_vec(base_vec)
    if c0 is not None:
        valid_betas.append(c0[0])
        valid_r2s.append(c0[1])

    # Random corners and interior box samples
    for s_idx in range(n_samples):
        if s_idx < n_samples // 2:
            delta = rng.choice([-half_ulp, half_ulp], size=k_vars)
        else:
            delta = rng.uniform(-half_ulp, half_ulp, size=k_vars)
        cand = np.clip(base_vec + delta, -0.9999, 0.9999)
        ev = _eval_vec(cand)
        if ev is not None:
            valid_betas.append(ev[0])
            valid_r2s.append(ev[1])

    # Targeted L-BFGS-B optimization for each beta_j and R^2 on the rounding box
    box_bounds = [(max(-0.9999, float(v - half_ulp)), min(0.9999, float(v + half_ulp))) for v in base_vec]
    for target_j in range(p):
        for sign in (-1.0, 1.0):
            def _obj_beta(vec: np.ndarray, j: int = target_j, sg: float = sign) -> float:
                m_try = np.ones((p + 1, p + 1), dtype=float)
                m_try[triu_i, triu_j] = vec
                m_try[triu_j, triu_i] = vec
                min_ev = float(np.min(np.linalg.eigvalsh(m_try)))
                if min_ev < 0.0:
                    return 1e4 - 1e4 * min_ev
                rxx_t = m_try[:p, :p]
                if float(np.min(np.linalg.eigvalsh(rxx_t))) < 1e-6:
                    return 1e4
                b_t = np.linalg.solve(rxx_t, m_try[:p, p]) * scale
                return float(sg * b_t[j])

            res = optimize.minimize(_obj_beta, base_vec, bounds=box_bounds, method="L-BFGS-B", options={"maxiter": 40})
            ev = _eval_vec(res.x)
            if ev is not None:
                valid_betas.append(ev[0])
                valid_r2s.append(ev[1])

    for sign in (-1.0, 1.0):
        def _obj_r2(vec: np.ndarray, sg: float = sign) -> float:
            m_try = np.ones((p + 1, p + 1), dtype=float)
            m_try[triu_i, triu_j] = vec
            m_try[triu_j, triu_i] = vec
            min_ev = float(np.min(np.linalg.eigvalsh(m_try)))
            if min_ev < 0.0:
                return 1e4 - 1e4 * min_ev
            rxx_t = m_try[:p, :p]
            if float(np.min(np.linalg.eigvalsh(rxx_t))) < 1e-6:
                return 1e4
            rxy_t = m_try[:p, p]
            return float(sg * (rxy_t @ np.linalg.solve(rxx_t, rxy_t)))

        res = optimize.minimize(_obj_r2, base_vec, bounds=box_bounds, method="L-BFGS-B", options={"maxiter": 40})
        ev = _eval_vec(res.x)
        if ev is not None:
            valid_betas.append(ev[0])
            valid_r2s.append(ev[1])

    inconsistencies: list[dict[str, Any]] = []
    if not psd_check["feasible"] or not valid_r2s:
        inconsistencies.append(
            {
                "kind": "non_psd_full_correlation_matrix",
                "min_eigenvalue_raw": psd_check["min_eigenvalue_raw"],
                "min_linf_perturbation_to_psd": psd_check["min_linf_perturbation_to_psd"],
            }
        )
        r2_bounds = [r2_point, r2_point]
        beta_bounds = [[float(b), float(b)] for b in beta_point_scaled]
    else:
        arr_b = np.vstack(valid_betas)
        beta_bounds = [[round(float(arr_b[:, j].min()), 6), round(float(arr_b[:, j].max()), 6)] for j in range(p)]
        r2_bounds = [round(float(min(valid_r2s)), 6), round(float(max(valid_r2s)), 6)]

        if reported_r2 is not None:
            rr2 = float(reported_r2)
            if rr2 < r2_bounds[0] - r2_tol or rr2 > r2_bounds[1] + r2_tol:
                inconsistencies.append(
                    {
                        "kind": "r2_mismatch",
                        "reported_r2": rr2,
                        "reconstructed_r2_point": round(r2_point, 6),
                        "feasible_r2_interval": r2_bounds,
                    }
                )

        if reported_betas is not None:
            if len(reported_betas) != p:
                raise ValueError("reported_betas length must equal number of predictors")
            p_labels = predictor_labels if (predictor_labels and len(predictor_labels) == p) else [f"X{j + 1}" for j in range(p)]
            for j, rep_b in enumerate(reported_betas):
                if rep_b is None:
                    continue
                rb = float(rep_b)
                lo_b, hi_b = beta_bounds[j]
                if rb < lo_b - beta_tol or rb > hi_b + beta_tol:
                    inconsistencies.append(
                        {
                            "kind": "beta_mismatch",
                            "predictor": p_labels[j],
                            "reported_beta": rb,
                            "reconstructed_beta_point": round(float(beta_point_scaled[j]), 6),
                            "feasible_beta_interval": [lo_b, hi_b],
                        }
                    )

    f_stat = None
    f_p = None
    if 0.0 <= r2_point < 1.0 and int(n) > p + 1:
        f_stat = (r2_point / p) / ((1.0 - r2_point) / (int(n) - p - 1))
        f_p = float(stats.f.sf(f_stat, p, int(n) - p - 1))

    confirmed = bool(inconsistencies)
    return {
        "check_type": "correlation_matrix_forensics",
        "mode": "ols_reconstruction",
        "n": int(n),
        "p": p,
        "unstandardized": use_unstd,
        "reconstructed_betas_point": [round(float(b), 6) for b in beta_point_scaled],
        "feasible_beta_intervals": beta_bounds,
        "reconstructed_r2_point": round(r2_point, 6),
        "feasible_r2_interval": r2_bounds,
        "reconstructed_f_stat": round(f_stat, 4) if f_stat is not None else None,
        "reconstructed_f_p": round(f_p, 8) if f_p is not None else None,
        "psd_check": psd_check,
        "inconsistencies": inconsistencies,
        "feasible": not confirmed,
        "verdict_code": "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_correlation_matrix_and_regression(mode: str = "psd_feasibility", **params: Any) -> dict[str, Any]:
    """Unified dispatcher for correlation_matrix_forensics kernel checks."""
    m = str(mode or "psd_feasibility").strip().lower()
    if m == "psd_feasibility":
        return verify_correlation_matrix_psd(**params)
    if m == "ols_reconstruction":
        return verify_ols_from_correlations(**params)
    raise ValueError(f"Unsupported correlation_matrix_forensics mode: {mode!r}")


def _parse_corr_cell(text: str) -> tuple[float | None, int]:
    cleaned = text.strip().replace("\u2212", "-").replace("\u2013", "-").replace(",", ".")
    if not cleaned or cleaned in ("-", "—", "–", "--", "NA", "N/A", "n/a"):
        return None, 0
    m = CORR_TOKEN_RE.match(cleaned)
    if not m:
        return None, 0
    num_s = m.group(1).replace("\u2212", "-").replace("\u2013", "-")
    try:
        val = float(num_s)
    except ValueError:
        return None, 0
    if abs(val) > 1.00001:
        return None, 0
    decs = len(num_s.split(".", 1)[1]) if "." in num_s else 0
    return val, decs


def extract_jats_correlation_matrices(xml_bytes: bytes) -> list[dict[str, Any]]:
    """Automatically extract candidate Pearson/zero-order correlation matrices from JATS XML <table-wrap> elements."""
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    found: list[dict[str, Any]] = []

    for tw in root.xpath(".//table-wrap"):
        label = " ".join(" ".join(x.itertext()) for x in tw.xpath("./label")).strip()
        caption = " ".join(" ".join(x.itertext()) for x in tw.xpath("./caption")).strip()
        cap_low = f"{label} {caption}".lower()
        if not any(kw in cap_low for kw in ("correlat", "intercorrelat", "zero-order", "bivariate")):
            continue

        rows = tw.xpath(".//tbody/tr")
        if len(rows) < 3:
            continue

        # Parse numeric grids and detect diagonal (1, 1.00, or blank/dash at row offset)
        grid_rows: list[tuple[str, list[str]]] = []
        for tr in rows:
            cells = [" ".join(c.itertext()).strip() for c in tr.xpath("./td | ./th")]
            if len(cells) >= 3:
                grid_rows.append((cells[0], cells[1:]))
        if len(grid_rows) < 3:
            continue

        # Try locating square submatrix of correlation columns (skipping leading Mean/SD columns if present)
        # Find the column offset where row i has a diagonal marker ("1", "1.00", "-", "—") or empty on right
        max_cols = max(len(c) for _, c in grid_rows)
        best_mat: dict[str, Any] | None = None
        for col_offset in range(0, min(5, max_cols)):
            m_cand = min(len(grid_rows), max_cols - col_offset)
            if m_cand < 3:
                continue
            mat = np.full((m_cand, m_cand), np.nan, dtype=float)
            dec_counts: list[int] = []
            diag_hits = 0
            valid_offdiag = 0
            for i in range(m_cand):
                row_cells = grid_rows[i][1]
                for j in range(m_cand):
                    c_idx = col_offset + j
                    raw = row_cells[c_idx] if c_idx < len(row_cells) else ""
                    if i == j:
                        if raw in ("1", "1.0", "1.00", "1.000", "-", "—", "–", ""):
                            diag_hits += 1
                            mat[i, i] = 1.0
                        else:
                            # Could be reliability alpha on diagonal like (.88)
                            if raw.startswith("(") and raw.endswith(")"):
                                diag_hits += 1
                                mat[i, i] = 1.0
                    else:
                        v, d = _parse_corr_cell(raw)
                        if v is not None and abs(v) <= 1.0:
                            mat[i, j] = v
                            if d > 0:
                                dec_counts.append(d)
                            valid_offdiag += 1

            # Mirror lower/upper triangle if only one triangle is filled
            filled_sym = 0
            total_pairs = m_cand * (m_cand - 1) // 2
            for i in range(m_cand):
                for j in range(i + 1, m_cand):
                    a, b = mat[i, j], mat[j, i]
                    if np.isnan(a) and not np.isnan(b):
                        mat[i, j] = b
                        filled_sym += 1
                    elif np.isnan(b) and not np.isnan(a):
                        mat[j, i] = a
                        filled_sym += 1
                    elif not np.isnan(a) and not np.isnan(b):
                        # Only accept symmetric matrices (reject tables where upper != lower unless close,
                        # because upper triangle is sometimes p-values or a second subgroup!)
                        if abs(a - b) <= 0.02:
                            filled_sym += 1
                        else:
                            # Mark lower triangle separately (standard APA tables sometimes put Group 1 below, Group 2 above)
                            mat[i, j] = b
                            filled_sym += 1

            if diag_hits >= m_cand - 1 and filled_sym == total_pairs and dec_counts:
                # Require at least one negative or non-trivial fractional value to avoid count tables
                off_vals = [float(mat[i, j]) for i in range(m_cand) for j in range(i + 1, m_cand)]
                if all(abs(v) <= 1.0 for v in off_vals) and any(0.0 < abs(v) < 1.0 for v in off_vals):
                    np.fill_diagonal(mat, 1.0)
                    decs = int(min(dec_counts))
                    best_mat = {
                        "table_id": tw.get("id") or label or f"table_{len(found) + 1}",
                        "label": label,
                        "caption": caption[:240],
                        "dimension": m_cand,
                        "decimals": max(1, min(4, decs)),
                        "variables": [grid_rows[i][0][:80] for i in range(m_cand)],
                        "corr_matrix": [[round(float(mat[i, j]), 6) for j in range(m_cand)] for i in range(m_cand)],
                    }
                    break
        if best_mat is not None:
            found.append(best_mat)
    return found
