# Audit Report: Hard input, soft management and student engagement: How institutional actions promote innovation ability and academic performance among top innovative talent

- Work ID: `educ-pmc12316290`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0328842`
- PMCID: `PMC12316290`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC12316290 (`pmc_pmc12316290`, `jats_xml`), listed in the bundle source snapshot. The article is a cross-sectional survey of 1,500 graduating doctoral students in China. It reports 7 tables and 2 figures. This audit used only the tables and the Methods and Results text. No figure image was read or used in any computation. The 1,500 respondents are described as drawn from 238 universities, split into 695 observations from world-class universities, 356 from universities featuring world-class disciplines, and 449 from other universities.

Two supplementary files are listed in the cache manifest. They were not opened, so nothing in this report depends on them.

## Audited Claims & Verbatim Quotes

The audit tested six claims that can be recomputed from printed numbers:

1. Table 2 reports a one-way ANOVA for gender on the excellent-dissertation indicator (F = 0.315, df 1 and 1498, p = 0.574). The text describes this as "no significant inter-group differences in gender."
2. Table 3 reports ANOVA results across disciplines for creativity (F = 1.125, df 6 and 1493, p = 0.345) and for the excellent-dissertation indicator (F = 0.388, df 6 and 1493, p = 0.887).
3. Table 1 reports 1006 male and 494 female participants, with percentages 67.1 and 32.9. The text states the total as 1,500 valid samples.
4. The text reports 205 excellent dissertations, 13.67% of 1,500. Table 4 gives excellence rates of 16.12%, 14.04% and 9.58% for the three university types.
5. Table 5 gives an overall Williams Creativity mean of 4.98, with 5.10 for excellent-dissertation authors and 4.96 for the rest.

The verbatim anchors are stored in the proof file: the Table 2 and Table 3 F rows, the Table 1 gender sentence, the Table 4 university-type sentence, and the Table 5 overall row.

## Deterministic Forensic Verification

Six substantive checks were run and all six reproduce at printed precision.

- chk-1 (nhst, F): F = 0.315 with df 1 and 1498 gives p = 0.57471. The printed p = 0.574 lies within the rounding interval.
- chk-2 (nhst, F): F = 1.125 with df 6 and 1493 gives p = 0.34519. The printed p = 0.345 matches.
- chk-3 (nhst, F): F = 0.388 with df 6 and 1493 gives p = 0.88706. The printed p = 0.887 matches.
- chk-4 (denominator conservation, Table 1 gender): 1006 + 494 = 1500, which equals the printed total with zero declared missing. Both printed percentages reproduce (67.1 and 32.9).
- chk-5 (denominator conservation, Table 4 university type): the excellent counts recovered from the printed rates and the Table 1 denominators are 112 (of 695, 16.12%), 50 (of 356, 14.04%) and 43 (of 449, 9.58%). They sum to 205, the printed total.
- chk-6 (subgroup weighted mean, Table 5): (205 x 5.10 + 1295 x 4.96) / 1500 = 4.9791, which rounds to the printed 4.98.

Labels: printed values are the Table 1 counts and percentages, the Table 2 and Table 3 sums of squares, df, F and p values, the Table 4 rates, the Table 5 means, and the text figures 1,500, 205 and 13.67%. Derived values are the F-test p values, the recovered counts 141 (men, 141/1006 = 14.02%), 64 (women, 64/494 = 12.96%), and 112, 50 and 43, the weighted mean, and the sums of squares discussed below. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Table 2 excellence row can be rebuilt from the individual indicator. If the excellent-dissertation indicator is coded 0 or 1 across 1,500 students with 205 ones, the total sum of squares is 1500 x (205/1500) x (1 - 205/1500) = 176.983, which matches the printed total of 176.983. The between-gender sum of squares computed from the recovered male and female counts is 0.03726, which matches the printed 0.037. Dividing by the within-group mean square gives F = 0.3154.

Rounding bounds for each F test were computed by moving F across its printed rounding interval. For Table 2, F in [0.3145, 0.3155) gives p in [0.57441, 0.57502], which contains the printed 0.574. For Table 3 creativity, F in [1.1245, 1.1255) gives p in [0.34490, 0.34548], which contains 0.345. For Table 3 excellence, F in [0.3875, 0.3885) gives p in [0.88674, 0.88738], which contains 0.887.

For the Table 5 weighted mean, moving each subgroup mean by its half-unit rounding bound (plus or minus 0.005) gives a total in [4.9741, 4.9841]. The printed 4.98 lies in the rounding interval [4.975, 4.985), and the central computed value 4.9791 lies inside it.

The discrepancies below were not counted. For the humanities and social-science group, the text gives 14.02%. Under the Table 1 partition (literature 80, history 30, philosophy 41, law 87, economics 216, management 128, art 12; total 594), no integer count reproduces 14.02%. The nearest values are 83/594 = 13.97% and 84/594 = 14.14%. Under the text's four-discipline science and engineering group (231 + 385 + 45 + 140 = 801), 13.36% is reproduced exactly by 107/801. The Table 4 column header names only engineering, agriculture and medicine, a set of 570, under which 13.36% does not reproduce (76/570 = 13.33%, 77/570 = 13.51%). The literature column in Table 4 repeats the male value pair (85.98, 14.02) exactly, although the rest of each row differs, so this is not a whole-row duplication. Table 4 has eight column headers but seven values per row.

## Falsification Checks & Alternative Explanations

The ANOVA checks could fail if the tests used different degrees of freedom or a different model. The printed df (1498, 1493, and the 1499 total) are consistent with n = 1500, and the F values reproduce from the printed sums of squares, so no alternative df was needed.

The Table 4 discrepancy depends on which discipline groups were used. The 13.36% figure matches only the four-discipline set described in the text, which is not the set named in the table header. Because the mismatch disappears under another plausible denominator that the table does not disclose, it was reported and not counted.

The text says "men accounted for 14.02% of the total." The figure equals 141/1006, the rate within men. The share of all 205 excellent dissertations that were male would be 141/205 = 68.8%. This wording was noted and not counted.

Table 7 reports a multivariate logistic model and a linear model with standardized coefficients and parenthetical values. Those parenthetical values are not stated to be standard errors, and no confidence interval or t value is printed. Under the contract, beta and standard-error pairs alone cannot test significance, so no Table 7 coefficient was used as a check. Two observations were noted and not counted. The logistic coefficient for scholarships, 0.577 (0.094), has no significance marker, yet 0.577/0.094 = 6.14. The logistic coefficient for interdisciplinary courses, -0.596 (0.087), has no marker, and the text says none of the five soft-management indicators is significant for excellence. Both observations depend on the parenthetical values being standard errors. The R-squared of 0.389 and the F of 20.1 are consistent with 46 parameters including the intercept (F = 20.11 with df 46 and 1453), but the model specification is not stated.

The text says the gender ratio is "5.1 percentage points lower" than the China Education Statistical Yearbook 2020 value. The paper's own 2015 to 2020 series ends at 41.87%, a gap of 8.97 points from 32.9%. The yearbook value itself is not printed, so this was not counted.

## Limitations & Scope of Verdict

The verdict covers six recomputable statistics: three F tests, two denominator conservation checks, and one weighted mean. It does not assess the causal claims, the regression results in Table 7, or the structural model described in the Methods. The raw survey data were not available, so counts were recovered only from printed percentages and printed denominators. The recovered counts were checked for uniqueness at the printed precision. The Table 6 indicator table contains no numeric values. Figures were not read. Missingness is not disclosed for the Williams Creativity scale, so the weighted-mean check assumes all 1,500 respondents contributed a score. The verdict is REPRODUCED_CLEAN for the six checks listed, and the discrepancies above are reported for the reader and were not counted as findings.
