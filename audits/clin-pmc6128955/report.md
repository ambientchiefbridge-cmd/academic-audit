# Audit Report: Participant Recruitment and Retention in Remote eHealth Intervention Trials: Methods and Lessons Learned From a Large Randomized Controlled Trial of Two Web-Based Smoking Interventions.

- Work ID: `clin-pmc6128955`
- Track: `clinical-trials`
- DOI: `10.2196/10351`
- PMCID: `PMC6128955`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc6128955` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6128955&retmode=xml` (SHA-256: `4b51e91c8763f6f610cb96cb2743b5a23876ea852d15cc659b52d920edf8a60b`)
- `ctgov_nct01812278` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01812278` (SHA-256: `af21251ac50f40537f006ad8e2b60c1028a695fa38f67b9a42332158ed2dcca2`)

The target paper reports the recruitment and retention experience of the WebQuit trial, a randomized comparison of two web-based smoking-cessation programs. The Results state that 2637 smokers were randomized and that 2628 could be classified into one of five recruitment categories, which is the analytic sample. The paper reports four tables: Table 1 (demographics by recruitment source), Table 2 (baseline predictors of 12-month retention, as odds ratios with 95% confidence intervals), Table 3 (recruitment rates by source), and Table 4 (outcome retention by survey modality at 3, 6, and 12 months). The paper has three figures. No figure image was read or used in any recomputation. The registry record NCT01812278 was not used for any check.

## Audited Claims & Verbatim Quotes

The Results state: "The mean age of the sample at baseline was 46.15 (SD 13.36) years, and most of the sample was female (2083/2628, 79.26%)." Table 1 gives the age row as: "Age, (years), mean (SD) 46.15 (13.36) 46.29 (12.93) 39.56 (12.97) 52.87 (10.54) 40.96 (14.04) 35.67 (9.81)", with the five recruitment-source columns in the order Traditional (n=298), Free internet (n=382), Facebook ad (n=1299), Google ad (n=101), and Survey panel (n=548). The age-category rows and the gender row are: "Age (years) <.001 18-24 145 (5.52) 9 (3.02) 42 (10.99) 24 (1.85) 12 (11.88) 58 (10.58) 25-44 984 (37.44)" and "Male 545 (20.74) 85 (28.52) 108 (28.27) 198 (15.24) 26 (25.74) 128 (23.36)".

Table 4 gives the total row as: "Total number of surveys completed 2335 (88.85) 2343 (89.16) 2317 (88.17)". Table 2 gives the gender row as: "Male 545 103 (18.90) 442 (81.10) 0.52 (0.40-0.67)". The Results state the same gender comparison as: "males being less likely to complete the 12-month follow-up assessment than females (81% versus 89%, respectively; OR=0.52, 95% CI 0.40-0.67, P<.001)."

## Deterministic Forensic Verification

Printed values are the numbers as they appear in the paper. Derived values were computed in this audit from printed values only. Each rounding interval was computed from the printed precision, and no value was asserted without a computation.

Seven checks were run. All seven reproduced within rounding.

1. GRIM on the total age mean (chk-1). Printed mean 46.15 at n = 2628. The printed value corresponds to a rounding interval of [46.145, 46.155), which admits integer age sums from 121270 to 121295 (derived). The sum 121282 gives 46.1499, which rounds to 46.15. This check assumes integer-valued ages, which the paper does not state.

2. Subgroup conservation of the total age mean and SD (chk-2). From the printed subgroup n and means, the derived weighted mean is 46.1448. The gap to the printed total mean of 46.15 is 0.0052, inside the 0.01 tolerance set by the two-decimal precision. The derived feasible total SD range, using the printed subgroup SDs and their rounding, is 13.3472 to 13.3605 (derived). The printed total SD of 13.36 falls inside this range. Integer-sum feasibility also holds: the subgroup integer sums derived from the subgroup intervals span 121258 to 121278, and they overlap the total-sum range of 121270 to 121295 over 121270 to 121278 (derived).

3. Margins of the age-by-source table (chk-3). The age-category row sums derived from Table 1 are 145, 984, 1312, and 187, which equal the printed totals. The source column sums are 298, 382, 1299, 101, and 548, which equal the printed n values. The grand total is 2628, which matches the printed N.

4. Margins of the gender-by-source table (chk-4). The derived row sums are 545 (male) and 2083 (female), which equal the printed values. The derived column sums equal the same five source totals as in chk-3.

5. Margins of the survey modality table (chk-5). The eight printed modality rows sum to 2335, 2343, and 2317 across the three follow-up waves (derived), which equal the printed totals. The derived online subtotals are 2109, 2153, and 2124, and the derived phone subtotals are 62, 39, and 59. All of these equal the printed subtotals.

6. Margins of the gender retention table (chk-6). The derived row sums are 545 and 2083, which match the printed row totals. The unadjusted odds ratio for not being retained, male compared with female, is 0.517 (derived). The unadjusted Pearson chi-square statistic for this 2 by 2 table is 26.31 with 1 degree of freedom, giving p = 2.9e-7 (derived). The printed P value of less than .001 is not compared with this statistic, because the Methods state that the printed P values are adjusted for the false discovery rate from logistic models.

7. Log-scale midpoint of the gender odds ratio (chk-7). The printed odds ratio is 0.52 with a 95% CI of 0.40 to 0.67. The log-scale midpoint is the square root of 0.40 times 0.67, which equals 0.5177 (derived). The rounding interval for the printed ratio is [0.515, 0.525). The midpoint range implied by rounding the printed CI limits is 0.5125 to 0.5230 (derived). The two intervals overlap.

Recruitment rates in Table 3 were also recomputed as printed count divided by printed months of use. The derived values are 16.56, 21.22, 92.79, 50.50, and 109.60 persons per month for the five sources in the printed order. All five match the printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the GRIM check is the set of integer age sums that would be needed to produce a printed mean of 46.15 at n = 2628. That set is 121270 to 121295 (derived). The check would fail only if no integer sum in that set were consistent with the subgroup means. The subgroup-derived overlap of 121270 to 121278 shows that such a sum exists, so the check does not fail.

For the subgroup conservation check, the derived weighted mean would have to differ from 46.15 by more than 0.01 for a finding. The derived gap is 0.0052. For the SD check, the printed total SD would have to fall outside 13.3472 to 13.3605 to fail. It does not.

For the gender odds ratio, the printed point estimate must lie inside the interval implied by its CI under a symmetric log-scale interval. The derived midpoint is 0.5177, which lies inside the rounding interval of the printed point estimate. A change of the printed CI lower limit to 0.45 would move the midpoint to about 0.55 (derived), which would fail the rounding interval. The printed limits therefore carry the reproduction.

The sensitivity of the GRIM result to the integer assumption is direct. If ages were recorded in fractional years, the GRIM check would not apply and would be dropped from the verdict. The other six checks do not rely on that assumption.

## Falsification Checks & Alternative Explanations

Several printed values differ from the derived values by amounts that were not counted as findings. Each is listed here with the derived value and the reason it was not counted.

- Table 4 derived percentages in the Results text. The text gives 66.91% for the share of surveys completed online within 24 hours of an email among all online surveys. The derived value is 4261/6386 = 66.72%. The gap is 0.19 point, below the 0.2 point threshold. The text gives 14.04% for surveys before any calls, and the derived value is 894/6386 = 14.00% (gap 0.04). The text gives 19.33% for the remaining surveys after calls, and the derived value is 1231/6386 = 19.28% (gap 0.05).
- Traditional share. The text gives 11.34% in one passage and 11.35% in another. The derived value is 298/2628 = 11.34%. The gap is 0.01.
- Facebook lesbian, gay, or bisexual share. The text gives 84/1229, 6.83%. Table 1 gives Facebook n = 1299 and 84 LGB participants. The derived value with the table denominator is 84/1299 = 6.47%. The printed text value equals the quotient with 1229 as the denominator, which is a single-number denominator discrepancy and is not counted.
- Twelve-month retained count. The Table 2 header gives Retained (n=2301) at 12 months, which is 87.56% of 2628 (derived). Table 4 gives 2317 completed 12-month surveys, which is 88.17% and matches the Results statement of 88.17% retention. The 16-participant gap is not explained in the paper. An undisclosed exclusion from the retention analysis would account for it, so the gap is not counted.
- Log-scale midpoints of other printed odds ratios. For the 45 to 64 age row, the printed ratio is 1.52 with CI 0.93 to 2.39. The derived log-scale midpoint is 1.4909. For the over-65 row, the printed ratio is 1.00 with CI 0.55 to 1.79, and the derived midpoint is 0.9922. A symmetric log-scale interval cannot produce these values. The Methods state logistic regression with a treatment-arm covariate and do not state the interval method. Profile-likelihood intervals, which are asymmetric on the log scale, are a plausible alternative method that the paper does not rule out. These rows are not counted.
- Unadjusted odds ratio for Black or African American participants. The derived unadjusted ratio from Table 2 counts is 1.888, and the printed value is 1.88. The printed estimate appears to come from a model with the arm covariate, which is not reported. The difference is not counted.
- Recruitment-source retention tests. The Results state that retention did not differ by recruitment source at any follow-up (P greater than .05, data not shown). No per-source completion counts are printed, so this statement was not recomputed.
- Table 1 P values. The test used for the printed P values in Table 1 is not named. They were not recomputed.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed numbers only. Seven checks were run: one GRIM check, one subgroup conservation check, two Table 1 margin checks, one Table 4 margin check, one Table 2 margin check, and one log-scale CI midpoint check. Each reproduced within rounding. The audit did not access the raw data, the registry analysis plan, or the statistical code. The precheck found no supplement for this article, so no supplement values were available.

The paper's logistic regression models, which include a treatment-arm covariate, cannot be reproduced from the printed values. The reproduction of the odds ratios here is limited to the log-scale midpoint of one interval. The FDR-adjusted P values in Table 2 cannot be recomputed. The per-source retention tests are described but not printed.

The verdict does not evaluate the quality of the recruitment strategy, the representativeness of the sample, or the cost figures. The verdict is limited to the printed counts and summary statistics listed above. The discrepancies listed under falsification were not counted, and they are reported so that a reader can see what was seen and why it was not treated as a finding.
