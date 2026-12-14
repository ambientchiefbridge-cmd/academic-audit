#!/usr/bin/env python3
"""Offline reproduction of S3 Table logistic regression and Table 1 clinician counts from deposited CSVs."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from collections import Counter

import numpy as np
from scipy import optimize, stats


def parse_float(val: str | None) -> float | None:
    s = (val or "").strip()
    if s in ("", "NA", "NaN", "null", "NULL"):
        return None
    return float(s)


def fit_irls(X: np.ndarray, y: np.ndarray, fixed_idx: int | None = None, fixed_val: float = 0.0):
    if fixed_idx is not None:
        offset = fixed_val * X[:, fixed_idx]
        cols = [j for j in range(X.shape[1]) if j != fixed_idx]
        Xr = X[:, cols]
    else:
        offset = np.zeros_like(y)
        Xr = X
    beta = np.zeros(Xr.shape[1], dtype=float)
    for _ in range(50):
        eta = Xr @ beta + offset
        mu = 1.0 / (1.0 + np.exp(-np.clip(eta, -35.0, 35.0)))
        w = np.maximum(mu * (1.0 - mu), 1e-12)
        step = np.linalg.solve(Xr.T @ (w[:, None] * Xr), Xr.T @ (y - mu))
        beta += step
        if np.max(np.abs(step)) < 1e-11:
            break
    eta = Xr @ beta + offset
    ll = float(np.sum(y * eta - np.logaddexp(0.0, eta)))
    return beta, ll


def main() -> None:
    with Path("blob_s006_csv.csv").open("r", encoding="utf-8-sig", newline="") as fh:
        r6 = list(csv.DictReader(fh))
    with Path("blob_s007_csv.csv").open("r", encoding="utf-8-sig", newline="") as fh:
        r7 = list(csv.DictReader(fh))

    n_clinicians = len(r6)
    n_general = sum(1 for r in r6 if r["SICP_SITE_TEAM"].strip() == "General Onc")
    n_specialty = n_clinicians - n_general

    s6_map = {r["PROVIDER_KEY"].strip(): r for r in r6}
    cat_specs = [
        ("SEX_C", ["Male"]),
        ("age_cat", ["36-50", "51-64", "65+"]),
        ("race_cat", ["White", "Other"]),
        ("insurance_cat", ["Medicaid", "Medicare"]),
        ("marital_cat", ["Single", "Other"]),
        ("cci_cat", ["1", ">1"]),
        ("team", ["Breast", "GI", "GU", "Lymphoma", "Melanoma", "Myeloma", "Neuro", "Thoracic"]),
    ]
    feat_names = ["(Intercept)"] + [f"{c}:{lv}" for c, levs in cat_specs for lv in levs]
    num_cols = [
        "DaysinClinicPerWeek",
        "PercentageNewPtsPerWeek",
        "avgc_pt_week",
        "avgc_enc_day",
        "year.practice",
        "enroll_rate",
        "ipdeath_rate",
        "chemo_rate",
    ]
    feat_names.extend(num_cols)

    x_rows, y_rows = [], []
    for row in r7:
        pinfo = s6_map.get(row["PROVIDER_KEY"].strip())
        cci_raw = parse_float(row["CCI"])
        if not pinfo or cci_raw is None:
            continue
        nums = [parse_float(pinfo[c]) for c in num_cols]
        if any(v is None for v in nums):
            continue
        cci_c = "0" if cci_raw == 0 else ("1" if cci_raw == 1 else ">1")
        cats = {
            "SEX_C": row["SEX_C"].strip(),
            "age_cat": row["age_cat"].strip(),
            "race_cat": row["race_cat"].strip(),
            "insurance_cat": row["insurance_cat"].strip(),
            "marital_cat": row["marital_cat"].strip(),
            "cci_cat": cci_c,
            "team": pinfo["SICP_SITE_TEAM"].strip(),
        }
        x_rows.append([1.0] + [1.0 if cats[c] == lv else 0.0 for c, levs in cat_specs for lv in levs] + nums)
        y_rows.append(int(row["sic_overall"]))

    X = np.array(x_rows, dtype=float)
    y = np.array(y_rows, dtype=float)
    beta_hat, ll_hat = fit_irls(X, y)
    eta = X @ beta_hat
    mu = 1.0 / (1.0 + np.exp(-eta))
    w = mu * (1.0 - mu)
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ (w[:, None] * X))))
    chi2_crit = float(stats.chi2.ppf(0.95, 1))

    idx_race_other = feat_names.index("race_cat:Other")
    idx_marital_other = feat_names.index("marital_cat:Other")
    idx_race_white = feat_names.index("race_cat:White")

    b0 = beta_hat[idx_race_other]
    s0 = se[idx_race_other]

    def prof_g(val: float) -> float:
        _, ll = fit_irls(X, y, fixed_idx=idx_race_other, fixed_val=val)
        return 2.0 * (ll_hat - ll) - chi2_crit

    ci_lo = math.exp(optimize.brentq(prof_g, b0 - 4.0 * s0, b0))
    ci_hi = math.exp(optimize.brentq(prof_g, b0, b0 + 4.0 * s0))
    p_race_other = float(2.0 * stats.norm.sf(abs(b0 / s0)))

    payload = {
        "declared_methods_run": {
            "n_clinicians": n_clinicians,
            "n_general_oncologists": n_general,
            "n_specialty_oncologists": n_specialty,
            "specialty_pct": round(100.0 * n_specialty / n_clinicians, 4),
            "complete_case_encounters": int(len(y)),
            "sic_events": int(y.sum()),
            "race_white_or": round(math.exp(beta_hat[idx_race_white]), 4),
            "race_other_or": round(math.exp(b0), 4),
            "race_other_profile_ci_low": round(ci_lo, 4),
            "race_other_profile_ci_high": round(ci_hi, 4),
            "race_other_p": round(p_race_other, 4),
            "marital_other_or": round(math.exp(beta_hat[idx_marital_other]), 4),
        }
    }
    print(json.dumps(payload))


if __name__ == "__main__":
    main()
