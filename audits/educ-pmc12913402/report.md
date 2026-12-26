# Audit Report: Controlled Motivation, Self-Efficacy, Learning Strategies and Physics Achievement

- Work ID: `educ-pmc12913402`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1745451`
- PMCID: `PMC12913402`
- Journal: Frontiers in Psychology (2026)

## Target Work & Canonical Source Anchors

- Source: the cached JATS full text for PMC12913402 (source kind `jats_xml`). Supplementary files, raw data and analysis scripts were not retrieved, and the abstract states only the sample size, gender share and mean age among the values checked here.
- Design: a cross-sectional survey of high school students in China. Of 557 students approached, 496 provided complete data and were analysed. The study reports a serial mediation model from controlled motivation (CM) through self-efficacy (SE) and learning strategies (LS) to physics achievement (PA). Table 1 gives sociodemographic counts, Table 2 descriptive statistics, Table 3 correlations, Table 4 path coefficients and Table 5 specific indirect effects from bootstrap estimation.
- Printed values are used as printed. Derived values are computed from printed counts, means, SDs, correlations and coefficients. Rounding ranges are computed from the printed decimals.

## Audited Claims & Verbatim Quotes

- Participant flow (Method, Participants): "Of 557 eligible students approached, 496 provided complete data (response rate = 89.1%)." The paper then states: "Five cases were identified as multivariate outliers and removed, resulting in the final sample of 496 participants."
- Gender test (Results 3.1.3): "significant gender differences in self-efficacy, t (494) = 3.42, p < 0.001, d = 0.32, with male students (M = 78.15, SD = 14.28) reporting higher physics self-efficacy than female students (M = 72.84, SD = 14.72)."
- Class test (Results 3.1.3): "F (2, 493) = 15.34, p < 0.001, η2 = 0.059" with advanced class M = 27.42 (SD = 4.88), key class M = 29.18 (SD = 5.02) and regular class M = 30.75 (SD = 5.15).
- Missing data (Method): "Little's MCAR test: χ2 = 47.23, df = 52, p = 0.654, allowing listwise deletion without bias."
- Correlations (Results 3.2 and Table 3): controlled motivation with self-efficacy r = -0.411, with learning strategies r = -0.325 and with physics achievement r = -0.279, all p < 0.001 with N = 496.
- Mediation (Table 4): a1 = -1.142 (SE 0.125), a2 = -0.648 (SE 0.162), d21 = 0.682 (SE 0.048), b1 = 0.152 (SE 0.032), b2 = 0.164 (SE 0.025), direct c' = -0.098 (SE 0.089, p = 0.272), total c = -0.537 (SE 0.086).

## Deterministic Forensic Verification

Twenty-nine kernel checks were run and sealed: 24 passing checks (REPRODUCED_CLEAN) and 5 failing checks (FINDING_CONFIRMED).

Failing checks:

1. Response rate (chk-response-rate-percent, CONTINGENCY_MARGIN_IMPOSSIBILITY). 496 / 557 = 89.048%, which rounds to 89.0% at one decimal. The printed 89.1% is outside the half-unit tolerance. Tier 3.
2. Self-efficacy overall mean (chk-se-gender-mean, RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY). The gender-weighted mean is (327 x 78.15 + 169 x 72.84) / 496 = 76.341. The printed overall mean is 76.28, a gap of 0.061 against a kernel allowance of 0.010. The implied pooled SD is 14.629 to 14.641, which is consistent with the printed 14.63. Tier 2.
3. Controlled-motivation overall mean (chk-cm-class-mean, RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY). The class-weighted mean is (155 x 27.42 + 133 x 29.18 + 208 x 30.75) / 496 = 29.288. The printed overall mean is 29.34, a gap of 0.052 against an allowance of 0.010. The implied pooled SD is 5.211 to 5.223, against the printed 5.12. Tier 2.
4. Little's MCAR p-value (chk-little-mcar, MINOR_NHST_DRIFT). The printed chi-square 47.23 on 52 df gives p = 0.662 (bounds 0.6615 to 0.6617), against the printed 0.654. Tier 3.
5. Participant flow (chk-participant-flow, SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY). The paper gives 557 students approached, 61 excluded (43 + 14 + 4), five more removed as outliers, and a final sample of 496. These parts sum to 562, five more than 557. The outlier count is printed as the word "Five". Tier 2.

The sibling subgroup check on the class-type splits of other variables could not be run. The paper prints class means only for advanced-class students on self-efficacy (M = 82.56), learning strategies (M = 98.34) and physics achievement (M = 91.23), so the other two class means for each variable are absent and a conservation check cannot be formed. Gender means are printed only for self-efficacy.

Passing checks (24): six Table 3 correlations (nhst r, df 494, with N = 496 and the constant 2 bound from quoted passages); four gender t-tests (self-efficacy t = 3.42, controlled motivation t = 1.23, learning strategies t = 0.87, physics achievement t = 1.65); two attrition chi-square tests (gender chi-square(1) = 0.87, p = 0.351; class chi-square(2) = 2.34, p = 0.310); the class-type F p-value (F(2, 493) = 15.34, p < 0.001); seven Table 4 path checks with CI, SE, t and p (regression_consistency); three Table 1 percentage checks (gender 65.9% and 34.1%, class 31.3%, 26.8% and 41.9%, tutorials 14.3% and 85.7%, each on N = 496); and the Table 3 positive semi-definite check (eigenvalues computed by the kernel).

Hand checks that were not sealed:

- Gender t from printed means. From M1 - M2 = 5.31, SD 14.28 and 14.72, and n = 327 and 169, the pooled-variance t is 3.88 and the Welch t is 3.85, with d = 0.37. The printed t = 3.42 and d = 0.32 do not follow. No kernel mode tests a two-group t from summary statistics.
- Class ANOVA from printed means. One-way ANOVA on the printed class means, SDs and counts gives F(2, 493) = 19.49 and eta-squared = 0.073, against printed F = 15.34 and eta-squared = 0.059. The printed p-value is reproduced by the kernel. No kernel mode tests ANOVA from summary statistics.
- Table 1 age. The age counts (5, 43, 411, 31, 6 for ages 15 to 19) give a mean of 16.98, matching the printed value. The sample SD from the same counts is 0.488, against the printed 0.52. The paper does not state whether age was recorded in whole years.
- Mediation identity. The printed total c = -0.537 and the sum c' + indirect effects = -0.098 + (-0.408) = -0.506, a gap of -0.031 whose rounding range is -0.029 to -0.034. The identity holds for OLS paths estimated on one sample with the same covariates in each equation. The paper does not state its covariates, and no kernel mode tests this identity.
- Table 5 proportions. Computed proportions of the total effect are 32.17 to 32.48, 19.70 to 19.88, 23.66 to 23.91 and 75.53 to 76.27 percent, against the printed 32.4, 19.7, 23.8 and 76.0. All four printed values lie inside these ranges.
- Table 5 bootstrap SEs and CIs cannot be recomputed from printed values.

Rows run and sealed: 29 kernel checks run, 29 sealed. Rows that miss or sit near a threshold: the response rate (89.048 against 89.1), the two subgroup means (gaps 0.061 and 0.052 against allowances of 0.010), the Little p-value (0.662 against 0.654), the participant flow (562 against 557), and the Table 5 proportion of the reported 19.7% (computed range from 19.70 to 19.88).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The participant-flow check asks which count would close the flow. If five outliers were removed from the 496 students with complete data, the analysed sample is 491. If 496 is the count after removal, 501 students provided complete data and 562 were approached. The paper prints 496 for both stages, so one of the counts must be wrong, and the paper does not show which.

The subgroup-mean checks ask whether the overall means match the group means. Both checks use the printed group counts, which sum exactly to 496. The gaps are 0.061 for self-efficacy and 0.052 for controlled motivation. Changing the SD denominator does not change either weighted mean, so the sensitivity of these results to the SD convention is zero.

The Little test check asks whether the printed p matches the printed chi-square and df. The paper states df = 52. Using df values from 50 to 54 gives p values of 0.585, 0.624, 0.662, 0.697 and 0.731, so no stated-df alternative produces 0.654. The rounding range of the chi-square does not move p outside 0.6615 to 0.6617.

The serial-mediation coefficients are the central result. Recomputing the standardized paths from the Table 3 correlations under a model without covariates gives -0.132 and 0.469 for the learning-strategies equation (printed -0.178 and 0.533) and -0.114, 0.161 and 0.304 for the physics-achievement equation (printed -0.051, 0.225 and 0.311). The printed a1 path also differs from its zero-order correlation: a simple regression would give a standardized coefficient equal to r = -0.411, while the printed coefficient is -0.400, and B x SD ratio gives -0.3997 (range -0.3993 to -0.400). Covariates in the model could produce this pattern, but the paper does not state any. Against that explanation, the printed total effect (beta = -0.279, B = -0.537) is what a simple regression on the Table 3 correlation gives. These mediation tests are therefore reported as inconclusive and not sealed.

## Falsification Checks & Alternative Explanations

Response rate. No other denominator is printed for the response rate. The 61 exclusions (43 + 14 + 4) reconcile with 557 - 496, so the arithmetic is internally consistent and the only question is the rounding of 89.048 to one decimal.

Participant flow. Two alternatives were considered. First, the five outliers were drawn from the 496 complete-data cases, which would make the analysed sample 491. Second, the outliers were drawn from a larger pre-listwise set, which would make that set 501. The paper states neither, and no stage in the paper adds cases back after removal. Each reading contradicts a printed count. A third reading, that the outliers are among the 61 excluded, is ruled out by the printed reasons, which already sum to 61.

Subgroup means. Both checks were run with the sample-SD and population-SD conventions. The weighted means do not depend on the SD convention. Listwise deletion is disclosed, but the group counts sum exactly to 496, so no additional missing-data subset is needed to explain the gap. No printed n for the overall self-efficacy or controlled-motivation mean differs from 496.

Little test. The printed df of 52 was used. The alternatives of df 50 to 54 were rerun by hand and none reproduces 0.654, so the drift finding does not depend on an unstated df.

Mediation paths. The zero-covariate reconstruction is the only deterministic test available from printed values, and it is sensitive to the covariate specification. Because covariates are not stated, the reconstruction is reported as a conditional result. Under a model with covariates the printed betas could differ from the zero-order correlations, so the finding is not sealed.

Mediation identity. The identity c = c' + sum of indirect effects holds for OLS on one sample with the same covariates in each equation. The gap of -0.031 is outside the computed rounding range, but the identity is conditional on the covariate set, which is not stated, so the gap is reported as unsealed.

## Limitations & Scope of Verdict

This audit covers the arithmetic that the printed text and tables allow to be recomputed. It does not assess whether the measures are valid, whether the sampling was representative, or whether the bootstrap procedure was implemented correctly. Supplementary files, raw data and analysis scripts were not retrieved. Verdict: FINDING_CONFIRMED on five sealed findings. None of them is a mediation estimate, and the printed t, F, chi-square, correlation and path rows reproduce from their own statistics apart from the Little test. The central serial-mediation coefficients could not be sealed, because the paper does not state whether covariates were used, so this audit does not confirm or dispute the headline mediation result.
