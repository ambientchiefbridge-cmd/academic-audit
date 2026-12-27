# Audit Report: The influence of physical exercise on emotional management ability in college students: A serial mediation model of exercise adherence and psychological resilience

- Work ID: `educ-pmc12599973`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0334288`
- PMCID: `PMC12599973`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12599973` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12599973&retmode=xml` (SHA-256: `7971c270ceb521c878a8abc8a10fdabf3f91db0eb23f72d5fd60fb86e2340234`)

The target is a cross-sectional survey of 11,388 Chinese university students, collected electronically in September 2024 (Methods). The paper fits a serial mediation model (PROCESS Model 6, bootstrap) with exercise adherence (EA) and psychological resilience (PR) as mediators between physical exercise (PE) and emotional management ability (EMA). It prints seven tables. Tables 1 to 7 were read from the JATS XML record above, and the two figures were not read for numbers. The supplement was not retrieved.

## Audited Claims & Verbatim Quotes

The audited items are: the gender and grade counts and percentages in Table 1; the overall and subgroup means and standard deviations in Table 3, and the overall EA standard deviation stated in the Results text; the coefficients, standard errors and t values of the three regression models in Table 5; and the bootstrap estimates and confidence intervals in Table 7. The verbatim passages for each sealed check are stored in the `source_locator` and `additional_locators` fields of `proof.json`. They are not repeated here.

## Deterministic Forensic Verification

Fourteen checks were sealed. Five fail and are sealed as FINDING_CONFIRMED. Nine reproduce.

Sealed failures:

- chk-1 (Table 5, PR model, Gender row): beta -0.661 and t -7.299 imply a standard error of 0.0906. The printed standard error is 0.906. Kernel verdict: REGRESSION_CI_STAT_IMPOSSIBILITY. Severity tier 2. Gender is a covariate in this model, so the headline is not affected.
- chk-2 (Table 7, Direct Effect): the printed interval [-0.013, -0.050] has its bounds reversed and excludes the estimate -0.009. Kernel verdict: REGRESSION_CI_STAT_IMPOSSIBILITY. Severity tier 2. The direct effect is not part of the headline mediation claim.
- chk-3 (Table 1, Gender rows): male 4134 plus female 7255 is 11389, but the printed total is 11388. Kernel verdict: SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY. Severity tier 2. The Table 2 male cells sum to 4133, which matches the total.
- chk-4 (Results text against Table 3): the text gives the overall EA standard deviation as 9.903. Table 3 prints 9.093. Kernel verdict: CLAIM_CONSISTENCY_MISMATCH. Severity tier 2. The digits are transposed.
- chk-5 (Table 3, EA by grade): the grade-weighted mean is 50.2216 and the pooled standard deviation is 9.0886. The printed overall values are 50.219 and 9.093. Kernel verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. Severity tier 3. The mean gap is 0.0026, about five half-units at three decimals.

Reproduced checks: chk-6, chk-7 and chk-8 (gender subgroup means and standard deviations for EMA, EA and PR); chk-9 (grade subgroups for EMA, gap 0.0007, which is inside two half-units); chk-10 to chk-14 (Table 5 coefficient, standard error and t triples for PE, EA and PR in the EMA model and the PR model).

Rows run and not sealed, with the reason:

- Table 2 chi-square values. The printed chi-square for gender is 1929.019 and for grade 223.091. The printed counts give 1527.28 and 47.09 by Pearson's test (computed with scipy). Both values give p below 0.001. The printed Cramer's V values (0.412 and 0.099) match the printed chi-square values, not the counts. No kernel field tests the statistic itself, so this is reported here and not sealed.
- Table 2 percentages. Each reproduces on the printed Table 1 denominators (4134 male, 7255 female) and on the male sum of 4133. Checked by hand.
- Table 3 F and eta-squared. The eta-squared values reproduce from the printed F values and degrees of freedom. The gender F of 0.938 gives p of 0.333, as printed. Checked by hand.
- Table 4 correlation of PE and EMA (r = 0.164, n = 11,388). It gives t of 17.74, against 17.773 in Table 6. Checked by hand.
- Table 5 model fit. The EMA model (R = 0.566, R-squared = 0.32, F = 1071.485) is consistent with five predictors and n = 11,388. The EA and PR models are consistent in the same way. Checked by hand.
- Table 5 against Table 6, grade term in the EMA model. Table 5 prints B = 0.006 and Table 6 prints 0.005, both with t = 0.107. Both are consistent with the printed standard error within rounding. The two values differ by 0.001, which is exactly two half-units, so the matched check was not run.
- Table 7 path sums. The direct effect and indirect effect sum to the total effect (-0.009 + 0.053 = 0.044). The three specific indirect paths sum to 0.054 against 0.053 printed. Both are inside rounding.
- Table 6. The column layout is not clear in the flattened record, so only the Model 3 column (which matches Table 5) was used.

Counts: 14 checks sealed, 5 failing, 9 reproducing. Of the printed values checked by hand, none depends on figure images.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, beta and t together fix the standard error at 0.0906 (0.661 / 7.299, derived). Rerunning the kernel with 0.0906 passes. For chk-2, a normal interval built from the printed bootstrap standard error of 0.002 gives -0.009 plus or minus 1.96 times 0.002, which is [-0.013, -0.005] after rounding. The printed upper bound -0.050 would read as -0.005 in that case. For chk-3, 11,388 minus 7,255 gives 4,133, the value that the male cells in Table 2 sum to. For chk-4, the pooled standard deviation from the gender split is 9.093, which matches Table 3. For chk-5, the grade-weighted mean would need to be 0.0026 lower to match the printed 50.219.

## Falsification Checks & Alternative Explanations

- chk-1. An alternative is that the standard error is correct and beta or t is misprinted. That would require beta near -6.6 or t near -0.73. Neither value is printed, and both printed values agree with a standard error of 0.0906. The rerun with 0.0906 passes.
- chk-2. The paper says bootstrap, which can give asymmetric percentile intervals. A percentile interval cannot have its lower bound above its upper bound, and this one also excludes the estimate. The normal reading gives [-0.013, -0.005]. The direct effect remains negative and its interval remains below zero under either reading, so the significance wording is not changed.
- chk-3. The female count 7255 matches the female cells of Table 2 (6139 + 818 + 298). Unanswered items would lower the gender sum, not raise it, and the paper states 11,388 valid data points. No benign reading of the one-student excess was found. A rerun with 11,389 would contradict the printed total.
- chk-4. The Table 3 value reproduces from the gender split. The text value does not reproduce from either split, so the text is the discrepant value.
- chk-5. The paper says data were retested or deleted before analysis but prints no EA-specific n. The gender split reproduces the overall mean and SD exactly on n = 11,388, which suggests the overall used the full sample. If some grade-level EA scores were excluded, that would explain the gap, but the paper does not say so. This is the least certain of the five findings and is recorded as provisional at severity tier 3.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and it is provisional. It rests on five kernel failures, all in printed numbers, and nine reproduced checks. It does not test the survey data, the measures, the PROCESS specification, or the bootstrap procedure. The chi-square statistics in Table 2 are reported but not sealed. The supplement was not retrieved, and the figure images were not read. Table 6 has an unclear column layout, so only its Model 3 column was tested.
