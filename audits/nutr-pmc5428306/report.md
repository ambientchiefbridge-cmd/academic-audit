# Audit Report: Persistent DNA methylation changes associated with prenatal mercury exposure and cognitive performance during childhood.

- Work ID: `nutr-pmc5428306`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-017-00384-5`
- PMCID: `PMC5428306`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc5428306` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5428306&retmode=xml` (SHA-256: `173384c477fc42ecd559faefd1425477c60d9b8ad294ae18e200d2d7f5940435`)

The target is a 2017 Scientific Reports article. It reports a PON1 differentially methylated region (DMR) in cord-blood DNA, its relation to maternal red blood cell mercury, persistence of methylation in early and mid-childhood blood, and associations with PPVT and WRAVMA cognitive scores in the Project Viva cohort. The audit used the cached JATS full text only. Table 1 reports N = 321 at cord blood, N = 75 in early childhood and N = 291 in mid-childhood. Table 2 reports the male PON1 DMR estimates (N = 160, 37 and 149 at the three time points). Table 4 reports the cognitive associations (PPVT N = 135, WRAVMA N = 128). No value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Table 1, nulliparity row (printed): `Nulliparous No 167 (52%) 41 (54.7%) 157 (54%) Yes 154 (48%) 34 (45.3%) 134 (46%)`

Table 1, child sex row (printed): `Sex Male 160 (49.8%) 37 (49.3) 149 (51.2%) Female 161 (50.1%) 38 (50.7) 142 (48.8%)`

Table 4, PPVT column (printed): `cg19678392 -2.2 (-4.6, 0.2) 0.07`

Results text (printed): the mean PON1 DMR methylation was "marginally associated with cognitive PPVT scores measured in early childhood (β = −2.6, 95% CI: −5.6, 0.3; P = 0.07)". This matches the Table 4 mean row.

Results text (printed): "an inverse multivariate adjusted association was observed between DNA methylation levels and the PPVT cognitive scores for cg05342682 (β = −3.2, 95% CI: −6.2, −0.2), cg21856205 (β = 4.5, 95% CI: −8.7, −0.1)". Table 4 prints −4.4 (−8.7, −0.1) for cg21856205. The text value is positive and the table value negative. This is recorded under discrepancies and is not counted.

## Deterministic Forensic Verification

Four checks were sealed. Three are Table 1 count-sum (denominator) reconciliations. One is a p-value reconstruction from a printed confidence interval.

- chk-1, cord-blood nulliparity: 167 + 154 = 321, the printed N. The printed percentages reproduce (167/321 = 52.02%, printed 52%; 154/321 = 47.98%, printed 48%).
- chk-2, early-childhood sex: 37 + 38 = 75, the printed N. The printed percentages reproduce (37/75 = 49.33%, printed 49.3%; 38/75 = 50.67%, printed 50.7%).
- chk-3, mid-childhood sex: 149 + 142 = 291, the printed N. The printed percentages reproduce (149/291 = 51.20%, printed 51.2%; 142/291 = 48.80%, printed 48.8%).
- chk-4, Table 4 PPVT row cg19678392: the printed values are β = -2.2 and 95% CI (-4.6, 0.2), with p printed as 0.07. The printed row gives no standard error or test statistic. The standard error was derived as (0.2 - (-4.6)) / (2 × 1.96) = 1.2245, and the statistic as z = 2.2 / 1.2245 = 1.797. Both are derived values. The recomputed two-sided p is 0.072 (derived), which rounds to the printed 0.07. Rounding each printed value by its half-unit gives a range of 0.061 to 0.085 (derived).

Rows run. I applied the same CI-to-p reconstruction to every printed CI row in Tables 2, 3 and 4. That is 56 rows: 30 in Table 2 (nine CpGs plus the mean row at each of three time points), 6 in Table 3 and 20 in Table 4 (PPVT and WRAVMA columns). Of these 56 rows, one was sealed as a check (chk-4). The other 55 were not sealed and are reported here.

Rows that miss their rounding bounds: Table 4, PPVT column, cg07404485. Its printed p of 0.19 lies outside the range of 0.013 to 0.026 given by its printed CI. This row is listed under discrepancies.

Rows near a threshold, where the printed p sits at the edge of its rounding range, or where a CI bound sits at zero:

- Table 4, WRAVMA, cg07404485: printed p 0.97; range 0.975 to 0.982 (edge).
- Table 4, PPVT, cg05342682: printed p 0.03; central 0.037; range 0.031 to 0.043.
- Table 4, PPVT, cg01874867: printed p 0.02; central 0.025; range 0.018 to 0.034.
- Table 4, PPVT, cg21856205: printed p 0.04; central 0.045; range 0.040 to 0.050.
- Table 4, PPVT, cg20119798: printed p 0.13; central 0.149; range 0.132 to 0.166 (edge).
- Table 4, PPVT, mean row: printed p 0.07; central 0.084; range 0.073 to 0.096 (edge).
- Table 2, mid-childhood, cg21856205: CI (-1.6, -0.01), printed p 0.03; central 0.049; range 0.025 to 0.082. The upper CI bound sits at zero.
- Table 2, mid-childhood, cg05342682: CI (-2.5, -0.01), printed p 0.04; central 0.059; range 0.040 to 0.082. The upper CI bound sits at zero.
- Table 3, cord blood, cg13340705: printed p 5.3 × 10^-7; central 8.9 × 10^-5; range 6.9 × 10^-12 to 0.014. The range is wide because the CI bounds are printed to one decimal place.

Discrepancies not counted as findings:

1. Table 4, PPVT, cg07404485: the CI (-3.7, -0.2) excludes zero, but the printed p is 0.19. The CI implies p between 0.013 and 0.026. The Results text lists four significant CpGs and does not include cg07404485. The text therefore agrees with p = 0.19, and the CI cell is the one that disagrees with it. I treated this as a single-cell discrepancy that the text contradicts, so it is not counted. The source should be checked. The same interval is also not centred on the printed β: its midpoint is -1.95 against β = -2.1, a gap of 0.15, while rounding of the three printed one-decimal values can account for a gap of at most 0.10. This row and cg04155289 (item 2) are the two rows whose intervals are not centred on their estimates.
2. Table 4, PPVT, cg04155289: the CI (-2.9, 4.0) is not centred on the printed β of -0.5 (its midpoint is 0.55). A Wald-type interval for a linear coefficient is symmetric about the estimate. I cannot tell from the printed cells which value differs. Not counted.
3. Text versus Table 4: cg21856205 is given as β = 4.5 in the text and β = -4.4 in Table 4. The text states an inverse association. Not counted.
4. Table 1, cord-blood female row: 161/321 = 50.16%, which rounds to 50.2%. The printed value is 50.1%. The difference is 0.06 point, inside the 0.2-point allowance. Not counted.
5. Table 1, cord-blood alcohol "Yes" row: 234/321 = 72.90%, printed 72.8%. The difference is 0.1 point. Not counted.
6. Whole-row duplication: none found in Tables 2 to 4. The interval (-3.7, -0.2) appears for both cg07404485 and cg01874867 in Table 4 (PPVT). The two rows differ in estimate and p, so this is not a duplicated row.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-4, the central p of 0.072 reproduces the printed 0.07. Across the rounding bounds, the p ranges from 0.061 to 0.085. Any combination of printed-precision values in that range is consistent with the printed p.

For cg07404485 (Table 4, PPVT), the printed β of -2.1 and printed CI width of 3.5 imply p = 0.019 (derived). To produce the printed p of 0.19 at β = -2.1, the standard error would need to be 1.60 (derived), which corresponds to a CI width of 6.3 (derived). The printed width is 3.5. This is a sensitivity statement only. It does not identify which cell is wrong.

For the denominator checks, the subgroup counts sum exactly to the printed N in each block, so no alternative denominator is needed to explain the totals.

## Falsification Checks & Alternative Explanations

- Denominator checks (chk-1 to chk-3): the table caption describes the samples as "eligible for analysis" at each time point, and the subgroup counts sum to the stated N. No alternative denominator is indicated.
- chk-4: the Methods state that the regional and cognitive models were robust linear models, but they do not print degrees of freedom. The normal approximation gives p = 0.072. A t distribution with about 130 degrees of freedom (assumed from N = 135) gives p = 0.075 (derived). Both round to the printed 0.07, so the result does not depend on this choice.
- The cg07404485 discrepancy has two readings. The CI could be misprinted, or the p could be misprinted. The text's count of four significant CpGs agrees with p = 0.19, which favours the first reading, but the printed cells alone do not settle it.
- The adjusted coefficients themselves were not recomputed, because the underlying Project Viva data are not available. The checks test internal consistency between printed CIs, printed p-values and printed counts only.

## Limitations & Scope of Verdict

- Only the cached JATS full text was used. The precheck records one supplement. The text cites Supplementary Tables S2 and S3 (the girls' PPVT association and the CpG-by-CpG results). Those tables were not in the cache, so those results are not audited.
- Figures 1 to 7 were not read. No value in this report came from a figure image.
- The degrees of freedom for the robust regressions are not printed. The p-value check uses the normal approximation, and the sensitivity to a t distribution is stated above.
- Rows run: 56 printed CI rows across Tables 2 to 4, plus three denominator rows. Checks sealed: four (chk-1 to chk-4). REPRODUCED_CLEAN here means that those four checks reproduce to printed precision. It is not a statement about the causal interpretation, the model choice or the adjustment set.
- The discrepancies above are not counted as findings. They remain open and are listed for review.
