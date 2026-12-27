# Audit Report: Race differences in the effect of obesity on inflammation among Black and White older adults who quit smoking: a longitudinal analysis of the Health and Retirement study.

- Work ID: `appl-pmc13616042`
- Track: `applied-econ`
- DOI: `10.1093/abm/kaag057`
- PMCID: `PMC13616042`
- Journal: Annals of behavioral medicine : a publication of the Society of Behavioral Medicine

## Target Work & Canonical Source Anchors

The target article reports a longitudinal analysis of Health and Retirement Study respondents who had quit smoking, comparing non-Hispanic White (NHW) and non-Hispanic Black (NHB) older adults. The exposure is an obesity measure (body mass index or waist circumference), the outcome is C-reactive protein (CRP), and the analysis asks whether the association between obesity and CRP change over time differs by race. The analytic sample was built by propensity-score matching at a 1:2 ratio with a logit caliper of 0.5, producing a final dataset of N = 391 (245 NHW and 146 NHB). The canonical source is the PubMed Central JATS full-text record PMC13616042, retrieved from the NCBI efetch endpoint and fixed by SHA-256 digest in the source snapshot. All quoted text, table values and recomputed statistics in this bundle come from that record. The supplementary files cited in the Results were not part of the retrieved record and were not examined.

## Audited Claims & Verbatim Quotes

The examination covered Table 1 (sample characteristics, with sex, education, diagnosis of diabetes, diagnosis of heart condition, and the continuous variables tested by t-test), Table 2 (longitudinal regression estimates for the obesity-by-time and obesity-by-race terms), the Methods sentence describing matching and sample size, the Results sentence on diabetes prevalence by race, and the Abstract sentence on the CRP time coefficient. Verbatim quotes were extracted from the JATS record and stored as locators on each check. The Table 1 education row for the Black group reads, verbatim, "Education ( n , % high school or less) 165 (67.3%) 114 (71.5%)". The Results text reads, verbatim, "a significantly higher proportion of NHB adults had diabetes (47%) compared to NHW adults (22%; p < .001)". The Methods sentence reads, verbatim, "matched 1:2 by specifying a caliper distance of 0.5 on the logit of the propensity scores, creating a final dataset of N = 391 ( n = 245 NHW and n = 146 NHB)".

Twenty-one deterministic checks were submitted. Eight are contingency checks on Table 1 percentages and p-values, one is a claim-consistency flow check on the Black education subtotal, one is a claim-consistency check on the diabetes figure in the text, nine are two-group t-test checks, one is a chi-square statistic check on the sex row, and one is a regression check on the waist-by-race interaction in Table 2. Of these, ten reproduce cleanly and eleven reveal discrepancies.

## Deterministic Forensic Verification

Contingency checks used the chi-square test without continuity correction, matching the printed method in the footnote. The sex row (148 of 245 and 86 of 146, p = 0.77), the diabetes row (54 of 245 and 55 of 146, p = 0.0009), the heart-condition row (82 of 245 and 42 of 146, p = 0.33), the White high-school-or-less percentage (165 of 245, 67.3%), and the four-category education test for both groups (printed p = 0.64) all reproduce at the printed precision. The Black high-school-or-less cell does not: 114 of 146 is 78.1%, not the printed 71.5%, and the two printed sub-rows for that group (grade school 30 and high school 74) sum to 104, not 114. The White college percentage (55 of 245) is printed as 22.5% against an exact value of 22.45%, which rounds to 22.4%. The Black grade-school percentage (30 of 146) is printed as 20.6% against an exact value of 20.55%, which rounds to 20.5%. For both of these last two cells, the printed values are consistent with largest-remainder rounding so that each group's percentages total 100.0; this is a plausible presentation choice and is recorded at tier 3 rather than as a numerical error.

The sex row prints a chi-square of 0.029 beside p = 0.77. Sex is a two-level variable compared across two groups, so the test has one degree of freedom, and 0.029 gives p = 0.865, not 0.77. The printed counts give a chi-square of about 0.086 (derived), which matches the printed p. The mismatch therefore sits in the printed statistic.

Two-group t-tests used 389 degrees of freedom (N minus 2) and two-sided tails, because the footnote states that t-tests were used and the Methods give N = 391. For household income, body weight, waist circumference, cigarettes per day, and time since quitting, the printed t and p agree with each other at the printed precision. For age, BMI, age at starting smoking, and baseline CRP they do not. Age (t = 0.25) implies p = 0.80, not 0.79. BMI (t = -1.78) implies p = 0.076, not 0.11; a p of 0.11 would need |t| of about 1.60. Age at starting smoking (t = 0.76) implies p = 0.45, not 0.43. CRP (t = -2.84) implies p = 0.005, not 0.019; a p of 0.019 would need |t| of about 2.36. The CRP printed t does match a pooled t computed from the printed means and standard deviations, so the mismatch sits in the p-value. Welch t-tests were also recomputed for transparency: the CRP p-value of 0.019 matches a Welch t of about -2.37 with roughly 175 degrees of freedom, and the BMI p of 0.11 does not match a Welch test either (p about 0.076). The four mismatches are therefore not explained by a single consistent test choice.

For the cigarettes-per-day row, the printed t of 1.58 and p of 0.11 agree with each other, but the printed means and standard deviations imply a pooled t of about 1.93. The discrepancy was noted and not sealed, because no kernel binding exists for a t statistic derived from summary moments.

The Table 2 regression check applied the normal reference with the printed estimate (0.005) and standard error (0.006) for the waist-by-race interaction. The implied t lies between 0.69 and 1.00 for the rounding range of both printed values, so the two-sided p must lie between 0.317 and 0.489 for any degrees of freedom. The printed p of 0.16 is outside that range. The other 35 Table 2 rows were swept with the same procedure; all were inside the admissible range, and none was submitted, because the sealing rules require at least two substantive checks per clean result and a bare beta, standard error and p triple does not meet that bar.

Claim-consistency checks compared printed values against the values they describe. The Results text gives 47% of NHB adults with diabetes, while Table 1 prints 55 of 146, or 37.7%, for the same matched sample. The Black high-school-or-less flow check compares the printed total of 114 with its two sub-rows summing to 104.

The Abstract reports a CRP time coefficient of -0.23. Table 2 prints -0.25, -0.29, and -0.25 across its three models, and the Abstract names no model, so no single row could be matched. This was recorded as untested rather than as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram in this bundle traces the path from the canonical source, through the forensic kernel, to the verdict. For the education discrepancy, the counterfactual is simple: changing the printed Black high-school-or-less count from 114 to 104 would make the flow check and the printed count agree, and 104 of 146 is 71.2%, which still differs from the printed 71.5% by a few tenths of a point. A count of 104 therefore does not fully reproduce the printed percentage, so the printed percentage and count cannot both be correct under any single digit correction. The printed chi-square statistic of 5.16 reproduces exactly only for a two-by-two table with the count 114 (p = 0.023 at one degree of freedom), while the printed p of 0.64 reproduces only for a four-category table (chi-square 1.68 at three degrees of freedom). The printed pair of 5.16 and 0.64 fits neither table: 5.16 gives p = 0.16 at three degrees of freedom. It is unsealed because the paper does not state the degrees of freedom or which of the two tables the statistic belongs to.

For the diabetes text claim, the counterfactual is that a value of 37.7% in the text would reproduce the table. A value of 47% would require 69 of 146 NHB adults, which the table does not contain. The discrepancy is 9.3 percentage points, far outside rounding.

For the four t-test mismatches, the counterfactual is the p-value that would reproduce the printed t at 389 degrees of freedom: about 0.80 for age, 0.076 for BMI, 0.45 for age at starting smoking, and 0.005 for CRP. For BMI and CRP the recomputed p-values stay on the same side of 0.05 as the printed values (BMI above, CRP below), so the stated significance decisions are unchanged.

For the waist-by-race interaction, the counterfactual is that a p-value of 0.32 or higher would reproduce the printed estimate and standard error. The printed p of 0.16 would be consistent with an estimate of about 0.008 or a standard error near 0.004. Either alternative leaves the interaction non-significant at 0.05, so the conclusion about race differences in the waist slope is unchanged.

Sensitivity to the degrees-of-freedom choice was checked. Using a Welch test instead of the pooled test changes the age p-value by less than 0.01 and leaves BMI near 0.076 under both methods. The CRP mismatch is the only one where the Welch test reproduces the printed p, and that reproduction reflects a different test than the one the table footnote describes.

## Falsification Checks & Alternative Explanations

Several benign explanations were considered for each discrepancy. For the education subtotal, a missing-data omission could in principle explain a 10-person gap, but the four printed education categories for the Black group sum to exactly 146, so no missing row is implied, and the table prints no missing-data note. A transcription error in one digit is the most likely explanation, but it cannot be confirmed from the record alone.

For the diabetes text, an alternative is that the 47% figure refers to a different sample, such as the unmatched cohort or a different wave. The text places the figure directly after the statement that the matched sample was balanced except for diabetes, which makes the matched sample the more likely reference. The unmatched cohort is not reported in the record, so this alternative could not be tested.

For the t-test mismatches, the main benign explanation is a different test, such as Welch's unequal-variance test, or a different denominator. The Welch test reproduces the CRP p-value but not the printed t, and it reproduces neither the BMI nor the age p-value. A rounding explanation was also checked: rounding the printed t to two decimals changes the p-value by less than 0.01 for each row, which cannot account for the BMI or CRP differences.

For the matching ratio, the Methods say the sample was "approximately matched 1:2", while the final counts give a ratio of 1.68 to 1. This is consistent with approximate matching under a caliper, and it was recorded as untested rather than as an error.

For the Abstract CRP coefficient, the value -0.23 could match a model not printed in Table 2, such as one with different covariates. The Abstract does not identify the model, so no discrepancy is asserted.

## Limitations & Scope of Verdict

The verdict is limited to the printed values in the JATS full-text record. The supplementary tables cited in the Results were not retrieved and were not examined. Table 2 regression rows were checked only for admissible ranges, because the printed degrees of freedom were not reported, so only the waist-by-race row could be tested against an exact reference. The chi-square statistics for diabetes (11.11) and heart condition (0.93) agree with their printed p values at one degree of freedom. The education statistic is unsealed for the reason given above. The two-group t-tests assume pooled variances and 389 degrees of freedom, as the footnote and sample size indicate; the Welch alternative is reported for transparency only.

The findings describe arithmetic and internal consistency of the printed tables and text. They do not assess the study design, the choice of covariates, the propensity model, or the causal interpretation. The headline conclusions about the race difference in obesity-related CRP change and about the absence of a race-by-obesity interaction on the change slope are not altered by the discrepancies found, because the only affected interaction p-value is non-significant under both the printed and the recomputed values. The verdict therefore assigns a table-arithmetic severity and does not affect the headline.
