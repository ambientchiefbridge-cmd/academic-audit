# Audit Report: An Examination of Factors Contributing to the Acceptance of Online Health Misinformation.

- Work ID: `psyc-pmc7957081`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2021.630268`
- PMCID: `PMC7957081`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The audited article is an online survey study published in Frontiers in Psychology in 2021 (DOI 10.3389/fpsyg.2021.630268). The canonical source is the PMC JATS full text recorded as `pmc_pmc7957081` in the source snapshot, with the SHA-256 digest listed there. The Methods report a sample of 22,706 participants, of whom 15,836 were female and 6,870 male, with a mean age of 31.13 (SD 9.51). Participants were recruited through a news application on a mobile platform. The Results report three hierarchical regression steps (Table 2) for health-related anxiety, preexisting misinformation beliefs and repeated exposure, a set of item-level correlations (Table 3), and a demographic summary (Table 1). One figure shows the survey design.

The questionnaire in Appendix A and any supplementary files were not retrieved, so item wording and scale scoring cannot be checked. Raw survey data are not available to this audit. Every value tested below is a printed value from the cached full text.

## Audited Claims & Verbatim Quotes

The audit tested five groups of printed values.

1. Table 1 sex block: "Female: 15,836 (69.7%)" and "Male: 6,870 (30.3%)", with the Methods sentence "A sample of 22,706 participants with a mean age of 31.13 (SD = 9.51) participated in the survey."
2. Table 1 education block: four counts with printed percentages 37.7, 29.6, 27.8 and 4.9.
3. Table 1 income block: 3,550 (15.6%), 8,403 (37%), 6,748 (29.7%) and 4,005 (17.7%).
4. Table 2 added-predictor steps, which the Results text repeats: "β = 0.31, t (22,700) = 50.10" with "F (1, 22,700) = 2,510.00"; "β = 0.30, t (22,699) = 45.14" with "F (1, 22,699) = 2,037.95"; and "β = 0.16, t (22,698) = 25.76" with "F (1, 22,698) = 663.40".
5. Table 3 item correlations, which the Results text summarizes as a range of 0.09 to 0.32.

## Deterministic Forensic Verification

Four kernel checks were sealed, all contingency checks on Table 1. Three reproduce and one shows a discrepancy. Table 1 contains ten printed percentage rows (two sex, four education and four income), and all ten were run. Each block's counts sum to 22,706, the Methods n, and each denominator is bound to that sentence.

Results for the Table 1 rows, with derived values at n = 22,706:

- Sex: 15,836 gives 69.74%, printed 69.7; 6,870 gives 30.26%, printed 30.3. Both reproduce.
- Education: 8,549 gives 37.6508%, printed 37.7; 6,732 gives 29.6486%, printed 29.6; 6,323 gives 27.8473%, printed 27.8; 1,102 gives 4.8533%, printed 4.9. All four reproduce. Three of these values sit close to a rounding boundary: 37.6508 is 0.0008 points above the 37.65 tie, 29.6486 is 0.0014 points below the 29.65 tie, and 4.8533 is 0.0033 points above the 4.85 tie.
- Income, passing rows: 3,550 gives 15.6346%, printed 15.6; 8,403 gives 37.0078%, printed 37; 6,748 gives 29.7190%, printed 29.7. All three reproduce.
- Income, failing row: 4,005 gives 17.6385%, which rounds to 17.6, but the table prints 17.7. The gap is 0.0615 percentage points, against a half-unit of 0.05 at one decimal. This row is sealed as a discrepancy (chk-income-17-7-fail).

The three added-predictor steps in Table 2 could not be sealed as regression checks. The regression kernel needs a standard error or a confidence interval, and only beta and t are printed for these steps, so it reports no testable relationship. By hand, each printed F change equals the square of the printed t within rounding. Squaring 50.10 gives 2,510.01, against a printed F of 2,510.00. Squaring 45.14 gives 2,037.62, against a printed F of 2,037.95. Squaring 25.76 gives 663.58, against a printed F of 663.40. Each printed F lies inside the range that the two-decimal t allows. The degrees of freedom for each step (22,700, 22,699 and 22,698) equal 22,706 minus the number of predictors in that model minus one, which matches the number of predictors added in each step.

Rows that were not sealed, with the reason for each:

- Table 2, Model 2 sex beta, printed as 0.9. Its printed t of 13.99 implies a standard error of 0.064 (derived). The same predictor's implied standard errors in Models 1, 3 and 4 are 0.0064, 0.0060 and 0.0058 (derived). The printed beta is inconsistent with its own t at that scale. No standard error or confidence interval is printed for this cell, so no kernel check can test the beta.
- Table 2, Model 4 age beta. The table prints -0.06 and the Results text prints -0.05 for the same model, with t = -9.29 in both. The two printed values differ by 0.01 at two decimals. They agree as two-decimal roundings only if the coefficient is -0.055 exactly. The gap equals the two-half-unit tolerance of the matched-comparison check, so it sits on the pass boundary and is listed here rather than sealed as a finding.
- Table 2, R-squared and delta R-squared rows. The delta R-squared values equal the differences of the printed R-squared values: 0.13 minus 0.03 gives 0.10, 0.20 minus 0.13 gives 0.07, and 0.22 minus 0.20 gives 0.02 (derived). R-squared is printed to two decimals, so the F values cannot be tested against it at that precision. Model 1's F of 193.53 with four predictors implies R-squared of 0.0331 (derived), which rounds to the printed 0.03.
- Table 2, beta and t for the demographic predictors in Models 1 to 4. Only beta and t are printed, with no standard error or interval, so a beta cannot be tested against its t. The Model 4 values for sex (0.06, t 10.29), education (-0.14, t -22.00) and income (-0.06, t -9.58) match the Results text.
- Table 3. The p values are printed as "p < 0.01", and the sample size for the item correlations is not printed. With n = 22,706 (derived), every printed r from 0.09 to 0.32 gives p far below 0.01, so the rows are consistent with the printed inequality. The printed range of 0.09 to 0.32 in the Results matches the table's minimum and maximum.
- Results text: "participants only identified less than four items of misinformation". The repeated exposure mean is 4.94 (SD 2.53). The text does not say whether "identified" is the same construct as the aggregated repeated exposure score, so the statement cannot be tested against that mean.
- Results text: "sex was dummy coded as: 0 = male, 1 = male". The label assigns the same category to both values, so the direction of the sex coefficient cannot be read from it.
- Results text: a mean score of 6.55 (SD 3.06) for participants who fail to recognize the misinformation. No table prints this group or its size, so no denominator is available.
- Table 1 age mean of 31.13 and SD of 9.51. These summary statistics cannot be recomputed without the underlying values. The mean matches the Methods sentence.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy in the income row is a difference of 0.0615 percentage points. Four quantities are derived from the printed values and the sample size of 22,706 to show what would reproduce the printed 17.7.

First, with the printed count of 4,005, the denominator would need to fall between 22,564 and 22,691 for the value to round to 17.7 (derived from 4,005 divided by 0.1775 and by 0.1765). No such denominator is printed. The three Table 1 blocks each sum to 22,706, and the other three income rows reproduce at that denominator.

Second, with n = 22,706, the printed value would require a count between 4,008 and 4,030 (derived from 0.1765 and 0.1775 times 22,706). Such a count would make the four income counts sum to between 22,709 and 22,731 instead of the printed 22,706.

Third, rounding rule changes do not affect the result. 17.6385 is not a tie, so half-up and half-even rounding both give 17.6.

Fourth, the arithmetic alone does not show which printed value was altered. The percentage, the count and the block total are mutually inconsistent in a way that a single change to the 4,005 count cannot close without also breaking the block total.

## Falsification Checks & Alternative Explanations

The finding was rerun under each benign alternative the paper leaves open. Table 1 prints no missing-data or exclusion footnote, and the Methods print no count of missing or excluded respondents. Under a different denominator, the only candidate the paper supports is the block total of 22,706 that the three Table 1 blocks share, and no other denominator is disclosed. Under a different rounding convention, the result is unchanged. The printed percentage for 4,005 therefore has no benign reading that the paper supports, so the finding is kept and labelled provisional.

The finding has tier 3 severity. The percentage is a descriptive share of one income band. The Results text does not compute any estimate from it. Under the uniform finding threshold, the difference is recorded as a finding of tier 3, minor rounding, with the headline impact marked as not affecting the headline claims.

The unsealed rows listed above are also disclosed here. The Table 2 Model 2 sex beta and the Model 4 age beta are the two Table 2 cells whose printed values disagree with the printed t or with the Results text. Neither can be tested to a deterministic outcome from the printed values, so each is recorded with its reason instead of being sealed.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the cached JATS full text: Tables 1 to 3, the Methods and Results text, and the figure caption. The raw survey data, the Appendix A questionnaire and any supplementary files were not retrieved, so item-level scores, scale reliability and standard errors cannot be checked. Figure 1 was not analysed numerically. Table 2 publishes beta and t but not standard errors or confidence intervals for most cells, which limits what the regression checks can test.

The single sealed defect is a rounding-scale difference of 0.06 percentage points in a descriptive income row, with its own printed count and denominator. The verdict is provisional and does not establish the cause of the printed value. Of the four sealed checks, three reproduce and one shows a discrepancy. The overall result for the paper is a finding of tier 3 with no effect on the headline claims.
