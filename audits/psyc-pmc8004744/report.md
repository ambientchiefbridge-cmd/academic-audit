# Audit Report: Health Literacy, Digital Health Literacy, and COVID-19 Pandemic Attitudes and Behaviors in U.S. College Students: Implications for Interventions.

- Work ID: `psyc-pmc8004744`
- Track: `psych-behavior`
- DOI: `10.3390/ijerph18063301`
- PMCID: `PMC8004744`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

The target is a 2021 cross-sectional online survey of U.S. college students published in the International Journal of Environmental Research and Public Health. The canonical source is the PMC JATS XML record listed above, with the SHA-256 digest shown. The authors report 256 responses collected in July 2020 through a managed research panel. The printed material consists of three tables and one figure. Table 1 gives sample characteristics, Table 2 gives pandemic perception and behavior counts by health literacy (HL) and COVID-19 digital health literacy (DHL) level, and Table 3 gives multivariable odds ratios (OR) with 95% confidence intervals (CI). The figure, which shows social media sources by HL, was not used, and no value in this report was read from a figure image. The editorial metadata in the cache gives received 2021-02-19, accepted 2021-03-19 and published 2021-03-23, a turnaround of 28 days. Precheck found no supplement files, no trial registration numbers, no retracted references and no prior scrutiny notices.

Source notation used below: a value marked printed appears in the JATS tables or text; a value marked derived was computed from printed values in this audit; no value was read from a figure image.

## Audited Claims & Verbatim Quotes

The text states that "Students with low HL were twice as likely to perceive an overreaction than those with adequate HL (p = 0.008)." The printed counts in Table 2 give 41 of 130 low-HL respondents (31.5%, derived) and 32 of 126 adequate-HL respondents (25.4%, derived) choosing overreaction. The ratio of these proportions is 1.24 (derived), and the odds ratio is 1.35 (derived). The p = 0.008 printed in that row belongs to the three-category chi-square test (chi-square 9.55, 2 degrees of freedom), which reproduces. The word "twice" is therefore not supported by the printed counts. No kernel mode in this repository compares a verbal ratio with a table, so this statement is reported here and was not sealed as a check.

The text also states that "Thirty-one percent of those with adequate HL followed all compliance guidelines compared to 17% of those with low HL (p = 0.008)." The printed counts give 39 of 126 (31.0%, derived) and 22 of 130 (16.9%, derived). The chi-square of 6.94 with p = 0.008 reproduces, and it is sealed as one check.

The text reports that those very likely to vaccinate had higher DHL (3.07 vs. 2.92; p = 0.02). The means 3.07 and 2.92 are printed in Table 2 and match the text. The p = 0.02 corresponds to the F-test printed as 5.39. That F-test cannot be recomputed here because the digital-literacy subgroup sizes are not printed; only the total of 246 is given.

The text says "124 (48%) of respondents were somewhat or very likely to receive a COVID-19 vaccine." The numbers match Table 2, but the label does not: the printed row for 124 (48%) is labelled "Very Likely", and the "Somewhat/Not Likely" row is 132 (52%). The population-level sentence "Seventy-three (29%) students felt that the public overreacted, 60 (23%) felt that the public underreacted, and 123 (48%) felt that there was a fair reaction" reproduces: 73, 60 and 123 sum to 256 and the derived percentages round to 29, 23 and 48.

## Deterministic Forensic Verification

Rows run and sealed: nine. The nine checks are contingency tests on the Low and Adequate HL counts of Table 2. Each uses the uncorrected Pearson chi-square, the printed group totals (130 and 126) and the printed response-column totals. The recomputed chi-square statistics and p-values are:

- Pandemic perception: chi-square 9.55 (printed 9.55), p 0.0085 derived, printed 0.008. Reproduces.
- Vaccination likeliness: 0.55 (printed 0.55), p 0.458 derived, printed 0.46. Reproduces.
- Hand washing: 9.76 (printed 9.76), p 0.0018 derived, printed 0.002. Reproduces.
- Social distancing: 2.60 (printed 2.60), p 0.107 derived, printed 0.11. Reproduces.
- Mask-wearing: 12.12 (printed 12.12), p 0.0005 derived, printed less than 0.001. Reproduces.
- Staying at home: 2.59 (printed 2.59), p 0.107 derived, printed 0.11. Reproduces.
- Full compliance: 6.94 (printed 6.94), p 0.0084 derived, printed 0.008. Reproduces.
- Chance of getting COVID-19: 1.51 (printed 1.51), p 0.220 derived, printed 0.22. Reproduces.
- COVID-19 would impact life: 0.38 (printed 0.38), p 0.829 derived, printed 0.83. Reproduces.

The Yates-corrected versions do not reproduce printed values; for hand washing the corrected statistic is 8.99 (derived). The printed statistics therefore correspond to the uncorrected test named in the methods.

Counts: each Table 2 block's Low and Adequate counts sum to 130 and 126 (derived), and each response partition sums to the printed total (for example 73 + 123 + 60 = 256). Table 1 partitions (gender, ethnicity and race, political affiliation, COVID-19 information search, and health literacy) each sum to 256, and every printed percentage reproduces to the printed integer. These partitions were not sealed as separate checks.

Percentages: 60 printed percentages in Table 2 were recomputed. Fifty-nine reproduce to the printed integer. One does not: the adequate-HL "No" cell for hand washing is printed as 41%, while 51/126 gives 40.48% (derived). This misses the rounding boundary by about 0.02 percentage points and is recorded here only.

Table 3: 62 printed odds ratios with their 95% confidence intervals were screened with the repository's log-midpoint kernel (decimals 2, Wald-type symmetry on the log scale). Sixty pass with no anomaly. Two do not, and both are discussed in the discrepancy list below.

Rows not run: the digital-literacy F-tests (subgroup sizes not printed), the Table 3 regression estimates (no model data are available for refitting), and the figure.

Discrepancies not counted:

1. Table 3, low-HL row, compliance column: the printed OR is 0.046, with a CI of 0.23 to 0.92. The point estimate lies outside its own interval. The log-scale midpoint of the interval is 0.460 (derived), and the value 0.46 would be consistent with the interval and the printed star. This is a single-cell typo that the other cells of the same row contradict, so it is not counted.
2. Table 3, social network size, underreaction column: the printed OR is 1.04 with a CI of 0.37 to 1.50. The log-scale midpoint of the interval is 0.745 (derived). Under symmetric Wald intervals this is impossible (kernel anomaly, asymmetry z = 0.93). The paper does not name its interval method. The row passes when asymmetric intervals, such as profile-likelihood intervals, are assumed. Because that benign alternative is not ruled out by the paper, the row is recorded here and not counted.
3. Table 3 footnote states that all "other gender" responses were dropped from analyses (N = 8). The Other Gender row nonetheless contains estimates in the last two columns (OR 5.09, CI 0.73 to 35.38; OR 6.11, CI 0.67 to 55.45). Both intervals are internally consistent with their estimates. This is a footnote-to-table inconsistency and is not counted.
4. The "twice as likely" sentence described under Audited Claims.
5. The hand-washing percentage described under Deterministic Forensic Verification.

Totals: nine rows run as checks, nine sealed, none released, none failed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counterfactual is asserted. The diagram shows the verification path used for each check: printed Low and Adequate counts from Table 2 feed an uncorrected Pearson chi-square, which is compared with the printed statistic and p-value. For hand washing the recomputed chi-square is 9.7564 (derived) against the printed 9.76.

For the single percentage discrepancy, the counts in the row reproduce the printed group total of 126 and the printed "No" column total of 129 exactly. The printed percentage is therefore the only value out of line in that cell, and no alternative count is implied.

For the Table 3 low-HL compliance cell, the value that would reproduce the printed interval is the log-scale midpoint of 0.460 (derived from the printed bounds 0.23 and 0.92). For the social network size cell, the printed interval implies an odds ratio of 0.745 (derived) under symmetric intervals; the printed 1.04 is consistent only with asymmetric intervals.

No "would be flagged" sensitivity threshold is asserted in this report.

## Falsification Checks & Alternative Explanations

Alternative test versions. The Yates continuity correction was tested for each of the nine rows with a printed chi-square and does not reproduce the printed statistics; the uncorrected Pearson statistic does. Denominators: the HL-group totals (130 and 126) sum to the printed total of 256, so the alternative denominator of 246 (the DHL total) does not apply to the HL-based rows. No alternative denominator reproduces the "twice" ratio in the text, which remains 1.24 by proportion and 1.35 by odds.

Interval method: the social network size row passes only under asymmetric intervals. The paper names no interval method, so this alternative is not ruled out and the row is not counted. The low-HL compliance cell is not explained by any interval method, since a point estimate must lie inside its own confidence interval; the dropped-digit reading (0.46) is the only reading that the interval and the other cells support.

Duplicated rows: no two rows of Table 2 contain identical count tuples, and no whole-row duplication was found, so no cloned-value finding is raised.

Footnote conflicts: the other-gender footnote conflicts with the printed estimates. Both explanations (the footnote was not updated, or the estimates were produced by a different model) are compatible with the printed text, and the report does not choose between them.

Rounding: the printed percentages in Table 2 carry the footnote "Rounding may result in percentage totals differing from 100%", which the authors state. The printed totals of 100% are not used as a test.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the nine chi-square statistics in Table 2, each recomputed from printed counts, together with the internal arithmetic of the Table 1 and Table 2 counts. It does not cover the digital-literacy F-tests, the Table 3 regression estimates (which were tested only for interval arithmetic and not refit, because no data are available), or the figure. No supplement was available, and the cached source is the published JATS record only.

The verdict does not endorse the "twice as likely" sentence, the "somewhat or very likely" label, the social network size interval, the other-gender footnote conflict, or the low-HL compliance cell. These are reported above as discrepancies. Every value in this report is either printed in the source or derived by the audit from printed values; the derived values are marked. The survey relies on self-reported data, which the authors acknowledge as a limitation.
