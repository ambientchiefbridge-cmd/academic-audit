# Audit Report: Family Function and Self-esteem among Chinese University Students with and without Grandparenting Experience

- Work ID: `educ-pmc5447753`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2017.00886`
- PMCID: `PMC5447753`
- Journal: Frontiers in Psychology (2017)

## Target Work & Canonical Source Anchors

The target is a cross-sectional survey of 2530 freshmen and sophomores at one university in Shanghai. Students who reported at least one year of childhood raised by grandparents form the grandparenting group (645). Students raised only by parents form the parent-raising group (1764). A further 121 students reported other non-parent caregivers. The paper reports independent-samples t tests on self-esteem, social support and family function (Table 1), Pearson correlations among the same variables (Table 2), and hierarchical regressions testing whether social support moderates the link between family function and self-esteem (Table 3).

The canonical source is the PMC JATS XML record for PMC5447753. The record contains three tables and one figure. The figure image was not read. The cached record lists no supplementary files. The original questionnaire and the raw data were not retrieved, so every check below rests on the printed values only.

## Audited Claims & Verbatim Quotes

The audited claims fall into seven groups: the group sizes and percentages in the Abstract and Results; the age summary in the Methods; the correlation matrix in Table 2; the t tests in Table 1; the chi-square tests in the Results; the Delta R-squared and F values in Table 3; and the interaction and simple-slope statements.

Four checks were sealed. The group-percentage check uses the Results sentence "1764 (70.25%) students were brought up only by their parents; and 121 (4.06%) students reported that they had experience of being raised by other persons". It also uses the Abstract sentence "Six hundred and forty-five (25.69%) students reported grandparenting experience", the Table 1 header "Grandparenting group ( n = 645) Parents-raising group ( n = 1764)", and the Methods sentence "A sample of 2530 freshmen and sophomores". The age check uses the Methods sentence "The students’ ages ranged from 16 to 20 years, with an average of 18.79 years ( SD = 0.02)". The two matrix checks use the Table 2 title and the Methods sentence "Pearson correlation was calculated to explore how levels of self-esteem and family functions as well as perceived social support were related".

## Deterministic Forensic Verification

Four checks ran and all four were sealed. Two are findings and two are clean.

1. Group percentages (contingency, verdict CONTINGENCY_MARGIN_IMPOSSIBILITY). The printed counts 645, 1764 and 121 sum to 2530, which matches the printed total. Their exact percentages of 2530 are 25.49%, 69.72% and 4.78%. The printed percentages are 25.69%, 70.25% and 4.06%. All three disagree with the counts, and the three printed percentages sum to 100.00, so the mismatch is not a single-cell slip. A search over denominators from 2400 to 2699 found no value that reproduces all three printed percentages. The same numbers appear in the Abstract and the Results. Sealed as a finding.

2. Age standard deviation (bounded distribution, verdict BOUNDED_DISTRIBUTION_INFEASIBLE). The printed mean is 18.79 years, the printed SD is 0.02, the stated range is 16 to 20, and N is 2530. For integer ages from 16 to 20, the achievable SD with that mean lies between 0.4039 and 1.8395. The printed 0.02 is outside that range, with a minimum perturbation of 0.3839. Without the integer assumption, the minimum SD is 0.0605 when both 16 and 20 are observed, which is still well above 0.02. The mean itself is possible: integer age sums from 47,526 to 47,551 round to 18.79 at N = 2530. Sealed as a finding.

3. and 4. Correlation matrices (positive semi-definiteness, verdict REPRODUCED_CLEAN). The 9 by 9 matrices for the grandparenting and parent-raising groups were transcribed from Table 2 in the order SS, PS, CM, RL, AR, AI, BC, GF, SE. Both are positive semi-definite, with smallest eigenvalues of 0.1891 and 0.1964. Both sealed as clean.

Checks that reproduce by hand but were not sealed:

- Table 1 t tests. The 12 rows were recomputed from the means, SDs and group sizes (645 and 1764) under pooled and Welch variance. Each printed t lies within the range produced by moving each two-decimal mean by 0.005, under at least one of the two variants. The sign convention is parents minus grandparenting on every row. The self-esteem row prints t = 2.000 and P = 0.046. Pooled recomputation gives a range of 1.93 to 2.035 for t, and the printed value sits inside it. The degrees of freedom are not printed, so no test binding exists and no check was sealed.
- The family-row t is printed as "3.3.15". Read as 3.315, it falls inside the pooled range of 3.271 to 3.375. The Welch range of 3.195 to 3.296 does not contain it, so the pooled reading is the one that reproduces.
- Chi-square tests. The gender test (X2 = 2.463, P = 0.117) reproduces with 943 of 1764 and 368 of 645, which give 53.5% and 57.1%. The only-child test (X2 = 9.648, P = 0.002) reproduces with 1411 of 1764 and 478 of 645. These counts are inferred from printed percentages and are not printed, so the contingency check could not bind them.
- Table 2 significance markers. The smallest absolute correlation is 0.237 in the grandparenting group, against a two-sided P < 0.01 critical r of 0.101 at n = 645. The smallest in the parent-raising group is 0.263, against a critical r of 0.061 at n = 1764. Every starred coefficient clears its threshold.
- Table 3 Delta R-squared. In both groups every step's increment equals the difference between consecutive printed R-squared values. The grandparenting steps are 0.129, 0.026, 0.012, 0.005, 0.027 and 0.013, and the parent-raising steps are 0.169, 0.009, 0.006, 0.002, 0.003 and 0.031.
- Table 3 F values, not sealed. For the RL step in the grandparenting group (N = 645, R-squared = 0.139), the model F with four predictors is 25.83, against the printed 29.244. For the parent-raising group (N = 1764, R-squared = 0.186), it is 100.48 with four predictors and 80.34 with five, against the printed 96.862. With the full group sizes, no integer predictor count reproduces either printed value. The parent-raising value would fit four predictors with about 1700 complete cases, which missing data could explain. The grandparenting value would need about 730 complete cases with four predictors, more than the 645 students in the group. No kernel covers a multi-predictor regression F, so this is recorded as an open item for review against the model specification.

Near-threshold rows: the self-esteem t test (printed P = 0.046; recomputed 0.0475 pooled and 0.0508 Welch) and the problem-solving row (printed P = 0.069; recomputed 0.0776 pooled and 0.0675 Welch) both sit close to 0.05 or 0.07 and depend on which variance form is used.

Counts for this pass: four checks were run and four were sealed. Two sealed checks are findings and two are clean. The precheck scan found no count or percentage leads and no estimate-versus-interval leads in the automated pass, which is advisory only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed values to the checks. The two findings are descriptive statistics. Neither the group percentages nor the age SD enters any t test, correlation, or regression in the paper. The analysis uses the group counts, and those counts sum correctly to 2530. The percentage mismatch therefore does not change the group comparisons as printed.

Sensitivity for the percentages: the counts sum to the printed total of 2530, and the printed percentages do not match any denominator in the tested range. If the counts were wrong, the Table 1 headers would also have to be wrong, and they agree with the Results counts. The percentage in the Abstract is the same printed value, so the mismatch appears in two places.

Sensitivity for the age SD: the kernel's achievable range for integer ages is 0.4039 to 1.8395. Any printed SD in that interval would pass, and the paper does not show which value was intended. The finding is that 0.02 cannot be correct under the stated range. It does not identify the intended value. One simple reading is that a standard error was printed under the SD label: 0.02 multiplied by the square root of 2530 is about 1.01, which is inside the achievable range. The paper labels the value SD, so this remains an inference.

Sensitivity for the moderation result: the interaction in the grandparenting group is reported as β = -0.123 with P < 0.01, and the t value of -3.536 is printed. The standard error is not printed, so the coefficient cannot be recomputed. The moderation statement is untested here and rests on the printed regression output.

## Falsification Checks & Alternative Explanations

Rounding does not explain the percentage mismatch. The differences are 0.20 points for the grandparenting percentage and 0.72 points for the other-experience percentage, while rounding to two decimals moves a percentage by at most 0.005 points. The counts are integers, so they cannot round to different values.

A different denominator does not explain it either. The search covered 2400 to 2699, and none reproduces all three printed percentages. A subsample that excludes the 121 students does not work either: 645 and 1764 would give 26.8% and 73.2% of 2409, which is not the printed pattern.

Population SD instead of sample SD changes the bound by less than 0.1 percent, because the divisor changes from 2529 to 2530. Non-integer ages with the stated range do not rescue the SD either, as shown above.

The t tests were checked under both pooled and Welch variance, and the printed values fall within the rounding range under at least one. No alternative test form was needed to reproduce the t tests. The correlation matrices are positive semi-definite, so they do not show an impossible pattern. The F values in Table 3 could not be reproduced under any integer predictor count, which is an open item rather than a settled discrepancy.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED. It rests on two sealed defects: the group percentages in the Abstract and Results, and the age SD in the Methods. Both are descriptive and do not enter the analyses that carry the paper's conclusions. The headline impact is recorded as does not affect the headline, with the severity tier set to table arithmetic.

The verdict does not evaluate the questionnaire instruments, the sampling design, the causal reading of the grandparenting association, or the moderation claims. The figure image, the original questionnaire and the raw data were not retrieved. Standard errors for the regression coefficients and simple slopes are not printed, so those values are untested. The step F values in Table 3 remain open. The chi-square tests reproduce only with counts inferred from percentages, so they are recorded as explained but not sealed. The authors would need to confirm the group percentages and the age SD against their data.
