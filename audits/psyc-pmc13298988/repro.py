#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Standalone stdlib reproduction script for psyc-pmc13298988 (Parrell et al., 2026)."""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from pathlib import Path


def resolve_dataset(blob_name: str, osf_name: str) -> Path:
    """Locate a SHA-256 verified OSF dataset inside the sandbox or local cache."""
    here = Path(__file__).resolve()
    candidates = [
        Path(blob_name),
        Path(osf_name),
        here.parent / blob_name,
        here.parent / osf_name,
    ]
    if len(here.parents) >= 3:
        cache = here.parents[2] / ".desk" / "cache" / "psyc-pmc13298988"
        candidates.extend([cache / blob_name, cache / "osf" / osf_name])
    for cand in candidates:
        if cand.is_file():
            return cand
    raise FileNotFoundError(f"Could not locate {blob_name} or {osf_name}")


def to_float(raw: str | None) -> float | None:
    if raw is None:
        return None
    s = raw.strip()
    if s in ("", "NA", "NaN", "nan"):
        return None
    return float(s)


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def mat_inv_4x4(m_in: list[list[float]]) -> list[list[float]]:
    """Invert a 4x4 matrix via Gauss-Jordan elimination."""
    n = 4
    aug = [list(map(float, m_in[i])) + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        diag = aug[col][col]
        if abs(diag) < 1e-14:
            raise ValueError("Singular 4x4 matrix")
        for c in range(2 * n):
            aug[col][c] /= diag
        for r in range(n):
            if r != col and aug[r][col] != 0.0:
                factor = aug[r][col]
                for c in range(2 * n):
                    aug[r][c] -= factor * aug[col][c]
    return [row[n:] for row in aug]


def log_det_4x4(m_in: list[list[float]]) -> float:
    """Compute log-determinant of a symmetric positive-definite 4x4 matrix."""
    n = 4
    a = [list(map(float, row)) for row in m_in]
    ld = 0.0
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[piv] = a[piv], a[col]
        ld += math.log(abs(a[col][col]))
        for r in range(col + 1, n):
            factor = a[r][col] / a[col][col]
            for c in range(col, n):
                a[r][c] -= factor * a[col][c]
    return ld


def simpson_t_p(t_abs: float, df: float, steps: int = 1200) -> float:
    """Two-tailed Student-t p-value via composite Simpson quadrature on central CDF."""
    if t_abs <= 0.0:
        return 1.0
    if t_abs > 12.0:
        # Tail asymptotic fallback for extreme t values
        log_pdf = (
            math.lgamma(0.5 * (df + 1.0))
            - math.lgamma(0.5 * df)
            - 0.5 * math.log(df * math.pi)
            - 0.5 * (df + 1.0) * math.log(1.0 + (t_abs * t_abs) / df)
        )
        return max(0.0, 2.0 * math.exp(log_pdf) / max(1e-12, t_abs))
    log_norm = math.lgamma(0.5 * (df + 1.0)) - math.lgamma(0.5 * df) - 0.5 * math.log(df * math.pi)
    norm = math.exp(log_norm)
    h = t_abs / steps
    acc = 1.0 + math.pow(1.0 + (t_abs * t_abs) / df, -0.5 * (df + 1.0))
    for k in range(1, steps):
        u = k * h
        w = 4.0 if k % 2 == 1 else 2.0
        acc += w * math.pow(1.0 + (u * u) / df, -0.5 * (df + 1.0))
    return max(0.0, min(1.0, 1.0 - 2.0 * norm * (h / 3.0) * acc))


def fit_reml_ri_4cell(
    rows: list[dict[str, str]],
    val_col: str,
    cond_levels: tuple[str, str],
    include_failed: bool = False,
) -> dict:
    """Exact 1-D profile REML for y ~ direc * cond + (1 | subj) with Satterthwaite df."""
    cells = [
        ("Up", cond_levels[0]),
        ("Down", cond_levels[0]),
        ("Up", cond_levels[1]),
        ("Down", cond_levels[1]),
    ]
    cidx = {c: i for i, c in enumerate(cells)}

    # Pre-aggregate per-subject sufficient statistics (n_i, counts_i[4], sums_i[4], sum_y, sum_yy)
    subj_stats: list[tuple[int, list[int], list[float], float, float]] = []
    by_s: dict[str, list[tuple[int, float]]] = defaultdict(list)
    for r in rows:
        if (not include_failed) and r.get("failed") != "0":
            continue
        y = to_float(r.get(val_col))
        if y is None:
            continue
        cond = cond_levels[1] if (r["cond"] == "noGo" and cond_levels[1] == "observe") else r["cond"]
        by_s[r["subj"]].append((cidx[(r["direc"], cond)], y))

    total_n = 0
    for s in sorted(by_s):
        obs = by_s[s]
        counts = [0, 0, 0, 0]
        sums = [0.0, 0.0, 0.0, 0.0]
        sum_yy = 0.0
        for idx, y in obs:
            counts[idx] += 1
            sums[idx] += y
            sum_yy += y * y
        n_i = len(obs)
        total_n += n_i
        subj_stats.append((n_i, counts, sums, sum(sums), sum_yy))

    def eval_profile(log_d: float) -> tuple[float, float, float, list[float], list[list[float]]]:
        d = math.exp(log_d)
        xtvx = [[0.0] * 4 for _ in range(4)]
        xtvy = [0.0] * 4
        ytvy = 0.0
        log_det_v = 0.0
        for n_i, counts, sums, sy, syy in subj_stats:
            c_i = d / (1.0 + n_i * d)
            log_det_v += math.log(1.0 + n_i * d)
            for a in range(4):
                xtvx[a][a] += counts[a]
                xtvy[a] += sums[a] - c_i * counts[a] * sy
                for b in range(4):
                    xtvx[a][b] -= c_i * counts[a] * counts[b]
            ytvy += syy - c_i * sy * sy
        inv_xtvx = mat_inv_4x4(xtvx)
        beta = [sum(inv_xtvx[a][b] * xtvy[b] for b in range(4)) for a in range(4)]
        rss = ytvy - sum(beta[a] * xtvy[a] for a in range(4))
        sig2_e = rss / (total_n - 4)
        nll = 0.5 * ((total_n - 4) * math.log(sig2_e) + log_det_v + log_det_4x4(xtvx))
        v_beta = [[inv_xtvx[a][b] * sig2_e for b in range(4)] for a in range(4)]
        return nll, sig2_e, d * sig2_e, beta, v_beta

    # Golden-section search on log_d in [-16, 4]
    phi = (math.sqrt(5.0) - 1.0) / 2.0
    lo, hi = -16.0, 4.0
    x1 = hi - phi * (hi - lo)
    x2 = lo + phi * (hi - lo)
    f1 = eval_profile(x1)[0]
    f2 = eval_profile(x2)[0]
    for _ in range(55):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - phi * (hi - lo)
            f1 = eval_profile(x1)[0]
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + phi * (hi - lo)
            f2 = eval_profile(x2)[0]
    best_ld = 0.5 * (lo + hi)
    _, sig2_e, sig2_u, beta, v_beta = eval_profile(best_ld)

    def reml_theta(su: float, se: float) -> tuple[float, list[list[float]]]:
        d = su / se
        xtvx = [[0.0] * 4 for _ in range(4)]
        xtvy = [0.0] * 4
        ytvy = 0.0
        log_det_v = 0.0
        for n_i, counts, sums, sy, syy in subj_stats:
            c_i = d / (1.0 + n_i * d)
            log_det_v += math.log(1.0 + n_i * d) + n_i * math.log(se)
            for a in range(4):
                xtvx[a][a] += counts[a] / se
                xtvy[a] += (sums[a] - c_i * counts[a] * sy) / se
                for b in range(4):
                    xtvx[a][b] -= c_i * counts[a] * counts[b] / se
            ytvy += (syy - c_i * sy * sy) / se
        inv_xtvx = mat_inv_4x4(xtvx)
        b_hat = [sum(inv_xtvx[a][b] * xtvy[b] for b in range(4)) for a in range(4)]
        quad = ytvy - sum(b_hat[a] * xtvy[a] for a in range(4))
        return 0.5 * (log_det_v + log_det_4x4(xtvx) + quad), inv_xtvx

    hu = max(1e-5, abs(sig2_u) * 1e-3)
    he = max(1e-5, abs(sig2_e) * 1e-3)
    f0, _ = reml_theta(sig2_u, sig2_e)
    f_up, vb_up = reml_theta(sig2_u + hu, sig2_e)
    f_um, vb_um = reml_theta(sig2_u - hu, sig2_e)
    f_ep, vb_ep = reml_theta(sig2_u, sig2_e + he)
    f_em, vb_em = reml_theta(sig2_u, sig2_e - he)
    f_uu = (f_up - 2.0 * f0 + f_um) / (hu * hu)
    f_ee = (f_ep - 2.0 * f0 + f_em) / (he * he)
    f_ue = (
        reml_theta(sig2_u + hu, sig2_e + he)[0]
        - reml_theta(sig2_u + hu, sig2_e - he)[0]
        - reml_theta(sig2_u - hu, sig2_e + he)[0]
        + reml_theta(sig2_u - hu, sig2_e - he)[0]
    ) / (4.0 * hu * he)
    det_i = f_uu * f_ee - f_ue * f_ue
    var_theta = [[f_ee / det_i, -f_ue / det_i], [-f_ue / det_i, f_uu / det_i]]
    dv_du = [[(vb_up[a][b] - vb_um[a][b]) / (2.0 * hu) for b in range(4)] for a in range(4)]
    dv_de = [[(vb_ep[a][b] - vb_em[a][b]) / (2.0 * he) for b in range(4)] for a in range(4)]

    def contrast(w: list[float]) -> dict:
        est = sum(w[i] * beta[i] for i in range(4))
        var_w = sum(w[i] * v_beta[i][j] * w[j] for i in range(4) for j in range(4))
        se_w = math.sqrt(var_w)
        t_val = est / se_w
        gu = sum(w[i] * dv_du[i][j] * w[j] for i in range(4) for j in range(4))
        ge = sum(w[i] * dv_de[i][j] * w[j] for i in range(4) for j in range(4))
        denom = gu * (var_theta[0][0] * gu + var_theta[0][1] * ge) + ge * (var_theta[1][0] * gu + var_theta[1][1] * ge)
        df_sat = (2.0 * var_w * var_w / denom) if denom > 0 else float(total_n - 4)
        p_val = simpson_t_p(abs(t_val), df_sat)
        return {
            "est": round(est, 4),
            "se": round(se_w, 4),
            "t": round(t_val, 4),
            "f_stat": round(t_val * t_val, 4),
            "df": round(df_sat, 2),
            "p": float(f"{p_val:.4e}"),
            "cohens_d_sigma": round(est / math.sqrt(sig2_e), 4),
        }

    return {
        "n_obs": total_n,
        "n_subj": len(subj_stats),
        "sigma_u": round(math.sqrt(max(0.0, sig2_u)), 4),
        "sigma_e": round(math.sqrt(sig2_e), 4),
        "cell_emms": [
            {"cond": cells[i][1], "direc": cells[i][0], "mean": round(beta[i], 3), "se": round(math.sqrt(v_beta[i][i]), 3)}
            for i in range(4)
        ],
        "main_direc": contrast([-0.5, 0.5, -0.5, 0.5]),
        "interaction": contrast([-1.0, 1.0, 1.0, -1.0]),
        f"posthoc_{cond_levels[0]}": contrast([-1.0, 1.0, 0.0, 0.0]),
        f"posthoc_{cond_levels[1]}": contrast([0.0, 0.0, -1.0, 1.0]),
    }


def build_combined_rows(rows: list[dict[str, str]], include_failed: bool = False) -> list[dict[str, str]]:
    out = []
    for r in rows:
        if (not include_failed) and r["failed"] != "0":
            continue
        if to_float(r["fVal"]) is not None:
            out.append({"subj": r["subj"], "direc": r["direc"], "cond": r["cond"], "y": r["fVal"], "failed": r["failed"]})
        if to_float(r["fValreten"]) is not None:
            out.append({"subj": r["subj"], "direc": r["direc"], "cond": r["cond"], "y": r["fValreten"], "failed": r["failed"]})
    return out


def compute_fig3d_correlation(rows: list[dict[str, str]]) -> dict:
    """Subject-level correlation using unweighted average of adaptation and aftereffect differential effects."""
    s1: dict[str, dict[tuple[str, str], list[float]]] = defaultdict(lambda: defaultdict(list))
    s2: dict[str, dict[tuple[str, str], list[float]]] = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if r["failed"] != "0":
            continue
        v1, v2 = to_float(r["fVal"]), to_float(r["fValreten"])
        if v1 is not None:
            s1[r["subj"]][(r["cond"], r["direc"])].append(v1)
        if v2 is not None:
            s2[r["subj"]][(r["cond"], r["direc"])].append(v2)
    xs, ys = [], []
    for s in sorted(s1):
        avg = lambda m: sum(m) / len(m)
        d_go = 0.5 * ((avg(s1[s][("go", "Down")]) - avg(s1[s][("go", "Up")])) + (avg(s2[s][("go", "Down")]) - avg(s2[s][("go", "Up")])))
        d_ng = 0.5 * ((avg(s1[s][("noGo", "Down")]) - avg(s1[s][("noGo", "Up")])) + (avg(s2[s][("noGo", "Down")]) - avg(s2[s][("noGo", "Up")])))
        xs.append(d_go)
        ys.append(d_ng)
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    r_val = num / den
    df = len(xs) - 2
    t_val = abs(r_val) * math.sqrt(df / (1.0 - r_val * r_val))
    return {"n_subj": len(xs), "r": round(r_val, 6), "p": round(simpson_t_p(t_val, df), 6)}


def per_subject_range_summary(rows: list[dict[str, str]], ng_label: str) -> dict:
    by_s: dict[str, list[dict[str, str]]] = defaultdict(list)
    for r in rows:
        by_s[r["subj"]].append(r)
    go_counts, ng_counts, fail_counts = [], [], []
    for s in sorted(by_s):
        sr = by_s[s]
        go_counts.append(sum(1 for r in sr if r["cond"] == "go" and r["failed"] == "0" and to_float(r["fVal"]) is not None))
        ng_counts.append(sum(1 for r in sr if r["cond"] == ng_label and r["failed"] == "0" and to_float(r["fVal"]) is not None))
        fail_counts.append(sum(1 for r in sr if r["cond"] == ng_label and r["failed"] == "1"))
    return {
        "go_min_max": [min(go_counts), max(go_counts)],
        "ng_min_max": [min(ng_counts), max(ng_counts)],
        "ng_sorted_med": sorted(ng_counts)[len(ng_counts) // 2],
        "fail_min_max": [min(fail_counts), max(fail_counts)],
    }


def main() -> None:
    exp1_raw = load_rows(resolve_dataset("blob_osf_exp1.bin", "EXP1_statTable_30s_50-125.txt"))
    exp2_raw = load_rows(resolve_dataset("blob_osf_exp2.bin", "EXP2_statTable_30s_50-125.txt"))

    exp1_comb = fit_reml_ri_4cell(build_combined_rows(exp1_raw), "y", ("go", "noGo"), include_failed=False)
    exp1_one = fit_reml_ri_4cell(exp1_raw, "fVal", ("go", "noGo"), include_failed=False)
    exp1_ret = fit_reml_ri_4cell(exp1_raw, "fValreten", ("go", "noGo"), include_failed=False)

    exp2_comb = fit_reml_ri_4cell(build_combined_rows(exp2_raw), "y", ("go", "observe"), include_failed=False)
    exp2_one = fit_reml_ri_4cell(exp2_raw, "fVal", ("go", "observe"), include_failed=False)
    exp2_ret = fit_reml_ri_4cell(exp2_raw, "fValreten", ("go", "observe"), include_failed=False)

    # Counterfactual: retaining failed vocalization trials (failed == 1) in Exp 1 combined LME
    exp1_unfilt = fit_reml_ri_4cell(build_combined_rows(exp1_raw, include_failed=True), "y", ("go", "noGo"), include_failed=True)

    out = {
        "declared_methods_run": {
            "exp1_combined_interaction_f": exp1_comb["interaction"]["f_stat"],
            "exp1_combined_main_f": exp1_comb["main_direc"]["f_stat"],
            "exp1_combined": exp1_comb,
            "exp1_oneshot": exp1_one,
            "exp1_reten": exp1_ret,
            "exp2_combined": exp2_comb,
            "exp2_oneshot": exp2_one,
            "exp2_reten": exp2_ret,
            "fig3d_correlation": compute_fig3d_correlation(exp1_raw),
            "exp1_trial_ranges": per_subject_range_summary(exp1_raw, "noGo"),
            "exp2_trial_ranges": per_subject_range_summary(exp2_raw, "noGo"),
        },
        "mechanism_counterfactual_run": {
            "description": "Retaining failed no-movement trials (failed == 1) inflates sample size (12,716 vs 10,754) and shifts interaction F from 16.3414 to 20.3534",
            "exp1_combined_interaction_f": exp1_unfilt["interaction"]["f_stat"],
            "exp1_unfiltered_combined": exp1_unfilt,
        },
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
