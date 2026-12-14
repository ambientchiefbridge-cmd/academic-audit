# Audit Report: A Call for Programmatic Assessment of Undergraduate Students' Conceptual Understanding and Higher-Order Cognitive Skills

- Work ID: `educ-pmc5969447`
- Track: `education-policy`
- DOI: `10.1128/jmbe.v19i1.1368`
- PMCID: `PMC5969447`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

The target is a Perspectives article in the Journal of Microbiology & Biology Education (volume 19, issue 1, 2018). Its canonical source is the PubMed Central JATS XML record listed in `source_snapshot.json` for this bundle. The article is an argument piece. Its only quantitative content is three groups of chi-squared results: one test of independence on a 4 by 3 table of test-question counts (Table 2), and twelve chi-squared tests in the captions of Figures 2 to 4, each with a printed statistic, degrees of freedom, sample size, and p value. Figure 1 carries one F statistic, which is discussed under the falsification checks below.

The Table 2 data come from 1,160 test questions drawn from tests that five faculty submitted across four course levels (100, 200, 300, and 400). The Figure 2 to Figure 4 data come from student responses to misconception statements, with stated sample sizes between 90 and 193 per statement. The article states that the data were collected under University of Northern Colorado IRB approvals (UNC IRB 662380-2 and 643327-2, both exempt).

The bundle metadata lists a published date of 2018-01-01. The JATS XML prints an electronic publication date of 27 April 2017 and a print issue year of 2018. This is a metadata difference, not a statistical claim, and it is not counted.

## Audited Claims & Verbatim Quotes

Every quote below was extracted with `desk.py quote` and its source locator is stored in the matching entry of `proof.json`.

The Table 2 claim reads, in the verified quote: "a chi-squared test of independence. a The results indicated a significant difference ( χ 2 [6, N = 1,160] = 211.968, p = 0.000, two-tailed)". The methods sentence is "we ran a chi-squared test of independence".

The Figure 2 to Figure 4 claims each read "A chi-squared analysis was performed". The twelve printed statistics are:

- Figure 2: Cell death χ 2 (4, 91) = 1.094; p = 0.895. Sexual reproduction χ 2 (4, 92) = 1.429; p = 0.839. Males are bigger χ 2 (4, 100) = 4.304; p = 0.366. Plants get food from soil χ 2 (4, 193) = 4.023; p = 0.403.
- Figure 3: Birds have wings χ 2 (4, 90) = 2.726; p = 0.605. Species adapt χ 2 (4, 90) = 1.212; p = 0.876. Evolution χ 2 (4, 99) = 4.372; p = 0.358. Plants Produce O 2 χ 2 (4, 102) = 1.624; p = 0.804.
- Figure 4: Species χ 2 (4, 90) = 0.586; p = 0.965. Homeostasis χ 2 (4, 97) = 7.731; p = 0.102. Wetlands χ 2 (4, 99) = 1.791; p = 0.774. Genetic changes χ 2 (4, 90) = 15.802; p = 0.003.

Table 2 prints the counts for each course level and cognitive level, the row totals (438, 359, 247, 116), the column totals (784, 168, 208), and a total of 1,160. The printed percent ratios are 89:5:6, 51:27:21, 66:13:21, and 41:14:46 for the four course-level rows, and 66:14:18 for the total row.

All values in this report are one of three kinds. Printed values are copied from the article. Derived values were computed by the verification tooling or by a separate Python calculation from the printed counts and statistics. No value in this report was read off a figure image. The figure images were not inspected.

## Deterministic Forensic Verification

Contingency check (Table 2). The 4 by 3 table of counts was tested with the uncorrected Pearson chi-squared test. Derived results: chi-squared = 211.968 (to three decimals, 211.9679), df = 6, and an analytical p of about 5.4 times 10 to the minus 43. The printed statistic matches the derived one to the third decimal place. The printed p of 0.000 is consistent with a derived p far below 0.0005. The derived row totals (438, 359, 247, 116), column totals (784, 168, 208), and N (1,160) match the printed margins exactly. The smallest expected cell count is 16.8 (derived). The derived Cramér's V (phi-c), computed as the square root of chi-squared divided by N times (min(r, c) minus 1), is 0.3023. The printed value is 0.302.

Twelve nhst checks (Figures 2 to 4). Each printed chi-squared statistic with df = 4 was converted to an analytical p (derived). The table below gives the printed p, the derived p, and the derived p-value range that results from rounding the printed statistic by plus or minus 0.0005.

| Statistic | Printed p | Derived p | Derived p range from statistic rounding |
|---|---|---|---|
| 1.094 | 0.895 | 0.895223 | 0.895144 to 0.895302 |
| 1.429 | 0.839 | 0.839139 | 0.839052 to 0.839227 |
| 4.304 | 0.366 | 0.366424 | 0.366362 to 0.366487 |
| 4.023 | 0.403 | 0.402902 | 0.402835 to 0.402969 |
| 2.726 | 0.605 | 0.604673 | 0.604585 to 0.604760 |
| 1.212 | 0.876 | 0.876119 | 0.876036 to 0.876202 |
| 4.372 | 0.358 | 0.357996 | 0.357934 to 0.358057 |
| 1.624 | 0.804 | 0.804472 | 0.804382 to 0.804562 |
| 0.586 | 0.965 | 0.964607 | 0.964552 to 0.964661 |
| 7.731 | 0.102 | 0.101944 | 0.101924 to 0.101964 |
| 1.791 | 0.774 | 0.774129 | 0.774037 to 0.774220 |
| 15.802 | 0.003 | 0.003297 | 0.003296 to 0.003297 |

In every row the derived p falls inside the interval implied by rounding the printed p to three decimals. The largest distance from a printed p is 0.000472 (statistic 1.624), which is inside the half-unit bound of 0.0005. All twelve decisions at alpha = 0.05 agree with the printed significance statements, and the Genetic changes result (p = 0.003) is the only one below 0.05.

Figure 1 F test (not counted). The printed statistic F(4, 352) = 0.961 with p = 0.429 gives a derived p of 0.428938. This is consistent with the printed value. It is left out of the checks list because the article does not name the test family in its methods, so no methods quote supports the check.

Printed percentages from Table 2 (derived). The percent ratios were recomputed from the printed counts. The 100-level row gives 88.81, 5.25, and 5.94, which round to 89:5:6. The 200-level row gives 51.25, 27.30, and 21.45, which round to 51:27:21. The 300-level row gives 66.40, 12.55, and 21.05, which round to 66:13:21. The 400-level row gives 40.52, 13.79, and 45.69, which round to 41:14:46. The row percentages sum to 100 at the 100 and 300 levels and to 99 and 101 at the 200 and 400 levels. Those sums are rounding effects and are not treated as discrepancies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed counts to the recomputed statistic and the one uncounted discrepancy.

Sensitivity of the Table 2 statistic (derived). Changing any single printed cell by one count moves the chi-squared statistic by between -2.31 and +2.32. The p-value for the Table 2 statistic therefore stays many orders of magnitude below 0.001 under any such change, so the printed significance statement is not sensitive to single-cell miscounts.

Counterfactual for the total row (derived). The printed total-row percentage for the 100-level cognitive category is 66. The counts give 784 divided by 1,160, or 67.586 percent. The rounding interval for a printed 66 is 65.5 to 66.5, and the derived value lies 1.086 points above the upper edge. The derived total row, rounded, is 68:14:18, which sums to 100. The printed 66 is therefore the only value in the row that the counts do not reproduce.

Under the audit's rules for discrepancies, a single printed cell that the other cells in its row contradict is recorded as a discrepancy and is not counted as a finding. This is the case here, so the total-row value is written only in this report.

Rounding bounds for the Figure 2 to Figure 4 statistics (derived). Rounding each printed chi-squared statistic by plus or minus 0.0005 moves the derived p by no more than about 0.0001 in any row. These ranges appear in the table above.

## Falsification Checks & Alternative Explanations

The methods sentence for Table 2 says the test was applied to "the ratio of lower-order, application-level, and higher-order test questions per course level". The per-figure methods sentence is "A chi-squared analysis was performed and no relationship was found". The recomputed statistics agree with the printed p-values under those stated tests. No alternative denominator or exclusion was needed to reproduce any printed statistic.

One alternative that the paper does not address is clustering. The 1,160 test questions come from 36 tests submitted by five faculty (8, 18, 7, and 3 tests at the four course levels). The chi-squared test treats each question as an independent unit. A test that accounted for the nesting of questions within tests would give a different p-value. The per-test counts are not printed, so this alternative cannot be recomputed here. It is noted as a limit on the inference, not as a discrepancy in the printed numbers.

A second alternative concerns the coding of questions into the lower-order, application, and higher-order categories. The article states the coding followed the Blooming Biology Tool and that two authors rated all questions together. The coding itself cannot be recomputed from the paper, so the printed counts are taken as given.

The total-row percentage discrepancy has no alternative denominator in the paper that reproduces 66. The unweighted mean of the four course-level percentages for lower-order questions is 61.8 (derived), which does not match 66 either. The discrepancy is therefore recorded without a proposed explanation.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers the thirteen counted checks: one contingency check on Table 2 and twelve chi-squared nhst checks on the Figure 2 to Figure 4 captions. The verdict does not extend to the article's qualitative claims about misconceptions, higher-order cognitive skills, or the recommendations for departments, none of which are numerically testable from the text.

The article's supplemental Appendix 1 is a model guide for department evaluation, and the bundle cache lists one supplement file. That file was not analyzed as data. The figure images were not inspected, and no value was read from them. The test questions and student responses behind the counts are not available, so the coding of questions and the per-statement responses could not be re-tallied.

Two discrepancies were seen and not counted. The first is the Table 2 total-row percentage 66, which the counts reproduce as 67.6 and round to 68 (see the counterfactual section). The second is the metadata publication-date difference noted above. Neither changes a significance decision.

The chi-squared statistics in Figures 2 to 4 and Table 2 reproduce from their printed inputs under the stated tests. This report does not assert that the study design, sampling, or coding was correct, and it does not assess the adequacy of the statistical approach beyond the clustering note above.
