# Audit report: Run4Love WeChat intervention RCT (appl-pmc7058168)

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is a parallel-group randomized controlled trial of a WeChat-delivered cognitive behavioral stress management and physical activity program (Run4Love) for people living with HIV with elevated depressive symptoms in Guangzhou, China. The article reports 300 randomized participants, 150 per arm, with follow-up at 3, 6 and 9 months. The primary outcome is the Centre for Epidemiological Studies Depression Scale (CES-D). The source is the PubMed Central full text of the Journal of Medical Internet Research article with DOI 10.2196/16715, cached for this audit. The trial is registered with the Chinese Clinical Trial Registry under ChiCTR-IPR-17012606. That registry record was not retrieved, and the article reports no ClinicalTrials.gov identifier, so the registry comparison was not run. The abstract is in the cached source and was tested. Multimedia Appendix 2 was not retrieved.

The checked material is Tables 1 to 5 and the Results text that refers to them. Table 1 gives baseline counts and percentages with chi-square p values; Table 2 gives CES-D changes and between-group differences; Table 3 gives secondary outcomes; Table 4 gives the proportion with CES-D 16 or higher; Table 5 gives subgroup changes.

## Audited Claims & Verbatim Quotes

Seven claim groups were tested. First, the baseline percentages and chi-square p values in Table 1, which the Methods describe as chi-square tests for categorical measures. Second, the Table 4 percentages and the P values below .001 for the yes/no comparison at each time point. Third, the quality-of-life between-group difference at 6 months, which the Results text gives as 6.6 (95% CI 4.24 to 8.87) and Table 3 gives as 6.6 (4.27 to 8.92). Fourth, the same quality-of-life difference at 9 months, which the text gives as 5.84 (2.76 to 8.31) and Table 3 as 5.84 (3.18 to 8.51). Fifth, the family-income count, which Table 1 prints as 68 and Table 5 prints as 82 under the same label. Sixth, the primary CES-D results in Table 2 and the follow-up rates in the Results text. Seventh, the abstract's follow-up figures: "about 91.3% (139/150), 88.3% (132/150), and 86.7% (130/150) participants completed the 3-, 6-, and 9-month follow-ups".

The verbatim quotes used as locators are the table rows and sentences returned by the quote tool for the Table 1, Table 3, Table 4 and Table 5 rows, the Results paragraph containing the quality-of-life sentences, and the Methods sentence naming the chi-square tests. Quotations of the text carry the article's own spacing, including the flattened superscript in the chi-square symbol.

## Deterministic Forensic Verification

The kernel ran 16 checks: 9 reproduced within rounding and 7 did not. The reproduced checks are the male, education, sexual orientation, marital status and family income rows of Table 1, where each printed percentage equals its count over 150 and each printed p value matches the uncorrected Pearson value; the three Table 4 yes/no comparisons with P below .001; and the Table 4 percentage check. The failing checks are the Table 1 employment row, the Table 1 physical activity row, the 6-month and 9-month quality-of-life intervals in Table 3 compared with the text, the family-income count, and the abstract's 3-month and 6-month follow-up fractions.

Table 1 employment row: the counts 123 of 150 and 128 of 150 give percentages 82.00 and 85.33, which are printed correctly. The printed p is .17. The Pearson chi-square gives p = 0.435, the Yates-corrected form 0.532, Fisher's exact test 0.533 and the likelihood-ratio test 0.435. No form gives .17. The same value, .17, is the interaction P value printed for employment in Table 5. The complement counts 27 and 22 are printed in Table 5.

Table 1 physical activity row: both arms print 65.0 (43.3), so the two rows are identical. Every chi-square form gives p = 1.00, while the printed p is .00. The decision changes from no difference to a significant difference in the printed value. The complement counts 85 and 85 are derived from N = 150 by subtraction, since no complement is printed.

Table 3 quality of life at 6 months: the text gives 6.6 (95% CI 4.24 to 8.87) and Table 3 gives 6.6 (4.27 to 8.92). The bounds are all printed to two decimals and differ by 0.03 and 0.05, beyond the rounding tolerance of 0.01. The check compares the two bounds only, because the point estimate is printed to one decimal and is the same in both places.

Table 3 quality of life at 9 months: the text interval midpoint is (2.76 + 8.31) / 2 = 5.535, which does not equal the printed point estimate 5.84. The Table 3 interval midpoint is (3.18 + 8.51) / 2 = 5.845, which agrees with 5.84. The lower bound differs by 0.42 and the upper bound by 0.20.

Family income: Table 1 prints 68 participants (45.3%) under income of 7000 yuan or more, and its percentage reproduces. Table 5 prints 82 under the row labelled 7000 yuan or more and 68 under the row labelled above 7000 yuan. The usual-care arm shows the same pattern (56 in Table 1, 94 against the same label in Table 5); it is one labelling conflict and is sealed once. Both tables sum to 150 per arm.

Abstract follow-up: 139/150 is 92.7% and 132/150 is 88.0% (derived), against the printed 91.3% and 88.3%. The Results text gives 91.3% and 88.3% as overall rates, with 92.7% and 88.0% for the intervention arm. The abstract therefore pairs whole-trial percentages with intervention-arm counts. The third pair, 86.7% (130/150), reproduces as printed, although the Results text gives 88.7% for the intervention arm at 9 months.

Rows that were run and not sealed: the twelve baseline continuous t-test p values in Table 1 were recomputed from the printed means and SDs with n = 150 per arm. Every printed p lies inside the rounding range under both pooled and Welch forms. No printed t statistic exists, so no kernel check could be bound. The Table 2 between-group differences and within-group intervals reproduce their midpoints within rounding; no standard error or t is printed, so the intervals were not tested as a substantive check. The Table 3 quality-of-life 9-month control interval is printed as 1.8.0, which is not a number; its midpoint with 1.80 reproduces the printed estimate of 0.07, and no kernel check fails. The Results text percentages of follow-up (91.3%, 88.3% and 86.7%) reproduce as overall rates over 300 participants (274/300, 265/300 and 260/300). The abstract attaches two of these percentages to counts over 150, which is the subject of the two abstract checks.

Counts: 16 checks were run, 9 passed, 7 failed, and all 16 were sealed. The counts are taken from the sealed proof after the last change.

## Counterfactual Mechanism & Sensitivity Analysis

For the two p-value mismatches, the result does not depend on the choice among the chi-square forms. For the physical activity row, identical counts cannot yield p = .00 under any form, so the printed value is not produced by an alternative denominator. For the employment row, the four forms return p between 0.435 and 0.533 and none rounds to .17. Neither mismatch changes a reported significant result in the primary analysis, and both rows are baseline balance checks. The physical activity mismatch changes the printed decision for that baseline row; .00 may be a misprint of 1.00. The employment mismatch leaves the decision (not significant) unchanged. Both are classed as Tier 2.

For the quality-of-life intervals, the alternatives considered were an adjusted model and a different interval method. The 6-month gaps are small and are classed as Tier 3. The paper states neither for these sentences, and both locations print the same point estimate, so the gaps are reported as printed. Had the text intervals been the adjusted estimates, the table would need a stated adjustment to reconcile them, and none is stated. The 9-month text interval cannot be reconciled with its own point estimate under any symmetric interval, which is why it is classed as Tier 2.

For the income count, the alternative is that the two tables use different cut points. The labels in both tables read 7000 yuan or more, and the paper states no different cut point. Table 5 labels its two rows "≥7000" and ">7000", which overlap, so the likely reading is that the first label should be below or up to 7000 yuan. The conflict is classed as Tier 2.

For the abstract fractions, the percentages would be right with denominators of 300 and counts of 274 and 265 (derived). The 3-month pair is classed as Tier 2 and the 6-month pair, a gap of 0.3 points, as Tier 3. None of the seven findings concerns the primary CES-D outcome, so none is classed as affecting the headline result.

## Falsification Checks & Alternative Explanations

For each mismatch the kernel was rerun under the alternative forms the paper does not rule out. Chi-square methods were named in the Methods, so the uncorrected and Yates forms were tried, and Fisher's exact and likelihood-ratio forms were computed for comparison. No alternative gave the printed value for the employment row or for the physical activity row. For the quality-of-life and income claims the kernel compared the printed values directly, so no alternative test applies.

Two supporting checks were also run by hand. The Results text percentages for the arms (92.7%, 90.0%, 88.0%, 88.7%, 84.7%) reproduce as counts over 150 per arm, and the overall percentages reproduce over 300. The sex and sexual orientation percentages in the text (92.3% and 81.7%) reproduce as 277/300 and 245/300, matching Table 1 sums. Three Table 4 intervals were spot-checked by hand against Wald intervals from the printed percentages (56.0 gives 48.1 to 63.9; 79.3 gives 72.9 to 85.8; the difference -23.3 gives -33.6 to -13.1), and they agree within rounding. No kernel mode tests single-proportion intervals, so they are not counted as checks.

## Limitations & Scope of Verdict

The verdict covers only the checks sealed in this bundle. Seven checks mismatch and nine reproduce. The reproduced checks do not clear the rows not tested: the Table 2 and Table 5 interaction and between-group p values, the 12 baseline t-test p values, the Table 3 secondary-outcome p values and the supplement. The CES-D intervals were tested by midpoint only. The registry record ChiCTR-IPR-17012606 was not retrieved. Table 1 employment and physical activity rows are stated as printed; the paper does not state a correction for multiple comparisons at baseline. The analysis is restricted to the printed tables; the raw trial data were not available, so no reanalysis of the trial was attempted.
