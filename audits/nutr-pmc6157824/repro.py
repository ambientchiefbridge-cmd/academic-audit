#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic raw-data and logistic-regression witness for PMC6157824 (Consonni et al., PLoS ONE 2018)."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy import stats


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def _one_hot(vals: np.ndarray, levels: list) -> np.ndarray:
    return np.column_stack([(vals == lv).astype(float) for lv in levels[1:]])


def _logistic_irls(X: np.ndarray, y: np.ndarray, max_iter: int = 60, tol: float = 1e-11) -> tuple[np.ndarray, np.ndarray]:
    beta = np.zeros(X.shape[1], dtype=float)
    mu = np.full(X.shape[0], 0.5, dtype=float)
    for _ in range(max_iter):
        eta = np.clip(X @ beta, -30.0, 30.0)
        mu = 1.0 / (1.0 + np.exp(-eta))
        w = np.clip(mu * (1.0 - mu), 1e-12, None)
        H = (X * w[:, None]).T @ X
        grad = X.T @ (y - mu)
        step = np.linalg.solve(H, grad)
        beta += step
        if float(np.max(np.abs(step))) < tol:
            break
    cov = np.linalg.inv((X * (mu * (1.0 - mu))[:, None]).T @ X)
    return beta, np.sqrt(np.diag(cov))


def main() -> None:
    with (DATA / "eagle_s1_file.csv").open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    n = len(rows)
    y = np.array([1.0 if r["case"] == "Case" else 0.0 for r in rows])
    sex = np.array([r["sex"] for r in rows])
    area = np.array([r["area"] for r in rows])
    age_cat = np.array([int(r["age_study_cat"]) for r in rows])
    edu = np.array([r["education"] for r in rows])
    smkother = np.array([int(r["smkother"]) for r in rows])
    ets = np.array([int(r["ets_total"]) for r in rows])
    pm10 = np.array([float(r["pm10"]) for r in rows])
    pm10cat5 = np.array([round(float(r["pm10cat5"]), 1) for r in rows])
    radon = np.array([float(r["radon"]) for r in rows])

    # 1. Exact Table 1 verification from deposited raw spreadsheet
    m_ca = (sex == "M") & (y == 1.0)
    f_ca = (sex == "F") & (y == 1.0)
    men_cases_other_ever = int(((smkother == 1) & m_ca).sum())
    men_cases_other_never = int(((smkother == 0) & m_ca).sum())
    men_cases_ets_ever = int(((ets == 1) & m_ca).sum())
    women_cases_high_edu = int(((edu == "High") & f_ca).sum())

    # 2. Radon Spearman correlation, PM10 mean, and diet/occupation missingness count
    rho, _ = stats.spearmanr(pm10, radon)
    pm10_mean = float(np.mean(pm10))

    diet_occ_cols = ("redmeat3", "meatproc3", "fruitveg3", "domasbcat3", "domsilcat3", "dompahcat3", "domnicrcat3", "domdmecat3")
    miss_cases = sum(1 for i, r in enumerate(rows) if y[i] == 1.0 and any(r[c] == "" for c in diet_occ_cols))
    miss_ctrls = sum(1 for i, r in enumerate(rows) if y[i] == 0.0 and any(r[c] == "" for c in diet_occ_cols))

    # 3. OR0 logistic regression (area, gender, 5-year age class, education)
    X0 = np.hstack(
        [
            np.ones((n, 1)),
            _one_hot(area, ["MI", "BS", "MZ", "PV", "VA"]),
            _one_hot(sex, ["M", "F"]),
            _one_hot(age_cat, sorted(set(age_cat.tolist()))),
            _one_hot(edu, ["None", "Elementary", "Middle", "High", "University"]),
        ]
    )
    q_levels = sorted(set(pm10cat5.tolist()))
    b_cat, _ = _logistic_irls(np.hstack([_one_hot(pm10cat5, q_levels), X0]), y)
    b_cnt, _ = _logistic_irls(np.hstack([(pm10 / 10.0)[:, None], X0]), y)

    payload = {
        "declared_methods_run": {
            "total_n": n,
            "men_cases_n": int(m_ca.sum()),
            "men_cases_other_tobacco_never": men_cases_other_never,
            "men_cases_other_tobacco_ever": men_cases_other_ever,
            "men_cases_ets_ever": men_cases_ets_ever,
            "women_cases_n": int(f_ca.sum()),
            "women_cases_high_edu": women_cases_high_edu,
            "women_cases_high_edu_pct": round(100.0 * women_cases_high_edu / int(f_ca.sum()), 2),
            "pm10_mean_full": round(pm10_mean, 4),
            "radon_pm10_spearman_rho": round(float(rho), 4),
            "missing_diet_occ_total": miss_cases + miss_ctrls,
            "missing_diet_occ_cases": miss_cases,
            "missing_diet_occ_controls": miss_ctrls,
            "or0_quintile2": round(math.exp(float(b_cat[0])), 2),
            "or0_quintile3": round(math.exp(float(b_cat[1])), 2),
            "or0_quintile4": round(math.exp(float(b_cat[2])), 2),
            "or0_quintile5": round(math.exp(float(b_cat[3])), 2),
            "or0_per_10ug": round(math.exp(float(b_cnt[0])), 2),
        }
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
