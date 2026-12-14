# Audit Report: Cognition improvement in U.S. veterans undergoing treatment for posttraumatic stress disorder: Secondary analyses from a randomized controlled trial.

- Work ID: `clin-pmc13044380`
- Track: `clinical-trials`
- DOI: `10.1002/jts.70033`
- PMCID: `PMC13044380`
- Journal: Journal of traumatic stress

## Target Work & Canonical Source Anchors

The target is a secondary analysis of a randomized noninferiority trial that compared cognitive processing therapy (CPT) with Sudarshan Kriya yoga (SKY) in U.S. veterans with posttraumatic stress disorder symptoms. The paper reports 85 randomized veterans (CPT n = 44, SKY n = 41) and 62 participants who completed both the baseline and posttreatment cognitive assessments (CPT 32, SKY 30). The canonical anchors are the PMC JATS full text and the ClinicalTrials.gov record NCT02366403, both listed above with the SHA-256 digests recorded at snapshot time.

The cached full text contains one table, Table 1, which reports within-person change statistics for the CAPS-5, the BDI-II, and seven CANTAB outcomes. Its note gives N = 62. Table 1 is the only source for the recomputations below, together with arithmetic on counts stated in the running text. Figures were not read numerically, and the supplementary tables were not examined.

## Audited Claims & Verbatim Quotes

Three groups of claims were audited.

First, the ten Table 1 rows. Each row gives a mean change, a 95% confidence interval, a standardized effect d with a standard error, a t statistic, degrees of freedom, and a p value. The CAPS-5 row reads "CAPS-5 6.90 [3.71, 10.10] 0.55 0.12 [0.28, 0.81] 4.32 61 < .001", and the other nine rows share that layout. Each row was entered as one nhst check in proof.json, with a source locator taken from the table with the desk quote tool.

Second, the abstract states d = 0.51 with p < .001 for episodic visual memory, d = 0.57 with p < .001 for motor learning, and d = 0.37 with p = .005 for visual sustained attention. These correspond to the Table 1 rows for PAL total errors, MOT mean latency, and RVP mean latency. The printed values agree with the table.

Third, the Methods state that analyses used JASP and included t tests on change scores. That sentence is the methods quote attached to each nhst check.

## Deterministic Forensic Verification

Method. For each of the ten paired t tests, the two-tailed p value was recomputed from the printed t statistic and printed degrees of freedom with the Student t survival function (scipy 1.18.1). Because t is printed to two decimals, the p range implied by t plus or minus 0.005 was also computed. The printed t and df are P (printed). The recomputed p values and ranges are D (derived).

| Outcome | t (P) | df (P) | p printed (P) | p recomputed (D) | p range over t rounding (D) |
|---|---|---|---|---|---|
| CAPS-5 total | 4.32 | 61 | < .001 | 0.00006 | 0.00006 |
| BDI-II | 4.91 | 61 | < .001 | 0.00001 | 0.00001 |
| CANTAB composite | 4.53 | 61 | < .001 | 0.00003 | 0.00003 |
| PAL total errors | 4.01 | 61 | < .001 | 0.00017 | 0.00017 |
| MOT mean latency | 4.50 | 61 | < .001 | 0.00003 | 0.00003 |
| MOT mean error | -1.98 | 61 | .053 | 0.05222 | 0.05165 to 0.05280 |
| RVP mean latency | 2.92 | 60 | .005 | 0.00492 | 0.00486 to 0.00499 |
| RVP total false alarms | -0.37 | 61 | .713 | 0.71266 | 0.70896 to 0.71637 |
| SWM between errors | -3.58 | 61 | < .001 | 0.00068 | 0.00067 to 0.00069 |
| SWM strategy | -5.43 | 61 | < .001 | below 0.00001 | below 0.00001 |

All ten printed p values agree with the recomputed values once the rounding of the printed t is taken into account. For the two rows printed to three decimals with a point value (MOT mean error, RVP total false alarms), the printed p lies inside the recomputed range. For the MOT mean error row, a printed p of .053 corresponds to an unrounded absolute t between 1.9690 and 1.9776 at df 61, and the printed t of -1.98 corresponds to an absolute value between 1.975 and 1.985, so the two intervals overlap.

Effect sizes. For each row, d = t divided by the square root of N (N = 62, or N = 61 for the RVP mean latency row, whose df is 60). The derived values agree with the printed d at two decimals for all ten rows. The SWM between errors row is the closest case: the derived value is -0.4547, which rounds to -0.45, and the printed -0.46 is reached only at the upper end of the t rounding interval.

Interval consistency. Each printed interval is centred on the printed mean within rounding. For the CAPS-5 row, the mean of 3.71 and 10.10 is 6.905, and the implied standard error of the mean change is 1.598, giving t = 4.318, which matches the printed 4.32. The same check passes for the other nine rows within the rounding of their endpoints.

Counts and percentages from the running text. 62 of 85 is 72.9% (printed 72.9%). 85 minus 62 is 23, and 23 of 85 is 27.1% (the text says approximately 27%). 44 plus 41 is 85, 30 plus 32 is 62, and 10 plus 75 is 85. The reliable-change percentages 9.7% and 24.2% of 62 are 6.0 and 15.0 participants, consistent with whole counts.

Nonparametric statistic. The text reports V = 1,520 with r = .56 for CAPS-5 with n = 62 pairs. The rank-biserial correlation 2V/T - 1, where T = 62 x 63 / 2 = 1,953, equals 0.557, which rounds to .56.

Correlations and regression. The CPT correlation of -.43 with p = .015 is consistent with n = 32, giving a p range of .0128 to .0153 over the rounding of r. The SKY correlation of .05 with p = .776 is consistent with n = 30, giving a range of .7728 to .8133. The regression slope of -.25 with p = .047 is consistent with n = 62 (df 60), since p = .047 corresponds to a standardized slope between -0.2538 and -0.2527, inside the rounding interval of -.25. The sample sizes for these three statistics are not printed, so they were recorded as consistent and not entered as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each check: the printed t and df are entered, the two-tailed p is recomputed, and the result is compared with the printed p at the printed number of decimals. No value in the diagram was read from a figure image.

Sensitivity of the MOT mean error row. A printed p of .053 is reproduced for an unrounded absolute t between 1.9690 and 1.9776 at df 61. The printed t of -1.98 is consistent with the overlap of that range and the interval 1.975 to 1.985. The p value stays above .05 across the whole rounding interval, so the significance decision is unchanged.

Sensitivity of the RVP mean latency row. The printed df of 60 implies 61 pairs, while the table note gives N = 62. If df were 61, the recomputed p would be 0.0049 instead of 0.00492, and the recomputed d would be 0.3708 instead of 0.3739. Both values round to the printed .005 and 0.37, so the df difference does not change any printed value at the precision printed.

Sensitivity of the standard error column for d. Under the standard formula for a within-person standardized effect at N = 62, the standard error ranges from 0.127 to 0.141 across the ten rows, while the printed values range from 0.12 to 0.17. The printed confidence intervals imply standard errors of about 0.135 for the CAPS-5 row, 0.128 for the RVP total false alarms row, and 0.143 for the SWM strategy row, using 1.96 as the multiplier. For the RVP total false alarms row, a printed standard error of 0.17 at d near zero corresponds to a sample size near 35 under that formula.

## Falsification Checks & Alternative Explanations

Each of the ten nhst checks was tested against the printed p value. The possible explanations for the discrepancies that were recorded but not counted are listed below.

1. Standard error column for d. The paper does not state which standard error formula was used. Alternatives include a correlation-dependent formula for a different effect-size definition, or a transcription error in the column. No kernel check type recomputes effect-size standard errors, so this was recorded as a discrepancy and not counted.

2. RVP mean latency df of 60 against N = 62. One explanation is one missing pair for that outcome. The text does not report missing data for this outcome. A mismatch that disappears under an undisclosed exclusion is not counted. Another explanation is a difference in how the test was computed. Neither explanation changes a printed value at two decimals.

3. MOT mean error p of .053. The point recomputation gives 0.0522, which is inside the rounding interval of the printed t and rounds to .052 at three decimals rather than .053. The difference is within rounding, and the significance decision does not change, so it was not counted.

4. SWM between errors d of -0.46. The derived value is -0.4547, which is reached only at the upper end of the t rounding interval. This is within rounding and was not counted.

5. The text reports three improvements among seven measures (PAL, MOT latency, RVP latency), and it describes the SWM rows as worsening. The table note gives the convention baseline minus posttreatment. Under that convention a positive value is an improvement, and the sign pattern of the table matches the text. The SWM rows are negative, which matches the worsening described. This is consistent and was not counted.

6. Shapiro-Wilk and Wilcoxon results for CAPS-5 are not recomputed, because no raw data are available in the cache. The V statistic is consistent with n = 62 as stated above.

No discrepancy in this bundle was entered as a check.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the ten printed p values in Table 1, each checked against its printed t and df, with the rounding bounds stated above. The verdict has ten substantive verified checks, which exceeds the minimum of two.

The following were not checked or were checked only for consistency: the standard error column for d (recorded as a discrepancy and not counted), the correlation and regression p values (sample sizes not printed), the Shapiro-Wilk and Wilcoxon statistics (no raw data), the Cronbach alpha values (no item-level data), the figures (not read numerically), the supplementary tables S1 to S7 (not examined), and the ANCOVA results. The paper states that data are available on request, and no raw data were present in the cache.

The verdict describes arithmetic consistency of the printed numbers only. It makes no claim about the trial design, the choice of analyses, or the interpretation of the cognitive findings.
