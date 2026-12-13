# Audit Report: Predicting urinary tract infections in the emergency department with machine learning.

- Work ID: `nutr-pmc5841824`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0194085`
- PMCID: `PMC5841824`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5841824` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5841824&retmode=xml` (SHA-256: `f81d4707f5356aff8228c8256213c67adcdacbd647e1f3cb1baa726a7bfa11d8`)

The target study is a retrospective observational analysis of emergency department visits with a urine culture result and a UTI-related symptom or sign. The precheck reports 80,387 included visits, 18,284 positive urine cultures, six tables and two figures. The validation cohort contains 7,311 admitted and 8,526 discharged visits (Tables 5 and 6). The four checks below cover the XGBoost confusion-matrix rows in Tables 5 and 6, the likelihood-ratio interval for the top model in Table 4, and the gender row of Table 3. No figure values were read off images. Each number in this report is either printed in the paper (stated as printed), derived by summing printed cells (stated as derived), or computed in this audit (stated as computed).

## Audited Claims & Verbatim Quotes

The paper states that "Exact binomial confidence limits were calculated for test sensitivity and specificity" and that "Confidence intervals for positive and negative likelihood ratios were based on formulae provided by Simel et al." These sentences set the interval methods used for the checks. The Table 6 XGBoost overall row prints TP 2,819, FN 705, TN 10,432, FP 1,881, sensitivity 80.0 (78.6-81.3), specificity 84.7 (84.1-85.4) and accuracy 83.7 (83.1-84.2). The Table 5 XGBoost overall row prints TP 2,601, FN 923, TN 10,988, FP 1,325, sensitivity 73.8, specificity 89.2 and accuracy 85.8. The Table 4 XGBoost row prints a positive likelihood ratio of 12.0 (11.1-13.0). Table 3 prints 40,390 (65.0%) females among negative cultures and 14,335 (78.4%) among positive cultures, with P < 0.001. The text states that the cohort contained 80,387 visits.

## Deterministic Forensic Verification

Check chk-1 (`classification_metric_algebra`) recomputes accuracy, sensitivity and specificity from the Table 6 XGBoost counts. Computed values are 83.67, 79.99 and 84.72 percent, which round to the printed 83.7, 80.0 and 84.7. Check chk-2 applies the same algebra to the Table 5 XGBoost counts and computes 85.81, 73.81 and 89.24 percent, matching the printed 85.8, 73.8 and 89.2.

Check chk-3 (`log_ratio_ci_midpoint`) tests whether the printed interval for the positive likelihood ratio is symmetric on the log scale. The geometric midpoint of 11.1 and 13.0 is computed as 12.01, and the printed value 12.0 is inside the rounding bounds. Using the printed sensitivity 61.7 and specificity 94.9, the computed likelihood ratio is 12.10, and its rounding-bound range is 11.97 to 12.23, which contains the printed 12.0.

Check chk-4 (`contingency`) reconstructs the 2x2 table of Negative and Positive cultures by Female and Male sex. The male cells are derived by subtraction: 62,103 minus 40,390 gives 21,713 and 18,284 minus 14,335 gives 3,949. Row totals 62,103 and 18,284 match the printed group sizes. The Pearson chi-square statistic computed from these cells is 1161.0, and the printed P < 0.001 is consistent with it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how printed counts map to the printed rates. The rates are not independent of the counts, so each recomputed rate was compared with its printed value and its rounding bound.

Several printed values differ from the count-based value. These were not counted as findings. The first is the admitted sensitivity in Table 5, printed as 77.7 in three rows. The counts 1,344 TP and 396 FN give 77.24 percent (computed). The printed interval 75.1 to 79.2 is consistent with the counts, since the exact binomial interval is computed as 75.20 to 79.19. The printed point estimate misses its rounding bound by about 0.46 points while the cells and interval agree with each other. The value 77.7 would be reproduced by TP 1,352 and FN 388 (computed 77.70), a change of eight cases. This is treated as a single-value typographical discrepancy, not as a count finding.

The second is the overall UTI-diagnosis sensitivity in Table 6, printed as 41.3. The counts 1,447 TP and 2,077 FN give 41.06 percent (computed), which misses the lower rounding bound of 41.25 by 0.19 points. This is below the 0.2-point threshold. The printed interval 39.7 to 42.9 is shifted upward relative to the exact binomial interval of 39.43 to 42.71 (computed). The shift is up to 0.27 points on the interval bounds. The point estimate of 41.3 would be reproduced by TP 1,455 (computed 41.29).

Other small differences are below the 0.2-point threshold. Table 6 overall UTI-diagnosis accuracy is printed as 75.1 and the counts give 75.01 (computed). Table 6 admitted UTI-diagnosis sensitivity is printed as 37.4 and the counts give 37.47 (computed). Table 5 discharged antibiotic sensitivity is printed as 70.4 and the counts give 70.46 (computed). The overall Diff Sens of 38.7 for XGBoost in Table 6 is computed from the printed 41.3; from the counts the difference is 38.94 (computed).

The text states 3,755 positive male cultures (18 percent). The derived male count is 3,949, and 3,949 minus 3,755 equals 194, which matches the printed Not Reported insurance count among positive cultures in Table 3. The paper does not state an exclusion of those 194 visits, so this difference is not counted. The text also states 14,335 females (35 percent) among positive cultures. Neither 14,335 over 80,387 (17.83 percent, computed) nor 14,335 over the female total of 54,725 (26.19 percent, computed) reproduces 35 percent, and no denominator was identified. This is recorded and not counted.

## Falsification Checks & Alternative Explanations

The checks confirm arithmetic agreement between printed counts and printed rates for the XGBoost rows. Three alternative explanations were considered for the discrepancies above. A rounding explanation covers the 37.4, 70.4, 75.1 and 41.3 point estimates, but not the 77.7 value. A denominator explanation was tested for the 3,755 male count and for the 35 percent female figure, and no plausible denominator reproduces the 35 percent. An exclusion explanation covers the 3,755 male count only if the 194 Not Reported visits are removed, which the paper does not state.

The Table 4 likelihood-ratio intervals are consistent with the printed sensitivity and specificity under rounding for the XGBoost row. The DeLong AUC comparisons and their P values in Table 4 were not recomputed, because the per-visit predictions are not available in the open-access text. The Bonferroni threshold of 0.004 stated in the methods was not tested against any printed value.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on four checks, which meets the minimum of two verified checks. The audit does not evaluate model performance, clinical validity or the choice of threshold. It does not check the supplementary variable list or the 212-variable full model, because those inputs are not in the open-access text. Male counts in the chi-square check are derived by subtraction and are not printed. The diagram and the mechanism description rely only on printed counts and computed rates. The 77.7 and 41.3 values, the 3,755 count and the 35 percent figure are discrepancies that were seen and not counted, as the audit rules require, and they are listed here so a reader can evaluate them.

