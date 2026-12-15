# Audit Report: The Effect of Situated Learning on Students Vocational English Learning

- Work ID: `educ-ej1159747`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Universal Journal of Educational Research

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF `pdf_educ-ej1159747` (`oa_pdf`) at `https://files.eric.ed.gov/fulltext/EJ1159747.pdf` (SHA-256 `dd3c5a32f680ef4f95b2d8f054e1d2f65e2f13be2ca4e69a87ffd23edf824a05`). The PDF runs 8 pages and reports a mixed-method study of 116 second-grade students in an accounting information systems department, split into two course sections of 58 students each. The quantitative part uses a 32-item achievement test given as a pre-test and post-test. Within-group comparisons use paired t-tests, and the between-group post-test comparison uses an independent t-test. Seven students were interviewed, and that qualitative part is outside this audit.

Three tables carry the statistics checked here. Table 2 reports the control group pre-test to post-test change, Table 4 reports the same change for the experimental group, and Table 5 compares the two post-test means. The paper states that the two groups were equivalent at baseline (p > .05), and Tables 1 and 3 print the pre-test means and standard deviations. Every value named below is either printed in the paper, derived by arithmetic from printed values, or read from the PDF text layer. No figure image was used.

## Audited Claims & Verbatim Quotes

The paper makes three quantitative claims. First, the control group improved from pre-test to post-test, reported as t (58) = -4.43 in the text and as t = -4.43 with df 57 in Table 2. Second, the experimental group improved, reported as t (58) = -5.37 in the text and as t = -5.37 with df 57 in Table 4. Third, the two groups did not differ at post-test, reported as t = 1.44 with df 114 and p .15 in Table 5.

The verbatim table rows used as source locators (page 5) are: "Exp. Gr. 32.02 13.82 1.44 114 .15 Cont. Gr. 28.29 14.04 *p>.05" (Table 5), "-8.30 14.25 1.87 -4.43 57 *p<.000" (Table 2), and "-11.76 16.66 -5.37 57 *p<.000" (Table 4). The methods statement on page 4 reads: "Therefore, a \"Paired samples t -test\" was used in order to compare the achievement pre-test and post -test mean scores within the", and the independent test is described as "an \"Independent samples t -test\" was used for the compa rison of achi evement pre -test and post -test results between the". The text layer splits some words, which is why the quotes contain spaces inside words.

## Deterministic Forensic Verification

Rows run: 5 (3 `nhst`, 2 `regression_consistency`). Rows sealed: 5. Rows released: 0. The `nhst` rows recompute a two-tailed p from the printed t and degrees of freedom and compare it with the printed p. The `regression_consistency` rows rebuild each paired t from its printed mean difference and standard error and compare it with the printed t.

| Row | Source | Inputs | Printed | Recomputed | Verdict |
|---|---|---|---|---|---|
| chk-1 | Table 5, post-test between groups | t 1.44, df 114 | p .15 | p 0.1526 | REPRODUCED_CLEAN |
| chk-2 | Table 2, control pre to post | t -4.43, df 57 | p<.000 (footnote), p<.05 (text) | p 4.33e-05 | REPRODUCED_CLEAN |
| chk-3 | Table 4, experimental pre to post | t -5.37, df 57 | p<.000 (footnote), p<.05 (text) | p 1.51e-06 | REPRODUCED_CLEAN |
| chk-4 | Table 2, control pre to post | M diff 8.30, SE 1.87 (both printed) | t 4.43 | t 4.439 (bounds 4.424 to 4.453) | REPRODUCED_CLEAN |
| chk-5 | Table 4, experimental pre to post | M diff 11.76, SE 2.1876 (derived from SD 16.66 and n 58) | t 5.37 | t 5.376 (bounds 5.372 to 5.380) | REPRODUCED_CLEAN |

Chk-2 and chk-3 use the printed p<.000 footnote as the bound p < .001, which is the strictest printed reading. The text's p<.05 is a weaker statement and is also consistent. Because those two rows only test an inequality, they carry little weight on their own. Chk-4 and chk-5 test the same two paired comparisons at the step from summary statistics to t, which is the substantive part. Chk-2 with chk-4, and chk-3 with chk-5, each concern one statistic, so the verdict rests on three independent statistics: the Table 5 between-group test (chk-1, an exact p) and the two paired t values (chk-4 and chk-5). The SE in chk-5 is derived, not printed, because Table 4 has no SE column.

The following values are derived by arithmetic from printed summaries. The Table 2 and Table 4 items are now also sealed as chk-4 and chk-5; the Table 5 and baseline items were not sealed as separate checks. Derived values are marked as such.

- Table 2 mean difference: 28.29 minus 19.99 gives 8.30, which matches the printed value. Derived standard error: 14.25 divided by the square root of 58 gives 1.871, which matches the printed 1.87. Derived t is 4.436. Propagating the half-unit rounding of the means and SD gives |t| between 4.4316 and 4.4401, which overlaps the printed-4.43 interval [4.425, 4.435).
- Table 4 mean difference: 32.02 minus 20.26 gives 11.76, which matches the printed value. Derived standard error from the SD of differences (16.66): 2.1876. Derived t is 5.3758. Rounding bounds give |t| between 5.3719 and 5.3797, which overlaps the printed-5.37 interval [5.365, 5.375).
- Table 5 difference: 32.02 minus 28.29 gives 3.73. The standard error is 2.5868 under both the pooled and Welch forms, because the two groups have equal n. Derived t is 1.4419 under both forms, which matches the printed 1.44. Rounding bounds give t between 1.4375 and 1.4463, and the corresponding two-tailed p between 0.1508 and 0.1533, which sits inside the printed .15 interval.
- Baseline (pre-test) comparison: means 20.26 and 19.99, SDs 8.76 and 6.49, n 58 each. Derived t is 0.19 and derived p is 0.85. This agrees with the printed statement p > .05. It has no printed t, so it was not counted.

Rows near a threshold: chk-1 sits comfortably inside its printed interval (recomputed p differs from .15 by 0.0026, and a row would flag only beyond 0.01). The t bounds for chk-1 reproduce the printed 1.44 only at the upper side of the rounding interval. Chk-2 and chk-3 reproduce their printed t only at the lower side of their rounding intervals, so those rows are close to the edge of consistency. For both, a row would flag only if |t| fell below about 3.34 at df 57, far from the printed values.

## Counterfactual Mechanism & Sensitivity Analysis

The paper gives no mechanism beyond the three t-tests, so this section records how sensitive the results are to the choices a reader could make.

Degrees of freedom: the text reports t (58) for both paired tests, while the tables report df 57. For a paired design with 58 pairs, df 57 is the correct value. Under df 58 the recomputed p for t = 4.43 is 4.24e-05, compared with 4.33e-05 under df 57. Neither choice changes the verdict.

Variance form: the independent test was recomputed under both the pooled and the Welch form. The two give the same t (1.4419) because the group sizes are equal, so the equal-variance assumption does not affect the Table 5 result.

Rounding: the printed values were perturbed across their half-unit rounding bounds. Each printed t lies inside the range reachable from the printed inputs, and no combination of rounding bounds moves any printed value out of its interval.

## Falsification Checks & Alternative Explanations

These items were seen but not counted as findings.

1. The text reports the paired tests as t (58), while Tables 2 and 4 report df 57. This is a degrees-of-freedom labelling difference. The recomputed p-values are the same to two significant figures under either df.
2. The experimental post-test SD is printed as 13.81 in Table 3 and in the text, and as 13.82 in Table 5. The two values sit on adjacent sides of a rounding boundary (13.815), so this is a last-digit difference and was not counted.
3. The control pre-test mean of 19.99 with n = 58 is not reachable as a mean of integer-valued scores. The nearest reachable means are 19.9828 and 20.0. The score scale is not stated, and the test has 32 items. Under half-point granularity, or under a 0 to 100 scale with 3.125 points per item, 19.99 is reachable. The mismatch therefore disappears under plausible scales and was not counted. The other printed means (20.26, 28.29, 32.02) are reachable as integer-sum means at n = 58.
4. The text states the between-group result as p > .05, while Table 5 prints .15. These statements agree.

Alternative explanations for the consistency found here: the printed p-values for the paired tests are inequalities, so the checks confirm consistency with a bound and not an exact magnitude. The checks confirm arithmetic consistency of printed summaries only. They do not address whether the groups were comparable, whether the instruction caused the difference, or whether the test instrument measured the intended construct.

## Limitations & Scope of Verdict

The verdict rests on three printed t-tests: each p is recomputed from its printed t and df, and the two paired t values are also rebuilt from their printed mean differences and standard deviations or standard errors. The verdict says that these printed statistics are internally consistent at their printed precision. It does not assess the research design, the randomisation of sections, the content validity of the achievement test, the interview data, or the causal interpretation the authors draw. Raw achievement scores are not published, so the group means and standard deviations could not be recomputed from item-level data. Values in this report come from the PDF text layer, where the layout of Tables 2, 4 and 5 is interleaved. Column assignments were confirmed from the column headers and from the in-text means and standard deviations on pages 4 and 5. No figure image was read.

![Mechanism of the three t-test recomputations](diagrams/mechanism.svg)
