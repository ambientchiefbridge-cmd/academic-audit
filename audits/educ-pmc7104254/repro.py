#!/usr/bin/env python3
"""Deterministic reproduction script for educ-pmc7104254 (Theobald et al., PNAS 2020)."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import numpy as np
from scipy import optimize


def fit_exam_reml(csv_path: Path) -> dict[str, float | int]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))

    y = np.array([float(r["stdExam"]) for r in rows], dtype=float)
    trt = np.array([1.0 if r["Treatment"] == "Active" else 0.0 for r in rows], dtype=float)
    mgs = np.array([1.0 if r["MGS"] == "1" else 0.0 for r in rows], dtype=float)
    sec_keys = sorted({(r["AuthorCourse"], r["Cluster"]) for r in rows})
    sec_map = {k: i for i, k in enumerate(sec_keys)}
    sec = np.array([sec_map[(r["AuthorCourse"], r["Cluster"])] for r in rows], dtype=int)
    clusters = [np.where(sec == j)[0] for j in range(len(sec_keys))]
    x = np.column_stack([np.ones(len(y)), trt, mgs, trt * mgs])
    p = x.shape[1]

    def neg_reml(log_ratio: float) -> float:
        r = float(np.exp(log_ratio))
        xtvinvx = np.zeros((p, p))
        xtvinvy = np.zeros(p)
        yvinvy = 0.0
        logdet_v = 0.0
        for idx in clusters:
            nj = len(idx)
            xj = x[idx]
            yj = y[idx]
            c = r / (1.0 + r * nj)
            logdet_v += float(np.log(1.0 + r * nj))
            sx = xj.sum(axis=0)
            sy = float(yj.sum())
            xtvinvx += xj.T @ xj - c * np.outer(sx, sx)
            xtvinvy += xj.T @ yj - c * sx * sy
            yvinvy += float(np.dot(yj, yj)) - c * (sy * sy)
        beta = np.linalg.solve(xtvinvx, xtvinvy)
        quad = yvinvy - float(np.dot(beta, xtvinvy))
        sigma2 = quad / (len(y) - p)
        _, logdet_xvx = np.linalg.slogdet(xtvinvx)
        return 0.5 * (logdet_v + float(logdet_xvx) + (len(y) - p) * float(np.log(sigma2)))

    opt = optimize.minimize_scalar(neg_reml, bounds=(-10.0, 10.0), method="bounded")
    r_opt = float(np.exp(opt.x))
    xtvinvx = np.zeros((p, p))
    xtvinvy = np.zeros(p)
    yvinvy = 0.0
    for idx in clusters:
        nj = len(idx)
        xj = x[idx]
        yj = y[idx]
        c = r_opt / (1.0 + r_opt * nj)
        sx = xj.sum(axis=0)
        sy = float(yj.sum())
        xtvinvx += xj.T @ xj - c * np.outer(sx, sx)
        xtvinvy += xj.T @ yj - c * sx * sy
        yvinvy += float(np.dot(yj, yj)) - c * (sy * sy)
    beta = np.linalg.solve(xtvinvx, xtvinvy)
    sigma2 = (yvinvy - float(np.dot(beta, xtvinvy))) / (len(y) - p)
    cov = sigma2 * np.linalg.inv(xtvinvx)

    gap_passive = float(beta[2])
    gap_active = float(beta[2] + beta[3])
    se_passive = float(np.sqrt(cov[2, 2]))
    se_active = float(np.sqrt(cov[2, 2] + cov[3, 3] + 2.0 * cov[2, 3]))
    pct_red = (1.0 - gap_active / gap_passive) * 100.0

    return {
        "exam_n": len(rows),
        "exam_studies": len({r["AuthorCourse"] for r in rows}),
        "exam_sections": len(sec_keys),
        "exam_mgs_passive": round(gap_passive, 4),
        "exam_mgs_passive_se": round(se_passive, 4),
        "exam_mgs_active": round(gap_active, 4),
        "exam_mgs_active_se": round(se_active, 4),
        "exam_interaction": round(float(beta[3]), 4),
        "exam_gap_reduction_pct": round(pct_red, 2),
    }


def check_percpass_margins(csv_path: Path) -> dict[str, int]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))

    tot_students = sum(int(r["TotStuTypePerSection"]) for r in rows)
    tot_pass_dfw = sum(int(r["Pass"]) + int(r["DFW"]) for r in rows)
    row_sum_errors = sum(1 for r in rows if int(r["Pass"]) + int(r["DFW"]) != int(r["TotStuTypePerSection"]))
    study_keys = {(r["AuthorCourse"], r["Subject"]) for r in rows}

    return {
        "percpass_rows": len(rows),
        "percpass_n": tot_students,
        "percpass_pass_plus_dfw": tot_pass_dfw,
        "percpass_row_sum_errors": row_sum_errors,
        "percpass_studies": len(study_keys),
    }


def main() -> None:
    base = Path(__file__).resolve().parent
    exam_path = base / "Exam_Final.csv"
    if not exam_path.is_file():
        exam_path = base / "data" / "Exam_Final.csv"
    pp_path = base / "PercPass_Final.csv"
    if not pp_path.is_file():
        pp_path = base / "data" / "PercPass_Final.csv"

    exam_res = fit_exam_reml(exam_path)
    pp_res = check_percpass_margins(pp_path)
    out = {"declared_methods_run": {**exam_res, **pp_res}}
    print(json.dumps(out))


if __name__ == "__main__":
    main()
