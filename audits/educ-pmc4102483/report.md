# Audit Report: Genetic variation associated with differential educational attainment in adults has anticipated associations with school performance in children

- Work ID: `educ-pmc4102483`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0100248`
- PMCID: `PMC4102483`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The target is a 2014 study that tested whether an unweighted allele score built from three SNPs (rs9320913, rs11584700, rs4851266), chosen from a large GWAS of adult educational attainment, is associated with key stage 3 national test results at age 13 to 14 in the ALSPAC cohort. The English analysis includes 5,979 children and the mathematics analysis 6,145. The canonical source is the JATS XML full text, registered as `pmc_pmc4102483`. The audit used the single regression table (Table 1) and the Results and Methods prose. The supplementary tables (S1 to S4) and the two figures were not available or not read, and no value in this report comes from a figure. No individual-level ALSPAC data were available, so every check works from printed summary statistics. Values are labelled printed when they appear in the paper and derived when I computed them from printed values.

## Audited Claims & Verbatim Quotes

Table 1 reports OLS coefficients, 95 percent confidence intervals, p-values and sample sizes for the English and mathematics z-scores against the allele score. The Results state that "English z-score was associated with the unweighted allele score" with a coefficient of 0.041 SD (95 percent CI 0.020, 0.063), p = 0.0002, and that the mathematics coefficient is 0.028 SD (95 percent CI 0.007, 0.050), p = 0.0103. The sex difference in English is 0.433 SD (95 percent CI 0.395, 0.470). The Results also state that a 58.3 percent share of participants had mothers in the discovery study, which the text gives as "3617 out of the 6208 children".

The audited claims are that each printed p-value agrees with its printed interval and coefficient, that the sex-difference p-values agree with their intervals, and that the 58.3 percent share follows from the stated counts.

## Deterministic Forensic Verification

Five checks were run, and all five returned REPRODUCED_CLEAN.

1. `chk-1-table1-english-all-nhst` (nhst). The standard error derived from the printed interval is 0.010969 (derived). The derived t is 3.7377 at 5,975 degrees of freedom, and the derived two-tailed p is 0.000187 (derived), against printed 0.0002.
2. `chk-2-table1-math-all-nhst` (nhst). The derived standard error is 0.010969 and the derived t is 2.5526 at 6,141 degrees of freedom. The derived p is 0.010716 (derived), against printed 0.0103.
3. `chk-3-sex-math-nhst` (nhst). The derived standard error from the sex-difference interval 0.004 to 0.080 is 0.019388, the derived t is 2.1663, and the derived p is 0.030309 at 10,681 degrees of freedom (derived), against printed 0.0303.
4. `chk-4-sex-english-nhst` (nhst). The derived t for the sex difference in English is 22.6315, and the derived p is below 1e-100 (derived), consistent with the printed statement p < 10^-10.
5. `chk-5-text-mothers-share-grim` (grim). The count 3,617 out of 6,208 gives 58.264 percent (derived), which rounds to the printed 58.3 percent.

For the nhst checks, the standard error is not printed. It is derived from the interval width using the 1.96 multiplier, and the t-statistic is the printed coefficient divided by that derived standard error. The degrees of freedom are the sample size less the number of estimated terms (intercept, sex, age and allele score, plus maternal score where included). For the two sex-difference checks, the sample size is taken from the Results counts of scores, which is an assumption, but the derived p changes by less than 0.0001 across the plausible range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the arithmetic. A printed interval gives a derived standard error, which gives a derived t and p. The printed p is then compared with that derived p. A discrepancy would have been a mechanism for a finding only if it changed the significance decision, or if the printed value lay outside its rounding range. Neither happened in the five counted checks.

Rounding sensitivity was computed by moving each printed coefficient and interval limit by plus or minus 0.0005. For the mathematics coefficient, the resulting p ranges from 0.0078 to 0.0143 (derived), which contains the printed 0.0103. The same procedure applied to the English coefficient gives a range of 0.00011 to 0.00031 (derived), which contains the printed 0.0002. The printed coefficients therefore sit well inside their own rounding ranges.

## Falsification Checks & Alternative Explanations

The methods quote used for the regression checks is the statement that statistical relationships were estimated by ordinary least squares with covariates where necessary. That statement does not give the exact covariates or the degrees of freedom, so the degrees of freedom used are derived from the sample sizes and the number of terms in each model. A different df would change the p-value only slightly at these sample sizes.

The mothers-share check uses the Methods statement that 3,617 of 6,208 children had mothers with genome-wide data. It shows that the stated percentage is consistent with that count. It does not show that the count is correct.

The following discrepancies were observed but not counted. Each is either within the rounding range of its printed value or a comparison that the printed text does not allow.

- Table 1, English coefficient without maternal data. Printed p is 0.0483. The derived t is 1.9680 and the derived p is 0.0492 (derived, df 1,967). The rounding range is 0.0433 to 0.0556 (derived), which contains the printed value. Significance at 0.05 is unchanged.
- Table 1, mathematics coefficient adjusted for maternal score. Printed p is 0.0094. The derived p is 0.0102 (derived, t 2.5705, df 4,103), with a rounding range of 0.0082 to 0.0125 (derived). Both values are significant at 0.05.
- Table 1, English coefficient adjusted for maternal score. Printed p is 0.0076. The derived p is 0.0074 (derived, t 2.6787), with a rounding range of 0.0059 to 0.0093 (derived).
- Table 1, mathematics coefficient without maternal data. Printed p is 0.4286. The derived p is 0.4269 (derived, t 0.7946, df 2,037), with a rounding range of 0.405 to 0.449 (derived). The result is non-significant under either value.
- Table 1, principal-component adjusted rows. The English coefficient, interval, p-value and sample size are identical to the unadjusted row. The mathematics row has the same coefficient and interval as its unadjusted row, with p 0.0102 against 0.0103. Identical coefficients to three decimals after adjustment are unusual, but this is not an arithmetic defect, and it is not counted.
- Results, levels per standard deviation. The text gives about 0.038 levels per allele for mathematics. The printed coefficient 0.028 times the printed SD of 1.32 levels gives 0.0370 (derived). The printed 0.038 is reachable only near the upper end of the coefficient's rounding range, so it is not counted.
- Results, mean allele score. The printed mean is 2.19. Twice the sum of the printed minor allele frequencies 0.483, 0.216 and 0.393 is 2.184 (derived), which is 0.001 below the lower rounding bound of 2.185. That comparison also assumes the frequencies refer to the scored allele and to the same sample, so it is not counted.
- Results, variance explained. The text states 0.27 percent of English variance and 0.10 percent of mathematics variance. Table S4 is described as unadjusted, and its coefficients are not printed. If the three SNPs are independent with the printed frequencies, the allele score has a derived SD of 1.147, and the covariate-adjusted English coefficient of 0.041 corresponds to about 0.22 percent (derived). That is not a like-for-like comparison, so it is not counted and is flagged as uncertain.
- Sample sizes. The child counts in Table 1 are consistent with the stated subgroup counts: 5,979 less 4,008 equals 1,971, and 6,145 less 4,106 equals 2,039 (derived).

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the printed Table 1 p-values and the 58.3 percent share. It does not test the genotyping, imputation, quality control, population-stratification adjustment, the choice of three SNPs, the test-score transformation, the causal interpretation of allele scores, or the claim that the association reflects early-life assessment. The supplementary tables were not accessed, the two figures were not read, and no individual-level data were available. The five checks confirm internal consistency of printed summaries only.
