# Audit Report: Integrating Curriculum-Based Dynamic Assessment in Computerized Adaptive Testing: Development and Predictive Validity of the EDPL-BAI Battery on Reading Competence

- Work ID: `educ-pmc6127628`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2018.01492`
- PMCID: `PMC6127628`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

## Target Work & Canonical Source Anchors

The audited source is the JATS XML of PMC6127628 (`pmc_pmc6127628`, SHA-256 `060149ade9900beb8f6ddd32047138f4c826547177abc58b6fabbacdc3678a14`). The paper is a Frontiers in Psychology report from 2018 on a computerized adaptive dynamic reading battery (EDPL-BAI). Its printed analyses are a descriptive table (Table 1, 12 rows), a correlation matrix (Table 2), and two structural equation models with fit tables (Table 3 for Model 1, Table 4 for Model 2). The study sample is described in the text as 324 students in grades three to six, while the Table 1 row sizes range from 186 to 283. No registry record and no supplement are attached to this bundle (`ncts=0`, `supplements=0`).

Run summary: 14 kernel checks were run and 14 were sealed. Twelve checks cover the Table 1 rows and two cover the printed chi-square statistics in Tables 3 and 4. Table 2 and the structural path coefficients were not sealed (reasons below).

## Audited Claims & Verbatim Quotes

The audited printed values are the Table 1 row sizes, means, standard errors, standard deviations and 95% limits; the Table 3 and Table 4 values of χ², df, p, CFI, TLI, RMSEA, PRATIO, PCFI and R²; and the two text statements that the Model 1 and Model 2 chi-square p-values are 0.161 and 0.073. The verbatim anchors are the Table 1 block (table-wrap T1), the Table 3 block (T3), the Table 4 block (T4), and two Methods sentences: the goodness-of-fit criteria, which include the χ² rule (p of 0.05 or greater indicating an appropriate fit), and the statement that descriptive statistics were obtained for all measures. The text also reports R² values of 56%, 46% and 68% for Model 1 and 53%, 49% and 66% for Model 2. Each matches the R² entries printed in Table 3 and Table 4. The text states 18 degrees of freedom for the Model 1 order condition, which matches Table 3.

## Deterministic Forensic Verification

Kernel checks (`regression_consistency` and `nhst`) were run for all 14 sealed checks, and all returned REPRODUCED_CLEAN. For each Table 1 row, the mean was entered as `beta`, the printed SE as `se`, and the printed 95% limits as `ci_low` and `ci_high`, with `reference` set to normal (z = 1.96). The kernel needs a residual df for a t reference, and that df is not a printed token, so it cannot be bound. The kernel's SE-and-CI test uses an absolute tolerance of 0.03. Under that tolerance the largest deviation between a printed limit and the z-based limit from the printed mean and SE is 0.0241 (row DS_Inv_MS), so all 12 rows pass. The half-unit analysis below uses the t reference with N−1 df, which is the appropriate reference, and it is stricter than the kernel check.

| Row | N | Printed SE | SE = SD/√N | Printed 95% CI | Mean ± t·SE | Rounding cells reproducing all printed values |
|---|---:|---:|---:|---|---|---:|
| Por_Pre (80) | 248 | 0.77 | 0.7734 | [67.60, 70.65] | [67.5966, 70.6434] | 1216 of 3600 |
| Por_Post2 (80) | 214 | 0.89 | 0.8873 | [68.83, 72.33] | [68.8310, 72.3290] | 2840 of 3600 |
| CLPT_pre | 261 | 0.58 | 0.5837 | [27.78, 30.08] | [27.7806, 30.0794] | 3112 of 3600 |
| CLPT_post | 186 | 0.72 | 0.7164 | [30.54, 33.37] | [30.5367, 33.3633] | 1199 of 3600 |
| Nivel_CS (1-7) | 199 | 0.06 | 0.0581 | [4.54, 4.77] | [4.5454, 4.7746] | 1640 of 3600 |
| Nivel_MS (1-7) | 196 | 0.06 | 0.0643 | [4.33, 4.59] | [4.3332, 4.5868] | 1266 of 3600 |
| Nivel_OF (1-7) | 283 | 0.07 | 0.0690 | [3.85, 4.12] | [3.8443, 4.1157] | 1540 of 3600 |
| DS_Inv_CS | 199 | 1.43 | 1.4291 | [65.74, 71.38] | [65.7418, 71.3782] | 2282 of 3600 |
| DS_Inv_MS | 196 | 1.78 | 1.7786 | [72.35, 79.37] | [72.3523, 79.3677] | 1920 of 3600 |
| DS_Inv_OF | 283 | 0.93 | 0.9339 | [27.48, 31.16] | [27.4818, 31.1582] | 2288 of 3600 |
| Z_Raven | 218 | 0.07 | 0.0657 | [0.04, 0.29] | [0.0305, 0.2895] | 208 of 3600 |
| Valor_Prof (1-5) | 212 | 0.06 | 0.0646 | [3.43, 3.68] | [3.4327, 3.6873] | 997 of 3600 |

Every printed SE equals the sample SD divided by √N, rounded to two decimals. A population-SD convention (dividing by N) would print the SE for CLPT_post as 0.71 (printed 0.72) and for DS_Inv_MS as 1.77 (printed 1.78), so those two printed values follow the N−1 sample convention. Rows in which the central (unrounded-input) interval misses a printed limit: Por_Pre (80), CLPT_post, Nivel_CS (1-7), Nivel_OF (1-7), Z_Raven, Valor_Prof (1-5). In each of these rows the printed limit is reproduced by some combinations of mean and SD inside their rounding cells, so none is a finding under the half-unit rule. The narrowest case is Z_Raven, where 208 of 3600 grid cells reproduce every printed value; with the SD at 0.97, a lower limit of 0.04 requires a mean of about 0.1645 or higher, while the printed mean is 0.16.

Chi-square checks. Model 1: χ² = 23.830, df = 18, printed p = 0.161. The computed p is 0.16068, which rounds to 0.161. The χ² values that reproduce the printed p within rounding lie between 23.806 and 23.835, and the printed 23.830 is inside that range. Model 2: χ² = 28.562, df = 19, printed p = 0.073. The computed p is 0.07319, and the reproducing χ² range is 28.544 to 28.603, which contains 28.562.

Fit indices derived from the printed values (not kernel-sealed). PRATIO = df/df_null gives df_null = 36 for both models (18/0.500 and 19/0.528). PCFI = PRATIO × CFI gives 0.4915 for Model 1 (printed 0.492) and 0.5132 for Model 2 (printed 0.513). Both agree within rounding. RMSEA computed as √((χ²−df)/(df·(N−1))) with N = 324 gives 0.0317 for Model 1 (printed 0.032) and 0.0395 for Model 2 (printed 0.039). The model sample size is not printed. The printed RMSEA values are reproduced for N between 327.4 and 307.6 (Model 1) and between 340.5 and 323.6 (Model 2), so N = 324 falls within both ranges. TLI computed from the null-model χ² implied by the printed CFI gives 0.9660 for Model 1 (printed 0.966). For Model 2 it gives 0.9469 at the printed CFI of 0.972, and 0.9479 at the top of the CFI rounding range (0.9725). The printed 0.948 is reproduced only at that upper edge. These were not sealed because no kernel mode takes CFI, TLI or RMSEA, and the null-model χ² is not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked here is rounding. Each printed SE and interval limit is a function of a mean and an SD that are themselves printed to two decimals. The counterfactual is therefore the set of (mean, SD) pairs inside the printed rounding cells, and the reported limits are reproduced by a part of that set in every row. Three alternatives were tested against the printed table. First, a normal (z = 1.96) reference in place of the t reference was tested cell by cell over the same rounding grid. Under z, 7 of the 12 rows have no grid cell that reproduces all printed values (Por_Pre, Por_Post2, CLPT_pre, CLPT_post, DS_Inv_CS, DS_Inv_MS and DS_Inv_OF). Under t, every row has at least 208 reproducing cells. The printed intervals therefore follow the t distribution with N−1 df. The sealed kernel checks use the normal reference, which passes them under the 0.03 tolerance; the half-unit result above is the one that supports the t reading. Second, the population SD convention misses the printed SE for CLPT_post, DS_Inv_MS. Third, the chi-square tests use the printed df (18 and 19) with no further adjustment, and those df reproduce the printed p-values.

The only printed value that would reproduce a different p-value for the Model 1 χ² is a χ² outside 23.806 to 23.835. For Model 2 that range is 28.544 to 28.603.

## Falsification Checks & Alternative Explanations

Alternative 1, a normal rather than t reference for the Table 1 intervals, was tested as described above and is rejected for seven rows. Alternative 2, population rather than sample SD, was tested as described above and is rejected for two rows. Alternative 3, a different df for the χ² tests, is not needed because the printed df values (18 and 19) reproduce the printed p-values.

Items not sealed, with the reason for each:

- Table 2 correlation coefficients and their significance stars (∗, ∗∗, ∗∗∗). The per-pair sample size is not printed, and the star thresholds depend on that n. No kernel check can bind a missing n, so the stars were not tested. The printed correlations are not recomputed.
- The structural path coefficients (0.17, 0.45 and 0.40 for Model 1; 0.15, 0.51 and 0.22 for Model 2) and the standardized paths on the CLPT pretest (0.54). These values appear only in the figures and in the text, and no covariance matrix is printed. They were not recomputed and the figure images were not measured.
- The Z_Raven mean of 0.16 with a 95% interval that excludes zero (printed 0.04 to 0.29). The text states that z-scores were computed within each grade. The analysed Z_Raven subsample (N = 218) is a subset of the 324 students, so a nonzero subset mean is not inconsistent with per-grade standardization on the full sample. The discrepancy cannot be decided from the printed values, so it is not reported as a finding.
- The abstract reports 47% girls for the 324-student subsample. The Methods text reports 46% female for the same 324 students. The two percentages cannot both be rounded values of one count of 324: 46% requires 148 to 150 students and 47% requires 151 to 153. The kernel's matched-value tolerance for two percentages is the sum of both half-units (one percentage point), so no kernel check fails on this pair. The discrepancy is reported here and was not sealed.
- The Cronbach's alpha values, the teacher rating scale, and the sample composition by grade (26, 73, 118 and 107 students, which sum to 324). These are either not testable from the printed values or consistent with the printed total.

## Limitations & Scope of Verdict

The verdict covers the printed values that a deterministic kernel check can test in this paper: 12 Table 1 rows, and the Model 1 and Model 2 χ² p-values. It does not cover the correlation matrix, the structural path coefficients, the R² values beyond the text-to-table comparison, the claims about multivariate normality and model identification, or the figures. The raw data, the item-level responses and the covariance matrix are not available here, so no check could be run against the underlying data. The paper's own limitations (partial sample, unavailable measures for some participants, and the audio-only prompts) are not testable from the printed numbers and are not assessed.

This verdict is REPRODUCED_CLEAN. It states that the checked printed numbers are arithmetically consistent within rounding. It does not state that the models are correctly specified or that the conclusions are supported.
