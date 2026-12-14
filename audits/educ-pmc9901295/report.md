# Audit Report: The effect of educational computer games on the academic resilience, academic self-regulation, and academic achievement of EFL students

- Work ID: `educ-pmc9901295`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.947577`
- PMCID: `PMC9901295`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a quasi-experimental study with a pre-test and post-test design and a control group, testing an Adobe Flash educational game with third-grade female EFL students in Zanjan, Iran. The canonical source is the JATS XML of PMC9901295, anchored as `pmc_pmc9901295` (`jats_xml`, SHA-256 `b1874aa88616336c1898ba45a0ae3234fcab76dbafa8f67a82f207333d320d55`). The paper reports 37 students per group, 74 in total (Table 1). Five tables were parsed from the source. The two figures were not read, so nothing in this audit depends on figure content.

Three kinds of values appear below and are labelled as such. Printed values are numbers the paper states in a table or in the text. Derived values are numbers this audit computed from printed values with the standard formulas. No value was read off a figure image.

## Audited Claims & Verbatim Quotes
The Results section states the ANCOVA group effects as "computer educational games have a significant effect on academic resilience (sig = 0.001, F = 80.32)", with the same format for self-regulation (F = 40.52) and achievement (F = 47.19). The method is described as "Analysis of covariance was used to test the research hypotheses". These three F statistics are the printed values checked in the forensic section.

The paper also states in its Table 3 footnote that correlations marked with two asterisks are "significant at the 0.01 level (2-tailed)", and the text repeats that all pre-test coefficients meet that level. Those two pre-test values (0.26 and 0.28) were recomputed but are not entered as checks; see the falsification section.

## Deterministic Forensic Verification
Three `nhst` checks were run with the kernel, covering the ANCOVA F statistics with df = 1 and 69. The F values of 80.32, 40.52 and 47.19 each give p below 0.001 (derived), matching the printed "0.000" in Table 5 and the text's "sig = 0.001" (`REPRODUCED_CLEAN`). Independent of the kernel, the F ratios reproduce from the printed sums of squares and mean squares: 15358.85 / 191.216 = 80.32, 589.07 / 14.536 = 40.52 and 3553.82 / 75.305 = 47.19 (derived). The partial eta squared values 0.538, 0.370 and 0.406 also reproduce from SS_effect / (SS_effect + SS_error) (derived), matching the 54%, 37% and 40% in the text.

Two further reconciliations passed but are not counted as checks. The corrected-total sums of squares in Table 5 (30138.71, 1921.51, 9889.11) fall inside the range obtained by shifting the printed Table 1 post-test means and standard deviations by plus or minus 0.005 (derived bounds 30118.9 to 30160.2, 1916.4 to 1926.6, and 9880.1 to 9903.1). The 12 printed Table 1 means are each attainable as an integer total divided by 37 at two decimals (derived, GRIM-style), which is low power and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis
![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is F = MS_effect / MS_error with df = 1 and 69, compared with the printed F and the printed p. The three F values are far above the alpha = 0.05 critical value at these degrees of freedom (about 3.98, derived), so no rounding of the printed sums of squares or F values could change the significance decision. Each derived p is below 0.001, so the printed "0.000" and "sig = 0.001" are consistent at their printed precision.

## Falsification Checks & Alternative Explanations
The paper's ANCOVA error degrees of freedom are 69 (Table 5), which equals 74 less 5 parameters. That count is consistent with a multivariate model holding an intercept, the group term and three pre-test covariates, which matches the multivariate analysis of covariance the text describes before Table 4. It does not change the three F checks, which reproduce at df 69.

Discrepancies seen but not counted:

- Pre-test correlations (Table 3). For r = 0.26 and r = 0.28 with df = 72 (the stated total of 74 less 2; the correlation sample size is not printed separately), the two-tailed p values are 0.0253 and 0.0157 (derived), above the printed "0.01 level" label. Across the rounding intervals (0.255 to 0.265 and 0.275 to 0.285), p ranges from 0.0225 to 0.0283 and from 0.0138 to 0.0177 (derived). Both coefficients remain significant at 0.05, the level the paper uses elsewhere ("significant level p < 0.05"), so the significance decision does not change. Under the review rules a p mismatch that does not change the significance decision is not a finding, and the correlation sample size is inferred rather than stated, so these values are recorded only.
- Levene p-values in Table 2 are inconsistent with their own F statistics in two cells. For post-test resilience, F = 3.987 with df 1 and 72 gives p = 0.0496 (derived), against a printed 0.0520. For post-test achievement, F = 1.158 gives p = 0.2855 (derived), against a printed 0.1680. Each mismatch is a single p-cell contradicted by the F and df cells in the same row, so these are treated as single-cell discrepancies.
- In Table 2 the control-group pre-test resilience asymptotic significance (0.128) equals its own statistic (0.128). The text also contains an "F = 67,000" typo for the Wilks test degrees of freedom (Table 4 shows 3 and 67), and "160/73" for 160.73.

## Limitations & Scope of Verdict
The verdict is REPRODUCED_CLEAN and covers only the three ANCOVA group-effect F statistics and their internal consistency with the printed sums of squares and mean squares in Table 5. It does not test the study's design, the validity of its ANCOVA assumptions, or the Levene and Kolmogorov-Smirnov tables, whose discrepancies are recorded above for the reader. The audit did not have the raw data, which the paper says will be provided on request, and it did not have a supplement. The figures were not read, and the audit makes no claim about their content.
