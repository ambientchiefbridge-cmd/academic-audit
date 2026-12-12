# Audit Report: Exploring predictors of analgesic response in adult women regularly using NSAIDs: insights from a machine learning approach.

- Work ID: `psyc-pmc13461323`
- Track: `psych-behavior`
- DOI: `10.3389/fpain.2026.1878751`
- PMCID: `PMC13461323`
- Journal: Frontiers in Pain Research

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of PMC13461323 (`pmc_pmc13461323`), cached by the desk tooling. The paper reports a cross-sectional online survey of 1,232 women, of whom 512 reported regular NSAID use for menstrual pain and were analyzed; 182 (35.5 percent) were classed as non-responders. The primary analysis is a group LASSO logistic regression repeated 100 times, with 25 or 27 predictors reported as non-zero depending on how Table 2 is counted. The flow diagram, as described in the figure text in the XML rather than read from the image, gives 3,030 assessed, 1,396 ineligible, 336 excluded by pain-rating quota, 6 duplicates or rescreens, 60 declining, 3 with incomplete data, and 717 not using NSAIDs for menstrual pain.

The printed flow values reconcile arithmetically: 3,030 minus 1,396, 336, and 6 gives 1,292 eligible; 1,292 minus 60 gives 1,232; and 1,232 minus 3 and 717 gives 512. These sums were computed by the auditor from the printed figures. The supplementary tables, the raw survey data, and the R code were not available in the cache, so the group LASSO selection fractions, odds ratios, and AUC values are reported in the paper but could not be recomputed here.

## Audited Claims & Verbatim Quotes

The central descriptive claim is stated in the Results: "NSAID non-responders reported significantly higher average menstrual pain severity than responders (mean = 7.4 vs. 6.2 on a 0–10 scale, p < 0.001)." The same comparison is reported in the text as "mean NRS 7.4 vs. 6.2, t(444.4) = 7.4, p < 0.001". The Table 1 footnote states that its p-values "reflect unpaired two-sample Welch's t-tests and 2 × 2 chi-squared tests."

Table 1 prints the White race category for NSAID responders as 224 (73.9 percent), and the total column as 384 (75.0 percent). The printed White row reads "White 384 (75.0) 224 (73.9) 140 (76.9) 0.522." The table title reads "Descriptive statistics of the analytic sample before missing data imputation." The education rows print "Less than Bachelor's degree 296 (57.8) 179 (54.2) 117 (64.3) 0.035" and "Bachelor's degree 144 (28.1) 98 (29.7) 46 (25.3) 0.336."

The Results also state that "Of the 14 possible menstrual symptoms, NSAID non-responders reported significantly higher severity (i.e., p < 0.01) on 10." The auditor counted the Table 1 symptom rows with p below 0.01 and found 10, consistent with the text.

## Deterministic Forensic Verification

Two checks were counted with the desk kernel. A separate observation on the race rows was not counted and is described first. With the printed White responder count of 224, the responder column sums to 310 (224 + 44 + 22 + 8 + 12), which is 20 short of the printed 330, and the White row sums to 364 (224 + 140), which is 20 short of the printed 384. Both printed totals and the printed percentage of 73.9 percent are consistent with 244 instead of 224: 244 / 330 is 73.9 percent, 244 + 140 is 384, and 384 / 512 is 75.0 percent. Because every other printed value in the row points to 244, the single cell reads as a transcription slip (a transposed digit) with a plausible benign explanation, so it was not recorded as a finding.

The first counted check is an nhst recomputation of the printed t(444.4) = 7.4 with two-tailed p and reported p < 0.001. The two-tailed p at df 444.4 is about 6 × 10^-13, consistent with the printed inequality. The recomputed Welch t from the printed means and SDs is 7.415 with df 445.4. Allowing for one-decimal rounding of each mean and SD gives t between 6.61 and 8.27 and df between 427.6 and 462.1. This check reproduces (REPRODUCED_CLEAN).

The second counted check is a contingency margin test on the education rows (179 / 117, 98 / 46, 53 / 19) against the printed row totals 296, 144, and 72 and column totals 330 and 182. All margins agree, and the printed percentages reproduce (179 / 330 = 54.2 percent, 117 / 182 = 64.3 percent, 98 / 330 = 29.7 percent, 46 / 182 = 25.3 percent). The printed education p-values (0.035, 0.336, 0.106) are reproduced by continuity-corrected 2 × 2 chi-squared tests (0.0349, 0.3357, 0.1056). Fisher exact tests give 0.0315, 0.3058, and 0.0854 for the same rows, so the printed values match the continuity-corrected form. The same continuity-corrected form reproduces the printed p-values for the Black, Asian, multiracial, and American Indian rows (0.656, 0.556, 0.630, 0.794).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the uncounted White responder cell and the margins it fails to match. Replacing 224 with 244 makes the responder column sum equal 330 and the White row sum equal 384. Under that replacement the continuity-corrected chi-square p-value for the White versus non-White comparison is 0.5224 and the Fisher exact p-value is 0.5225, both matching the printed 0.522. With 224 in place, the continuity-corrected p-value is 0.0395, the uncorrected p-value is 0.0307, and the Fisher exact p-value is 0.0327. The counterfactual is an arithmetic illustration of which printed value is internally consistent; it is not a claim about the underlying survey responses.

The sensitivity of the Welch test to rounding was computed across all combinations of printed means and SDs at the printed precision. The t-statistic range (6.61 to 8.27) and the df range (427.6 to 462.1) both contain the printed values, so the printed inequality p < 0.001 is not sensitive to rounding. The Welch p-values were also recomputed for the continuous rows of Table 1, including the symptom rows, from the printed means and SDs. Every printed p-value falls inside its rounding range. For example, the symptom rows nausea (printed 0.006; central 0.0071, range 0.0021 to 0.0202), more bowel movements (printed 0.006; central 0.0055), and pain in upper thighs (printed 0.005; central 0.0047) are consistent with the printed values, and the printed-range widths reflect the one-decimal SDs. None of these rows was counted as a discrepancy.

## Falsification Checks & Alternative Explanations

The race discrepancy has three candidate explanations. The first is a transcription error in the single printed cell. The second is missing race data, which the Table 1 title (before imputation) would allow. The third is a different denominator. Missingness does not account for the printed values. Missing race values would reduce a column sum, but they cannot explain the printed 73.9 percent over 330 (which requires 244), nor the printed total of 384 (which equals 140 plus 244), nor the printed p-value of 0.522 (which reproduces only with 244). The printed Total column and the printed percentage both point to 244, so the transcription explanation is the one most consistent with the printed numbers. Because a benign transcription slip explains every printed value, the cell is reported as an observation and not as a finding.

The analysis of the principal LASSO results cannot be falsified here because the coefficients were not available. The paper's text states 25 non-zero predictors, but Table 2 lists 27 rows (six demographic, three menstrual, nine symptom, and nine clinical). The auditor did not count this as a finding because the paper's use of "variables" may refer to groups or dummy-coded levels, which cannot be resolved from the cache. The Table 1 checks are unadjusted descriptive comparisons, so no covariate adjustment is involved.

The Table 1 p-values for age (0.578) and fewer bowel movements (0.746) lie inside their rounding ranges, and the central estimate for age (0.564) was not counted as a discrepancy. The printed age p-value equals the central t-statistic (0.578) to three decimals; the auditor treats this as a coincidence and does not rely on it.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on two counted checks: the menstrual pain Welch t-test and the education rows of Table 1. The White responder cell (224) is reported as an uncounted transcription-level observation; it does not show that the underlying analysis was wrong, and with 244 the printed p-value of 0.522 reproduces. The group LASSO selection fractions, odds ratios, AUC values, Boruta results, and sensitivity-analysis coefficients were not recomputed because the data and supplementary tables were not in the cache. Those results are outside the scope of this verdict.

The Welch and chi-squared checks were run on printed summary statistics with stated rounding bounds. The printed SDs and means are rounded to one decimal place in most rows, so the recomputed p-values are ranges rather than point values. The chi-squared comparison uses the continuity-corrected form because that is the form that reproduces the printed values across rows; this choice is inferred from the printed values, not from a stated method in the paper. The verdict does not evaluate the appropriateness of the LASSO approach, the choice of predictors, or the interpretation of the modest AUC of 0.64.
