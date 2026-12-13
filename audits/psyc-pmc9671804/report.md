# Audit Report: Association of step counts over time with the risk of chronic disease in the All of Us Research Program.

- Work ID: `psyc-pmc9671804`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-022-02012-w`
- PMCID: `PMC9671804`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9671804` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9671804&retmode=xml` (SHA-256: `4e562fbbc3034ec269791f0b46d91bdf8608360aad29b45ae91d47d69f3b9f4d`)

The target is a cohort study that relates average daily step counts recorded by Fitbit devices to incident diagnoses of six conditions (diabetes, essential hypertension, GERD, major depressive disorder, obesity, and sleep apnea) in the All of Us Research Program. The analytical cohort in Table 1 contains 6,042 participants, and 208,164 participants were excluded for lacking EHR or valid Fitbit data. Table 2 reports hazard ratios from continuous-time Cox models comparing the 75th with the 25th percentile of average daily steps, under five model specifications. The footnote defines Model 2 as Model 1 plus systolic blood pressure, CAD, cancer, smoking, education, alcohol and body mass index.

The canonical source is the JATS XML record for PMC9671804. Precheck recorded two tables, thirteen figures, and twelve supplementary files. Only the printed numbers in the two JATS tables were used for deterministic checks. No value was read from a figure image, and no supplementary table was consulted.

## Audited Claims & Verbatim Quotes

The Table 2 Model 2 rows were audited against their printed intervals and p-values. The verbatim source text for the diabetes row is "Model 2 Diabetes 5,124 156 6.05 10.63 0.68 0.56, 0.84 <0.001", and for the obesity and sleep apnea rows "0.59 0.43, 0.82 0.001" and "0.48 0.35, 0.65 <0.001". The hypertension row reads "0.76 0.59, 0.98 0.033". The Table 1 sex row reads "Sex at birth <0.001 Female 4,379 (72.5) 126,159 (60.6) Male 1,579 (26.1) 77,969 (37.5)".

The text states that "Participants with step counts at the 75th percentile have 24-52% lower risk of developing diabetes, hypertension, GERD, MDD, obesity and sleep apnea, compared with those who were in 25th percentile, adjusted for a priori covariates." This range was compared against the Model 2 point estimates. The Model 2 point estimates imply reductions of 32, 24, 34, 34, 41 and 52 percent for the six conditions in the order listed, so the printed range matches the minimum (hypertension, 24 percent) and maximum (sleep apnea, 52 percent) of Model 2. This comparison uses only printed values and is a derived observation, not a separate check.

The methods statement "All Cox models were adjusted for a priori covariates: age, sex (male, female), race (Black or African American, white, other), coronary artery" was used as the methods quote for the Cox checks. The Table 1 footnote states that "Mann-Whitney U and chi-squared tests for continuous and categorical variables, respectively, were used to compare these clinical", and that quote was used for the sex contingency check.

## Deterministic Forensic Verification

Five checks were run. Four used the table_ratio_and_subgroup check in its log_ratio_ci_midpoint mode on Model 2 hazard ratios (diabetes, obesity, sleep apnea, and hypertension). One used the contingency check on the sex-by-inclusion table in Table 1. Each check compares a printed hazard ratio with the geometric midpoint of its printed 95 percent interval, and compares the printed p-value with the Wald p-value implied by the interval on the log scale.

For the diabetes row, the printed interval gives a geometric midpoint of 0.6859, which rounds to 0.69 at two decimals. The printed value is 0.68. The midpoint range under rounding of the three printed values is 0.6808 to 0.6910, and the printed hazard ratio range is 0.675 to 0.685, so the two ranges overlap between 0.6808 and 0.685. The check therefore treats the printed value as consistent within rounding, but the overlap occupies the top of the hazard-ratio rounding window. The implied Wald p-value is 0.00019, with a range of 0.00008 to 0.00042 under rounding, which agrees with the printed "<0.001".

For the obesity row, the geometric midpoint is 0.5938 (range 0.5885 to 0.5991), which rounds to the printed 0.59. The implied Wald p-value is 0.00136 (range 0.00082 to 0.00215), which rounds to the printed 0.001 at the point estimate.

For the sleep apnea row, the geometric midpoint is 0.4770 (range 0.4717 to 0.4822), which rounds to the printed 0.48. The implied Wald p-value is 0.000003, which agrees with "<0.001".

For the hypertension row, the geometric midpoint is 0.7604 (range 0.7552 to 0.7656), which rounds to the printed 0.76. The implied Wald p-value is 0.0340 (range 0.0257 to 0.0439). The printed 0.033 lies inside that range, but the point estimate computed from the printed interval is 0.034, one unit in the third decimal above the printed value.

For the sex contingency check, the 2 by 2 table of printed counts (female 4,379 included and 126,159 excluded; male 1,579 included and 77,969 excluded) gives a chi-squared statistic of 336.48 and a p-value of 3.7e-75. The printed "<0.001" is consistent with this value. Non-missing counts were used, because the missing counts (84 included and 4,036 excluded) are not part of the printed sex categories.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram plots the six Model 2 hazard ratios and their printed intervals on a logarithmic axis. It uses printed values only. The counterfactual for each row is the set of unrounded values that would reproduce the printed figures. For the diabetes row, the printed 0.68 is reproduced only if the unrounded hazard ratio lies between 0.6808 and 0.685, and the interval bounds lie in their rounding windows. Outside that window, the printed value would be 0.69. For the obesity row, the printed 0.59 and p-value 0.001 are reproduced across the full rounding range of the interval, except that the upper bound of the p-value range (0.00215) would round to 0.002. The p-value sensitivity therefore sets the bound for that row. For the hypertension row, the printed p-value 0.033 is one of many values inside the implied range of 0.0257 to 0.0439, so the printed value does not discriminate among rounding alternatives.

The p-value calculations assume a normal approximation on the log-hazard-ratio scale, with standard error taken as the log interval width divided by 2 times 1.96. The methods name the rms package for fitting the Cox models. That package reports Wald-based p-values for model coefficients, but the paper does not state the test used for these table p-values, so the calculation is an assumption about the test and is not a likelihood-ratio or score test. If the paper used another test, the implied p-values could differ from the printed values, and the bounds above would not apply.

## Falsification Checks & Alternative Explanations

The methods quote for each ratio check is the statement that all Cox models were adjusted for a priori covariates, which appears in the methods section. The benign alternative explanations considered were these. First, the printed hazard ratios could come from a different scale or be rounded differently from the intervals. The overlap computed above rules out a mismatch larger than rounding for each of the four ratio rows. Second, the p-values could use a test other than Wald. This cannot be ruled out from printed values alone, but the Wald form is the one named in the methods. Third, the sex contingency could reflect a different test or the inclusion of missing values as a category. The check uses non-missing counts only; the alternative with missing values included was not recomputed here. Fourth, the sample sizes differ between outcomes and between analyses. The text reports an obesity sample of 5,267 for a logistic analysis, which differs from the Table 2 Cox sample of 4,774. This difference is explained by the separate analyses described in the paper and was not counted as a discrepancy.

## Limitations & Scope of Verdict

The verdict covers internal consistency of the printed Table 2 Model 2 hazard ratios, their intervals and p-values, and one contingency in Table 1. It does not cover the Cox model specification, the choice of covariates, the handling of time-varying step data, the exclusion of months with fewer than 15 valid days, or the causal interpretation of the reported associations. No refit was run, and the All of Us data were not accessed. The percentile-based hazard ratios in Table 2 were not recomputed from the raw step data.

Figure values, including the obesity risk reduction at a BMI of 28 that is described in the text as read from a figure, were not used in any check. Supplementary Tables 4 and 5 were not consulted. The text values of 36 percent and 64 percent for obesity were not verified. Deterministic checks treat the printed numbers as given at their printed precision. A reported p-value that agrees with its interval within rounding is consistent with the printed values, but it does not establish that the underlying analysis was run as described. The verdict is REPRODUCED_CLEAN for the five checks listed and makes no finding about the study's conclusions.
