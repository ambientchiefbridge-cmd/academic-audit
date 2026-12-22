# Audit Report: The Effect of Length of Exposure to CALL Technology on Young Iranian EFL Learners' Grammar Gain

- Work ID: `educ-ej1076722`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: English Language Teaching

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1076722` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1076722.pdf` (SHA-256: `a36f5c565a770328b0cb5625231a2ec888fcab7d05a509a4b16cc390ce09be3c`)

The target is a 2013 article by Sadeghi and Dousti in English Language Teaching (Vol. 6, No. 2), listed as ERIC record EJ1076722. The PDF has 13 pages, and the results appear on PDF pages 6 to 9. The study is a quasi-experimental comparison of three intact classes of young Iranian learners of English. The classes were randomly assigned to a control group, which used book-based teaching with paper activities, and two experimental groups, which used computer software (MultiRom) for 12 sessions. The Methods describe the two experimental groups as differing in length of exposure. The outcome is a 14-point grammar achievement test given immediately after teaching and again two weeks later.

The design counts differ across the paper. The pre-test table (Table 1) lists 49 participants (17, 16 and 16). The text says that four low scorers were excluded as outliers, and the post-test tables list 15 participants per group (45 in total, with error degrees of freedom of 42). The Methods text says the control group had 16 participants. This count is discussed under the deterministic section. No supplement was cited, and no raw data were available, so every check uses printed values only.

## Audited Claims & Verbatim Quotes

Five groups of printed claims were audited: the pre-test equivalence test (Table 3, F(2, 46) = .29, p = .74); the immediate post-test ANOVA (Table 6, F(2, 42) = 10.36); the delayed post-test ANOVA (Table 11, F(2, 42) = 9.95); the group descriptives (Tables 1, 4 and 9); and the Tukey comparisons (Tables 7 and 12).

Verbatim sources used for the sealed checks: the pre-test table row (page 6) reads "first class 17 60.82 7.88 1.91 second class 16 62.00 5.31 1.32 third class 16 62.44 5.16 1.29 Total 49 61.73 6.19 .88". The immediate post-test statistic (page 8) reads "F (2, 42) = 10.36, p = .0." and the delayed post-test statistic (page 9) reads "F (2, 42) = 9.95, p = .0." The Methods sentence on group sizes (page 6) reads "with 16 participants in the control group and 15 participants in each of the experimental ones."

## Deterministic Forensic Verification

Four kernel rows were run. Three were sealed as REPRODUCED_CLEAN, and one returned MINOR_NHST_DRIFT and was not sealed.

Row 1 (sealed) is the pre-test conservation check on Table 1 with raw class means and SDs. The implied weighted mean is 61.734 against the printed 61.73. The pooled SD implied by the within and between sums of squares lies between 6.1847 and 6.1952, which contains the printed 6.19. The check is substantive because the means are unadjusted.

Row 2 (sealed) is the immediate post-test F test. The F value 10.36 with 2 and 42 degrees of freedom gives a recomputed p of 0.00022, which rounds to the printed .00 at two decimals.

Row 3 (sealed) is the delayed post-test F test. The F value 9.95 with 2 and 42 degrees of freedom gives a recomputed p of 0.00029, which also rounds to the printed .00.

Row 4 (not sealed) is the pre-test F test, F(2, 46) = .29 with printed p = .74. The recomputed p is .7496. Over the rounding interval of F (.285 to .295), the p lies between .7459 and .7533. The printed .74 is outside this interval. Both values are non-significant, so the decision is unchanged. The kernel reports MINOR_NHST_DRIFT for this row, and it is described here.

Derived values computed by hand and not sealed. For Table 1, the mean-based between-group sum of squares is 23.31 (range 23.00 to 23.62), against the printed 23.14, and the SD-based within sum of squares is 1815.8 (range 1813.0 to 1818.7), against the printed 1818.40. The F ratio 11.57 divided by 39.53 gives .2927, which rounds to the printed .29. The Table 1 standard errors match SD divided by the square root of n, except that 5.31 divided by 4 gives 1.3275, which rounds to 1.33 rather than the printed 1.32.

For Table 4 (immediate post-test), the weighted mean of the three group means is 11.087, which rounds to the printed 11.09, and the pooled SD is 1.701, which rounds to the printed 1.70. The SD-based within sum of squares is 85.11 (range 84.52 to 85.70) against the printed 85.46, and the mean-based between sum of squares is 42.23 (range 41.82 to 42.64) against the printed 42.17. The standard error for the second experimental group is 1.58 divided by the square root of 15, which equals 0.408 and rounds to .41, against the printed .40. The Table 4 total row could not be anchored with the quote tool, so it is not part of a sealed check.

For Table 9 (delayed post-test), the standard errors (.398, .320 and .408) round to the printed .40, .32 and .41. The mean-based between-group sum of squares is 43.07 (range 42.66 to 43.48), against the printed 42.97. The SD-based within-group sum of squares is 89.68 (range 89.07 to 90.29), while the printed within-group sum of squares in Table 11 is 90.66, which lies above that range. This gap is explained if the paper cut decimals off instead of rounding them, a pattern seen elsewhere in its tables (90.66 / 42 = 2.1586 is printed as 2.15, and the recomputed pre-test p of .7496 is printed as .74). If the three SDs were cut to two decimals, the within-group sum lies between 89.68 and 90.90, which contains 90.66. Whole-number test scores also fit: score totals of 141, 148 and 175 with squared-score totals of 1,359, 1,482 and 2,077 give the printed means, SDs of 1.549, 1.246 and 1.589, sums of squares of 42.98 and 90.67, and F = 9.95. These reconstructed totals are derived, not printed. The F value implied by the SD-based sums is 10.09 (range 9.92 to 10.25), which contains the printed 9.95. The kernel has no mode that rebuilds ANOVA sums of squares from group SDs when a table has no printed total row, so this row is described here and no check is sealed for it.

For Table 6 (immediate post-test), the sums of squares add to 127.63 against the printed 127.64, and the mean squares 21.085 and 2.035 round to the printed 21.08 and 2.03. The Levene statistics in Tables 2, 5 and 10 (.99, 1.58 and 1.11) imply p values of .379, .218 and .339 at (2, 46) and (2, 42) degrees of freedom. The printed values are .37, .21 and .33. Each difference is about 0.01, and the assumption-met decision is unchanged.

For the Tukey tables, the mean differences from the printed group means are -1.87 (printed -1.86), -2.20 (printed -2.20) and -0.33 (printed -.33) for the immediate post-test, and -0.47, -2.27 and -1.80 for the delayed post-test (printed -.46, -2.26 and -1.80). These agree within rounding of the printed means. The Tukey p values themselves were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the design and the printed F tests from Tables 3, 6 and 11. The immediate and delayed F tests each have 2 and 42 degrees of freedom, and the test statistics are consistent with the printed p values at two decimals.

Sensitivity to rounding: the pre-test p value ranges from .7459 to .7533 across the rounding of F, so the printed .74 is not reproduced under the full rounding range. The immediate post-test p remains below .001 across the rounding range of F (10.355 to 10.365), and the delayed post-test p remains below .001 across the range of 9.945 to 9.955.

Counterfactual on the sample size: if the control group had 16 participants as the Methods text states, the within-groups degrees of freedom would be 43, not 42, and the total would be 46 rather than 45. The printed degrees of freedom (42 and 44) match 15 participants per group, so the printed tables and the Methods text disagree on this count. The table values are the ones checked here.

Sources for each value: the group means, SDs, sums of squares, F statistics and degrees of freedom are printed in Tables 1, 3, 4, 6, 9 and 11. The p values, Levene p values, standard errors, and sums of squares recomputed from SDs are derived by hand or by the kernel. No figure values were read off images; Figure 1 is a box plot whose values were not extracted.

## Falsification Checks & Alternative Explanations

The paper's main claim is that the CALL groups scored higher than the control group on the immediate and delayed grammar post-tests. The F tests support a difference among the three group means at both times. Which pairs differ is a separate question, answered by the Tukey tables, whose mean differences agree with the printed means but whose p values were not recomputed here. The text's statement that exposure length has no immediate effect and a delayed effect therefore rests on unrecomputed Tukey p values.

Alternative explanations are not tested by these numbers. The groups received different materials, and the control group received paper activities that were described as similar in content. Teacher, time on task and novelty effects are not separated by the printed statistics.

Discrepancies recorded in the deterministic section and listed here for review. First, the Methods text gives 16 control participants, while Tables 4 and 9 and the error degrees of freedom imply 15. Second, the printed within-group sum of squares for the delayed test (90.66) lies above the range implied by the printed group SDs (89.07 to 90.29), although it lies inside the range obtained if the SDs were truncated, and the F value derived from the sums remains within rounding of the printed 9.95. Third, the pre-test p value (.74 printed, .7496 recomputed) differs from the recomputed value but does not change the decision. Fourth, the Levene p values and the Table 4 and Table 1 standard errors differ from recomputed values by about 0.01 or less.

Timing of the outlier exclusion: the pre-test ANOVA in Table 3 uses 49 participants, while the text describes four low scorers excluded after examining the box plot. The text does not state whether the pre-test table was computed before or after that exclusion. The degrees of freedom (46) match the 49-participant analysis.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the three sealed checks: the raw pre-test conservation check on Table 1, and the immediate and delayed F tests in Tables 6 and 11. The Table 3 pre-test p value, the Levene assumption tests, the Tukey p values, the Table 4 total row and the Table 9 within-group sums of squares are not covered by a sealed check. Their recomputed values are reported above.

All checks use printed values at two or three decimals, and no raw participant scores were available. The verdict therefore reflects internal numerical consistency of the printed tables and does not evaluate the instruments, the randomization, the teaching procedures, or whether the design supports the causal interpretation of the software effect. The Methods and table counts conflict on the size of the control group, and this audit cannot determine which count is correct from the printed record. The two post-test p values are printed only as .00, so matching them is a weak test; the F values themselves were also recomputed from the printed sums of squares (10.36 and 9.95).

Counts: four kernel rows were run. Three were sealed and one (the pre-test p value) was not sealed because its recomputed value does not change the decision. Derived values were computed by hand and are not sealed checks.
