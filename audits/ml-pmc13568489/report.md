# Which class was counted in the breast cancer benchmark?

## Target Work & Canonical Source Anchors

Bamodu, Nezam and Chung evaluated eight classifiers on the Wisconsin Diagnostic Breast Cancer dataset in *PLOS Digital Health* (September 2026, DOI 10.1371/journal.pdig.0001706, PMC13568489). Three questions determine how to read the results. Which diagnosis is positive in the published metrics? Do the figure, table and supplement describe the same predictions? Does the archived analysis recover the reported ranking?

The proof uses PMC XML, S2 Table and Figure 3 and pins the linked repository at fa9777eb9060c29fbc324ea48f17e86baa25944d. The accompanying analysis uses UCI dataset 17, S1 Table and the Zenodo release 10.5281/zenodo.18928723. The article and supplements are by the above authors under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The two CSV files under sources transcribe S2 and Figure 3. Figure 3 counts are read by actual class first and predicted class second. Original URLs and source hashes are preserved for independent inspection.

## Audited Claims & Verbatim Quotes

Section 2.4 fixes the test composition at “42 malignant, 72 benign”. Section 2.6 prioritizes avoiding missed cancers. Section 3.2 states “KNN attained perfect recall (1.000)”. The Figure 3 caption describes “false negative counts (missed malignancies) ranging from 1 to 2”. The abstract places logistic regression first on accuracy and highlights three features as consistently dominant across models.

## Deterministic Forensic Verification

**The positive class.** S2 lists true positives, true negatives, false positives and false negatives. Adding its first and fourth counts gives 72 in every row. The other two sum to 42. Only the benign class contains 72 specimens. On the same subjects, the malignant-event counts in that order must be S2’s second, first, fourth and third counts. This relabelling preserves accuracy and the Matthews correlation coefficient. It exchanges sensitivity with specificity and precision with negative predictive value.

| Model | Table 2 recall | Cancers detected | Cancers missed | Cancer sensitivity |
|---|---:|---:|---:|---:|
| Logistic regression | 0.986 | 41 | 1 | 0.9762 |
| Random forest | 0.972 | 39 | 3 | 0.9286 |
| XGBoost | 0.986 | 38 | 4 | 0.9048 |
| LightGBM | 0.986 | 39 | 3 | 0.9286 |
| SVM | 0.972 | 41 | 1 | 0.9762 |
| Gradient boosting | 0.986 | 38 | 4 | 0.9048 |
| Decision tree | 0.917 | 39 | 3 | 0.9286 |
| Nearest neighbors | 1.000 | 39 | 3 | 0.9286 |

These counts come from S2 alone. The proof checks each Table 2 row twice for accuracy, precision, recall and F1. All eight are compatible with benign-positive scoring at the kernel tolerance of 0.008. All eight differ under malignant-positive scoring. A tighter half-last-digit check of those four quantities plus Matthews correlation agrees for 38 of 40 cells with benign positive. Logistic accuracy 112/114 is 0.982456 and LightGBM precision 71/74 is 0.959459. Both printed values can arise from rounding first to four decimals and then to three.

**Read the image by its axes.** In Figure 3 the upper right cell is a malignant specimen called benign. Panels A through D show 4, 3, 4 and 4 misses. The lower left cells show 2, 2, 1 and 1. The latter range matches the caption but counts benign specimens called malignant. An independent count check adds the correctly identified cancers in each panel to the missed cancers inferred from S2. Only LightGBM fails, with 38 + 3 = 41 rather than 42. XGBoost also has a benign-row difference. Its image shows 2 false alarms and 70 correctly classified benign cases against 1 and 71 in S2. Random forest and gradient boosting match throughout. The two displays cannot both describe an identical set of eight model outputs.

**An independent denominator check.** Figure 1B labels its no-skill average precision as 0.632. This is 72/114 rounded. A malignant baseline would be 42/114 = 0.368. Figure 5A shows decreasing SHAP values as worst perimeter increases, contrary to the stated positive direction. The reconstructed XGBoost dependence has a negative rank correlation of about −0.86 with benign positive and +0.93 with malignant positive. This direction check is consistent with class reversal, though it cannot establish which run produced the image.

## Counterfactual Mechanism & Sensitivity Analysis

![Nearest-neighbor confusion matrix and both recall denominators](diagrams/mechanism.svg)

Two different operations matter. Relabelling a finished matrix leaves the subjects fixed. Relabelling before a seeded stratified split can select other subjects. The independently written breast_refit.py compares both encodings with scikit-learn 1.3.2, random state 42, a 20% hold-out, training-based standardization and the published model specifications. The 114-case sets overlap in only 24 records despite identical class counts. Both contain 42 malignant cases.

Keeping the native target, where one denotes benign, reproduces seven of eight published S2 matrices. XGBoost differs. The refit recovers 46 of 56 Table 2 test metrics and 25 of 32 cross-validation means and standard deviations at printed precision. Logistic regression classifies 112 of 114 correctly. The archived preprocessing code reverses the target before stratification. That refit recovers all eight archived matrices and 52 of 56 archived test metrics at four places. Logistic regression then classifies 110 of 114 correctly, behind random forest and SVM at 111 each. Five archived accuracies differ from the paper beyond a combined rounding allowance of 0.00055. This comparison tests reproducibility of the stated ranking. It does not select a preferred split.

## Falsification Checks & Alternative Explanations

**Data integrity.** UCI labels and all 569 by 30 measurements agree with the packaged scikit-learn copy to numerical precision. No feature vector is duplicated or missing. All 15 displayed sets of means, sample standard deviations, U statistics and raw two-sided Mann–Whitney probabilities reproduce. Even multiplying by 30 gives a maximum adjusted probability below 2.34 × 10⁻¹⁷. The baseline-screen warning compares groups defined by diagnosis. It cannot be interpreted as a randomization check. Neither refitted split has a significant train/test feature imbalance after correction. The implied training proportion is 170/455 or 37.36%, slightly above the stated 37.1%.

**Rank sensitivity.** Re-ranking the 15 displayed rows of Table 3 gives Spearman correlations of 0.825 for XGBoost versus random forest, 0.900 for XGBoost versus LightGBM and 0.782 for random forest versus LightGBM. The display reports 0.82, 0.86 and 0.67. The differences in the final two pairs exceed rounding. A 30-feature comparison is a different calculation. The paper's geometric means and medians reproduce. Its arithmetic means are consistent with truncating to integers. For instance, ranks 1, 2 and 2 average 1.667 and appear as 1. The archived XGBoost rank of worst area is 8, against 3 in print. With benign positive, refitted ranks match 43 of 45 printed positions. The same three leading features reappear across those refits. Different splits, tree implementations or SHAP configurations offer plausible explanations for the drift.

**Version and scoring alternatives.** The main branch and release tags v1.0.0 and v1.0.1 led to the same pinned code. The archived code and result files predate publication. A previous analysis could account for version differences. Averaging over folds cannot explain the event denominator because S2 and Figure 3 explicitly report the 114 held-out specimens. Logistic regression does miss one malignancy under either reading of its published matrix, since the two error counts both equal one.

## Limitations & Scope of Verdict

The confirmed issue affects the claimed cancer sensitivity and reproducibility of the model ranking. The underlying data support strong internal discrimination and several stable feature associations. Logistic regression retains a low Brier score in both refits. These calculations do not establish a clinically superior model. The original split identifiers, predictions and exact fold assignments were unavailable. The independent refits, manual plot interpretations and checks of Table 1 and rank correlations supplement the proof. No independent cohort, raw specimen images or clinical outcomes were available to verify transfer to other settings.
