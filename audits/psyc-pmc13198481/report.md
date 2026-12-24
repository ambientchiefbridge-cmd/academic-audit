# Audit Report: Sex differences in physical activity, psychosocial determinants, and symptom outcomes in knee osteoarthritis: a cross-sectional analysis of a Hispanic/Latino-predominant cohort.

- Work ID: `psyc-pmc13198481`
- Track: `psych-behavior`
- DOI: `10.1007/s00296-026-06148-7`
- PMCID: `PMC13198481`
- Journal: Rheumatology international

## Target Work & Canonical Source Anchors

- `pmc_pmc13198481` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13198481&retmode=xml` (SHA-256: `1e3a1bf54a787498415359862d5d3cd6413e83541c953d7b00885395e4bdf9dc`)

The study is a cross-sectional analysis of 736 patients with symptomatic knee osteoarthritis. The paper reports sex-stratified one-way ANOVA comparisons (Table 3), multivariable linear regressions of three symptom outcomes on exercise-related variables (Table 2), and demographic characteristics (Table 1). Precheck found four tables, two figures and one supplement. The supplement was not read or used. Precheck flagged no retracted references, no spinbot tells and no non-positive-semidefinite correlation matrices.

Checks sealed: 20. Eight reproduce (six F tests in Table 3 and two Table 1 count reconciliations). Twelve are discrepancies: 11 cells of Table 2 whose coefficient, standard error and p-value do not agree, and one overall standard deviation in Table 2.

## Audited Claims & Verbatim Quotes

Claim 1, Table 1 counts. The sex rows read "Male 352 (47.8) Female 384 (52.2)" under "Total (n = 736)". The Kellgren-Lawrence rows print 20, 184, 148, 87 and 297.

Claim 2, sex-difference tests. Table 3 prints F statistics, degrees of freedom and p-values for six exercise variables, for example "F(1, 289) = 6.03" with p = 0.015 for physical activity (PA).

Claim 3, physical activity and pain. The Results text reads "higher physical activity (PA) score was associated with lower pain (VAS; β = -0.037, 95% CI [- 0.063, - 0.011], p =.004)". Table 2 prints beta -0.037, SE 0.056 and p-value 0.004 for the same cell.

Claim 4, the spread of pain scores. Table 2 labels the outcome "VAS (Mean = 4.63 ± 4.64)". Table 4 prints "Male: 4.34 ± 2.83 Female: 4.91 ± 2.83".

Claim 5, missing data. The Methods state: "Of the 820 enrolled participants, 736 had complete data on the primary study variables and were included in the main analyses."

## Deterministic Forensic Verification

**Checks that reproduce.** The Table 1 sex counts sum to 736 and give 47.8 and 52.2 percent. The Kellgren-Lawrence counts also sum to 736. All six Table 3 p-values follow from their F statistics: PA .015, affective attitude (AA) .495, social support (SS) .038, perceived barriers (SB) .558, exercise self-efficacy (ESE) .007 and exercise intention (EI) .031.

**Finding A: Table 2 standard errors.** A coefficient divided by its standard error should give the printed p-value. The recomputed values below are derived with a normal reference. The regression degrees of freedom are not printed, but with samples of about 290 or more the choice of reference moves these values only slightly.

| Outcome | Predictor | Beta | SE | Printed p | p from beta / SE | p if SE is on the standardized scale |
|---|---|---:|---:|---:|---:|---:|
| VAS | PA | -0.037 | 0.056 | 0.004 | 0.509 | 0.0002 |
| VAS | SS | 0.017 | 0.037 | 0.042 | 0.646 | 0.038 |
| VAS | ESE | 0.003 | 0.037 | 0.719 | 0.935 | 0.698 |
| VAS | EI | 0.008 | 0.037 | 0.066 | 0.829 | 0.059 |
| PCS | PA | -0.124 | 0.056 | 0.004 | 0.027 | 0.0002 |
| PCS | AA | 0.145 | 0.037 | 0.013 | 0.0001 | 0.012 |
| PCS | SS | -0.007 | 0.037 | 0.796 | 0.850 | 0.796 |
| PCS | ESE | -0.061 | 0.037 | 0.017 | 0.099 | 0.017 |
| PCS | EI | -0.010 | 0.037 | 0.487 | 0.787 | 0.476 |
| WOMAC | AA | 0.048 | 0.037 | 0.672 | 0.194 | 0.666 |
| WOMAC | SB | 1.407 | 0.037 | 0.077 | below 0.0001 | 0.074 |

Each of the 11 rows returned REGRESSION_CI_STAT_IMPOSSIBILITY. The other seven cells print p < 0.001, a bound that this check does not accept. By hand, five of them agree with their bound. VAS on AA (p = 0.055) and WOMAC on EI (p = 0.0025) do not.

For VAS on PA, the text interval of -0.063 to -0.011 implies an SE of about 0.013 (derived), which agrees with the printed p = .004. The Table 2 SE of 0.056 would give an interval of about -0.147 to 0.073 (derived). The interval bounds are printed with a space after the minus sign and could not be bound as check inputs, so the sealed check uses beta, SE and p.

**Finding B: the VAS standard deviation.** The Table 4 group values, weighted by 352 men and 384 women, give an overall mean of 4.637 and an overall SD of 2.84 (derived). Table 2 prints 4.63 and 4.64. The mean agrees and the SD does not. The check returned RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.

**Comparison left open: Table 2 overall means.** The same weighting applied to the group means gives values that differ from every Table 2 exercise mean. Weighted and printed values are 17.642 and 17.84 for PA, 4.124 and 4.05 for AA, 10.147 and 9.97 for SS, 0.3927 and 0.386 for SB, 9.036 and 8.88 for ESE, and 19.334 and 18.99 for EI. PCS (8.956 and 8.97) and WOMAC (24.41 and 24.43) also differ slightly. The Table 2 means carry no printed denominator. The Methods disclose 820 enrolled participants and more than 736 complete observations for single variables, so the two sets of means may describe different people. The comparison is inconclusive for all eight rows.

Table 1 ethnicity counts sum to 704 of 736. The paper does not say that the three printed categories are exhaustive, so this is not a conflict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

One explanation accounts for most of Finding A. If the betas are unstandardized while the SEs belong to standardized coefficients, each beta must be multiplied by the predictor SD and divided by the outcome SD before it is compared with its SE. The last column of the table applies that conversion, with the Table 2 SDs for PCS and WOMAC and the derived 2.84 for VAS. Nine of the 11 p-values then come close to the printed values, and PCS on SS and PCS on ESE match to three decimals. The SEs of 0.036 to 0.037 are also close to 1 divided by the square root of 734, as expected for standardized coefficients in this sample. The two PA rows do not match under this reading: it gives 0.0002, not 0.004.

This reading supports most of the printed p-values. It also means that the SE column cannot be used with the beta column as printed, for example in a meta-analysis or to build confidence intervals.

For Finding B, an overall SD of about 2.84 would agree with Table 4. The conversion above also works for the VAS rows only with an SD near 2.84. The printed 4.64 is close to the mean of 4.63 beside it, but the paper does not show how it arose.

## Falsification Checks & Alternative Explanations

- **Footnotes.** The Table 2 note defines SE as "Standard Error" and does not mention two scales. Figure 1 is captioned "Standardized beta coefficients", which does not describe the table.
- **Rounding.** Every Table 2 check allows for half a unit in the last printed digit of beta, SE and p. The mismatches remain.
- **Reference distribution.** With 289 degrees of freedom in place of a normal reference, p for VAS on PA is still about 0.51.
- **Variance estimator.** A robust estimator would change the SE and the p-value together, so it does not explain a mismatch between them.
- **Denominator for the VAS SD.** VAS runs from 0 to 10. If all 84 enrolled participants outside the 736 scored at the extreme farthest from the mean, the SD would reach only about 3.2 (derived). A subset of the 736 with an SD of 4.64 could contain at most about 280 people (derived), while the SEs in the VAS row point to about 730.
- **Within-group SDs.** The two printed SDs of 2.83 are identical, which suggests a pooled value. They reproduce the printed sex comparison for VAS (p = .0064 printed, 0.0065 derived).

## Limitations & Scope of Verdict

The audit used the printed tables and text of the JATS XML. The supplement was not read, and there were no raw data to refit the regressions. The Methods say that model sample sizes are reported in the tables, but Table 2 prints none.

The verdict is FINDING_CONFIRMED on two table-level defects: a standard error column that does not fit the coefficients beside it, and one overall SD. The 11 regression checks share one likely cause and should be read as one finding. The headline impact is recorded as unclear. The text interval and p-value for physical activity and pain agree with each other, so the reported association is not shown to be wrong, but the table entry for that association does not support it as printed. The six sex-difference tests are unaffected. The scale explanation is an inference from the printed numbers that the authors would need to confirm.
