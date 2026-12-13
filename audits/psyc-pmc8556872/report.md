# Audit Report: Initial impact of the COVID-19 pandemic on college student mental health: A longitudinal examination of risk and protective factors.

- Work ID: `psyc-pmc8556872`
- Track: `psych-behavior`
- DOI: `10.1016/j.psychres.2021.114254`
- PMCID: `PMC8556872`
- Journal: Psychiatry research

## Target Work & Canonical Source Anchors

The target is a 2021 Psychiatry research article that reports anxiety and depression symptom severity in a convenience sample of University of Nevada, Reno students at four time points between August 2019 and April 2020. The analytic sample at the April 2020 follow-up is n = 205, as printed in the Table 1 caption. The canonical source is the PMC JATS XML record, source id `pmc_pmc8556872`, with the SHA-256 digest recorded in the bundle snapshot.

The audit used the cached full text and the five printed tables (Table 1 for cutoff prevalence, Table 2 for pairwise comparisons, Tables 3 and 4 for regression output, and Table 5 for descriptive counts). Figures 1 and 2 are line plots without printed values, so no value was read from either figure image. No supplementary file is attached to this record. The inferential statistics that could be recomputed from printed values were the repeated-measures F-tests on symptom severity, two independent-samples t-tests on COVID-19 disruption and health impact, and the post-pandemic cutoff overlap in Table 1.

## Audited Claims & Verbatim Quotes

The five recomputed statistics are drawn from these printed passages. Each locator in `proof.json` was generated with `desk.py quote`.

- Depression repeated-measures test: F (3, 167) = 22.90, p < .001, with partial eta squared printed as 0.29.
- Anxiety repeated-measures test: F (3, 167) = 13.00, p < .001, with partial eta squared printed as 0.19.
- Financial impact t-test: t (202) = -2.08, p = .039.
- Own-health impact t-test: t (202) = -2.78, p = .006.
- Table 1, post-pandemic row for the union of cutoffs: GAD-7 at or above 10 is 105 (51.2%), PHQ-9 at or above 10 is 121 (59%), both is 88 (42.9%), and either is 138 (67.3%), with n = 205.

## Deterministic Forensic Verification

Check `chk-1` (nhst, F). The stated F(3, 167) = 22.90 gives an upper-tail p of about 1.8 x 10^-12, which satisfies the printed p < .001. The partial eta squared derived from the same F and degrees of freedom is 3 x 22.90 / (3 x 22.90 + 167) = 0.291, which rounds to the printed 0.29.

Check `chk-2` (nhst, F). The stated F(3, 167) = 13.00 gives an upper-tail p of about 1.1 x 10^-7, which satisfies p < .001. The derived partial eta squared is 39.00 / (39.00 + 167) = 0.189, which rounds to the printed 0.19.

Check `chk-3` (nhst, t). The two-tailed p for t = 2.08 with 202 degrees of freedom is 0.0388, which rounds to the printed .039.

Check `chk-4` (nhst, t). The two-tailed p for t = 2.78 with 202 degrees of freedom is 0.0059, which rounds to the printed .006.

Check `chk-5` (contingency). Table 1 gives GAD-7 at or above 10 as 105 and PHQ-9 at or above 10 as 121, with both as 88 and either as 138. The derived 2 x 2 table is therefore both 88, GAD-7 only 17, PHQ-9 only 33, and neither 67, which sums to 205. The printed either count of 138 equals 88 + 17 + 33. The printed percentages 51.2, 59, 42.9 and 67.3 each equal the count divided by 205 at one decimal place.

Other printed percentages in Table 1 for the pre-pandemic column were recomputed as a consistency check but were not counted. Those results are listed in the falsification section below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the reported p-values, F statistics, t statistics, degrees of freedom, means, standard deviations and counts. Derived values are the recomputed p-values, partial eta squared values, the 2 x 2 cell counts, and the t statistics computed from printed means and standard deviations. No value was read from a figure.

The t-tests have 202 degrees of freedom, which corresponds to a total of 204 respondents under the independent-samples formula, while the paper reports n = 205. Group sizes are not printed. For the financial-impact comparison, a split of 157 women and 47 men, which matches the printed 76.6 percent female share, gives a Student t of about 2.19 and a two-tailed p of about 0.030. The printed t of 2.08 is reproduced only under a markedly more unequal split of roughly 163 and 41. This discrepancy does not change the decision at p < .05, so it was not counted as a finding.

For the disruption comparison with printed t = 2.32, the two-tailed p over the rounding range of t from 2.315 to 2.325 is between 0.0211 and 0.0216. The printed p = .022 therefore sits just outside that range by 0.001. Again the decision is unchanged, so it was not counted.

## Falsification Checks & Alternative Explanations

Several printed numbers were recomputed and did not match at the printed precision. They were recorded and excluded from `checks` under the audit rules for rounding, truncation, and single-value typos.

In Table 1, the pre-pandemic PHQ-9 cell reads 75 (27.1%). Under n = 205, 75 gives 36.6 percent. The Venn relation among the printed GAD-7 count (67), both count (56) and either count (87) implies 76 for PHQ-9, which gives 37.1 percent. No count at n = 205 gives 27.1 percent. The printed value is within 0.2 points of 75 out of 278, the number of students who completed the six-month follow-up in the Methods (75 of 278 gives 27.0 percent), but the paper does not state that denominator for Table 1. The cell is treated as a single-value typo that the other cells contradict, and it is not counted.

The pre-pandemic item 9 cell reads 25.0 percent, while 51 of 205 gives 24.9 percent. The gap of 0.12 points is inside the rounding tolerance, so it was not counted.

The text gives 128 students, or 62.1 percent, below the PHQ-9 cutoff before the pandemic. Table 1 implies 130 below the cutoff, and 128 of 205 is 62.4 percent. The percentage matches a denominator of 206 rather than 205. The text also gives 137 (66.5 percent) below the GAD-7 cutoff, while Table 1 implies 138 (67.3 percent). The text value of 137 is one lower than the Table 1 implication, and 66.5 percent matches 137 of 206.

In the Table 5 descriptive rows, two printed percentages do not match their counts under n = 205. The sanitizer count of 55 should read 26.8 percent rather than the printed 6.8, and the face-covering count of 98 should read 47.8 percent rather than the printed 7.8. Both printed values match a dropped leading digit, so they are recorded as printed-truncation patterns. The Table 5 row for others I know sums to 204 rather than 205, which may reflect one missing response that the paper does not state.

The text reports 93.3 percent for education impact, where 191 of 205 gives 93.2 percent, and 94.7 percent for worry about others, where 194 of 205 gives 94.6 percent. Both differences are inside the rounding tolerance. The text reports 89.8 percent for worry about education, where 185 of 205 gives 90.2 percent. The printed value matches 185 of 206, so the denominator would need to be 206. This is recorded as a discrepancy and not counted.

The Discussion states that PHQ-9 and GAD-7 scores increased by approximately four points between February and April. The Table 2 comparisons imply an increase of about 3.5 points for PHQ-9 and about 2.4 points for GAD-7. This is a narrative approximation and was not counted.

The limitations section states that 76.2 percent of the sample was female, while the Participants section gives 76.6 percent. With n = 205 the attainable shares near that value are 76.1 and 76.6, so 76.2 is not an exact share of the printed n. The difference is under the rounding tolerance and was not counted.

The regression tables print R-squared and adjusted R-squared values without the regression sample size or the number of predictors. Those values were not recomputed as a check. The adjusted values are consistent with a single regression sample size for a range of predictor counts, but the sample size is not printed, so no deterministic regression check was run.

## Limitations & Scope of Verdict

The verdict covers five recomputed statistics: two repeated-measures F-tests, two independent-samples t-tests, and the post-pandemic 2 x 2 overlap derived from Table 1. Each recomputation used only numbers printed in the paper and the arithmetic stated above. The verdict does not evaluate the study design, the sampling, the measurement instruments, or the causal interpretation the authors draw from observational data.

The audit did not read values from Figures 1 and 2 and did not recompute the regression models, since their sample sizes and predictor counts are not printed. The independent-samples t-tests were recomputed under an assumed group split that the paper does not report, so the financial and disruption comparisons are reported only as sensitivity ranges. The discrepancies listed in the falsification section were observed but not counted as findings, under the audit rules for rounding, truncation, single-value typos, denominators the paper does not disclose, and mismatches that do not change a significance decision.
