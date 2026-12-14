# Audit Report: Examination of University Students' Level of Satisfaction and Readiness for E-Courses and the Relationship between Them

- Work ID: `educ-ej1095972`
- Track: `education-policy`
- DOI: printed in the PDF header as 10.13187/ejced.2016.15.7 (not present in the bundle metadata)
- Journal: European Journal of Contemporary Education, 2016, Vol. 15, Is. 1, pp. 7-23

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF at `https://files.eric.ed.gov/fulltext/EJ1095972.pdf` (`pdf_educ-ej1095972`, SHA-256 `f6bbbd0438507ce8699b08143e4d6d606d58fd7f6155953e4a15add38cc22c5b`), 17 pages. The paper is a cross-sectional survey of 352 students at Kocaeli University who completed at least one online course in 2014-15. Two instruments were used: the E-Course Satisfaction Scale (35 five-point items, five subscales) and the Online Learning Readiness Scale (18 items, five subscales). Analyses were run in SPSS 20.0 and include descriptive statistics, independent-sample t-tests, one-way ANOVA, and simple and multiple regression.

Labels follow the source. A value is printed when it appears in the PDF text or tables. A value is derived when the audit computed it from printed inputs. Two derived maxima were used for satisfaction rates. Each subscale maximum is 5 points times its item count, and the item counts (8, 4, 8, 6 and 9 for the satisfaction subscales) were inferred from the printed minimum and maximum totals and from the 35-item total. No value was read off a figure.

## Audited Claims & Verbatim Quotes

The Results state the group-level satisfaction findings: "Overall the students' satisfaction was determined to be at moderate level (67%)" (printed, Table 3 text). Table 8 states the materials-count pattern: "When the number of materials and satisfaction rate are examined ( Table 8), it is understood that provided the number of materials was 7 and over, student satisfaction was at a high level." The gender result is stated as "(t(350)=0.867, p>.05)" and the ANOVA as "(F(2,349)=.631, p=.533)". The t-test in Table 7 for the virtual classroom is printed as "(t(349)=2.01, p<.05)" in the text, while Table 7 itself prints t = 2.563 for that row. The text's 2.01 is the value Table 7 prints for the forum row (t = 2.01, p = 0.045), so the text appears to have attached the forum statistic to the virtual classroom. The counted check uses the Table 7 row. Each of these claims was tested against the printed tables.

## Deterministic Forensic Verification

Four substantive checks were run. Each reproduced at printed precision.

1. Subgroup conservation, Table 8 (11 materials-count groups, N summing to 352). The weighted mean of the printed group means is 116.85, which rounds to the printed total 116.8. The pooled SD, using within-group and between-group sums of squares, is 25.22, which rounds to the printed 25.2.
2. Subgroup conservation, Table 4 (9 faculty groups, N summing to 352). The weighted mean is 116.84 (printed 116.8) and the pooled SD is 25.20 (printed 25.2).
3. One-way ANOVA, Table 6. Between-groups mean square 803.902/2 = 401.951 and within-groups mean square 222401.178/349 = 637.253 (printed 637.253). F = 0.6308, which rounds to the printed 0.631. The F(2,349) p-value is 0.5327, which rounds to the printed 0.533.
4. t-test, Table 7, virtual classroom row. Printed t = 2.563 with df 349 gives two-sided p = 0.0108, which rounds to the printed 0.011. The pooled-variance t recomputed from the printed means, SDs and group sizes is 2.561, inside rounding tolerance. The Welch t for the same row is 2.534, so the printed statistic corresponds to the pooled-variance test.

Additional derived consistency observations, not counted as checks: the subscale means in Table 3 sum to the printed total 116.8, and the Table 3 and Table 8 satisfaction-rate columns reproduce from mean divided by maximum (for example 109.7/175 = 62.7, printed 63). The regression t-values in Table 10 for materials, environment, attitude, content and total agree with their printed R values under the simple-regression identity, to within 0.02 in t.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding sensitivity was checked by sampling 200,000 draws within the printed rounding intervals of each Table 8 group mean (plus or minus 0.05) and SD (plus or minus 0.05). The weighted mean then ranges from 116.81 to 116.89 and the pooled SD from 25.18 to 25.26. The sampled ranges are not exhaustive bounds, but both printed values (116.8 and 25.2) fall inside the overlapping region. For the Table 7 virtual-classroom t-test, rounding of the two means to two decimals and the SDs to three decimals gives a pooled t between 2.557 and 2.565, and a p-value between 0.0107 and 0.0110, which rounds to the printed 0.011.

No printed value was found to require a different input to reproduce. The discrepancies below are of a different kind: they involve text or label mismatches rather than a missing input to the reported statistic.

## Falsification Checks & Alternative Explanations

The reproductions were run against the pooled-variance assumption, and the printed statistics matched that assumption rather than Welch's. A Welch test would not match the printed t of 2.563 at the printed p. The alternative that the table totals were computed from a different sample was tested through the subgroup sums: each table's group sizes sum to 352 and reproduce the printed total mean and SD, so no undisclosed exclusion is implied for those tables.

The following discrepancies were seen but not counted under the bundle rules, because each is a text or label mismatch, a single-cell issue, or a change that does not alter the printed significance decision:

- Gender means. The text gives female 115.8 and male 115.81, but Table 5 prints male 118.09. The Table 5 means reproduce the printed t magnitude of 0.867 (pooled, df 350) and give p = 0.3865, which sits on the rounding boundary of the printed .387, so the table is internally consistent and the text value appears to be the outlier. The printed t is positive while the female mean is lower, which is a sign convention issue only.
- Degrees of freedom in Table 7. Printed df is 349 for every row. Eleven of the twelve rows have group sizes summing to 352, which implies df 350. The exception is the virtual-classroom row used in chk-4, whose group sizes (209 and 142) sum to 351, so df 349 is correct for the counted row. The p-value does not change at three decimals for the other rows.
- Student-instructor interaction regression, Table 10. The printed R is 0.417 and R-squared 0.174, repeated in the text. The printed F of 86.75 and t of 9.314 imply R near 0.446 under the simple-regression identity, and the other five rows agree with their printed R values. The significance decision is unchanged.
- Multiple regression df, Table 11 and text. The text labels the model F(1, 350), but five predictors are listed, which implies F(5, 346). The printed F of 32.99 is consistent with the five-predictor model. The p-value is unchanged.
- Eigenvalue and variance columns, Table 1. The cumulative 67.61 percent reproduces as the sum of five eigenvalues divided by 35 items (23.663/35). The per-factor percentages do not: factor 1 eigenvalue 17.104 divided by 35 is 48.9 percent, against a printed 17.657 percent.
- Internet usage. The text says 61.1 percent had a good or very good command of internet use. Table 2 prints 48.9 and 26.7 for those categories, which sum to 75.6 percent.
- Faculty label. The text assigns 9.4 percent to the physical education school. Table 2 prints 9.4 for the Faculty of Education and 6.5 for the school, and 23/352 is 6.5 percent.
- Internet-usage counts. The 15-hour-plus row (137) and other rows sum to 351, not 352. The 11-hour-to-15-hour row (75) reproduces as 21.3 percent against a printed 21.4, which is within 0.2 point and was not counted.
- Total readiness SD. Table 9 prints a total SD of 1.5 against subscale SDs of 2.8 to 4.6. This is a plausibility concern only. It would require strongly negative inter-subscale correlations, which the paper does not report, so it is not treated as arithmetically impossible.

## Limitations & Scope of Verdict

The verdict covers four recomputed statistics from printed tables and text: two pooled subgroup means and SDs, one ANOVA F-test, and one t-test. The paper's item-level data are not published, so the scale reliabilities, item-total correlations, factor loadings, and the other alpha values could not be checked. The Table 1 eigenvalue discrepancy could not be resolved from the printed values, so it is reported without a verdict. The subsidiary t-tests in Table 7 were checked only for the virtual-classroom row in the counted check; the other rows were recomputed as derived consistency observations and reproduce within rounding. The Table 4 and Table 8 satisfaction rates rely on derived maxima, as stated above.

This report makes no claim about the validity of the instruments, the sampling frame, or the interpretation of the satisfaction levels. The verdict is REPRODUCED_CLEAN on four substantive checks. It does not establish that every printed value is error-free, and the discrepancies listed above remain open for the authors or readers to resolve.
