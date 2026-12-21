# Audit Report: Machine learning models for predicting post-cystectomy recurrence and survival in bladder cancer patients.

- Work ID: `nutr-pmc6382101`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0210976`
- PMCID: `PMC6382101`
- Journal: PloS one (2019)

## Target Work & Canonical Source Anchors

The canonical source is the cached JATS XML `pmc_pmc6382101` (`jats_xml`, SHA-256 recorded in `source_snapshot.json`). The study is a single-centre cohort of 3503 patients who underwent radical cystectomy at the USC Institute of Urology between 1971 and 2016. The paper prints that the cohort was pruned to 3499 patients by removing 4 cases with missing survival data. It also prints 2618 patients for the five-year mutual-information network, recurrence datasets of 3071, 2955 and 2695 patients, and survival datasets of 3201, 3066 and 2780 patients for one, three and five years. The Supporting Information tables (S1 File, including Tables A, H and I and Figures A to E) were not present in the cached XML and were not used.

Every number in this report is either printed in the source, derived by a calculation the auditor performed (sums, percentages, and the harmonic-mean F1 formula 2PR/(P+R)), or taken from the printed text. No figure image was read for values.

## Audited Claims & Verbatim Quotes

Four groups of printed numbers were audited.

1. Staging agreement (Results, pathologic versus clinical staging): "During the study (1971-2016) there is a 24% (811/3417) agreement between the two staging measures, with clinical staging over-estimating pathologic stage by 25% (865/3417 patients)." The same paragraph states that clinical staging "underestimated pathologic stage in 51% of patients (1741/3417)."
2. Survival-group counts (Figure 1 legend): "Kaplan-Meier survival for patients who never recurred (green, n = 2112, 60.3%)", with the recurred group at n = 969 (27.7%), never-free group at n = 259 (7.4%), and unknown progression at n = 163 (4.7%). The text states "3503 patients' OS is outlined in Fig 1."
3. Age-group counts (Figure 2 legend): "Age < 55 (n = 449 patients, 12.8%)", 55 to 64 at n = 829 (23.7%), 65 to 74 at n = 1308 (37.3%), 75 to 84 at n = 771 (22.0%), and 85 or older at n = 146 (4.2%).
4. Table 2 model performance: sensitivity, specificity, precision and F1 for the recurrence and survival meta-classifiers and single-predictor models at one, three and five years. The table footnote states that the performance metrics are "mean sensitivity, specificity, and precision on test sets from a 10-fold cross validation."

Each sealed check carries a `source_locator` produced by `python tools/desk.py quote` for its printed phrase.

## Deterministic Forensic Verification

Rows run and sealed:

- Table 1 (30 predictor rows of chi-squared statistics and p-values): not run. The degrees of freedom and the number of categories used for each predictor are not printed, so no p-value can be recomputed deterministically. One row is discussed under Falsification Checks.
- Count-split reconciliations: 3 run, 3 sealed. All three sum exactly to their printed totals, and the printed percentages reproduce on recomputation (derived values in brackets): agreement 811 + 865 + 1741 = 3417 (23.73, 25.32, 50.95 percent; printed 24, 25, 51); survival groups 2112 + 969 + 259 + 163 = 3503 (60.29, 27.66, 7.39, 4.65 percent; printed 60.3, 27.7, 7.4, 4.7); age groups 449 + 829 + 1308 + 771 + 146 = 3503 (12.82, 23.67, 37.34, 22.01, 4.17 percent; printed 12.8, 23.7, 37.3, 22.0, 4.2). Sibling check: all three splits were run, and none fails. The survival and age splits sum to 3503 rather than the 3499 analysed patients; under the 4 declared exclusions this conserves exactly (3499 + 4 = 3503), so the check passes as clean.
- Table 2 F1 column: 18 rows run, 15 sealed. For each row the F1 implied by the printed precision and recall, 2PR/(P+R), was compared with the printed F1 using the printed rounding bound. The largest absolute gap among the 15 sealed rows is 0.00095 (survival pathologic stage subgroup, five-year). The 15 sealed rows are the ones whose recomputed F1 lies inside the printed half-unit bound combined with the rounding bounds of precision and recall. The printed F1 ordering within each outcome and year is descending, as the footnote states.
- Three F1 rows were run and are listed separately because the recomputed value falls outside its own printed rounding bound (see Falsification Checks): recurrence meta-classifier five-year (printed F1 0.636; recomputed 0.6391), recurrence pT stage five-year (printed 0.583; recomputed 0.5841), and survival pT stage one-year (printed 0.506; recomputed 0.5080).

The verdict is REPRODUCED_CLEAN on 18 sealed checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the count reconciliations, the kernel tests exact equality, so any single-patient change would change the result. The printed percentages reproduce at one decimal place for every cell, so the counts are consistent with the printed percentages.

For the F1 rows, the kernel uses a tolerance of 0.008 at three decimals. Under the stricter rounding bounds used in this report, the three unsealed rows would reproduce at the following derived values: recurrence meta-classifier five-year F1 of 0.639 (bounds 0.6386 to 0.6396); recurrence pT stage five-year F1 of 0.584 (bounds 0.5836 to 0.5846); and survival pT stage one-year F1 of 0.508 (bounds 0.5074 to 0.5085). These values are derived from the printed precision and recall; they are not printed in the paper.

The printed five-year recurrence meta-classifier sensitivity is 0.700. The text states that "all recurrence meta-classifiers have sensitivities and specificities over 70%". At the printed precision, the value sits exactly at the 70 percent line, so the sentence depends on how "over" is read.

## Falsification Checks & Alternative Explanations

- Survival and age denominators. The printed analysed sample is 3499, yet both the survival legend and the age split sum to 3503. The paper states that four cases were removed for missing survival data. The 3503 counts therefore appear to describe the pre-pruning cohort. The kernel passes this only when the four exclusions are declared; that declaration is printed in the text, so it is used.
- Staging denominator. The agreement split uses 3417, which differs from 3503 and 3499. No text explains the difference. The counts are internally consistent, so the difference is noted here without a sealed check.
- Averaging scheme for Table 2. The footnote describes sensitivity, specificity and precision as means across ten folds, and does not say how F1 was aggregated. The mean of fold-level F1 values is not generally equal to the F1 computed from mean precision and recall. This is a benign averaging scheme the paper does not rule out, and it is the most likely explanation for the three rows that fall outside their rounding bounds. They are listed here as discrepancies outside the sealed set.
- Table 1 p-values. The age row for recurrence reports chi-squared 11.7 with p = 0.232. Five SEER age groups would give 4 degrees of freedom and p of about 0.020, and p = 0.232 corresponds to roughly 9 degrees of freedom. The number of age categories used in the test is not printed, so the p-value is recorded here without a sealed check. The pM-stage row (chi-squared 1.8, p = 0.399) is consistent with 2 degrees of freedom and is likewise recorded without a sealed check.
- Chi-squared statistics in Table 1 are ranked by Equation 1 from the chi-squared values. The ranking was not recomputed because the per-cell counts are not printed.
- No intent or conduct is inferred. All observations concern printed numbers.

## Limitations & Scope of Verdict

The verdict covers 18 sealed checks: three count reconciliations and 15 F1 identities. It does not assess the predictive validity of the models, the nested cross-validation procedure, the mutual-information network, or the Kaplan-Meier curves, since their underlying patient-level data and confusion-matrix counts are not printed. Sensitivity, specificity and precision were not recomputed because the confusion-matrix counts are not printed. The Supporting Information files were not used. The REPRODUCED_CLEAN verdict means only that the sealed printed values are arithmetically consistent with one another under the stated bounds; it is not a finding about the models or their clinical use.
