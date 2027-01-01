# Audit Report: Artificial intelligence applied to coronary artery calcium scans (AI-CAC) significantly improves cardiovascular events prediction.

- Work ID: `appl-pmc11538462`
- Track: `applied-econ`
- DOI: `10.1038/s41746-024-01308-0`
- PMCID: `PMC11538462`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC11538462, cached from the NCBI efetch endpoint (SHA-256 `0b03e0711b15aa0b206cfdb7d0fbe1a379c276b41b6913b3ae81a98c282562a7`, recorded in `source_snapshot.json`). The paper reports a prospective, population-based cohort study (MESA, Multi-Ethnic Study of Atherosclerosis) with 6,814 recruited participants. The analysed sample is 5,830: 771 participants were excluded for not consenting to commercial use of their data (leaving 6,043), then 125 were excluded for missing CT slices and 88 for missing event or follow-up data. The arithmetic of these exclusions closes exactly (6,814 - 771 - 125 - 88 = 5,830). The publication dates in the XML are received 2024-05-16, accepted 2024-10-22 and published 2024-11-05. A Research Square preprint DOI is linked in the XML; the cross-version comparison was not run on the preprint text, and no newer published version is flagged. The precheck found two tables and three figures in the cached XML, one supplement reference, and no retraction, expression of concern, or external scrutiny notice.

The audit covers Table 1 (baseline characteristics by 15-year cardiovascular event status) and Table 2 (time-dependent AUC and category-free NRI). Supplementary Tables 1 to 7 and Supplementary Figures 1 to 11 were not retrieved, and the figure images were not read.

## Audited Claims & Verbatim Quotes

Table 1 prints three denominators in its header: "Overall ( N = 5830)", "No ( N = 4057)" and "Yes ( N = 1773)". The methods state that the analysis used the 5,830 participants after the exclusions described above, and that "All values are reported as means ± SD except for CAC and plaque characteristics". The audited claim is that each printed overall value in Table 1 is the average of the two printed event-group values, weighted by the printed group sizes. This is the arithmetic a reader can verify without the underlying data.

The abstract prints the same sample as "5830 asymptomatic individuals (52.2% women, age 61.7 ± 10.2 years)". The 52.2% female share agrees exactly with Table 1. The abstract age of 61.7 ± 10.2 years does not agree with the Table 1 overall age of 62.2 ± 10.3 years: the two values describe the same overall mean of the same 5,830 participants, and the gap of 0.5 years is far outside the one-decimal tolerance of 0.10. The Results text prints 62 ± 10 years, which agrees with Table 1. The abstract age is therefore a mismatch between printed values for one quantity (a matched-claim check, sealed).

Text-to-table agreement was also checked. The Results state a mean age of 62 ± 10 years, 52% female, 40% non-Hispanic White, 26% non-Hispanic Black, 22% Hispanic and 12% Chinese, and 1,773 CVD events. Each of these matches the overall column of Table 1 at the precision printed in the text. The Results also state that cases had higher LA, LV, RA and LV mass volumes; the printed event-group columns show higher values in the "Yes" column for those four rows (for example LA 58.8 cc against 67.3 cc). Those directional statements rest on the event-group columns, which were not recomputed from any other source.

Table 2 prints AUC values with 95% confidence intervals for 1-, 5-, 10- and 15-year follow-up. All 56 AUC values printed in Table 2 lie inside their own printed intervals. The Figure 3 legend prints AUC values for all cardiovascular events at the same four times, and these were compared with the All CVD events rows of Table 2. The text statements of C-statistics (0.742, 0.709, 0.751, 0.705, 0.701 and 0.672) and the supplementary incremental AUCs are not printed in any table of the cached source, so they were not matched.

## Deterministic Forensic Verification

The kernel `table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`, was run on every printed row of Table 1 that has a printed overall value and two printed arm values. That is 25 rows in total: 17 failed and 8 passed. Continuous rows carry their printed SDs, which also enter the pooled-SD identity. The kernel's tolerance is two half-units of the printed decimal, as stated in the kernel. Each row was also tested at exact rounding bounds, which is stricter, and the last column of the table shows the range of weighted means that the printed arm values can produce. A check with the row label "Table 1 header" quotes the three printed denominators, which are the basis of each weighting.

Rows run: 25. Rows passed: 8 (Age, Body Surface Area, Diabetes, Current alcohol usage, LDL cholesterol, Total cholesterol, Diastolic blood pressure, Lipid-lowering Rx). Rows failed: 17. Matched claim checks run: 4 (abstract age against Table 1 age, failed; abstract female share against Table 1, passed; Agatston AUC in the Figure 3 legend against Table 2 at 1 and 15 years, both failed). Checks sealed in `proof.json`: 29, with 20 failing checks (17 Table 1 rows, the abstract age and two AUC values) and 9 clean checks.

For the Agatston score and all cardiovascular events, the Figure 3 legend prints 0.701 at 1 year and 0.729 at 15 years. Table 2 prints 0.69 and 0.72. Rounding allows a gap of 0.0055, and the gaps are 0.011 and 0.009. The 5-year and 10-year values (0.709 and 0.712) both round to the 0.71 in Table 2. Two passing rows sit near the threshold: LDL cholesterol (gap 0.0995 against a tolerance of 0.10) and Diabetes (gap 0.085). The LDL row also passes the exact rounding bounds. The four chamber-volume rows fail with a pooled-SD violation as well as the mean violation.

| Row | Printed overall | Arm values (no / yes) | Weighted mean of arms | Gap | Exact rounding range of weighted mean | Kernel result |
|---|---|---|---|---|---|---|
| Age (years) | 62.2 | 60.1 / 67.1 | 62.2288 | 0.0288 | [62.1788, 62.2788] | pass |
| Female sex (%) | 52.2 | 55.7 / 43.8 | 52.0810 | 0.1190 | [52.0310, 52.1310] | FAIL (weighted mean conservation violation) |
| Body Surface Area | 1.90 | 1.89 / 1.93 | 1.9022 | 0.0022 | [1.8972, 1.9072] | pass |
| Non-Hispanic White (%) | 39.7 | 37.7 / 43.8 | 39.5551 | 0.1449 | [39.5051, 39.6051] | FAIL (weighted mean conservation violation) |
| Chinese (%) | 12.1 | 12.2 / 11.0 | 11.8351 | 0.2649 | [11.7851, 11.8851] | FAIL (weighted mean conservation violation) |
| Non-Hispanic Black (%) | 26.1 | 27.2 / 24.5 | 26.3789 | 0.2789 | [26.3289, 26.4289] | FAIL (weighted mean conservation violation) |
| Hispanic (%) | 22.0 | 22.9 / 20.7 | 22.2309 | 0.2309 | [22.1809, 22.2809] | FAIL (weighted mean conservation violation) |
| LA volume (cc) | 102.5 | 58.8 / 67.3 | 61.3850 | 41.1150 | [61.3350, 61.4350] | FAIL (weighted mean conservation violation, pooled sd anova violation) |
| LV volume (cc) | 61.4 | 100.8 / 106.6 | 102.5639 | 41.1639 | [102.5139, 102.6139] | FAIL (weighted mean conservation violation, pooled sd anova violation) |
| RA volume (cc) | 134.3 | 69.4 / 74.4 | 70.9206 | 63.3794 | [70.8706, 70.9706] | FAIL (weighted mean conservation violation, pooled sd anova violation) |
| RV volume (cc) | 77.0 | 133.2 / 136.7 | 134.2644 | 57.2644 | [134.2144, 134.3144] | FAIL (weighted mean conservation violation, pooled sd anova violation) |
| LV mass (g) | 107.8 | 103.2 / 110.9 | 105.5417 | 2.2583 | [105.4917, 105.5917] | FAIL (weighted mean conservation violation) |
| Total heart volume (cc) | 482.3 | 465.4 / 495.9 | 474.6756 | 7.6244 | [474.6256, 474.7256] | FAIL (weighted mean conservation violation) |
| Diabetes (%) | 12.7 | 10.2 / 18.7 | 12.7850 | 0.0850 | [12.7350, 12.8350] | pass |
| Hypertension (%) | 44.7 | 38.5 / 59.5 | 44.8864 | 0.1864 | [44.8364, 44.9364] | FAIL (weighted mean conservation violation) |
| Current smoking (%) | 13.0 | 12.2 / 13.3 | 12.5345 | 0.4655 | [12.4845, 12.5845] | FAIL (weighted mean conservation violation) |
| Current alcohol usage (%) | 68.6 | 69.7 / 65.9 | 68.5444 | 0.0556 | [68.4944, 68.5944] | pass |
| Family history of CHD (%) | 42.7 | 40.5 / 48.5 | 42.9329 | 0.2329 | [42.8829, 42.9829] | FAIL (weighted mean conservation violation) |
| LDL cholesterol (mg/dL) | 117.2 | 117.8 / 115.5 | 117.1005 | 0.0995 | [117.0505, 117.1505] | pass |
| HDL cholesterol (mg/dL) | 51.0 | 51.2 / 50.1 | 50.8655 | 0.1345 | [50.8155, 50.9155] | FAIL (weighted mean conservation violation) |
| Total cholesterol (mg/dL) | 194.2 | 195.0 / 192.5 | 194.2397 | 0.0397 | [194.1897, 194.2897] | pass |
| Systolic blood pressure (mmHg) | 126.5 | 123.7 / 133.4 | 126.6499 | 0.1499 | [126.5999, 126.6999] | FAIL (weighted mean conservation violation) |
| Diastolic blood pressure (mmHg) | 71.9 | 71.4 / 73.0 | 71.8866 | 0.0134 | [71.8366, 71.9366] | pass |
| Blood pressure lowering Rx (%) | 37.0 | 31.8 / 49.7 | 37.2437 | 0.2437 | [37.1937, 37.2937] | FAIL (weighted mean conservation violation) |
| Lipid-lowering Rx (%) | 16.6 | 14.6 / 21.3 | 16.6376 | 0.0376 | [16.5876, 16.6876] | pass |

All mean values are from the printed table; weighted means, gaps, ranges and implied counts are derived by the kernel or by arithmetic on the printed values and the printed group sizes. No value was read from a figure image.

Table 1 also prints p-values for each row. These were not sealed and were not recomputed. The table does not name the test for each row, and the two-sample comparisons for the percentage rows cannot be reproduced without the cell counts, which are not printed. Table 2 prints AUC p-values and NRI p-values. Testing an AUC difference requires the covariance of the two paired AUC estimates, which is not printed, so these p-values were not tested.

Median rows in Table 1 (Agatston score, number of plaques, number of affected vessels, CAC density) report medians with ranges, and the kernel has no median check, so those rows were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For all 17 failing rows, the printed overall value lies outside the range produced by the printed arm values and their group sizes, even at exact rounding bounds. The largest gaps are in the chamber-volume block. The overall LA value (102.5) is within rounding of the weighted mean of the printed LV arm values (102.56, derived), and the overall LV value (61.4) is within rounding of the weighted mean of the printed LA arm values (61.39, derived). The overall RA value (134.3) is within rounding of the weighted mean of the printed RV arm values (134.26, derived). The overall RV value (77.0) matches no arm pair printed in that block; its closest value is the RA weighted mean (70.92, derived). The SDs follow the same pattern: the LA overall SD of 25.4 lies inside the range of 25.30 to 25.41 that the printed LV arm values and their SDs imply (kernel output, derived). This suggests that the overall and arm columns of these rows were not paired as printed. The cached source does not settle which cell is misplaced, so the finding is stated as a mismatch between printed cells.

For the percentage rows, the printed group percentages imply counts that do not reproduce the overall count. For non-Hispanic White, 37.7% of 4,057 and 43.8% of 1,773 imply about 1,529.5 and 776.6 participants, totalling about 2,306.1. The printed overall 39.7% of 5,830 implies about 2,314.5, and the printed overall value would need a total of about 2,311.6 to 2,317.4 after rounding. The gap of about 8 participants is not a rounding effect.

The value that would reproduce each printed overall figure from the printed arms is given in the counterfactual summary of each check. Those values are derived, not printed, and are reported so that a reader can compare them with the printed overall cell.

Sensitivity to the headline finding was assessed. `headline_finding_impact` is recorded as `does_not_affect_headline`, because the headline comparison of AI-CAC with the Agatston score rests on the Table 2 AUC and NRI values and on the Figure 3 results, none of which depend on the Table 1 overall column. The two Agatston AUC mismatches are about 0.01, and AI-CAC has the higher AUC at every time in both places. The chamber-volume direction statements in the Results depend on the event-group columns. Every chamber row prints a higher value in the event column, so a mix-up between rows would not change that direction. The findings are recorded as tier 2 table arithmetic.

## Falsification Checks & Alternative Explanations

Each failing row was re-run under the benign alternatives that the paper does not rule out. Rounding was tested at exact bounds, and no rounding of the printed arm values reproduces any failing overall value. The denominator was tested against the printed group sizes: 4,057 and 1,773 sum to the printed 5,830, and the paper states that 5,830 is the analysed sample after the listed exclusions. The race shares in each event-group column sum to 100.0 (37.7 + 12.2 + 27.2 + 22.9 for the event-free group, and 43.8 + 11.0 + 24.5 + 20.7 for the event group), which indicates that the race variable is complete within each group. No per-variable missing-data count is printed, and the paper does not disclose missing values in Table 1, so the listwise-deletion exception in the rules does not apply.

A denominator that excludes the 771 non-consenting participants was considered and is already applied; the printed overall N of 5,830 is the post-exclusion figure. A pre-exclusion denominator of 6,043 was not tested because the paper prints the 5,830 sample as the analysed sample and gives no group counts for 6,043. Covariate adjustment and survey weighting do not apply, since Table 1 presents raw group means and percentages.

Two further alternatives were considered for the chamber rows. One is that the overall and arm columns were assigned correctly and the values are real. Under that reading the overall values would have to be the arm weighted means, and they are not. The other is that the SDs are pooled on a different basis. The pooled-SD identity was run with the printed SDs, and the chamber rows fail it under the same kernel tolerance.

The kernel's mean-gap tolerance of two half-units was applied as written. Every failing row also fails the stricter exact rounding bounds, so the result does not depend on that tolerance.

The AI-CAC values in the abstract and the Figure 3 legend (0.784, 0.771, 0.789 and 0.816) also differ from Table 2 (0.77, 0.75, 0.76 and 0.76), by 0.014 to 0.056. They are unsealed because the models may differ. A Table 2 footnote lists the AI-CAC predictors, and it has no plaque measures, while the abstract describes AI-CAC as volumetry plus plaque characterization. The Agatston score is a single predictor, so that explanation does not reach the two sealed AUC values. A log transform of it keeps the ranking of participants and so leaves its AUC unchanged. The text statements that the paper does not print as a table value, including the C-statistics quoted in the Results, the 17.7% and 22.7% figures read from Figure 2, the EBCT-versus-MDCT LA volume comparison (57.4 cc against 65.4 cc) and the unadjusted correlations R = 0.20 and 0.10 cited to Supplementary Figures 1 and 2, were not checked, because the cited tables and figures are not in the cached source.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic of Table 1, two Agatston AUC values, and the internal consistency of Table 2 confidence intervals. It does not assess the validity of the AI-CAC method, the segmentation model, the Cox models or the prediction claims, since the underlying MESA data and the supplementary tables were not available. The Table 1 findings are deterministic statements about printed cells, derived from the cached XML. They do not establish which printed cell is wrong, and they do not show that the underlying data are wrong. The PDF of the published article was not compared with the XML, and the figure images were not read. Table 2 p-values and NRI p-values were not tested. The audit does not reach a conclusion on whether the AI-CAC prediction claim holds.

The outcome is a set of mismatches between printed values, not a finding of intent or of any particular cause. Corrections or a published erratum, if any, would need to be checked against the journal record, which was not retrieved.
