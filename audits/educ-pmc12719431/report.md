# Audit Report: Cross-sectional psychometric validation, convergent validity, and measurement invariance of the DASS-21 in Mexican university students

- Work ID: `educ-pmc12719431`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1707786`
- PMCID: `PMC12719431`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12719431` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12719431&retmode=xml` (SHA-256: `167808c4bf4667d37e968ed79b17d2e11764e8e0777aa91bf0179765beb0660a`)

The target study is a single-site, cross-sectional psychometric validation of the Depression Anxiety Stress Scales (DASS-21) in first-year undergraduates at a private Mexican university. The Methods report N = 1,251. The Results give sample composition (Table 1), a three-factor confirmatory model with hierarchical, bifactor and ESEM comparisons (Table 2), reliability coefficients (Table 3), gender invariance across women (n = 607) and men (n = 629) (Table 4), known-groups comparisons by prior diagnosis (Table 5) and by two impairment indicators (Table 6), gender differences with Welch t-tests (Table 7), and Holm-adjusted Spearman correlations with coping styles (Table 8). The JATS editorial metadata give received 2025-09-17, accepted 2025-11-05 and published 2025-12-08.

The canonical source is the PMC JATS XML cached under the anchor above. The one figure in the paper was not used for any value. The supplementary tables cited in the text (S3, S4, S12) and the published PDF were not in the cache, so no value from them is used.

## Audited Claims & Verbatim Quotes

Every quote below was extracted with `desk.py quote` from the cached JATS XML. All numbers quoted in this section are printed values from the paper, not recomputed values.

1. Gender differences, Table 7 (Results, section 3.7): "Between-group comparisons were conducted using Welch’s t -tests due to violations of normality and homoscedasticity." The printed rows are Stress "7.14 (1205) <0.001 0.41", Anxiety "6.30 (1142) <0.001 0.36", Depression "1.13(1221) 0.26 0.06", and Total "5.51 (1187) <0.001 0.31".
2. Sample composition, Table 1: gender counts 629, 607, 5, 1 and 9; marital status 1,018, 210, 20 and 3; physical activity frequency 433, 315, 210, 179 and 114. The Table 1 footnote states "Percentages are based on valid responses."
3. Known-groups comparison by prior diagnosis, Table 5: n = 1,019 without and n = 232 with a diagnosis. Printed means and SDs are Stress "7.26 (4.60)" and "10.82 (5.03)", Anxiety "4.63 (3.94)" and "8.75 (5.76)", Depression "3.97 (3.83)" and "6.25 (4.91)", and Total "15.86 (11.18)" and "25.82 (14.23)". Printed rank-biserial values are -0.40, -0.42, -0.29 and -0.41.
4. Overall descriptive statistics, Table 3: Stress 7.9 (4.9), Anxiety 5.4 (4.6), Depression 4.4 (4.2), Total 17.7 (12.4).

## Deterministic Forensic Verification

Eleven checks were sealed in `proof.json`. All are REPRODUCED_CLEAN. Each is listed below with its kernel type and its result.

- chk-1 to chk-4 (`nhst`, Welch t on Table 7): the printed t and printed df were tested against the printed p. Stress (t = 7.14, df = 1205, p < 0.001), Anxiety (t = 6.30, df = 1142, p < 0.001), Total (t = 5.51, df = 1187, p < 0.001) and Depression (t = 1.13, df = 1221, p = 0.26) all reproduce. The Total df is discussed as discrepancy D1 below.
- chk-5 to chk-7 (`supplement_conservation`, denominator conservation on Table 1): the subgroup counts sum to the main-text N of 1,251 with zero declared missing for gender (629 + 607 + 5 + 1 + 9), marital status (1,018 + 210 + 20 + 3) and physical activity (433 + 315 + 210 + 179 + 114). The printed percentages reproduce. Derived gender percentages are 50.28, 48.52, 0.40, 0.08 and 0.72 (printed 50.3, 48.5, 0.4, 0.1 and 0.7). Derived marital percentages are 81.37, 16.79, 1.60 and 0.24 (printed 81.4, 16.8, 1.6 and 0.2). Derived activity percentages are 34.61, 25.18, 16.79, 14.31 and 9.11 (printed 34.6, 25.2, 16.8, 14.3 and 9.1).
- chk-8 to chk-11 (`table_ratio_and_subgroup`, subgroup weighted-mean and pooled-SD conservation): Table 3 overall values were conserved against the Table 5 diagnosis split. Subgroup n values are 1,019 and 232, which sum to 1,251. The derived overall means are 7.92, 5.39, 4.39 and 17.71, which round to the printed 7.9, 5.4, 4.4 and 17.7. The derived pooled SDs, using the ANOVA within-plus-between identity with sample SD, are 4.88, 4.62, 4.15 and 12.42, which round to the printed 4.9, 4.6, 4.2 and 12.4. The Depression SD is the closest case; see D5. The kernel was run with one printed decimal on both means and SDs. That tolerance is wider than the two-decimal printing of the subgroup rows, so the test is conservative in the direction of not flagging.

Welch recomputation. These values are derived, not kernel outputs. They use the printed means, SDs and group sizes (629 men, 607 women), with the difference taken as women minus men. Stress gives t = 7.135, df = 1205.2 and g = 0.41. Anxiety gives t = 6.299, df = 1142.5 and g = 0.36. Depression gives t = 1.113, df = 1220.9 and g = 0.06. Rounding of the printed means alone (plus or minus 0.005) gives a t range of 1.070 to 1.156 for Depression, which contains the printed 1.13. Total gives t = 5.524 and a rounding range of 5.508 to 5.541, which contains the printed 5.51.

Table 5 rank-biserial values. These are derived, not sealed. With n1 = 1,019, n2 = 232 and U taken for the no-diagnosis group, r = 2U/(n1 n2) - 1 gives -0.402 (Stress), -0.423 (Anxiety), -0.290 (Depression) and -0.417 (Total). The first three round to the printed values. The Total value is discussed as D4.

Table 8 Holm adjustment. These are derived, not sealed. Each correlation was converted to a two-sided p with a t approximation on df = N - 2 = 1,249. Holm adjustment was applied within each DASS dimension across its five coping tests. Under that family, every printed significance star in Table 8 is reproduced. The text values of pHolm of about 0.067 to 0.075 for Stress and Anxiety with Social Support and Reflective/Preventive coping are also reproduced (0.068 and 0.074). Adjusting across all twenty cells instead would make the printed single star on Total with Reflective/Preventive coping non-significant (unadjusted p = 0.040), so the within-dimension family is the one that matches the printed stars.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows which printed values feed each sealed check. Table 7 supplies the Welch inputs for the t-test checks. Table 1 supplies the sample counts. Table 3 and Table 5 supply the overall and subgroup means and SDs for the conservation checks.

Sensitivity thresholds. The kernel flags a printed value only when the derived and printed values differ by more than twice the half-unit of the printed last digit. Applying that rule:

- Table 5 Total rank-biserial. The half-unit is 0.005, so the flag threshold is 0.010. The derived value -0.417 and the printed -0.41 differ by 0.007. The value would not be flagged.
- Table 3 Depression SD. The half-unit is 0.05, so the flag threshold is 0.10. The derived pooled SD of 4.146 (range 4.140 to 4.152) and the printed 4.2 differ by about 0.054 at the midpoint. The value would not be flagged.
- Table 7 Total df. There is no kernel tolerance for this df. Two-sided p at t = 5.51 is below 0.001 at df 1187 and also at the derived Welch df of about 1214. The significance decision is the same under either df.

Counterfactual values. The printed Total df of 1187 is not produced by the printed SDs and group sizes. A Welch df of 1187 would require SDs or group sizes different from those printed. The paper does not report those values, so the printed df cannot be reproduced from the paper's own numbers.

## Falsification Checks & Alternative Explanations

Methods agreement. The printed tests match the methods text. Welch t-tests are named for the gender comparison. Mann-Whitney tests are named for the diagnosis and impairment comparisons. Holm correction is named for the correlations. The methods sentence cited in each sealed check is the sentence that names the test used.

Discrepancies seen and not counted. Each item below is a printed value that differs from a derived value, but falls within the exclusions in the audit rules. Each is written here and left out of the checks.

- D1. Table 7 Total df. The printed df is 1187, and the Welch df derived from the printed SDs and group sizes is about 1214. The printed t of 5.51 is inside its rounding range, and p < 0.001 holds at either df. The p matches under a different df, so this is not counted.
- D2. Table 2 ESEM row. The printed ΔCFI is +0.003 and the printed ΔRMSEA is -0.023. Subtracting the oblique three-factor values (CFI 0.989, RMSEA 0.068) from the ESEM row's own values (CFI 0.870, RMSEA 0.116) gives -0.119 and +0.048. The Results text describes ESEM as having inferior fit, which agrees with the printed CFI and RMSEA and not with the printed deltas. Two delta cells in one row disagree with the row's own raw cells. The paper labels ESEM a non-comparable robustness check, and the deltas are not used in any hypothesis. The Bifactor CFA row's deltas do reproduce from its own cells (0.997 - 0.989 = +0.008 and 0.022 - 0.068 = -0.046), so the mismatch is confined to the two ESEM delta cells, which the Results text and the row's own raw cells both contradict. On review this was not counted: it is a transcription-level error in two derived cells of a row the paper marks as not comparable, and no hypothesis test or counted check uses Table 2.
- D3. Results text, hierarchical model ΔRMSEA. The text gives -0.035. Table 2 gives 0.000, with both the hierarchical and three-factor RMSEA printed as 0.068. This is a single-cell text mismatch and is not counted.
- D4. Table 5 Total rank-biserial. The printed value is -0.41 and the derived value is -0.417, which would round to -0.42. The derived value misses the rounding bound of -0.415 by 0.002, which is less than 0.2 of the printed last digit. Not counted.
- D5. Table 3 Depression SD. The printed SD is 4.2. The pooled SD derived from Table 5 is 4.140 to 4.152 across the rounding ranges of the inputs. The shortfall below the bound of 4.15 is at most 0.0015, which is less than 0.2 of the printed last digit. Not counted.
- D6. Table 6 Mann-Whitney U values. The table prints "81,76", "86,19", "87,67", "78,08", "41,26", "45,26", "48,04" and "40,59". The text prints the same values with a decimal point, for example "U = 81.76". Mann-Whitney U values are integers or half-integers, and these are not. No group sizes are reported for these comparisons, so the rank-biserial values cannot be recomputed. This appears to be a decimal-separator formatting problem. Not counted.
- D7. Table 6 Depression rank-biserial for the impairment indicator "did less than desired." The table prints 0.41 and the Results text prints 0.40. This is a single-cell text mismatch and is not counted.
- D8. Results text, avoidant coping. The text gives a range of rho = 0.245 to 0.418. Table 8 prints avoidant values of 0.392, 0.375, 0.370 and 0.418, so the lower bound of 0.245 matches no printed cell. All four avoidant links are significant at the printed level, so no conclusion depends on the lower bound. Not counted.
- D9. Table 1 impairment rows. The footnote says percentages are based on valid responses. The printed impairment percentages reproduce with the full N of 1,251. With the valid-response denominators of 1,249 and 1,247, the value 318 gives 25.46 (printed 25.4) and the value 158 gives 12.67 (printed 12.6). Both shifts are below 0.2 of the printed last digit. Not counted, and these rows were not used as checks.
- D10. Table 3 reliability columns. The omega and alpha columns print identical confidence intervals in every row, although the point estimates differ in the Anxiety row (omega 0.84, alpha 0.85). Whole rows are not duplicated, so this is recorded and not counted.

Alternative explanations for the printed Total df. A pooled-variance df would be 1,234, which matches neither the printed 1,187 nor the derived Welch value. The printed df may reflect a different analysis sample or a different variance estimate, but the paper does not state one. The decision is unaffected in any case.

## Limitations & Scope of Verdict

The audit covers only the printed values in the cached JATS XML for PMC12719431. The published PDF, the supplementary tables (S3, S4, S12) and the figure were not used as sources, so no check depends on them.

Item-level data are not available. Latent-mean differences (for example ΔM = -0.324 for Stress), CFI, RMSEA, ECV and omega-hierarchical from the fitted models, factor loadings, and ROC analyses cannot be recomputed from printed values and are not counted.

The Welch t-statistics were recomputed by hand from printed means and SDs. The kernel check confirms only the printed p against the printed t and df. The Table 5 rank-biserial values and the Table 8 Holm adjustments were derived by hand and are not sealed, because the kernel does not expose a Mann-Whitney U check or a Holm family check.

The verdict REPRODUCED_CLEAN means that the eleven sealed checks reproduce within the printed rounding and that the ten discrepancies above are not counted. It does not assess the validity of the instrument, the adequacy of the model specification, or the conduct of data collection.
