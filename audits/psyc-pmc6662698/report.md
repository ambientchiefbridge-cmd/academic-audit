# Audit Report: Error-correcting dynamics in visual working memory

- Work ID: `psyc-pmc6662698`
- DOI: `10.1038/s41467-019-11298-3`
- PMCID: `PMC6662698`
- Journal: Nature Communications (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6662698` (`jats_xml`), SHA-256 `89313b8aab603b2bdbbfaedd9d4d19994632d2654494538565c60c19c8151650`

The paper tests whether memories of a color drift toward a few stable values, called attractors, in 90 human subjects and two monkeys (W and E). Two online experiments with 120 subjects each follow. The article has no main-text table. Its statistics are printed in the Results and Methods text. The supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

- Clustering in humans: "F (1, 89) = 9.56, p = 0.003" for delay and "F (1, 89) = 5.45, p = 0.022" for memory load
- Model and observed precision in monkey W: "W: r (58) = .377, p = 0.003"
- Debriefing responses in Experiments 1b and 2: "χ 2 (1) = 0.015, p = 0.902"
- Tails: "all t-tests are two-tailed and all randomization tests are one-tailed, unless otherwise indicated"

## Deterministic Forensic Verification

Nineteen printed tests were recomputed from the statistic and degrees of freedom. Four have p values printed as plain decimals and are sealed:

1. F(1, 89) = 9.56 gives p = 0.0027, printed 0.003.
2. F(1, 89) = 5.45 gives p = 0.0218, printed 0.022.
3. r(58) = .377 gives p = 0.0030, printed 0.003.
4. Chi-square 0.015 at 1 degree of freedom gives p = 0.9025, and the rounding range of 0.0145 to 0.0155 includes the printed 0.902.

The other fifteen print p in scientific notation or as a bound of 10^-15. The step that ties each input to a printed number cannot read that format, so they were recomputed by script and not sealed. Thirteen agree once the rounding of both the statistic and the p value is allowed for. They are F(1, 89) = 147.23 and 13.92; t(89) = 13.90, 43.49, -12.60 and -4.90; r(70) = .909, .741 and .934; r(88) = 0.939 and .370; and r(58) = .850 and .630.

Two do not. The first is the bias correlation for monkey W, r(58) = 0.864, printed with p = 6.95 × 10^-19. The unrounded r could lie between 0.8635 and 0.8645, which gives p between 5.65 and 6.89 × 10^-19. The printed value is about 1 percent above that range. The second is the human effect of delay on error, F(1, 89) = 85.44, printed with p = 1.17 × 10^-14. The rounding range of F gives 1.1755 to 1.1785 × 10^-14, which prints as 1.18. The nhst check adds an absolute tolerance of 10^-12 to every p value, so it reports agreement for any pair of values this small. No kernel check can test these two rows, and they are therefore reported here and left unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The four sealed rows were tested across the half-unit rounding of each statistic. The recomputed p values run from 0.00265 to 0.00266, 0.02176 to 0.02188, 0.00295 to 0.00303, and 0.9009 to 0.9042. Each range meets the rounding interval of the printed p value.

For the monkey W correlation, a printed p of 6.95 × 10^-19 would need an r of about 0.86345, which prints as 0.863. For the delay effect, a printed p of 1.17 × 10^-14 would need an F of at least 85.447, which prints as 85.45. In both rows the recomputed and printed values are far below any threshold the paper uses, so the reading of the result does not change.

## Falsification Checks & Alternative Explanations

- Degrees of freedom: all are printed beside the statistic. The value of 89 fits the 90 human subjects retained in Experiment 1a.
- Tails: the Methods state two-tailed t-tests, and the correlations agree with two-tailed p values. A one-tailed p for the monkey W correlation would be half as large and further from the printed value.
- Sphericity: the human ANOVA factors have two levels each, so no correction applies.
- Debriefing percentages: with 120 subjects per experiment, 59, 58 and 3 abstaining give 49.2 and 48.3 percent, and 59, 60 and 1 abstaining give 49.2 and 50.0 percent.

The debriefing counts do not lead directly to a chi-square of 0.015. Leaving out abstainers gives 0.017, and including them gives 0. The paper does not state which table or correction was used, so this step is inconclusive. Only the agreement between 0.015 and its p value is sealed.

## Limitations & Scope of Verdict

The verdict rests on four sealed tests and covers the agreement between printed statistics and printed p values. It does not confirm the statistics themselves, which would need the source data. Most monkey results are bootstrap or randomization p values without a test statistic and could not be recomputed. Model fits, figures and supplementary material were not checked. The monkey W correlation and the delay effect above are disclosed exceptions that the available checks cannot decide.
