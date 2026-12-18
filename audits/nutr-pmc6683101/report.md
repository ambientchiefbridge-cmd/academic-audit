# Audit Report: Comparisons of Visceral Adiposity Index, Body Shape Index, Body Mass Index and Waist Circumference and Their Associations with Diabetes Mellitus in Adults

- Work ID: `nutr-pmc6683101`
- Track: `nutrition-epi`
- DOI: `10.3390/nu11071580`
- PMCID: `PMC6683101`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target paper is a cross-sectional analysis of 5,838 adults from the 2009 China Health and Nutrition Survey. It compares the Chinese visceral adiposity index (CVAI) and a body shape index (ABSI) with body mass index and waist circumference for diabetes, using multivariable logistic regression (Table 4) and ROC analysis (Table 5). The printed diabetes count is 482 (8.3%). The canonical source is the PMC JATS XML for PMC6683101, anchored in the scaffold source snapshot. The supplementary flowchart (Figure S1) was not in the cached source and was not examined.

## Audited Claims & Verbatim Quotes

Audited numbers are the printed Table 4 odds ratios and 95% confidence intervals (48 cells: two indices, two sexes, three quartile rows, four models), the diabetes counts and percentages in the Table 1 and Table 2 DM rows, and the Table 5 sensitivity, specificity and Youden values. Every value entered in a check was taken from a `desk.py quote` match in the JATS XML. Quoted text is not reproduced here beyond the printed numbers.

## Deterministic Forensic Verification

Rows run: 48 Table 4 odds-ratio cells, 8 DM percentage cells (as four row checks), and the 8 Table 5 Youden values by arithmetic. Checks sealed: 44 (40 distinct Table 4 printed intervals and 4 DM rows). Seven Table 4 cells print the same odds ratio and interval as another cell in the same row or block (for example, CVAI men second quartile, models 1 and 2 both print 2.0 (1.2 to 3.5)). An identical comparison adds no information, so each such triple was counted once. The 40 odds-ratio checks use the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode with no reported p-value, which tests whether each printed interval is consistent with a log-scale midpoint at one-decimal precision. All 40 returned feasible. The 4 DM checks use the `contingency` kernel and reproduce every printed percentage at one decimal. All 44 returned REPRODUCED_CLEAN.

Printed values are the odds ratios, intervals, counts and percentages named above. Derived values are the log-scale midpoints and recomputed percentages, which the kernels produced from printed values. The kernel's implied percentages and midpoints were not adjusted by rounding bounds beyond the half-unit tolerance the kernel uses.

One Table 4 cell was run and flagged but not sealed. ABSI, women, third quartile, model 2 is printed as 1.2 (1.2 to 3.0). The point estimate equals the lower bound, and the log-scale midpoint of the interval implies about 1.9. The same row's models 1, 3 and 4 are 1.9 (1.2 to 2.9), 1.8 (1.1 to 2.8) and 1.7 (1.1 to 2.7). The other cells contradict the printed 1.2, which makes this a single-cell typo under the brief. It is recorded here and is not counted.

Table 5 Youden values were recomputed as sensitivity plus specificity minus 1 for all eight cells. Seven agree exactly at printed precision. ABSI men gives 0.29 from 0.72 and 0.57, and the printed value is 0.28, which lies within the plus-or-minus 0.005 rounding bounds on each proportion. No kernel mode covers the Youden identity, so these eight cells are reported and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The paper's conclusion is that CVAI discriminates diabetes best, while BMI and waist circumference are more practical for screening. The odds-ratio checks cannot test that conclusion, which depends on area-under-curve values and sensitivity trade-offs. They test only whether each printed odds ratio sits inside a log-symmetric interval. Under the half-unit tolerance for one-decimal values, a cell would be flagged only if its interval was non-overlapping with the tolerance-adjusted midpoint interval and the asymmetry exceeded the kernel's threshold. Only the single cell above met that condition.

Sensitivity of the Table 5 Youden values. Each Youden value is the sum of sensitivity and specificity minus one, so its rounding uncertainty is at most about 0.01 when each proportion is printed to two decimals. Within that range the printed Youden values for CVAI, BMI and waist circumference are reproduced, and the ranking cited in the text (CVAI highest in both sexes) holds at printed precision: men 0.36 against 0.34, 0.32 and 0.28; women 0.50 against 0.46, 0.45 and 0.41.

Counterfactual for the single flagged cell. If the printed 1.2 were 1.9, the interval would be consistent with the other models in its row. That is a counterfactual, not a reproduced value; the printed cell is kept as printed.

## Falsification Checks & Alternative Explanations

Discrepancies recorded and not counted, each with the reason the brief excludes it from a finding.

First, the text states that the odds ratio increased by about 10% after adding blood pressure and inflammatory markers (models 3 and 4). Table 4 shows the ratios decreasing in every row, for example men CVAI fourth quartile from 5.9 in model 2 to 4.9 in model 4, and women CVAI fourth quartile from 22.9 to 14.2. This is a claim-to-table contradiction, not a kernel failure.

Second, the Discussion cut-off sample is given as 2433 men and 3320 women. Tables 1 and 2 total 2463 men and 3375 women, which together equal 5838. The subset used for the cut-off analysis is not described, so the difference cannot be reconciled from the printed values.

Third, Table 3 lists ABSI with HDL-C as r = -0.005 with p below 0.01. At n = 5838 that correlation gives p of about 0.70, and no sample up to that size yields p below 0.01 at this r. The sample size for Table 3 is not printed, so the cell is reported only; a typo in the coefficient is a benign alternative.

Fourth, the ABSI men AUC of 0.679 has a 95% interval of 0.552 to 0.721. The interval midpoint is 0.637, so the point estimate is not centred. The interval method is not stated, so no deterministic recomputation is possible.

Fifth, the Table 5 column headers read Sensitivity (%) and Specificity (%), but the values are proportions. The values were used as proportions.

Alternative explanations for the Table 4 patterns include residual confounding and the cross-sectional design, which the authors acknowledge; neither can be tested from printed numbers.

## Limitations & Scope of Verdict

The verdict covers internal arithmetic consistency of the printed Table 4 odds-ratio intervals, the DM percentages in Tables 1 and 2, and the Table 5 Youden identity as a reported arithmetic check. It does not cover the AUC values or their intervals, the Table 3 correlations beyond the flagged cell, the causal and screening conclusions, or the supplementary flowchart, which was not in the cached source. The one flagged Table 4 cell is not sealed and not counted, per the brief. No p-value magnitude was asserted as wrong. The REPRODUCED_CLEAN verdict is therefore limited to the 44 sealed checks described above.
