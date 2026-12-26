# Audit Report: Prediction of the 1-Year Risk of Incident Lung Cancer: Prospective Study Using Electronic Health Records from the State of Maine.

- Work ID: `nutr-pmc6542253`
- Track: `nutrition-health`
- PMCID: `PMC6542253`
- Journal: Journal of medical Internet research (2019)

## Target Work & Canonical Source Anchors

The audited article develops and prospectively validates an XGBoost model that estimates the probability of a new lung cancer diagnosis within one year, using electronic health records from the Maine Health Information Exchange. The retrospective cohort has 873,598 patients (training 582,398; calibration 291,200), and the prospective cohort has 836,659 patients. Patients are stratified into low-, medium- and high-risk categories with predictive-score thresholds of 0.0045 and 0.01. The reported AUC in the prospective cohort is 0.881 (95% CI 0.873 to 0.889).

The canonical source is the PubMed Central JATS XML for PMC6542253 (`pmc_pmc6542253`). Table 1, the Abstract and the Results and Methods text were read from that XML. The four figure images and the twelve Multimedia Appendix files were not retrieved, so no check relies on them.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the Table 1 baseline counts for both cohorts (age, gender, the comorbidity, symptom and laboratory rows), the Results percentages that restate counts for the high-risk and low-risk categories, the Abstract's incidence figures (579/53,922, 1.07%; 1167/836,659, 0.14%), the risk-category sizes, the training and calibration split, and the cases-by-category percentages. Quotations were taken from the cached JATS XML. Representative quotations are "A total of 27.7% (14,972/53,922) individuals in the high-risk group had one or more pulmonary diseases", "only 22.45% (262/1167) of them were classified into the low-risk category", and the Table 1 row "Glucose in serum or plasma 137,575 (15.8) 103,671 (12.4)".

## Deterministic Forensic Verification

Sixteen checks were sealed: six contingency checks covering the four partition blocks (retrospective and prospective age and gender) and the eighteen comorbidity, symptom and laboratory rows of each cohort; five contingency checks on single failing values; and five further checks on the Results text (two supplement-conservation checks on the risk-category sizes and the training split, and three contingency checks on the abstract and Results percentages that pass). Eleven checks are clean and five fail.

The retrospective age and gender blocks sum to 873,598 (derived) and the prospective blocks sum to 836,659 (derived). Each printed percentage reproduces at one decimal from its count and N. The eighteen retrospective rows reproduce except glucose, and the eighteen prospective rows reproduce except dyspnea. The three risk-category counts, 673,075, 109,662 and 53,922, sum to 836,659 (derived), and the training and calibration counts sum to 873,598 (derived). The abstract and Results percentages 1.07% (579/53,922), 0.14% (1167/836,659), 49.61% (579/1167), 22.45% (262/1167), 41.82% (289/691) and 68.02% (470/691) reproduce at two decimals.

Five checks fail. In Table 1, the retrospective glucose count 137,575 over N = 873,598 gives 15.748% (derived), which rounds to 15.7, not the printed 15.8. The prospective dyspnea count 3,755 over N = 836,659 gives 0.4488% (derived), which rounds to 0.4, not the printed 0.5. In the Results text, 14,972 of 53,922 gives 27.766% (derived), which rounds to 27.8, not the printed 27.7. The pulmonary-only count 3,082 gives 5.7157% (derived), which rounds to 5.72, not the printed 5.76. The smoking-history count 47 over 2,677 gives 1.7557% (derived), which rounds to 1.76, not the printed 1.61.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram above shows the chain for the high-risk pulmonary figure: the printed counts 3,082 and 11,890 sum to 14,972 (derived), so the count is internally consistent, and the printed 27.7% is the element that does not reproduce from it. For the Table 1 failures the required counts are: at least 137,592 for glucose (derived; 17 more than printed) and at least 3,765 for dyspnea (derived; 10 more than printed). Changing the printed dyspnea count from 3755 to 3765 (one digit in the tens place) reproduces 0.5. Changing the printed 14,972 to 14,962 reproduces 27.7, but that would break the sum with 3,082 and 11,890, so the percentage is the more likely element. For 5.76%, the printed count would need to lie between 3,104 and 3,108 (derived), and the count 3,082 is consistent with the printed totals, so the percentage is the element that does not reproduce; 5.72% would match. For 1.61%, the only count over 2,677 that gives 1.61 is 43 (derived). Changing 47 to 43 reproduces 1.61 (1.6063%, derived).

No failing value can be explained by a denominator the paper prints. A denominator for the glucose row would need to lie between 867,981 and 873,492 (derived), and none is printed. The dyspnea denominator window is 682,727 to 834,444 (derived), and the 5.76% window is 53,461 to 53,553 (derived). Headline impact: none of the five failures affects the AUC (0.881), the risk-category sizes, or the incidence figures of 1.07% and 0.14% in the Abstract.

## Falsification Checks & Alternative Explanations

For the glucose and dyspnea failures, the alternative explanations were tested against the table's own structure. The abnormal-laboratory rows are not mutually exclusive, so no block sum applies, and the overall cohort N is the only denominator the paper prints. The retrospective dyspnea row (4,071, printed 0.5) reproduces on the same N, which argues against a systematic denominator problem in that block. For the Results-text failures, each printed percentage was recomputed with the count and the subgroup denominator printed in the same sentence. The high-risk denominator 53,922 reproduces the high-risk incidence (1.07%) in the Abstract, so it is the denominator the authors used for that category.

The 7.36% figure for the low-risk mental-disorder-medication group reproduces from either printed low-risk denominator, 673,075 or 673,073, which differ by two patients in the same paragraph. This is noted but not sealed, since both values give the same percentage.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML. The figures, the twelve Multimedia Appendix files and the study's software outputs were not retrieved. The Cox hazard ratio (27.74, 95% CI 23.97 to 32.09) was run through the ratio and interval check. The log-scale midpoint of its limits is 27.73 (derived), which agrees with the printed value within rounding, so it reproduces. It is reported here and not sealed as a separate check. The AUCs and their CIs are symmetric about the printed values (0.881, 0.880, 0.755 and 0.865, derived), but an AUC has no printed standard error that a kernel mode accepts.

Not sealed, with reasons: the count-only sum of the 118 final predictors (2 + 11 + 19 + 9 + 28 + 37 + 12 = 118, derived) has no printed percentages and is not substantive. The low-risk incidence of 0.04% and the statement that more than 99.6% of low-risk patients did not develop lung cancer agree with the printed 262 low-risk cases (262/673,075 = 0.039%, derived). The medium-risk case count is not printed; subtracting the other two categories leaves 326 of 109,662, or 0.30% (derived), which agrees with the printed 0.3%. These were checked by hand and not sealed. The "more than 1.1 million" patients figure cannot be tested, because the two cohorts total 1,710,257 records before overlap (derived) and the number of unique patients is not printed. The relative risk of 7.7 is consistent with 1.07% divided by 0.14%, which is 7.70 (derived), and was not sealed separately.

The verdict is FINDING_CONFIRMED on five descriptive discrepancies, none of which is a headline result. Sixteen checks are sealed: eleven clean and five failing.
