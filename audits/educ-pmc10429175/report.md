# Audit Report: Linking sedentary behavior and mental distress in higher education: a cross-sectional study

- Work ID: `educ-pmc10429175`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1205837`
- PMCID: `PMC10429175`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc10429175` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10429175&retmode=xml` (SHA-256: `50ed531e1a5118a0d5fa9d60f4773bb6a0697ed56ea2019a222b347cef87d28a`)

The target is a cross-sectional survey of 257 health-science students at the University of Zaragoza (Nursing, Physiotherapy and Occupational Therapy). Sedentary behavior was measured with the SBQ questionnaire and anxiety and depression with the abbreviated Goldberg scale (GADS). The source is the JATS XML full text. It contains five tables and no figures. Table 1 reports the sample characteristics, Tables 2 and 3 report sedentary-time means and standard deviations for subgroups by gender and by GADS risk status, Table 4 reports regression output and Table 5 reliability coefficients. The text reports the subgroup comparisons in the Results.

Every value in this report is labeled as printed (copied from the source), derived (computed by the audit from printed values), or read from a figure (none were used, since the source has no figures). The audit recomputed the Table 2 and Table 3 overall-column means and standard deviations from the printed subgroup means, sizes and standard deviations, and it recomputed the Table 1 percentages from the printed counts.

## Audited Claims & Verbatim Quotes

Table 1 prints the place-of-residence pair "Urban 240 (93.7%)" and "Rural 17 (6.3%)" for a total of 257. The Results repeat the urban figure as "93.7% lived in an urban area." The audit recomputed 240 divided by 257 as 93.39 percent and 17 divided by 257 as 6.61 percent. This pair is recorded as an uncounted discrepancy and is not one of the checks.

Table 2 reports, for the overall column with n = 255, a total mentally-active sedentary time of "3.74 (26.20)" and a total mentally-passive sedentary time of "4.37 (30.34)". Table 3 reports, for the overall column with n = 253, "3.77 (26.30)", "4.34 (16.10)" and "5.27(25.18)" for the rows of mentally-active weekend time, total mentally-active time and total mentally-passive time, with the weekday mentally-passive row printed as "42.25 (5.23)". Each of these overall-column cells is the claimed quantity of the corresponding check.

The subgroup cells for the same rows are the inputs to the arithmetic check. For Table 2 they are the male and female cells within the at-risk and not-at-risk groups, with sizes 19, 46, 36 and 154. For Table 3 the sizes are 20, 68, 35 and 130. In both tables the subgroup sizes sum exactly to the printed overall size (255 and 253), and the Table 1 "Absent" categories (2 for anxiety and 4 for depression) account for the difference from 257.

## Deterministic Forensic Verification

The audit ran seven checks. All seven use the subgroup weighted-mean and pooled-SD kernel on the four printed subgroups of each row. For each row the kernel computes the sample-size-weighted mean of the subgroups, compares it with the printed overall mean under a rounding tolerance of 0.01 (two decimals), and computes the feasible pooled SD interval from the within-plus-between variance identity, then compares it with the printed overall SD.

Table 2, weekday mentally-passive time: the implied weighted mean is 42.319 against a printed overall 40.02 (difference -2.299). The feasible pooled SD interval is 7.036 to 7.047 against a printed 5.25.

Table 2, total mentally-active time: the implied mean is 3.853 against a printed 3.74 (difference -0.113), and the feasible pooled SD interval is 1.776 to 1.787 against a printed 26.20.

Table 2, total mentally-passive time: the implied mean is 3.749 against a printed 4.37 (difference +0.621), and the feasible pooled SD interval is 3.359 to 3.372 against a printed 30.34.

Table 3, weekday mentally-passive time: the implied mean is 42.662 against a printed 42.25 (difference -0.412), and the feasible pooled SD interval is 6.381 to 6.392 against a printed 5.23.

Table 3, weekend mentally-active time: the implied mean is 5.695 against a printed 3.77 (difference -1.925), and the feasible pooled SD interval is 4.726 to 4.737 against a printed 26.30.

Table 3, total mentally-active time: the implied mean is 3.884 against a printed 4.34 (difference +0.456), and the feasible pooled SD interval is 1.776 to 1.787 against a printed 16.10.

Table 3, total mentally-passive time: the implied mean is 3.775 against a printed 5.27 (difference +1.495), and the feasible pooled SD interval is 26.307 to 26.313 against a printed 25.18.

The same computation was applied to the eleven rows that were not flagged, as a control on the subgroup sizes. In each of them the weighted mean of the printed subgroups lies within about 0.01 of the printed overall mean and the pooled SD lies within about 0.012 of the printed SD (for example, Table 2 weekday sitting time gives 51.373 and 24.905 against printed 51.37 and 24.90, and Table 3 total sedentary time gives 10.782 and 4.810 against printed 10.78 and 4.81; all derived). Several of these controls match by truncation rather than rounding at the second decimal, which is well inside the deviations in the flagged rows. Because the same header sizes (19, 46, 36 and 154 in Table 2; 20, 68, 35 and 130 in Table 3) reproduce the overall column in the control rows, the flagged deviations cannot be attributed to different subgroup sizes. For four flagged rows the printed overall SD (26.20, 30.34, 26.30 and 16.10) also exceeds any pooled SD the printed subgroup means and SDs can produce under any split of the sample, so those rows are impossible even without the header sizes.

The other thirteen Table 1 percentages (gender, country, degree, anxiety and depression categories) were recomputed by script from their printed counts over 257, and each falls inside its one-decimal rounding interval. They were not entered as kernel checks.

The remaining 11 rows, 6 in Table 2 and 5 in Table 3 (sitting time on weekdays and weekends, total sedentary time, and the mentally-active and mentally-passive weekend rows that were not flagged), did not trigger the kernel, so their printed overall means and SDs reproduce within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that produces a mismatch of this kind is a printed overall-column cell that is not the weighted combination of the four printed subgroup cells beside it. The kernel does not identify which cell is wrong, and the audit does not assume one. For each flagged row, the counterfactual summary gives the value the printed subgroups imply, so a reader can compare the printed overall cell with the implied value directly.

The sensitivity analysis asked whether the mismatches depend on the choice of SD convention or on the rounding tolerance. The kernel uses sample SDs (n minus 1) and a two-decimal tolerance of 0.01 on means and 0.01 on SDs. For the SD mismatches, the gap between the printed overall SD and the feasible interval is far larger than either convention can produce: for example 26.20 against 1.78 for Table 2 total mentally-active time. Under the population-SD convention (n in place of n minus 1) the feasible interval for Table 2 total mentally-active time becomes 1.786 to 1.797, which still excludes the printed 26.20, so that convention does not account for the SD mismatch.

For the mean-only gaps the tolerance matters more. The Table 2 total mentally-active gap of 0.113 and the Table 3 total mentally-active gap of 0.456 are above the 0.01 kernel tolerance, but the Table 2 gap is under 0.2 point, so the audit does not count its mean alone. Its SD mismatch is the basis for that row. Several other row gaps are larger than 0.2, so the mean component is counted there.

The residence pair is not counted. The printed 93.7 and 6.3 sum to 100.0 and differ from the derived 93.39 and 6.61 by 0.265 point each. At 256, 240 divided by 256 is 93.75 and 17 divided by 256 is 6.64, and at 270, 240 divided by 270 is 88.89, so neither tested denominator reproduces both printed values. A single transposed or mistyped value in the pair would produce this pattern, and the paper gives no other count that would separate that reading from a computation error, so it is treated as a single-cell discrepancy.

## Falsification Checks & Alternative Explanations

Several discrepancies were recorded and not counted, because each falls inside a benign reading or below the threshold. The Results state that "74.7%" of students were not at risk of anxiety and "65.8%" were not at risk of depression. Table 1 prints 190 (73.9%) and 165 (64.2%) for the not-at-risk categories. The text values equal 192 of 257 (74.71 percent) and 169 of 257 (65.76 percent), which add the "Absent" category to the not-at-risk count. This plausible inclusion reading accounts for both values, so the audit did not count it.

The Results text gives the men's total sedentary time as "8.7 (3.28)", while Table 2 prints 7.8 with the same SD. This is a single-cell difference between text and table, so it is recorded but not counted. The Results also report p below 0.001 for the weekday sitting-time comparison, where Tables 2 and 3 print 0.005 and 0.008. The decision at the 0.05 level is unchanged, so this is not counted. The weekday mentally-passive overall mean in Table 2 also differs by 0.13 point from the mean of its male and female risk cells (38.60 derived), which is under the 0.2 threshold.

The Table 2 and Table 3 rows labeled as hours per day contain mentally-passive values between 30 and 45 for weekday time. This is a units-label question that the audit cannot resolve from the source, so it is recorded only. The Discussion states that "65%" of students spend more than 9.75 hours in sedentary behavior, which cannot be recomputed because only means are printed. The text R-squared and p values for the Table 4 regression rows match the printed Table 4 entries, but the F-to-p pairs were not recomputed, because residual degrees of freedom are not printed.

The alternative explanation for the subgroup mismatches is a transcription error in the overall column for those rows. That explanation is consistent with the pattern, which is confined to the overall column, but the audit cannot distinguish it from a computation error or from a different analysis sample, because the per-student data are not published. The audit did not assume any of these.

## Limitations & Scope of Verdict

The overall verdict rests on the seven flagged rows in Tables 2 and 3 only. The arithmetic is deterministic, but the audit could not check the source data, the analysis code, or any correction issued after publication. The verdict is about the printed numbers only and does not evaluate the study design, the questionnaires, or the conclusions drawn in the Discussion.

The subgroup findings depend on the assumption that the four subgroups are complete and disjoint. The subgroup sizes sum to the printed totals, and the eleven control rows reproduce with them, which supports that assumption. The Mann-Whitney comparisons in the tables were not recomputed. The Table 4 F and p values were not recomputed because residual degrees of freedom are not printed. The Table 1 residence pair is an uncounted discrepancy.

No figure values were used. Reliability coefficients in Table 5 and the SBQ alpha range cited in the Methods were not recomputed. The audit did not access the supplementary file that the cache lists, and no per-student data were available.
