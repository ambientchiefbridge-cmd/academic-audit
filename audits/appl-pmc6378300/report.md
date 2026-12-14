# Audit Report: Hurricane Irma pre-post study of climate beliefs and pro-environmental intentions

- Work ID: `appl-pmc6378300`
- Track: `applied-econ`
- PMCID: `PMC6378300`

## Target Work & Canonical Source Anchors

- `pmc_pmc6378300` (`jats_xml`): JATS full text in the local cache for PMC6378300, with the source anchor recorded in the bundle metadata.

The study is a repeated-measures design. The same Florida residents (recruited through MTurk) completed a first survey on 8 to 10 September 2017, before hurricane Irma, and a second survey from 20 to 28 September 2017. The Participants paragraph reports that 209 people answered the first survey, 131 answered both surveys, and 9 of those were excluded, leaving a final sample of 122 (58.2% female, mean age 38). The main analysis uses paired-samples t-tests, summarized in Table 1 with means, standard deviations, p values, mean differences, 95% confidence intervals, and Cohen's d for repeated measures. A secondary mediation model (PROCESS Model 1, SPSS) is reported with an F test for the model and t tests for the coefficients.

## Audited Claims & Verbatim Quotes

The Results section states that after Irma participants reported stronger negative emotions, with the statement "[ t (121) = 3.00, p = 0.003, d = 0.30]". It also reports "[ t (121) = 1.99 p = 0.049, d = 0.17]" for willingness to sacrifice, "[ t (121) = 2.45, p = 0.016, d = 0.24]" for willingness to pay higher taxes, and "[ t (107) = 2.4, p = 0.018, d = 0.23]" for the cause of Irma. The mediation paragraph reports "[ F (3,103) = 3.06, p = 0.03, R 2 = 0.08]" and "(β = 0.21, t = 2.10, p = 0.04, 95% CI [0.01,0.40])". Each quoted phrase was located with `desk.py quote` and the verified locator is stored in `proof.json`.

## Deterministic Forensic Verification

Six checks were sealed, five `nhst` checks and one `regression_consistency` check. All values below were computed for this audit. The printed values are the reported statistics. The derived values are the two-tailed p values computed from the printed t or F value and the printed degrees of freedom. Where a printed statistic has a limited number of decimals, the rounding bounds were computed by moving the statistic by half a unit in its last printed digit.

For t(121) = 3.00, the derived p is 0.00328, which rounds to the printed 0.003. For t(121) = 2.45, the derived p is 0.01572, which rounds to the printed 0.016. For t(107) = 2.4, the derived p is 0.01812, which rounds to the printed 0.018. For t(121) = 1.99, the derived p is 0.04885, which rounds to the printed 0.049. For F(3,103) = 3.06, the derived p is 0.03155, which rounds to the printed 0.03.

For the mediation coefficient (beta = 0.21, t = 2.10, df 103), the derived p is 0.03817, which rounds to the printed 0.04. The printed 95% CI [0.01, 0.40] implies a standard error of about 0.098 (derived from the CI half-width and the t critical value at df 103). The printed beta divided by the printed t gives 0.100. The derived t from the CI, using the rounding bounds, lies between about 2.03 and 2.24, which contains the printed 2.10.

The F statistic was also checked against the printed R-squared. For R-squared between 0.075 and 0.085 (the rounding bounds of the printed 0.08), the derived F for 3 and 103 df lies between about 2.78 and 3.19, which contains the printed 3.06.

Two further p values were consistent with their printed t values under rounding of the t value, but did not match at the printed number of decimals and were not sealed as checks. For t(106) = 1.23, the derived p is 0.2214 against a printed 0.223. For t(121) = 1.71, the derived p is 0.0898 against a printed 0.089. Both printed p values fall inside the range produced by rounding the printed t by half a unit in its last digit.

Whole-row duplication was checked in Table 1. No two rows share the same tuple of values, so no cloned-tuple finding is raised.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path used for each check: the printed statistic and its degrees of freedom are taken from the text, the p value is recomputed, and the recomputed value is compared with the printed p after rounding. No counterfactual value is asserted. The rounding-based statements above are limited to the printed digits. No values in this report were read from a figure image.

The Table 1 confidence intervals were used to derive an implied standard error for each row (half-width divided by the critical t value at the stated df). For the emotions row, the implied standard error is 0.0732, giving an implied t of 3.00, which matches the text. For the cause row at df 107, the implied t is 2.40, which matches the text value of 2.4. For the taxes row, the implied t is about 2.38 against the text value of 2.45, within the rounding bounds of the printed mean difference and interval endpoints.

## Falsification Checks & Alternative Explanations

The first alternative is that the degrees of freedom differ from those printed. The text gives df 121 for most tests, df 107 for the cause of Irma, and df 106 for personal normative belief. The df of 107 and 106 imply that 15 and 16 fewer observations were used for those items than the 122 in the final sample. The text does not state how those responses were handled. The checks above use the printed df, and every sealed p value matches under that df.

The second alternative is that the printed p = 0.050 for progress versus the environment (text: t(121) = -2.0) reflects a rounding of the t value. The printed t has one decimal place, so the rounding bounds are -2.05 to -1.95. Over that range the derived two-tailed p is 0.0425 to 0.0535, which contains the printed 0.050. The exact value of -2.0 gives 0.0477. This row was therefore not counted, and it is not sealed as a check.

The third alternative concerns the d values in Table 1. For the emotions row, t divided by the square root of 122 gives 0.27, against a printed d_RM of 0.30. The paper does not state the d_RM formula, and the pre-post correlation needed for the alternative formula is not printed in the main text; the correlations appear only in Table A1, which this audit did not check. This mismatch depends on an undisclosed definition and was not counted.

## Limitations & Scope of Verdict

The verdict covers the six sealed statistics, which are the t, F, and regression values reported in the text, and does not cover the Table 1 d values, the Table A1 correlations, or the Table A2 Johnson-Newman regions. Raw data were not available to this audit, so no model was refit and no value was recomputed from individual responses.

Several descriptive percentages in the Participants paragraph were checked against counts out of 122. Most are reproducible. The printed 39.5% (extremely low, low, or moderate to low income) has a nearest attainable value of 39.34% (48 of 122), which differs from the printed figure by 0.11 point. The printed 80.2% (concerned about the environment) has a nearest attainable value of 80.33% (98 of 122), which differs by 0.08 point. Both differences are below the 0.2-point threshold and are not counted. The three income categories sum to 98.7%, and the text does not account for the remaining 1.3%. That gap is noted and not counted. The automated fragility lead on the marginal p values was reviewed; the marginal values are the rows discussed above and are not counted as findings. The verdict is limited to the arithmetic consistency of the printed statistics.
