#!/usr/bin/env python3
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0
"""Deterministic NB2 DID reproduction and sensitivity audit for appl-pmc9812321."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy import optimize, special, stats


def _load_rows() -> list[dict[str, str]]:
    base = Path(__file__).resolve().parent
    cand = base / "data" / "ma_lottery_state_day_did.csv"
    if not cand.is_file():
        cand = base / "ma_lottery_state_day_did.csv"
    with cand.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fit_nb2_nr(y: np.ndarray, X_raw: np.ndarray, offset: np.ndarray, clusters: np.ndarray | None = None) -> dict[str, object]:
    n, p = X_raw.shape
    scales = np.ones(p)
    for j in range(1, p):
        s = float(np.std(X_raw[:, j]))
        scales[j] = s if s > 0.0 else 1.0
    Xs = X_raw / scales[None, :]

    y_pos = np.maximum(y, 0.5)
    b, *_ = np.linalg.lstsq(Xs, np.log(y_pos) - offset, rcond=None)
    for _ in range(25):
        mu = np.exp(np.clip(Xs @ b + offset, -25.0, 25.0))
        z = (Xs @ b) + (y - mu) / np.maximum(mu, 1e-8)
        XtW = Xs.T * mu[None, :]
        b = np.linalg.solve(XtW @ Xs + 1e-10 * np.eye(p), XtW @ z)

    theta = np.append(b, math.log(0.05))

    def eval_ll_g_h(th: np.ndarray) -> tuple[float, np.ndarray, np.ndarray]:
        beta = th[:p]
        la = float(np.clip(th[p], -20.0, 10.0))
        alpha = math.exp(la)
        r = 1.0 / alpha
        eta = np.clip(Xs @ beta + offset, -30.0, 30.0)
        mu = np.exp(eta)
        ll = float(
            np.sum(
                special.gammaln(y + r)
                - special.gammaln(r)
                - special.gammaln(y + 1.0)
                + r * (np.log(r) - np.log(r + mu))
                + y * (eta - np.log(r + mu))
            )
        )
        g_eta = (y - mu) * (r / (r + mu))
        d_r = (
            special.digamma(y + r)
            - special.digamma(r)
            + np.log(r)
            - np.log(r + mu)
            + 1.0
            - (y + r) / (r + mu)
        )
        g = np.append(Xs.T @ g_eta, -r * float(np.sum(d_r)))
        w_eta = mu * r * (r + y) / ((r + mu) ** 2)
        h_bb = Xs.T @ (w_eta[:, None] * Xs)
        w_bl = (y - mu) * (r * mu) / ((r + mu) ** 2)
        h_bl = Xs.T @ w_bl
        d2_r = (
            special.polygamma(1, y + r)
            - special.polygamma(1, r)
            + 1.0 / r
            - 2.0 / (r + mu)
            + (y + r) / ((r + mu) ** 2)
        )
        h_ll = -(r * float(np.sum(d_r))) - (r * r) * float(np.sum(d2_r))
        h = np.zeros((p + 1, p + 1))
        h[:p, :p] = h_bb
        h[:p, p] = h_bl
        h[p, :p] = h_bl
        h[p, p] = h_ll
        return -ll, -g, h

    for _ in range(60):
        nll, grad, h = eval_ll_g_h(theta)
        if float(np.max(np.abs(grad))) < 1e-10:
            break
        try:
            step = np.linalg.solve(h, grad)
        except np.linalg.LinAlgError:
            step = np.linalg.lstsq(h + 1e-6 * np.eye(p + 1), grad, rcond=None)[0]
        lam = 1.0
        while lam > 1e-6:
            th_try = theta - lam * step
            nll_try, _, _ = eval_ll_g_h(th_try)
            if nll_try <= nll + 1e-12:
                theta = th_try
                break
            lam *= 0.5
        else:
            break

    nll, grad, h = eval_ll_g_h(theta)
    cov_s = np.linalg.inv(h)
    beta_s = theta[:p]
    alpha = math.exp(float(theta[p]))
    r = 1.0 / alpha
    eta = np.clip(Xs @ beta_s + offset, -30.0, 30.0)
    mu = np.exp(eta)
    g_eta = (y - mu) * (r / (r + mu))
    d_r = (
        special.digamma(y + r)
        - special.digamma(r)
        + np.log(r)
        - np.log(r + mu)
        + 1.0
        - (y + r) / (r + mu)
    )
    scores_s = np.column_stack([g_eta[:, None] * Xs, d_r * (-r)])

    inv_sc = 1.0 / scales
    b_orig = beta_s * inv_sc
    se_oim = np.sqrt(np.maximum(0.0, np.diag(cov_s)[:p])) * inv_sc

    se_cl = np.full(p, np.nan)
    if clusters is not None:
        uniq = np.unique(clusters)
        g_cnt = len(uniq)
        meat = np.zeros((p + 1, p + 1))
        for ug in uniq:
            sg = scores_s[clusters == ug].sum(axis=0)
            meat += np.outer(sg, sg)
        meat *= g_cnt / max(1, g_cnt - 1)
        cov_cl = cov_s @ meat @ cov_s
        se_cl = np.sqrt(np.maximum(0.0, np.diag(cov_cl)[:p])) * inv_sc

    terms = []
    for bj, so, sc in zip(b_orig, se_oim, se_cl):
        po = float(2.0 * (1.0 - stats.norm.cdf(abs(bj / so)))) if so > 0 else float("nan")
        pc = float(2.0 * (1.0 - stats.norm.cdf(abs(bj / sc)))) if (not np.isnan(sc) and sc > 0) else float("nan")
        terms.append({
            "irr": round(math.exp(float(np.clip(bj, -30.0, 30.0))), 4),
            "oim_ci": [round(math.exp(float(bj - 1.96 * so)), 4), round(math.exp(float(bj + 1.96 * so)), 4)],
            "oim_p": round(po, 6),
            "cluster_state_ci": [round(math.exp(float(bj - 1.96 * sc)), 4), round(math.exp(float(bj + 1.96 * sc)), 4)] if not np.isnan(sc) else None,
            "cluster_state_p": round(pc, 6) if not np.isnan(pc) else None,
        })
    return {"alpha": round(alpha, 6), "log_lik": round(-nll, 3), "terms": terms}


def main() -> None:
    rows = _load_rows()
    y_full = np.array([float(r["complete_18_64"]) for r in rows])
    y_one = np.array([float(r["administered_dose1_recip_18_64"]) for r in rows])
    y_d_full = np.array([float(r["daily_complete_18_64"]) for r in rows])
    pop = np.array([float(r["population"]) for r in rows])
    states = np.array([r["state"] for r in rows])
    ma = np.array([float(r["ma"]) for r in rows])
    post = np.array([float(r["post"]) for r in rows])
    day = np.array([float(r["days"]) for r in rows])
    no_eng = np.array([float(r["no_english"]) for r in rows])
    nhw = np.array([float(r["non_hispanic_white"]) for r in rows])
    inc = np.array([float(r["median_hh_income"]) for r in rows])
    off = np.log(pop)

    names = ["Intercept", "MA", "Post", "MAxPost", "no_english", "non_hispanic_white", "median_hh_income", "Day"]
    X = np.column_stack([np.ones(len(rows)), ma, post, ma * post, no_eng, nhw, inc, day])

    res_full = fit_nb2_nr(y_full, X, off, clusters=states)
    res_one = fit_nb2_nr(y_one, X, off, clusters=states)
    res_daily = fit_nb2_nr(y_d_full, X, off, clusters=states)

    # Sensitivity with day fixed effects (147 day indicators) and state-clustered SEs
    day_ints = np.array([int(float(r["days"])) for r in rows])
    day_dummies = np.column_stack([(day_ints == d).astype(float) for d in range(2, 149)])
    X_dfe = np.column_stack([np.ones(len(rows)), ma, ma * post, no_eng, nhw, inc, day_dummies])
    res_full_dfe = fit_nb2_nr(y_full, X_dfe, off, clusters=states)

    t3_full_map = {nm: res_full["terms"][i] for i, nm in enumerate(names)}
    t3_one_map = {nm: res_one["terms"][i] for i, nm in enumerate(names)}
    t3_daily_did = res_daily["terms"][3]
    dfe_full_did = res_full_dfe["terms"][2]

    payload = {
        "declared_methods_run": {
            "n_state_days": len(rows),
            "full_dose_did_irr": t3_full_map["MAxPost"]["irr"],
            "one_dose_did_irr": t3_one_map["MAxPost"]["irr"],
            "table3_full_dose_eq1": t3_full_map,
            "table3_one_dose_eq1": t3_one_map,
            "sensitivity_daily_full_did": t3_daily_did,
            "sensitivity_day_fe_full_did": dfe_full_did,
        }
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
