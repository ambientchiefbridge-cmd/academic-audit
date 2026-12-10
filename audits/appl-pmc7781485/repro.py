#!/usr/bin/env python3
"""Re-execute unweighted TWFE difference-in-differences models on CC-BY-4.0 S1 Dataset."""
import csv
import json
import math
from pathlib import Path
import numpy as np
from scipy import stats


def fit_twfe_did(sub_rows):
    stores = sorted({r["busid"] for r in sub_rows})
    prods = sorted({r["productname"] for r in sub_rows})
    s_idx = {s: i for i, s in enumerate(stores)}
    p_idx = {p: i for i, p in enumerate(prods)}

    n_obs = len(sub_rows)
    n_stores = len(stores)
    n_prods = len(prods)
    y = np.array([float(r["actual_peroz"]) for r in sub_rows], dtype=float)
    post = np.array([1.0 if r["fu"] == "24 Months" else 0.0 for r in sub_rows], dtype=float)
    oak = np.array([1.0 if r["site"] == "Oakland" else 0.0 for r in sub_rows], dtype=float)
    did = post * oak
    cl = np.array([s_idx[r["busid"]] for r in sub_rows], dtype=int)
    pr = np.array([p_idx[r["productname"]] for r in sub_rows], dtype=int)

    # Full two-way fixed effects matrix: [Posttax, Posttax*Oakland, store FE (M-1), product FE (P)]
    x_mat = np.zeros((n_obs, 2 + (n_stores - 1) + n_prods), dtype=float)
    x_mat[:, 0] = post
    x_mat[:, 1] = did
    for i in range(n_obs):
        if cl[i] > 0:
            x_mat[i, 2 + cl[i] - 1] = 1.0
        x_mat[i, 2 + (n_stores - 1) + pr[i]] = 1.0

    coef, _, rank, _ = np.linalg.lstsq(x_mat, y, rcond=None)
    resid = y - x_mat @ coef

    # Pseudoinverse of X'X via SVD and Stata areg cluster-robust variance (clustered on store busid)
    _, s_vals, vt_mat = np.linalg.svd(x_mat, full_matrices=False)
    keep = s_vals > 1e-10
    pinv_xtx = (vt_mat[keep].T / (s_vals[keep] ** 2)) @ vt_mat[keep]

    meat = np.zeros((x_mat.shape[1], x_mat.shape[1]), dtype=float)
    for g in range(n_stores):
        mask = cl == g
        score = x_mat[mask].T @ resid[mask]
        meat += np.outer(score, score)

    df_cluster = n_stores - 1
    scale_areg = (n_stores / (n_stores - 1)) * ((n_obs - 1) / (n_obs - int(rank)))
    v_areg = scale_areg * (pinv_xtx @ meat @ pinv_xtx)
    se_did = math.sqrt(float(v_areg[1, 1]))
    t_crit = float(stats.t.ppf(0.975, df_cluster))
    b2 = float(coef[1])
    ci_lo = b2 - t_crit * se_did
    ci_hi = b2 + t_crit * se_did
    return {
        "n_obs": n_obs,
        "n_stores": n_stores,
        "beta": round(b2, 4),
        "se_clustered": round(se_did, 4),
        "ci_low": round(ci_lo, 4),
        "ci_high": round(ci_hi, 4),
        "beta_2d": round(b2, 2),
        "ci_2d": [round(ci_lo, 2), round(ci_hi, 2)],
    }


def main() -> None:
    csv_path = Path("data/s1_dataset.csv")
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    specs = [
        ("supermarkets_grocery_taxed", ("Supermarket", "Grocery"), (0.85, 0.54, 1.16)),
        ("convenience_taxed", ("Chain Convenience Store", "Non-chain Convenience Store"), (-0.06, -0.60, 0.48)),
        ("pharmacies_taxed", ("Drug Store/Pharmacy",), (1.45, 0.91, 1.99)),
    ]

    results = {}
    max_delta = 0.0
    for key, store_types, (pub_b, pub_lo, pub_hi) in specs:
        sub = [r for r in rows if r["oak_taxed"] == "Taxed" and r["a1"] in store_types]
        est = fit_twfe_did(sub)
        deltas = [
            abs(est["beta"] - pub_b),
            abs(est["ci_low"] - pub_lo),
            abs(est["ci_high"] - pub_hi),
        ]
        max_delta = max(max_delta, max(deltas))
        results[key] = est

    taxed_count = sum(1 for r in rows if r["oak_taxed"] == "Taxed")
    untaxed_count = sum(1 for r in rows if r["oak_taxed"] == "Untaxed")
    oak_stores = len({r["busid"] for r in rows if r["site"] == "Oakland"})
    sac_stores = len({r["busid"] for r in rows if r["site"] == "Sacramento"})

    out = {
        "declared_methods_run": {
            "total_rows": len(rows),
            "taxed_rows": taxed_count,
            "untaxed_rows": untaxed_count,
            "oakland_stores": oak_stores,
            "sacramento_stores": sac_stores,
            "models": results,
            "max_abs_did_delta": round(max_delta, 6),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
