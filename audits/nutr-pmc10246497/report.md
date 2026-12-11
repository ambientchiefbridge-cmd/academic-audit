# Audit Report: Associations of Gestational Perfluoroalkyl Substances Exposure with Early Childhood BMI z-Scores and Risk of Overweight/Obesity: Results from the ECHO Cohorts.

- Work ID: `nutr-pmc10246497`
- Track: `nutrition-epi`
- DOI: `10.1289/ehp11545`
- PMCID: `PMC10246497`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

- `pmc_pmc10246497` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10246497&retmode=xml` (SHA-256: `5d1894a71ff30ecd4a811795644fd930f5f43eed538f064c5062ac1029d137c3`)

The target is a 2023 pooled analysis of eight ECHO cohorts (1,391 mother-child pairs) relating maternal serum or plasma PFAS during pregnancy to child BMI z-scores and overweight/obesity at 2 to 5 years. The paper has no trial registration. Its main tables are Table 1 (cohort characteristics, counts and percentages), Table 2 (linear mixed model estimates per doubling of PFAS), Table 3 (modified Poisson relative risks), and Tables 4 and 5 (Bayesian weighted sums). The supplement (Tables S1 to S28) was not retrieved, so no check depends on supplementary material. All numbers in this report are printed in the paper text or tables, or derived by the auditor from those printed values. No value was read off a figure image; Figures 1 to 4 were not used for any number.

## Audited Claims & Verbatim Quotes

Claim A (Table 1, printed): the sex of the child is listed as male 684 (49.2) and female 707 (50.8) across eight cohorts with cohort totals 303, 155, 92, 28, 105, 424, 90 and 194. The Statistical Analyses section states that a complete case analysis was performed.

Claim B (Results text, printed): "PFOS had the largest risk ratio (RR) ( RR = 1.12 ; 95% CI: 1.01, 1.24)". The fifth-quintile risk ratio for PFUnDA is given as "51% (95% CI: 1.05, 2.16)" higher risk. The NMFOSAA fifth-quintile ratio in the same sentence is 33% (95% CI: 0.98, 1.80).

Claim C (Table 2 and Results text, printed): "Notably, PFHxS had the strongest association with BMI z -scores ... [ β = 0.07 ; 95% confidence interval (CI): 0.01, 0.12]." The Methods state that the models were "multivariable linear mixed models" estimating the difference in BMI z-score per doubling.

## Deterministic Forensic Verification

Check 1 (`contingency`, Table 1 sex by cohort). Male and female counts by cohort were entered as a 2 by 8 table. Male cells sum to 684 and female cells to 707 (derived), matching the printed totals. Each cohort column equals male plus female, and the column sums are 303, 155, 92, 28, 105, 424, 90 and 194, which total 1,391 (derived). The printed percentages 49.2 and 50.8 reproduce from 1,391 (derived 49.17% and 49.83% rounded at one decimal to 49.2 and 50.8). The counts are integers, so no rounding bounds are needed. Result: REPRODUCED_CLEAN.

Check 2 (`table_ratio_and_subgroup`, overall PFOS RR). The geometric midpoint of the printed CI, the square root of 1.01 times 1.24, is 1.1190 (derived). It rounds to the printed 1.12. The log-scale standard error is 0.0523 and the implied z is 2.165 (derived). No p-value is printed for this estimate. Result: REPRODUCED_CLEAN.

Check 3 (`table_ratio_and_subgroup`, fifth-quintile PFUnDA RR in the text). The square root of 1.05 times 2.16 is 1.5060 (derived), which rounds to the printed 1.51. The same procedure for the NMFOSAA fifth-quintile value (0.98 to 1.80) gives 1.3282 (derived), which rounds to 1.33. Result: REPRODUCED_CLEAN for the PFUnDA value.

Check 4 (`regression_consistency`, overall PFHxS coefficient). The CI midpoint is 0.065 (derived), which rounds to the printed 0.07 and lies within the printed interval. Endpoint rounding of plus or minus 0.005 keeps the midpoint between 0.060 and 0.070 (derived). The implied SE is 0.0281 and the implied z is 2.495 (derived). Result: REPRODUCED_CLEAN.

Discrepancies observed but not counted. First, Results state "1,391 child BMI measurements" while also reporting 272 children with more than one measurement. If every child had at least one measurement, the measurement count is at least 1,663 (derived), so the 1,391 figure cannot be a measurement count. Second, the text gives "373 (21.0%) children were overweight or obese". 373 divided by 1,391 is 26.8% (derived). A 21.0% share implies a denominator between 1,772 and 1,780 (derived), which is not stated in the paper. Third, the text says all seven PFAS are associated with slightly higher BMI z-scores, but overall PFDA in Table 2 is 0.00 (-0.05, 0.06). Fourth, the text gives sex-interaction p values as greater than 0.59, while the NMFOSAA entry in Table 2 is 0.589 (printed). Fifth, the PFOA male and female rows in Table 2 are identical (0.04, -0.04 to 0.11) with an interaction p of 1.000. Those values are internally consistent with equal estimates (derived), so no defect is recorded. Sixth, the text names PFNA among the strongest positive Bayesian associations with BMI z-score, but Table 4 gives PFNA 0.01 and PFHxS 0.04 (printed). None of these is recorded as a verdict finding.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The reproduction question for the three ratio and coefficient checks is whether the printed point estimate sits where the printed confidence interval places it on the scale the model uses. For the ratio estimates the scale is log, so the check uses the geometric midpoint. The diagram shows the path from printed intervals to midpoints and back to the printed point estimates. For the PFOS ratio the midpoint is 1.1190 (derived) against a printed 1.12, a difference of 0.0010 (derived). For the PFUnDA fifth-quintile ratio the midpoint is 1.5060 (derived) against a printed 1.51, a difference of 0.0040 (derived). For PFHxS on the linear scale the midpoint is 0.065 (derived) against a printed 0.07, a difference of 0.005 (derived). Each of these differences is within the bounds from rounding the printed endpoints to two decimals, which is the sensitivity range used here.

For Table 1 the counterfactual is the change that would be required to break the margins. Changing any single male or female cohort cell by one would move a row total or column total off its printed value, so the printed margins constrain every cell that is printed. The reproduction is exact for integers and needs no tolerance.

No counterfactual value is asserted for the 21.0% figure. Its implied denominator range of 1,772 to 1,780 (derived) is reported only to show that the printed percentage and the printed count are not computed on the same base.

## Falsification Checks & Alternative Explanations

Each check listed a methods quote used to confirm that the statistical method matches the test used. The complete case analysis statement applies to Table 1 and to the overall counts. The modified Poisson sentence applies to the PFOS and PFUnDA ratios. The linear mixed model sentence applies to the PFHxS coefficient. For the ratios, a possible alternative is that the printed intervals were computed on a different scale, such as additive or from a model with a different variance estimator. The log-scale midpoint reproduces the printed point estimates, which argues against that alternative for these three values, but the paper does not state the variance estimator used for the intervals, so the match is evidence of internal consistency only.

Alternative explanations for the text-level observations were considered. The 1,391 measurement count and the 373 denominator may both reflect a wording error rather than a numerical error, since the Methods define 1,391 as a count of mother-child pairs. Because the paper does not define the denominator for the 373 figure, no verdict was recorded. The PFDA and NMFOSAA wording differences are minor and within the printed interval widths, so no finding is recorded.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 margins, three printed ratio intervals (PFOS overall and PFUnDA and NMFOSAA fifth quintile), and one printed linear coefficient interval (PFHxS overall). It is REPRODUCED_CLEAN for those checks. It does not cover the Bayesian analyses (Tables 4 and 5), the quintile results in Figures 3 and 4, the sensitivity analyses reported only as supplementary tables, or any p-value reproduction, since few p-values are printed. The supplement was not retrieved, and checks that depend on it were not run. The author's dataset and code were not available. The verdict states only what the printed numbers permit, and it does not evaluate study design or confounder selection.
