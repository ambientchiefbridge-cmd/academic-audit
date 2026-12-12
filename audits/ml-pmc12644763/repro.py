#!/usr/bin/env python3
"""Sandboxed counterfactual re-execution for ml-pmc12644763 (PMC12644763 / SepsisFormer)."""
import csv
import json
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import rankdata


def _load_csv(path: Path):
    with path.open("r", encoding="utf-8-sig") as f:
        r = csv.reader(f)
        hdr = next(r)
        rows = list(r)
    arr = np.array(rows, dtype=float)
    di = hdr.index("dead")
    X = np.delete(arr, di, axis=1)
    y = arr[:, di].astype(int)
    return X, y


def _roc_auc(y_true: np.ndarray, y_score: np.ndarray) -> float:
    pos = y_score[y_true == 1]
    neg = y_score[y_true == 0]
    ranks = rankdata(np.concatenate([pos, neg]))
    return float((ranks[: len(pos)].sum() - len(pos) * (len(pos) + 1) / 2.0) / (len(pos) * len(neg)))


def _weighted_5nn_auc(X_tr: np.ndarray, y_tr: np.ndarray, X_te: np.ndarray, y_te: np.ndarray, k: int = 5) -> float:
    mu = X_tr.mean(axis=0)
    sd = np.where(X_tr.std(axis=0) > 1e-8, X_tr.std(axis=0), 1.0)
    Z_tr = (X_tr - mu) / sd
    Z_te = (X_te - mu) / sd
    dmat = cdist(Z_te, Z_tr, metric="euclidean")
    idx = np.argpartition(dmat, kth=min(k, len(Z_tr) - 1), axis=1)[:, :k]
    dk = np.take_along_axis(dmat, idx, axis=1)
    w = 1.0 / (dk + 1e-6)
    probs = (w * y_tr[idx]).sum(axis=1) / w.sum(axis=1)
    return _roc_auc(y_te, probs)


def _split_and_oversample_train(X: np.ndarray, y: np.ndarray, seed: int = 256):
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(X))
    n_tr = int(len(X) * 0.7)
    X_tr, y_tr = X[perm[:n_tr]], y[perm[:n_tr]]
    X_te, y_te = X[perm[n_tr:]], y[perm[n_tr:]]
    pos_idx = np.where(y_tr == 1)[0]
    neg_idx = np.where(y_tr == 0)[0]
    if len(pos_idx) < len(neg_idx):
        extra = rng.choice(pos_idx, size=len(neg_idx) - len(pos_idx), replace=True)
        X_tr = np.vstack([X_tr, X_tr[extra]])
        y_tr = np.concatenate([y_tr, y_tr[extra]])
    return X_tr, y_tr, X_te, y_te


def main():
    root = Path(".")
    decl = {}
    cf = {"mechanism_type": "data_leakage"}

    # 1. Cohort 2 (MIMIC-IV 36 markers): Raw 4,191 vs Pre-split duplicated 6,465
    m4_raw_p = root / "data/mimic4_4191_36.csv"
    m4_smote_p = root / "data/mimic4_smote_36.csv"
    if m4_raw_p.is_file() and m4_smote_p.is_file():
        X_m4_raw, y_m4_raw = _load_csv(m4_raw_p)
        X_m4_smote, y_m4_smote = _load_csv(m4_smote_p)

        X_tr_clean, y_tr_clean, X_te_clean, y_te_clean = _split_and_oversample_train(X_m4_raw, y_m4_raw, seed=256)
        clean_auc_m4 = _weighted_5nn_auc(X_tr_clean, y_tr_clean, X_te_clean, y_te_clean, k=5)

        np.random.seed(256)
        perm_m4 = np.random.permutation(len(X_m4_smote))
        n_tr_m4 = int(len(X_m4_smote) * 0.7)
        X_tr_leak, y_tr_leak = X_m4_smote[perm_m4[:n_tr_m4]], y_m4_smote[perm_m4[:n_tr_m4]]
        X_te_leak, y_te_leak = X_m4_smote[perm_m4[n_tr_m4:]], y_m4_smote[perm_m4[n_tr_m4:]]
        leaked_auc_m4 = _weighted_5nn_auc(X_tr_leak, y_tr_leak, X_te_leak, y_te_leak, k=5)

        tr_set_m4 = set(map(tuple, np.round(X_tr_leak, 6)))
        dup_pos_m4 = sum(1 for row, lbl in zip(np.round(X_te_leak, 6), y_te_leak) if lbl == 1 and tuple(row) in tr_set_m4)
        tot_pos_m4 = int(y_te_leak.sum())

        decl["mimiciv_36_test_roc_auc"] = round(clean_auc_m4, 6)
        cf["mimiciv_36_test_roc_auc"] = round(leaked_auc_m4, 6)
        cf["mimiciv_36_duplicate_pos_in_train"] = f"{dup_pos_m4}/{tot_pos_m4}"

    # 2. Cohort 1 (MIMIC-III + eICU 8 markers): Raw 7,791 vs Pre-split duplicated 12,537
    c1_raw_p = root / "data/mimic3_eICU_8.csv"
    c1_smote_p = root / "data/mimic3_eICU_smote_8.csv"
    if c1_raw_p.is_file() and c1_smote_p.is_file():
        X_c1_raw, y_c1_raw = _load_csv(c1_raw_p)
        X_c1_smote, y_c1_smote = _load_csv(c1_smote_p)

        X_tr_c1_clean, y_tr_c1_clean, X_te_c1_clean, y_te_c1_clean = _split_and_oversample_train(X_c1_raw, y_c1_raw, seed=256)
        clean_auc_c1 = _weighted_5nn_auc(X_tr_c1_clean, y_tr_c1_clean, X_te_c1_clean, y_te_c1_clean, k=5)

        np.random.seed(256)
        perm_c1 = np.random.permutation(len(X_c1_smote))
        n_tr_c1 = int(len(X_c1_smote) * 0.7)
        X_tr_c1_leak, y_tr_c1_leak = X_c1_smote[perm_c1[:n_tr_c1]], y_c1_smote[perm_c1[:n_tr_c1]]
        X_te_c1_leak, y_te_c1_leak = X_c1_smote[perm_c1[n_tr_c1:]], y_c1_smote[perm_c1[n_tr_c1:]]
        leaked_auc_c1 = _weighted_5nn_auc(X_tr_c1_leak, y_tr_c1_leak, X_te_c1_leak, y_te_c1_leak, k=5)

        tr_set_c1 = set(map(tuple, np.round(X_tr_c1_leak, 6)))
        dup_pos_c1 = sum(1 for row, lbl in zip(np.round(X_te_c1_leak, 6), y_te_c1_leak) if lbl == 1 and tuple(row) in tr_set_c1)
        tot_pos_c1 = int(y_te_c1_leak.sum())
        unseen_pos_c1 = tot_pos_c1 - dup_pos_c1

        decl["cohort1_nonleaked_positive_test_cases"] = float(unseen_pos_c1)
        decl["cohort1_clean_split_roc_auc"] = round(clean_auc_c1, 6)
        cf["cohort1_nonleaked_positive_test_cases"] = float(tot_pos_c1)
        cf["cohort1_leaked_split_roc_auc"] = round(leaked_auc_c1, 6)
        cf["cohort1_duplicate_pos_in_train"] = f"{dup_pos_c1}/{tot_pos_c1}"

    print(json.dumps({"declared_methods_run": decl, "mechanism_counterfactual_run": cf}))


if __name__ == "__main__":
    main()
