#!/usr/bin/env python3
"""Deterministic reproduction script for clin-pmc13768157 over deposited MOESM2_ESM.xlsx."""
import json
from pathlib import Path
from collections import Counter
import openpyxl
from scipy import stats


def load_sheet(wb, name):
    ws = wb[name]
    rows = list(ws.iter_rows(values_only=True))
    hdr = rows[3]
    cols = [(i, h) for i, h in enumerate(hdr) if h is not None]
    out = []
    for r in rows[4:]:
        if all(x is None for x in r):
            continue
        if r[1] == "NA*" or (r[2] is None and r[3] is None):
            continue
        out.append({h: r[i] for i, h in cols})
    return hdr[1], out


def auc_mw(y_true, y_score):
    pos = [s for y, s in zip(y_true, y_score) if y == 1]
    neg = [s for y, s in zip(y_true, y_score) if y == 0]
    u, _ = stats.mannwhitneyu(pos, neg, alternative="two-sided")
    return float(u / (len(pos) * len(neg)))


def main():
    xlsx_path = Path("data/MOESM2_ESM.xlsx")
    if not xlsx_path.is_file():
        xlsx_path = Path("MOESM2_ESM.xlsx")
    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)

    id_col, t1 = load_sheet(wb, "Supplemental Table 1 ")
    _, t5 = load_sheet(wb, "Supplementary Table 5")
    _, t7 = load_sheet(wb, "Supplementary Table 7")
    t1_by_sid = {r["Sample ID"]: r for r in t1}

    # 1. BLCA Detection Model (Training & Validation)
    tr_ctrl = [r for r in t5 if r["Subject type"] == "Control" and r["Group"] == "Training"]
    tr_blca = [r for r in t5 if r["Subject type"] == "BLCA" and r["Group"] == "Training"]
    det_train_auc = auc_mw(
        [0] * len(tr_ctrl) + [1] * len(tr_blca),
        [float(r["BLCA Detection Score"]) for r in tr_ctrl + tr_blca],
    )

    va_ctrl = [r for r in t5 if r["Subject type"] == "Control" and r["Group"] == "Validation"]
    va_blca = [r for r in t5 if r["Subject type"] == "BLCA" and r["Group"] == "Validation"]
    det_val_auc = auc_mw(
        [0] * len(va_ctrl) + [1] * len(va_blca),
        [float(r["BLCA Detection Score"]) for r in va_ctrl + va_blca],
    )

    # 2. BLCA Grade Model (Training & Validation)
    tr_g = [r for r in t5 if r["Subject type"] == "BLCA" and r["Group"] == "Training" and r["BLCA Grade Score"] not in (None, "NA")]
    grade_train_auc = auc_mw(
        [1 if t1_by_sid[r["Sample ID"]]["Grade"].strip() == "HG" else 0 for r in tr_g],
        [float(r["BLCA Grade Score"]) for r in tr_g],
    )
    va_g = [r for r in t5 if r["Subject type"] == "BLCA" and r["Group"] == "Validation" and r["BLCA Grade Score"] not in (None, "NA")]
    grade_val_auc = auc_mw(
        [1 if t1_by_sid[r["Sample ID"]]["Grade"].strip() == "HG" else 0 for r in va_g],
        [float(r["BLCA Grade Score"]) for r in va_g],
    )

    # 3. BLCA Muscle Invasion Model (Training & Validation)
    mibc_train_auc = auc_mw(
        [1 if t1_by_sid[r["Sample ID"]]["Stage"].strip() == "T2" else 0 for r in tr_g],
        [float(r["BLCA MIBC Score"]) for r in tr_g],
    )
    mibc_val_auc = auc_mw(
        [1 if t1_by_sid[r["Sample ID"]]["Stage"].strip() == "T2" else 0 for r in va_g],
        [float(r["BLCA MIBC Score"]) for r in va_g],
    )

    # 4. LG cutpoint 0.446 & recurrence t-test
    lg_rows = [r for r in tr_g if t1_by_sid[r["Sample ID"]]["Grade"].strip() == "LG"]
    lg_below_0446 = sum(1 for r in lg_rows if float(r["BLCA Grade Score"]) <= 0.446)
    lg_rec = [float(r["BLCA Grade Score"]) for r in lg_rows if t1_by_sid[r["Sample ID"]]["Recurrence status, related to Figure 3d"] == "Recurrence"]
    lg_non = [float(r["BLCA Grade Score"]) for r in lg_rows if t1_by_sid[r["Sample ID"]]["Recurrence status, related to Figure 3d"] == "Nonrecurrence"]
    _, lg_ttest_p = stats.ttest_ind(lg_rec, lg_non)

    # 5. Paired cytology counts
    cyto_rows = [r for r in t5 if r["Subject type"] == "BLCA" and r["Urine Cytology result"] not in (None, "NA")]
    cyto_pos = sum(1 for r in cyto_rows if r["Urine Cytology result"] == "Positive")

    # 6. Cohort donor conservation & train/val overlap
    unique_donors = len({r[id_col] for r in t1})
    tr_ids = {r[id_col] for r in t1 if r["Subject type"] == "BLCA" and r["Group"] == "Training"}
    va_ids = {r[id_col] for r in t1 if r["Subject type"] == "BLCA" and r["Group"] == "Validation"}
    overlap_count = len(tr_ids & va_ids)

    # 7. Response Prediction Model (LOOCV BCG Training)
    bcg_19 = [
        r for r in t7
        if r["Treatment"] == "BCG"
        and r["Group"] == "Training"
        and r["Intravesical Response Score"] not in (None, "NA")
        and r["Molecular Response Class"] != "mCR after surgery"
    ]
    resp_train_auc = auc_mw(
        [1 if r["Molecular Response Class"] == "mCR after BCG" else 0 for r in bcg_19],
        [float(r["Intravesical Response Score"]) for r in bcg_19],
    )

    out = {
        "declared_methods_run": {
            "detection_train_auc": round(det_train_auc, 4),
            "detection_val_auc": round(det_val_auc, 4),
            "grade_train_auc": round(grade_train_auc, 4),
            "grade_val_auc": round(grade_val_auc, 4),
            "mibc_train_auc": round(mibc_train_auc, 4),
            "mibc_val_auc": round(mibc_val_auc, 4),
            "response_train_auc": round(resp_train_auc, 4),
            "lg_below_0446_count": lg_below_0446,
            "lg_rec_vs_nonrec_ttest_p": round(float(lg_ttest_p), 6),
            "cytology_positive_count": cyto_pos,
            "unique_donor_ids": unique_donors,
            "blca_training_donors": len(tr_ids),
            "train_val_overlap_donors": overlap_count,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
