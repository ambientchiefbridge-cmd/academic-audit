#!/usr/bin/env python3
"""Summary re-execution witness for ml-pmc12686399 (PMC12686399).

Pure stdlib audit of Figure 1 cohort flow, Table 1 subgroup proportions, and
all 20 rows of Table 3 (41398_2025_3629_Tab1_HTML.jpg).
"""
import json

# Fig. 1 cohort accounting
INITIAL_PATIENTS = 21381
EXCLUSIONS = {
    "age_out_of_range": 10339,
    "missing_notes": 97,
    "not_first_psych_hosp": 6225,
    "cns_disease": 21,
    "prior_mania": 19,
    "prior_psychosis": 51,
}
ELIGIBLE_COMPUTED = INITIAL_PATIENTS - sum(EXCLUSIONS.values())
N_CONTROLS = 3433
N_CASES = 1196
COHORT_TOTAL = N_CONTROLS + N_CASES

# Table 1 cannabis use contingency counts
CANNABIS_ROWS = [
    ("None", 2297, 66.9, 585, 48.9),
    ("<=4/month", 397, 11.6, 150, 12.5),
    (">=2/week", 238, 6.9, 124, 10.4),
    ("Daily", 501, 14.6, 337, 28.2),
]

# Table 3 rows: (note_set, clf, f1, prec, rec, npv, spec, acc, auroc, au_lo, au_hi)
TABLE3_ROWS = [
    ("Full", "ICD Code", 0.7608, 0.8144, 0.7139, 0.9049, 0.9436, 0.8844, None, None, None),
    ("Full", "Base keywords", 0.4129, 0.2601, 1.0, 1.0, 0.0137, 0.2677, None, None, None),
    ("Full", "Base+strict keywords", 0.4129, 0.2601, 1.0, 0.9643, 0.0137, 0.2677, None, None, None),
    ("Full", "All keywords", 0.4111, 0.2587, 1.0, 1.0, 0.0064, 0.2623, None, None, None),
    ("Full", "LogisticRegression", 0.7835, 0.9365, 0.6741, 0.8966, 0.9841, 0.904, 0.9682, 0.9674, 0.9690),
    ("Full", "RandomForestClassifier", 0.8488, 0.8786, 0.8214, 0.9395, 0.9607, 0.9248, 0.9717, 0.9711, 0.9723),
    ("Full", "MLPClassifier", 0.862, 0.9038, 0.8245, 0.9407, 0.9694, 0.932, 0.9626, 0.9618, 0.9634),
    ("Full", "XGBoost", 0.8646, 0.9, 0.8323, 0.9433, 0.9679, 0.933, 0.9753, 0.9747, 0.9759),
    ("All keyword selected", "LogisticRegression", 0.8474, 0.9266, 0.7811, 0.9278, 0.9785, 0.9275, 0.9762, 0.9756, 0.9768),
    ("All keyword selected", "RandomForestClassifier", 0.8604, 0.8913, 0.832, 0.943, 0.9648, 0.9305, 0.9735, 0.9729, 0.9741),
    ("All keyword selected", "MLPClassifier", 0.8442, 0.8747, 0.8163, 0.9376, 0.9594, 0.9225, 0.9529, 0.9677, 0.9693),
    ("All keyword selected", "XGBoost", 0.8787, 0.8931, 0.8651, 0.9536, 0.964, 0.9385, 0.9685, 0.9748, 0.9760),
    ("All keyword selected", "BlueBERT", 0.8591, 0.9245, 0.8028, 0.9268, 0.9744, 0.9262, 0.9704, 0.9569, 0.9818),
    ("All keyword selected", "ClinicalBERT", 0.8678, 0.8357, 0.903, 0.9609, 0.9307, 0.9229, 0.9708, 0.9598, 0.9808),
    ("Base keyword selected", "LogisticRegression", 0.845, 0.9302, 0.7745, 0.9257, 0.9797, 0.9267, 0.9754, 0.9748, 0.9760),
    ("Base keyword selected", "RandomForestClassifier", 0.8678, 0.8973, 0.8406, 0.9457, 0.9665, 0.934, 0.9708, 0.9700, 0.9716),
    ("Base keyword selected", "MLPClassifier", 0.8471, 0.8747, 0.8218, 0.9395, 0.9592, 0.9238, 0.9519, 0.9509, 0.9529),
    ("Base keyword selected", "XGBoost", 0.8881, 0.8932, 0.8835, 0.9597, 0.9633, 0.9427, 0.9725, 0.9717, 0.9733),
    ("Base keyword selected", "BlueBERT", 0.8841, 0.8672, 0.887, 0.9551, 0.9465, 0.93, 0.97, 0.9580, 0.9820),
    ("Base keyword selected", "ClinicalBERT", 0.8612, 0.8506, 0.8725, 0.9497, 0.9401, 0.9211, 0.9571, 0.9397, 0.9731),
]


def check_base_strict_confusion():
    # Check whether any (TP, FP, FN, TN) with 1 <= N_pos <= 1196 and 1 <= N_neg <= 3433
    # simultaneously rounds to Rec=1 (to 4 decimals: >= 0.99995 -> FN=0),
    # Spec=0.0137 +/- 0.0001, and NPV=0.9643 +/- 0.0001.
    matches = 0
    for nneg in range(1, N_CONTROLS + 1):
        tn = round(0.0137 * nneg)
        if abs(tn / nneg - 0.0137) > 0.00015:
            continue
        for fn in range(0, N_CASES + 1):
            rec_ok = (N_CASES - fn) / N_CASES >= 0.99995
            npv = tn / (tn + fn) if (tn + fn) > 0 else 0.0
            if rec_ok and abs(npv - 0.9643) <= 0.00015:
                matches += 1
    return matches


def main():
    cannabis_max_pct_diff = 0.0
    for _, c_cnt, c_pct, p_cnt, p_pct in CANNABIS_ROWS:
        d1 = abs(100.0 * c_cnt / N_CONTROLS - c_pct)
        d2 = abs(100.0 * p_cnt / N_CASES - p_pct)
        cannabis_max_pct_diff = max(cannabis_max_pct_diff, d1, d2)

    ci_violations = []
    f1_gaps = []
    headline_xgb = None
    for ns, clf, f1, prec, rec, npv, spec, acc, auroc, lo, hi in TABLE3_ROWS:
        exp_f1 = 2.0 * prec * rec / (prec + rec)
        f1_gap = round(f1 - exp_f1, 6)
        f1_gaps.append({"note_set": ns, "classifier": clf, "reported_f1": f1, "f1_from_pr": round(exp_f1, 4), "gap": f1_gap})
        if ns == "Base keyword selected" and clf == "XGBoost":
            headline_xgb = {"reported_f1": f1, "f1_from_pr": round(exp_f1, 6), "auroc_in_ci": (lo <= auroc <= hi)}
        if auroc is not None and not (lo <= auroc <= hi):
            ci_violations.append({
                "note_set": ns,
                "classifier": clf,
                "auroc": auroc,
                "ci": [lo, hi],
                "midpoint": round(0.5 * (lo + hi), 4),
            })

    out = {
        "declared_methods_run": {
            "fig1_eligible": ELIGIBLE_COMPUTED,
            "cohort_total": COHORT_TOTAL,
            "cannabis_controls_sum": sum(r[1] for r in CANNABIS_ROWS),
            "cannabis_cases_sum": sum(r[3] for r in CANNABIS_ROWS),
            "cannabis_max_pct_diff": round(cannabis_max_pct_diff, 4),
            "headline_xgb_f1_from_pr": headline_xgb["f1_from_pr"],
            "headline_xgb_auroc_in_ci": headline_xgb["auroc_in_ci"],
            "auroc_ci_violation_count": len(ci_violations),
            "bluebert_base_f1_gap": next(x["gap"] for x in f1_gaps if x["classifier"] == "BlueBERT" and x["note_set"] == "Base keyword selected"),
            "base_strict_npv_rec1_solutions": check_base_strict_confusion(),
        },
        "auroc_ci_violations": ci_violations,
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
