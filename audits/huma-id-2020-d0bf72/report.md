# Audit Report: The Effect of Metacognitive Strategies Implementation on Students’ Reading Comprehension Achievement

- Work ID: `huma-id-2020-d0bf72`
- Track: `humanities`
- DOI: `10.29333/iji.2020.13257a`
- Journal: International Journal of Instruction, 13(2), pp. 847–862 (2020)

## Target Work & Canonical Source Anchors

The audited source is the open-access PDF of the article, retrieved from `https://www.e-iji.net/dosyalar/iji_2020_2_57.pdf` (SHA-256 `a34f4308d2d011f0a800f60b8351b972aa71aa4ea6d127f49082b5548c1a54d8`). The PDF has 16 pages. The design is a quasi-experimental comparison of two intact Senior High School classes of 25 students each (experimental class XI IPA 5, control class XI IPS 2), with a reading comprehension test given before and after a two-month instruction period. The audited statistics are the descriptive table (Table 4), the paired-samples t-test table (Table 5), the effect-size statement derived from it, the sub-category table of strategy use (Table 7), and the two percentages in the introduction. No supplement was retrieved, and no registry or retraction record applies to this article. Precheck found no retraction, expression of concern or public scrutiny notice for the DOI.

## Audited Claims & Verbatim Quotes

The central claim is that the experimental class improved from a pretest mean of 61.76 to a posttest mean of 70.24 (printed in Table 4 and the Findings text), a paired difference of −8.48 with t = −4.72, df = 24 and p = 0.000 (Table 5). The control class changed from 60.96 to 62.24, a difference of −1.28 with t = −1.00 and p = 0.327 (Table 5). The text states an eta squared of 0.48 for the experimental class.

The paired-samples rows of Table 5 are quoted as printed: “PretestCon - PosttestCon -1.28 6.40 1.28 -3.92 1.36 -1.00 24 .327 Pair 2 PretestExp - PosttestExp -8.48 8.97 1.79 -12.18 -4.77 -4.72 24 .000”. The introduction states “around 85% (43 out of 50 items) of the questions for junior high and 70% (35 out of 50 items) for senior high”. The Findings text states that the degrees of freedom are 24 (25 − 1).

## Deterministic Forensic Verification

Five kernel checks were sealed. Each check took its numbers from the printed text or tables, and each binding names the printed cell it came from.

Check chk-1 (`nhst`, paired t for the control class): t = −1.00, df = 24, two-tailed p = 0.327 computed, 0.327 printed. Pass.

Check chk-2 (`nhst`, paired t for the experimental class): t = −4.72, df = 24, p printed as 0.000. The computed two-tailed p is 0.000085 from t = −4.72, which rounds to 0.000 at three decimals. Pass.

Check chk-3 (`regression_consistency`, paired difference for the experimental class; kernel verdict REPRODUCED_CLEAN): beta = −8.48, SE = 1.79, t = −4.72, df = 24, CI −12.18 to −4.77, n = 25, 95% level. Derived values: SE = 8.97 / √25 = 1.794 (printed 1.79); t = −8.48 / 1.794 = −4.73 (printed −4.72; −4.72 is reproduced when the unrounded SD is at least 8.974). The t-based CI from the printed SD is −12.18 to −4.78. The printed upper limit −4.77 and the printed lower limit −12.18 are both reproduced only at the edge of their rounding intervals, where the half-width equals 3.705 (the lower limit needs a half-width of at most 3.705, the upper limit at least 3.705). Both limits therefore sit inside the combined half-unit rounding tolerance. The kernel returned REPRODUCED_CLEAN for this check. Because chk-3 and chk-2 re-express the same printed t statistic, chk-3 is not counted as a second substantive check.

Check chk-4 (`claim_consistency`, level of Selective Attention): Table 7 prints the mean 3.60 with the label M. The text lists Selective Attention under "a high overall use" and calls it the highest strategy, at 3.6. The paper's own scale in Table 3 places 3.5 to 4.49 in the high band. Discrepancy.

Related label, not sealed: Table 7 prints Advance Organizer at 3.23 with the label H, while the text lists it among the seven sub-categories with "a medium overall used" and Table 3 places 2.5 to 3.49 in the medium band. The text does not reprint the mean, and the matched check needs an independently printed value on each side, so no kernel check can test this row. The two labels look exchanged between the first and third rows of the table; the other seven labels agree with Table 3.

Check chk-5 (`contingency`, percentage of senior high items): 35 of 50 is 70.0%, printed 70%. Pass.

Derived values that were not sealed as checks: eta squared = t² / (t² + 24). With t = −4.72 this is 0.481, and with t = −4.73 it is 0.483; both round to the printed 0.48. Because this uses the same t statistic as chk-2, it is one statistic and not a separate check. Table 4 sums equal the printed means times 25 for all four columns (1524, 1544, 1556, 1756). Table 7 overall mean 3.28 is reproduced by the item-weighted mean of the nine sub-category means, using the item counts printed in Table 1, which gives 3.277 (unweighted 3.278); both round to 3.28.

Checks sealed in total: 5. Four pass (chk-1, chk-2, chk-3, chk-5) and one records a discrepancy (chk-4).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is two level labels in Table 7. If the H beside Advance Organizer and the M beside Selective Attention were exchanged, all nine labels would match both the Table 3 bands and the sentence below the table. Changing the cut-off instead does not work: Advance Organizer (3.23, H) has a lower mean than Self-Management (3.30, M) and Production Monitoring (3.41, M), so no single threshold produces the printed labels.

For the paired statistics, the sensitivity to the printed SD is the main mechanism. Across the printed SD range of 8.965 to 8.975 for the experimental class, the t statistic runs from −4.73 to −4.72, the t-based lower limit stays at −12.18, and the upper limit runs from −4.78 to −4.77, so the printed upper limit sits at the edge of that range. The control class has a much smaller SD (6.40) and an SE of 1.28, so its t is −1.00 at any rounding of the printed values and its p is 0.327 to three decimals.

A derived comparison between classes, not printed in the paper, was computed from the printed means and SDs as a Welch test on the pre-to-post gain scores. The gain is 8.48 (SD 8.97) for the experimental class and 1.28 (SD 6.40) for the control class, with n = 25 each. This gives t = 3.27 with df ≈ 43.4 and two-tailed p ≈ 0.002. This value is derived here and is not a printed statistic. The paper reports no test of the between-class difference, and the correlation between pre and post scores needed for an exact paired gain-score test is not printed.

## Falsification Checks & Alternative Explanations

For the two Table 7 labels, the alternatives considered were a different banding and rounding of the means. Table 3 is the only banding the paper prints, and it supports the text. The means 3.23 and 3.60 are 0.27 and 0.10 away from the 3.5 threshold, far more than any rounding.

Introduction percentage. The text says "around 85% (43 out of 50 items)". The exact share is 86.0%. This is not sealed because the sentence marks the figure as approximate and prints the exact counts beside it, so a half-unit rounding test does not apply.

For chk-1 to chk-3, the paired t-test is the test named in the paper (Data Analysis Technique, “Paired-sample t-test”), and the Sig. (2-tailed) column is the p reported. The methods text does not state a correction for multiple comparisons, so none was applied. The df of 24 follows from N = 25 per class and is stated in the paper.

Text-level observations that are not kernel checks: the Table 5 p of 0.000 is described as “actually rounded down” and as “less than 0.005”. A three-decimal zero implies p < 0.0005, so the stated bound is looser than the printed value but is not contradicted. Several cross-references (Table 4.5, table 4.7, Table 4.9) do not match the printed table numbers. The two-class design is quasi-experimental with intact classes. The paper states that the classes were homogeneous in English competence and reports pretest means of 60.96 and 61.76, but no test of pretest equivalence is printed.

## Limitations & Scope of Verdict

This verdict covers the statistics printed in the cached PDF: Tables 4, 5 and 7, the eta squared statement, and the two introduction percentages. Raw item-level and person-level scores were not available, so standard deviations, medians and the pretest-posttest correlation cannot be recomputed. Appendix 2, which the text cites for the five reading competencies, is not in the PDF and was not retrieved. The reading comprehension test items and the questionnaire were not retrieved. The verdict does not evaluate the design’s ability to support a causal claim about the instruction, which the paper’s own limitations section discusses. It does not evaluate the Welch comparison between classes, which is derived here and not printed. The two label discrepancies concern the description of strategy use in Table 7 and do not bear on the reading-score comparison. The abstract follows the text version, which agrees with the Table 3 scale.
