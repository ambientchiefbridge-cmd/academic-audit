# Audit Report: Pittsburgh Sleep Quality Index (PSQI) responses are modulated by total sleep time and wake after sleep onset in healthy older adults.

- Work ID: `psyc-pmc9232154`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0270095`
- PMCID: `PMC9232154`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc9232154` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9232154&retmode=xml` (SHA-256: `8b65c28f87c91231621947a74dd320c7fecebbf10da36b01fa2e4a0fbbfd8567`)

The study is a cross-sectional analysis of 32 cognitively healthy community-dwelling older adults. Each participant completed the Pittsburgh Sleep Quality Index (PSQI) and wore a Zeo home sleep monitor for up to 10 nights. The source has two tables and no figures. Table 1 prints demographic and sleep summaries. Table 2 prints linear mixed model coefficients, standard errors (SE) and p-values for five Zeo parameters and their night-to-night standard deviations, each against three PSQI outcome components: sleep disturbance, daytime dysfunction and sleep efficiency. The article was received 2021-12-01, accepted 2022-06-04 and published 2022-06-24. The audit used the cached full-text JATS XML only. The supplementary file listed in the source was not retrieved.

## Audited Claims & Verbatim Quotes

The Results text gives Table 2 values in this form: "where the greater the WASO, the higher the PSQI sleep disturbance score (WASO % β = 1.06, p = 0.005; WASO Min β = 0.69, p = 0.01). We also found that objective SE (% β = -0.82, p = 0.016) was". The eight coefficient and p-value pairs quoted in the Results text agree with the Table 2 cells; one is printed as "p<0.047" in the text and "0.047" in the table. The text therefore carries the table's values, and any discrepancy in the table applies to the text as well.

The Table 2 footnote reads: "Data are presented as regression coefficients and standard errors (SE)." The Methods read: "Linear mixed models were used to analyze the effect of objective sleep parameters on PSQI subjective sleep outcomes adjusting for age, gender, years of education, Berlin Sleep Questionnaire". Neither passage names the reference distribution, the degrees of freedom or any multiplicity adjustment for the p-values.

Table 1 prints 59.4% women and 81.25% low apnea risk. The Results text gives 78% (25 of 32) with good sleep quality. With a denominator of 32, these reproduce exactly (19/32 = 59.375%, 26/32 = 81.25%, 25/32 = 78.125%), so they are consistent. Table 1 also prints light sleep 61.7 ± 8.8, deep sleep 9.3 ± 5 and REM sleep 28.4 ± 9.7 percent, which are examined below.

## Deterministic Forensic Verification

Table 2 contains 30 coefficient, standard error and p-value triples: ten rows across three outcome columns. Each triple was run through the `regression_consistency` kernel with a normal reference distribution and decimals of 2 for beta, 2 for SE and 3 for p. The normal reference is used because the Methods name Stata/SE 16.1, whose mixed-model Wald tests are z tests; the t reference was run separately as described below. Twenty-five triples print an SE of 0.01 or more and were testable. Five print an SE of 0.00, which the kernel cannot take as an input, so those were checked by hand.

Of the 25 testable triples, 12 are sealed as `FINDING_CONFIRMED` checks. In each of the 12, the printed p-value is larger than the largest two-sided p-value that the printed coefficient and SE allow at 1 degree of freedom, with rounding included. The implied p-value falls as the degrees of freedom rise, so no t reference with 1 or more degrees of freedom, whole or fractional, and no normal reference reproduces these rows. The other 13 testable triples are not sealed: ten fit a small degrees-of-freedom value and three fit a multiplicity correction, and the paper states neither. They are listed below the table. No check was sealed as reproduced clean.

The table gives the printed values for the 12 sealed rows and the derived quantities. Every t statistic and implied p-value is derived from printed coefficients and SEs. None was read from a figure.

| Row | Column | beta (SE) | Printed p | abs. t (derived) | Implied p, normal (derived) | Largest implied p, 1 df (derived) | Significant: printed / implied (normal) |
|---|---|---|---|---|---|---|---|
| WASO (%) | daytime dysfunction | 0.12 (0.03) | 0.741 | 4.00 | 5.7e-07 to 0.001 | 0.19 | no / yes |
| WASO (%) | sleep efficiency | -0.50 (0.04) | 0.202 | 12.50 | 2.1e-45 to 3.2e-29 | 0.058 | no / yes |
| WASO SD (%) | daytime dysfunction | -0.93 (0.04) | 0.793 | 23.25 | 6.4e-154 to 6.9e-96 | 0.031 | no / yes |
| WASO SD (%) | sleep efficiency | 0.52 (0.05) | 0.517 | 10.40 | 1.9e-31 to 7.7e-21 | 0.068 | no / yes |
| WASO (Min) | sleep efficiency | -0.22 (0.01) | 0.423 | 22.00 | 0 to 7.3e-51 | 0.044 | no / yes |
| WASO SD (Min) | daytime dysfunction | -0.27 (0.01) | 0.916 | 27.00 | 0 to 4.5e-75 | 0.036 | no / yes |
| WASO SD (Min) | sleep efficiency | 0.29 (0.01) | 0.281 | 29.00 | 0 to 1.7e-80 | 0.033 | no / yes |
| SE (%) | daytime dysfunction | -0.26 (0.02) | 0.937 | 13.00 | 8.2e-65 to 3e-26 | 0.062 | no / yes |
| TST SD (Min) | sleep efficiency | 0.20 (0.01) | 0.201 | 20.00 | 0 to 1.2e-38 | 0.049 | no / yes |
| Deep Sleep (Min) | sleep efficiency | -0.04 (0.01) | 0.858 | 4.00 | 2.6e-12 to 0.0027 | 0.26 | no / yes |
| Deep Sleep SD (Min) | sleep disturbance | -0.22 (0.01) | 0.367 | 22.00 | 0 to 7.3e-51 | 0.044 | no / yes |
| Deep Sleep SD (Min) | sleep efficiency | 0.27 (0.02) | 0.914 | 13.50 | 4.5e-75 to 3e-26 | 0.060 | no / yes |

All 12 sealed rows change their significance decision at the 0.05 level when the printed coefficient and SE are read against a normal reference. One of them is in the sleep-disturbance column: Deep Sleep SD (Min) prints a coefficient of −0.22 with an SE of 0.01 and a p-value of 0.367, which gives a t statistic of about 22 and an implied p-value far below 0.05. The Results text states that "No other significant associations were found with PSQI sleep disturbance", so this row bears on a claim in the text. The other eleven lie in the daytime-dysfunction and sleep-efficiency columns.

Unsealed, degrees of freedom not stated: ten triples fail under the normal reference but match the printed p-value for a t reference within a narrow df range (derived, with rounding). In the sleep-disturbance column these are WASO (%) at 1.4 to 1.6 df, WASO SD (%) at 1.2 to 1.3, WASO (Min) at 3.4 to 3.9, WASO SD (Min) at 4.3 to 5.5, SE (%) at 4.7 to 5.5, SE SD (%) at 1.4 to 1.6 and TST (Min) at 2.3 to 2.8. The others are SE (%) sleep efficiency at 1.9 to 2.1, SE SD (%) sleep efficiency at 1.6 to 1.8 and Deep Sleep (Min) daytime dysfunction at 2.9 to 3.5. Fractional degrees of freedom can arise from small-sample corrections in mixed models. The paper names no such correction and prints no degrees of freedom, and the required values differ from row to row, so these ten rows are reported and left open. They include every row whose printed p-value is below 0.05.

Unsealed, correction not stated: three triples have printed p-values above the 1 df maximum, but a multiplicity correction applied to the normal-reference p-value would reproduce them (derived, with rounding). SE SD (%) daytime dysfunction prints 0.04 (0.04) with p 0.902, against an implied 0.20 to 0.44, and needs a multiplier of 3 or 4. TST SD (Min) sleep disturbance prints −0.13 (0.08) with p 0.488, against 0.07 to 0.14, and needs 4 to 6. Deep Sleep SD (Min) daytime dysfunction prints 0.07 (0.08) with p 0.741, against 0.32 to 0.44, and needs 2. The paper states no correction, so these rows are left open.

Unsealed, zero SE: five triples print SE 0.00. The printed SE lies between 0.000 and 0.005, so the absolute t statistic is at least (|beta| − 0.005)/0.005 (derived). For WASO (Min) daytime dysfunction (0.09), t is at least 17. For TST (Min) daytime dysfunction (−0.06), t is at least 11. For TST (Min) sleep efficiency (0.16), t is at least 31. For TST SD (Min) daytime dysfunction (−0.04), t is at least 7. For Deep Sleep (Min) sleep disturbance (−0.25), t is at least 49. At one degree of freedom, the two-sided p-value at those minimum t values is at most 0.10, below each printed p-value of 0.730, 0.713, 0.386, 0.807 and 0.265. These five are reported with both printed values because the kernel cannot bind a zero standard error.

Table 1 sleep-stage percentages: light sleep 61.7, deep sleep 9.3 and REM sleep 28.4 sum to 99.4. If the three shares use the same total for each participant, their means must sum to 100. The rounding bounds on the printed means give a sum between 99.25 and 99.55 (derived), so the gap to 100 is at least 0.45. No kernel mode accepts a percentage partition, so this is unsealed.

Table 1 age: 74 with an SD of 0.3, range 67 to 84, for 32 participants. If the sample includes both 67 and 84, the sum of squared deviations is at least (m − 67)² + (84 − m)², which is at least 146.5 for a mean m between 73.5 and 74.5 (derived). The sample SD is therefore at least √(146.5/31) = 2.17 (derived), against a printed SD of 0.3. Reading the 74 ± 0.3 as a standard error gives an SD of 1.70, which is also below that minimum. No kernel mode tests whether the extreme values occur, so the SPRITE kernel was run on the bounds only and returned a feasible distribution. The age row is unsealed.

The PSQI total score (4.4 ± 3.2, range 0 to 13) was run through the SPRITE kernel on bounds 0 to 13 and returned a feasible integer distribution. This pass is reported for completeness and is not counted as substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row, the counterfactual value is the SE that would reproduce the printed p-value at the printed coefficient under the normal reference (derived). For WASO (%) sleep efficiency, the printed coefficient of −0.50 would need an SE of 0.392 instead of 0.04. For WASO (%) daytime dysfunction, the printed coefficient of 0.12 would need an SE of 0.363 instead of 0.03.

For five sealed rows printing p-values between 0.74 and 0.94, the coefficient that matches the printed p-value at the printed SE is between 0.001 and 0.011 (derived), against printed coefficients from 0.12 to 0.93 in absolute size. These rows are WASO (%) daytime dysfunction, WASO SD (%) daytime dysfunction, WASO SD (Min) daytime dysfunction, SE (%) daytime dysfunction and Deep Sleep SD (Min) sleep efficiency.

Rounding of the printed beta and SE widens the implied ranges. For rows whose SE is printed to 0.01, the rounding bounds are wide: for WASO SD (Min) daytime dysfunction the implied t statistic runs from about 18 to about 53. The kernel uses the full bounds of beta and SE, and the implied p-value range stays outside the printed value in every sealed row.

## Falsification Checks & Alternative Explanations

The first alternative is that the p-values come from a test other than a Wald test on the printed coefficient and SE, such as a likelihood-ratio test. The paper does not state the test. A likelihood-ratio p-value is not a function of the printed coefficient and SE alone, so this audit cannot evaluate it. The Wald reading is the standard one for a table of coefficients with standard errors, and it is the reading under which the 12 sealed rows fail.

The second alternative is an unstated degrees-of-freedom choice. For the 12 sealed rows, the printed p-value exceeds the 1 df maximum, so no df of 1 or more reproduces it. Ten rows do match at a small df, and those are unsealed as described above.

The third alternative is an unstated multiplicity adjustment. The table footnote and the Methods state none. Under the normal reference, none of the 12 sealed rows is reconciled by any multiplier from 1 to 30, the number of tests in the table. The three rows that a multiplier of 2 to 6 would reconcile are unsealed as described above.

The fourth alternative is a transcription difference between the table and the text. The Results text values match the table cells, so the text does not add a separate mismatch. The table and the text carry the same values.

The fifth alternative is rounding of the printed decimals. The kernel applies half a unit of the last printed decimal to beta and SE, and half a unit at three decimals to p. Those bounds were used in every run, and the 12 sealed rows fail with them included.

## Limitations & Scope of Verdict

The audit covers the cached full-text JATS XML only. The supplementary file listed in the source was not retrieved, so any supplementary table, model specification, degrees-of-freedom statement or data is not examined. The PSQI total-score models reported only in the Results text (p-values of 0.827, 0.711, 0.458 and others) have no printed coefficient or SE in the source and are not tested. The audit does not test the raw Zeo or PSQI data, and it does not assess whether the statistical model suits the research question.

The verdict is limited to the printed numbers. Twelve checks are sealed as findings because the printed p-values are larger than the printed coefficients and SEs allow under any t reference with 1 or more degrees of freedom or under the normal reference. Thirteen testable triples, five zero-SE triples and two Table 1 values are unsealed, and each is reported above with its printed values and derivation. The headline impact is recorded as unclear. The associations named in the abstract rest on rows that are unsealed because the degrees of freedom are not stated, while the 12 sealed rows, printed as not significant, would be significant under a normal reference.
