# Audit Report: Association between prenatal ambient particulate matter and childhood asthma is modified by community safety and child sex.

- Work ID: `nutr-pmc12518613`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-025-19639-7`
- PMCID: `PMC12518613`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12518613, pinned by SHA-256 (`10469c7391eaa543887588f85599615336d068682c53fa1836206ba3d81ceedd`). The study pools mother-child pairs from two Boston-area pregnancy cohorts: ACCESS (n = 830 analysed) and PRISM (n = 348 analysed), giving 1,178 children. Asthma was reported for 204 children (17.3%). The audit covers the one printed table, Table 1 ("Summary of sample characteristics"), which gives counts and percentages for the full sample and by child sex, plus means and standard deviations for five continuous variables. The supplementary material was not retrieved, and no check in this bundle depends on it. The Bayesian distributed-lag estimates shown in the figures were not recomputed, because they cannot be re-derived from printed summaries.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Table 1 prints blocks for maternal education, atopy, cohort, race/ethnicity, obesity, smoking, child asthma and NSSI, each with All, Girls and Boys columns. The printed rows are quoted from the canonical source:

> Participants 1178 575 48.8 603 51.2 Maternal education <=12years 632 53.7 325 56.5 307 50.9 > 12years 546 46.3 250 43.5 296 49.1 Maternal atopy*

> White/Non-Hispanic White 201 17.7 96 17.2 105 18.2 Black/Hispanic Black 326 28.7 152 27.2 174 30.1 Non-Black Hispanic 535 47.1 274 49.1 261 45.1 Others 74 6.5 36 6.5 38 6.6 Maternal Obesity** Yes 324 30.4 162

> Maternal smoking*** Yes 362 30.7 181 32.3 181 31 No 782 66.4 380 67.7 402 69 Child Asthma Yes 204 17.3 85 14.8

> NSSI High 306 26 134 23.3 172 28.5 Low 872 74 441 76.7 431 71.5 Mean SD Maternal age at enrollment 28.13 6.04 28.11 6.08 28.16 6.01

> Child age 15.09 2.96 15.06 2.85 15.14 3.07 NSSI**** - 0.17 0.27 - 0.17 0.27 - 0.16 0.28 Average pregnancy temp 11.23 2.5 11.45 2.5 11 2.5

> Average pregnancy PM 2.5 9.9 1.74 9.95 1.71 9.81 1.76

The Results text states that women were "28.7% black, 47.1% Hispanic", that "53.7%" had less than a high school education, that 204 children (17.3%) developed asthma, and that asthma occurred at "19.7% vs. 14.8%" for boys and girls. The Abstract gives "29% black, 47% Hispanic", "54%", "15.1 ± 3 years" and "204 (17%)". Each figure matches the printed table value after rounding. The 28.7% black figure is reproduced on the 1,136 women with a race/ethnicity value (326 / 1,136), not on 1,178 (27.7%). The cohort counts 830 and 348 match the Methods text.

## Deterministic Forensic Verification

Eleven kernel checks were sealed: nine reproduce the printed values and two are findings. Percentage blocks were checked as `contingency` checks, with the subgroup columns as groups. Each denominator is the sum of the two printed counts in that column, which the binding gate can express. Means were checked as `table_ratio_and_subgroup` checks in the subgroup weighted-mean mode, with the girls and boys means, n = 575 and 603, and the printed All mean and SD.

- chk-1, maternal education, 6 cells (denominators 1,178, 575, 603): reproduced.
- chk-2, maternal atopy, 6 percentage cells: reproduced within each column. Girls' values are printed as whole numbers and reproduce at that precision.
- chk-11, maternal atopy, girls plus boys against the All column: sealed as a finding (`CONTINGENCY_MARGIN_IMPOSSIBILITY`, tier 2). The Yes row gives 362 + 243 = 605 against the printed 722, and the No row gives 213 + 360 = 573 against the printed 456. Each row is off by 117.
- chk-3, cohort, 6 cells: reproduced. Girls' values are printed as whole numbers and reproduce.
- chk-4, maternal obesity, 6 cells (denominators 1,065, 513, 552): reproduced.
- chk-5, maternal smoking, Girls and Boys columns, 4 cells (denominators 561 and 583): reproduced.
- chk-6, child asthma, 6 cells: reproduced.
- chk-7, NSSI category, 6 cells: reproduced.
- chk-8, maternal age at enrollment, mean and SD: reproduced. Weighted mean 28.1356, which is 0.0056 from the printed 28.13 (allowance 0.01).
- chk-9, average pregnancy PM2.5, mean and SD: reproduced. The total is printed to one decimal, so the allowance is 0.10. Weighted mean 9.87834, which is 0.0217 from the printed 9.9.
- chk-10, child age, mean and SD: sealed as a finding (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`, tier 3). The weighted mean is (575 x 15.06 + 603 x 15.14) / 1,178 = 15.10095, a gap of 0.01095 from the printed 15.09. The allowance is 0.01, so the kernel flags the check. The SD identity holds.

Not sealed, with reasons:

- Race/ethnicity, all 12 cells. Each denominator is a four-term sum of printed counts (1,136, 558 and 578), and the binding gate accepts at most two operands, so these rows cannot be bound. Recomputed by hand, all cells reproduce on their block sums except one (below).
- Race/ethnicity, Boys, Non-Black Hispanic, printed 45.1%. Recomputed as 261 / 578 = 45.16%, which rounds to 45.2%. The gap of 0.056 points is outside the half-unit tolerance of 0.05. This is a kernel-level mismatch found by hand; it is not sealed because the denominator cannot be bound.
- NSSI mean row. Negative values are printed with a space after the minus sign, so no signed token can be bound. Recomputed by hand: weighted mean -0.16488 against the printed -0.17, within the allowance.
- Smoking, All column, 2 cells. The printed 30.7% and 66.4% reproduce on 1,178, not on the column's own counts, which sum to 1,144 (362 + 782). The paper states no denominator for this column.
- Average pregnancy temperature, 3 cells. The Boys mean is printed as the integer 11, so its rounding interval (10.5 to 11.5) is too wide to test.

Totals: 11 checks sealed (9 reproduced, 2 findings). Of the 54 percentage cells in the eight blocks, 40 are sealed and 14 are not. Of the 15 mean cells (five variables, three columns each), 9 are sealed and 6 are not. The count row `Participants` (1,178 = 575 + 603) and the block count sums were added; the girls and boys counts sum to the All count in every block except maternal atopy (chk-11).

## Counterfactual Mechanism & Sensitivity Analysis

The diagram shows the three steps: the printed table, the recomputation, and the verdict. Every number in this section was computed from the printed counts and means; no printed value was adjusted.

Maternal atopy. Exchanging the two Boys counts (360 Yes and 243 No) makes both rows add up: 362 + 360 = 722 and 213 + 243 = 456. The Boys Yes share would then be 59.7% and not the printed 40.3%. As printed, atopy is much less common among mothers of boys (40.3%) than of girls (63%); after the exchange the two shares are close. The paper does not state which values are correct.

Child age. The n-weighted mean of the two sex groups is 15.10095. Over the half-unit bounds of the printed inputs, it ranges from 15.0960 to 15.1060, and the printed total's upper bound is 15.095, so no combination of rounded values reproduces the printed total. The unweighted average of the two sex means is 15.10, which differs from the printed total by exactly 0.01. That average is not the mean over the 1,178 participants, so it is not treated as a benign alternative. The finding stands.

Race/ethnicity, Boys, non-Black Hispanic. The printed 45.1% needs a denominator between 578.07 and 579.36. The other three Boys rows need denominators of 575.34 to 578.51 (White), 577.11 to 579.03 (Black) and 571.43 to 580.15 (Others). The White and non-Black Hispanic ranges overlap only between 578.07 and 578.51, which contains no integer. No single integer denominator reproduces all four printed Boys percentages. At the block sum of 578, no integer count gives 45.1%: 260 gives 45.0% and 261 gives 45.2%. At 579, the count 261 gives 45.1%, but the White row then gives 18.1% against the printed 18.2%.

Smoking, All column. The printed All percentages match 362 and 782 over 1,178 (30.73% and 66.38%). Over their own sum of 1,144 they would be 31.64% and 68.36%. The Girls and Boys columns use their own sums (561 and 583, which add to 1,144), so the column denominator is inconsistent within the block and is not determined by the printed values.

## Falsification Checks & Alternative Explanations

For the atopy finding, a narrower population was considered. The columns sum to the full 1,178, 575 and 603, and the Methods state that missing atopy values were imputed, so missing data do not explain the gap. Rounding does not apply to counts. Atopy is a covariate in the adjusted models, but the table does not show how the model data were coded, and the finding covers the printed table only.

For the child-age finding, the printed sample sizes are 575, 603 and 1,178, and no alternative denominator in the paper reproduces the total. Shifting each printed input by its own half-unit does not close the gap. The remaining gap is about 0.001, so an unstated shortfall of about 28 boys with no missing girls would close it, but the paper states no missing values for child age. The finding is sealed with `headline_finding_impact` set to `does_not_affect_headline`. The Methods list the model covariates as maternal age, education, atopy, prenatal average temperature, cohort and child sex (child sex as a modifier where applicable); child age is not among them. The value is therefore a descriptive entry that does not enter the adjusted models. The main model results were not recomputed.

Missing data. The Methods state that multiple imputation was used for maternal education (5.3% missing) and atopy (8.0% missing). Table 1 prints totals of 1,178 for both, which is consistent with that statement. The Methods state no missing-data handling for race/ethnicity, obesity or smoking. Their blocks print totals of 1,136 (42 fewer than 1,178, 3.6%), 1,065 (113 fewer, 9.6%) and 1,144 (34 fewer, 2.9%). Their percentages reproduce on their own sums, so these gaps are not kernel failures. The undisclosed gaps are reported as unexplained differences in counts.

Near-threshold rows. The race/ethnicity Others cell for girls (36 / 558 = 6.4516%) rounds to 6.5% and sits 0.0016 above the rounding boundary of 6.45%. The Girls cohort cell (407 / 575 = 70.78%) is printed as 71 and reproduces at that precision. The maternal age and NSSI means lie within their allowances by margins of 0.0044 and 0.0049, respectively. The PM2.5 mean lies 0.078 inside its allowance of 0.10.

## Limitations & Scope of Verdict

The verdict covers Table 1 only. No odds ratio, confidence interval or p-value from the text or figures was recomputed, and the Bayesian distributed-lag estimates cannot be reproduced from printed summaries. The supplementary material was not retrieved, so the sensitivity analyses cited as supplementary figures are outside this audit.

The sealed findings concern descriptive values in one table. The atopy counts are off by 117 mothers in each row. The child-age finding is small: the mean differs from the printed total by 0.01095 against an allowance of 0.01. The race/ethnicity Boys cell, which is also a kernel-level mismatch, is not sealed because its denominator is a four-term sum that the binding gate cannot express. The smoking All column is not sealed because its denominator is not stated. The pregnancy temperature Boys mean and the NSSI mean are not sealed because of printed precision and sign formatting.

The verdict makes no statement about why the differences occur. It reports only that the printed values do not reproduce from the printed counts and means under the rounding rules in the kernel.
