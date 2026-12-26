# Audit Report: Effect of a machine learning-based severe sepsis prediction algorithm on patient survival and hospital length of stay: a randomised clinical trial.

- Work ID: `clin-pmc5687546`
- Track: `clinical-trials`
- DOI: `10.1136/bmjresp-2017-000234`
- PMCID: `PMC5687546`
- Journal: BMJ open respiratory research

## Target Work & Canonical Source Anchors

The target is a 2017 randomised clinical trial, published in BMJ Open Respiratory Research, of a machine-learning algorithm that predicts severe sepsis from electronic health record vital signs. The trial ran in two mixed medical-surgical intensive care units at one centre between December 2016 and February 2017. The paper randomised 142 patients, 75 to the control arm and 67 to the experimental arm. The primary outcome is mean hospital length of stay (LOS). The secondary outcome is in-hospital mortality. ICU LOS and a retrospective comparison with four scoring systems are also reported.

The audit used the JATS XML full text and the ClinicalTrials.gov record NCT03015454, both listed above with their SHA-256 digests. The registry record is cached, but no outcome-by-outcome registry comparison was run in this bundle. Supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

The audit covered the Table 1 counts, percentages and P values; the Table 2 means, standard errors, differences, P values and confidence bounds; the Results sentences on mortality, risk ratio and length of stay; and the Table 3 metrics and intervals. Each checked quotation was extracted from the cached XML with the verified quote tool, and the verbatim text is stored in the proof file. The quotations for Table 1 cover the male, race and ethnicity, age and comorbidity rows, together with the sentence giving 142 randomised patients (75 and 67), the sentence giving the average age as 59 years with SD 16.5, and the statistical-analysis sentences that state the tests and single-tailed inference.

The Results and Discussion state a 20.6% reduction in mean hospital LOS, from 13.0 to 10.3 days. The Discussion states a mortality decrease of 12.4 percentage points from 21.3% to 8.96%. The Results state a relative mortality reduction of 58.0%. These statements were compared with the printed means, group counts and Table 2 values.

## Deterministic Forensic Verification

Five checks were sealed. Three reproduce and two find a discrepancy.

Check chk-1 covers five Table 1 rows (male, white, African American, Asian American and Hispanic), ten cells in all. Every printed percentage reproduces from the printed count over the printed group size of 75 (control) or 67 (experimental) at the printed number of decimals. Check chk-2 covers the 14 comorbidity rows, 28 cells, from sepsis to pneumonia, including the severe sepsis and septic shock rows that the XML prints in a merged line. All 28 reproduce. Comorbidity rows are not a partition, so no row totals were used.

Check chk-4 applies the subgroup weighted-mean and pooled-SD conservation test to the age row. The group means of 59.3 and 58.9 years, with n of 75 and 67 and SDs of 16.3 and 16.8, give a pooled mean of 59.11 (derived), which rounds to the 59 printed in the Results text. The pooled SD is 16.48 (derived), which rounds to the printed 16.5. Both pass.

Check chk-3 is the first finding. In the Other row, the control cell is printed as 3 (4.4%), but 3 out of 75 is 4.00% (derived). The experimental cell, 5 (7.5%) of 67, reproduces at 7.46% (derived). The control gap is 0.4 percentage points, which is well outside the half-unit rounding tolerance of 0.05 at one decimal.

Check chk-5 is the second finding. Table 2 prints the amount of reduction in hospital LOS as 2.30 days. The two means in the same row, also given in the Results text, are 13.0 and 10.3 days, which differ by 2.70 days (derived). Rounding of the two means allows 2.60 to 2.80 days (derived), so 2.30 is outside. The ICU row of the same column does equal its difference of means (8.40 - 6.31 = 2.09).

Counts for this run: 20 Table 1 rows and 40 percentage cells were run, of which 39 reproduce and one does not. Five checks were sealed: three reproduce, and two are findings (the Other percentage and the LOS reduction).

Items seen but not sealed, with the reason for each:

- Table 2 prints the mortality reduction as 12.3%, and the text gives 12.4 percentage points. The printed counts give 12.38 points (16 of 75 minus 6 of 67, derived). The 0.1-point gap equals the two half-units of rounding added together, so it is inside the tolerance.
- The Table 2 hospital LOS P value (0.042) is consistent with the stated two-sample t-test under rounding bounds: 0.037 to 0.050 pooled and 0.034 to 0.046 Welch (derived). The t statistic is not printed, so no kernel check was sealed.
- The Table 2 ICU LOS P value (0.030) agrees with a Welch test (0.0296 to 0.0310) but not with a pooled-variance test (0.0319 to 0.0334). The paper does not state which variant was used, so this is not sealed.
- The Table 1 age P value (0.49) does not match the one-sided t-test from the printed summaries. The t statistic is 0.144 on 140 degrees of freedom (derived), which gives a one-sided p of 0.443 with rounding bounds of 0.429 to 0.457, and a two-sided p of 0.886. The t statistic is derived rather than printed, so no kernel check could bind it, and the discrepancy is listed here as unsealed.
- The Table 1 P values for male sex (printed 0.09) and the Other row (printed 0.18) are below the one-sided two-proportion z values recomputed both pooled and unpooled (male 0.0955 and 0.0967; Other 0.189 and 0.186; derived). The paper does not state whether the variance was pooled or whether a continuity correction was applied, so these are not sealed.
- The printed mortality P value (0.018) and risk-difference bound (-0.0271) reproduce from the unpooled two-proportion z-test (derived). The risk-ratio P value (0.026) and upper bound (0.880) also reproduce on the log scale (0.0264; 0.877 rounds to 0.88; derived). The z statistics are not printed, so these are not sealed.
- The LOS one-sided upper bound of -3.08 hours and the ICU bound of -6.30 hours are not reproduced by one stated method. The LOS bounds range from -2.76 to -4.35 hours and the ICU bounds from -5.46 to -6.56 hours, depending on the pooled or Welch standard error and on t or z quantiles (derived).
- The subpopulation results (LOS 16.8 and 9.83 days; mortality 40.0% and 13.6%) cannot be tested, because the subpopulation sizes are in Supplementary Table S2, which was not retrieved.
- The Table 3 AUROC and the sensitivity and specificity intervals are symmetric about their point estimates. No case counts are printed, so no interval can be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Other control cell, the question is which printed value is wrong. The printed count of 3 is consistent with the control column total of 75, because the race rows in that column add to exactly 75 (36, 10, 13, 13 and 3). No whole count out of 75 gives 4.4%: a count of 3 gives 4.0% and a count of 4 gives 5.3% (derived). The printed percentage is reproduced only by a denominator of 68 (3 divided by 68 is 4.41%, derived), and 68 is not printed anywhere in the paper. A denominator of 68 would also require the control race rows to sum to 68, and they sum to 75. The rounding tolerance at one decimal is 0.05 points, so the 0.4-point gap is not a rounding effect.

The reproduced values are the printed counts, the printed group sizes of 75 and 67 and the printed percentages. The derived values are the recomputed percentages, standard errors, z and t statistics, one-sided and two-sided P values, rounding bounds and pooled or Welch variants. No value in this bundle was read from a figure image.

For the LOS reduction, the other printed values point to 2.70 days. The printed 20.6% reduction fits 2.70 of 13.0 (20.8%, or 20.1% to 21.5% with rounding, derived) and not 2.30 of 13.0 (17.7%, derived). With the printed standard errors of 1.23 and 0.912, a 2.70-day difference gives a one-sided p of about 0.04, in line with the printed 0.042, while 2.30 days gives about 0.067 (derived). The headline averages, percentage and P value are therefore consistent with each other, and only the 2.30 entry differs.

The sensitivity of the Table 1 finding to the denominator is shown above. Under the paper's own control n of 75, the cell is 4.0%. The Table 1 finding does not enter the headline outcomes, because the race rows of Table 1 are not used in any outcome analysis. Its effect on the reported LOS and mortality results is therefore nil.

## Falsification Checks & Alternative Explanations

For the Other finding, the following benign explanations were tested. A different denominator was tested first, and only 68 reproduces the printed percentage, which is not a printed group size. A missing-data explanation was tested against the Results sentence stating that no patients were lost to follow-up, and against the race rows, which account for the full control group of 75. A counting error was tested next. No whole count out of 75 gives 4.4%: 3 gives 4.0% and 4 gives 5.3%. The printed count of 3 agrees with the column total, so the discrepancy lies in the printed percentage or in an unprinted denominator. The paper does not explain it.

For the LOS finding, an adjusted difference was considered. The Statistical analysis section names a two-sample t-test and no covariates, so the amount of reduction is the plain difference of the two printed means, as it is in the ICU row.

For the age summary, the sealed check found agreement between the table and the text. The pooled mean and SD are the same to the printed precision. The alternative of a pooled standard deviation computed with population rather than sample variance gives 16.42, which would round to 16.4 and not 16.5; the printed value therefore indicates the sample SD, which is the default in the kernel.

For the P values that were not sealed, the alternatives were tested as far as the paper allows. For the age P value, a pooled and a Welch t-test both give a one-sided p of 0.44, and a two-sided test gives 0.89, so neither the test variant nor the tail choice reproduces the printed 0.49. A non-parametric test would explain a different value, but the paper names a two-sample t-test, so that alternative is not available. For the ICU LOS P value, the match depends on the variance assumption, which the paper does not state. For the male and Other categorical P values, pooled and unpooled variances and a continuity correction are alternatives that the paper does not state. Each of these items is listed above as unsealed.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two printed values: a Table 1 percentage printed as 4.4% for a count of 3 in a group of 75, and the Table 2 hospital LOS reduction printed as 2.30 days against means that differ by 2.70 days. The findings are provisional. They do not determine whether the trial's primary conclusions are sound, and the audit does not assess the design, randomisation, outcome choice or clinical interpretation.

The audit did not retrieve the supplementary tables S1 to S3 or the supplementary file, so the subpopulation sizes, the ICD-10 coding and the severe sepsis definitions were not checked. The figure images were not read, so the error bars in Figures 2 and 3 were not measured. The ClinicalTrials.gov record was cached but not compared outcome by outcome.

No Table 2 P value or confidence bound was sealed, because the test statistics and degrees of freedom are not printed, and the kernel requires a printed or bound statistic. The unsealed items listed above are therefore reported as observations and not as findings. The Table 3 intervals could not be recomputed without case counts.
