# Audit Report: A Course-Embedded Comparison of Instructor-Generated Videos of Either an Instructor Alone or an Instructor and a Student

- Work ID: `educ-pmc5998313`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-12-0288`
- PMCID: `PMC5998313`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The audited article reports a course-embedded comparison of two kinds of instructor-generated video, one showing an instructor alone and one showing an instructor with a student tutee. The article compares student survey responses (usefulness and enjoyment, Table 7), preclass value ratings (Table 2), and weekly quiz scores (Table 8). The student survey and quiz analyses use N = 217. The analysis is within-subject, and the article reports three Wilcoxon signed-rank tests in the text.

The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and hashed as recorded in `source_snapshot.json` (SHA-256 `5563318d04c1b053d16cfb922ac754b3d5a2456ad10115d116edbdea74c1db99`). The article has eight tables and four figures. This audit used the eight tables only. The four figures were not read, so no value in this report was read off a figure image. Every number below is either printed in a table, derived by the arithmetic described in each check, or derived from the rounding half-units of printed values.

## Audited Claims & Verbatim Quotes

The article states that the instructor-generated videos were valued more highly than other preclass reading. Table 2 footnote text reads that students rated instructor-generated videos "significantly higher than other reading (M = 2.73, SD = 1.28, Z = -8.73, p < 0.001" and "textbook reading (M = 2.26, SD = 1.32, Z = -9.84, p < 0.001". Table 7 reports that instructor-only videos were rated higher on perceived usefulness and enjoyment, with Z = -2.61 and Z = -3.69. Table 8 reports the quiz-score result: "There was no significant difference in students’ quiz scores after they watched instructor-only videos and instructor-tutee videos." The Table 8 footnote also reports a significant difference in the lower-achieving group (Z = -2.75, p = 0.008) and no significant difference in the higher-achieving group.

The methods text states that the assumption of normality was violated for paired t tests, so the authors ran three Wilcoxon signed-rank tests, and that missing data were treated with five imputations whose results were pooled. These two statements are used as the methods quotes for the checks below.

## Deterministic Forensic Verification

Six checks were recorded in `proof.json`, all with a REPRODUCED_CLEAN verdict. Two are subgroup arithmetic checks on Table 8, and four are Z-to-p recomputations (one from Table 7 and three from Table 2).

Check 1 and check 2 apply the subgroup weighted-mean conservation mode to the two rows of Table 8. For the instructor-only row, the subgroup cells are 110 at mean 8.32 and 107 at mean 7.58, and the printed overall mean is 7.95. The subgroup-implied weighted mean is 7.9551 at the point values. Each subgroup mean carries a half-unit of 0.005, so the weighted mean lies between 7.9501 and 7.9601. The printed value 7.95 has a rounding interval of 7.945 to 7.955, and the two intervals overlap between 7.9501 and 7.955. For the instructor-tutee row, the subgroup cells are 110 at mean 8.41 and 107 at mean 7.34, and the printed overall mean is 7.89. The point weighted mean is 7.8824, with a half-unit range of 7.8774 to 7.8874. The overlap with the printed interval of 7.885 to 7.895 is 7.885 to 7.8874, so this row is consistent only at the upper edge of the rounding range.

Check 2 also applies the pooled-SD identity to the instructor-tutee row. The subgroup SDs are 0.65 and 0.99. The pooled SD implied by the cells is 0.9908 at the point values and spans 0.9840 to 0.9976 under half-unit rounding. The printed overall SD is 1.00. That value lies 0.0024 above the top of the derived range, which is below twice the half-unit of 0.005 (0.01), so it is not counted as a discrepancy.

Checks 3 through 6 recompute two-sided p values from Z using the normal approximation. For Table 7 enjoyment (Z = -3.69, df 216 = N 217 minus one), the recomputed p is 0.00022, which agrees with the printed 0.000 at three decimals. For the three Table 2 comparisons (Z = -8.73, -9.84, and -3.88), the recomputed p values are below 1e-7, below 1e-7, and 0.00010, each consistent with the printed p < 0.001. Tailedness is not printed. A two-sided test was assumed, and a one-sided test would give smaller p values with the same decisions.

### Discrepancies not counted

Several discrepancies were seen and deliberately left out of the checks. The Table 8 instructor-only overall SD of 1.04 cannot be reproduced from its two subgroup cells. The derived pooled-SD range is 0.9488 to 0.9617, and 1.04 lies 0.0783 above its upper edge. This is one cell contradicted by the other cells in its row, so under the audit rule it is reported here and not counted as a finding. The article also discloses multiple imputation, which is not explored further here because the imputed datasets are not printed.

Several printed p values differ from the recomputed two-sided p values, but none changes its significance decision. Table 7 usefulness (Z = -2.61) prints 0.013 against a recomputed 0.00905. Table 8 overall (Z = -1.26) prints 0.214 against 0.2077, the higher-achieving group (Z = -0.97) prints 0.348 against 0.3320, and the lower-achieving group (Z = -2.75) prints 0.008 against 0.00596. The footnotes state that the Holm-Bonferroni adjustment was applied on the alpha level, which does not explain these printed values, so they are recorded only.

The Cohen's d values in the Table 2 footnote cannot be reproduced from the printed means and SDs under the pooled-SD convention. That convention gives 1.02, 1.41, and 0.36 against printed values of 0.76, 1.00, and 0.30. The article does not state its standardization, and the within-subject form would require a printed SD of differences, so these values are not counted.

The percentages in Tables 3 to 6 were recomputed against their stated denominators (207, 124, and 42). Examples include 99/207 = 47.8 percent and 62/207 = 30.0 percent, and the printed values reproduce at one decimal. These were not counted as checks because they are count-level reconciliations and do not test a statistic.

No whole-row duplication was found in Tables 2 through 8.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two Table 8 rows as subgroup cells feeding the derived weighted-mean and pooled-SD identities, which are compared against the printed overall row. The instructor-only row matches on the mean and does not match on the SD. The instructor-tutee row matches on both, at the edge of its rounding range.

For the instructor-only overall SD of 1.04 to be reproduced with the subgroup means held at their printed values and the between-group sum of squares at 29.70 (derived), the within-group sum of squares would need to be about 203.9. The subgroup cells give 167.40 (derived from the printed SDs with n minus one degrees of freedom). The gap is about 36.5 sum-of-squares units, far larger than the half-unit allowance, which contributes about 2 units to the within-group sum. Under the audit rule, a row flags only when the derived and printed values differ by more than twice the half-unit. For an SD printed to two decimals that threshold is 0.01, and the instructor-only gap of 0.0783 exceeds it.

The overall-SD cell would reproduce if the printed value were near 0.96, the top of the derived range, or if the subgroup SDs were different from those printed. Neither can be determined from this table alone.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for the instructor-only SD is the multiple-imputation procedure the article discloses. Pooled means are linear across imputed datasets, so the weighted-mean identity is preserved and check 1 was run without suppression. The pooled-SD identity is not linear. If the printed SD combines within-imputation and between-imputation variance, or averages SDs across imputations, the printed value could differ from the single-dataset identity. The article does not print the imputed datasets or the imputation variance, so this explanation can neither be confirmed nor ruled out.

A second alternative is that the overall row uses a different estimand or sample than the subgroup rows. The printed N sums match (110 plus 107 equals 217, and Table 7 also reports 217), which argues against a different sample, but it does not rule out a different estimand.

For the Z-to-p checks, the alternatives are one-sided testing and a different continuity convention. Neither would change a printed decision. Holm-Bonferroni adjustment is stated on the alpha level, so the printed p values are assumed to be unadjusted.

## Limitations & Scope of Verdict

The verdict covers only the six recorded checks and the eight tables. The four figures were not read. The precheck found one supplement file, which was not examined. The citation-integrity lookup returned an HTTP 429 error during precheck, so no reference check was performed. The cached source contains only the article XML, so the raw student data and the imputed datasets were not available to this audit. The Z statistics themselves cannot be verified, only the p values implied by them. The Table 8 SD discrepancy and the printed p-value drifts are recorded as uncounted discrepancies, and this verdict does not treat them as findings.
