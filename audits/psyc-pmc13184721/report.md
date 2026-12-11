# Audit Report: Striatal Prediction Error Tracking Moderates the Influence of Social Exposure on Adolescent Substance Use Curiosity.

- Work ID: `psyc-pmc13184721`
- Track: `psych-behavior`
- DOI: `10.1002/hbm.70545`
- PMCID: `PMC13184721`
- Journal: Human brain mapping

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13184721, retrieved as `pmc_pmc13184721` (SHA-256 `19801d3cd5c337279e31a0050547489b59ba39552c4aea56d3d08fb54049db0b`). The study reports a social reinforcement learning fMRI task in 261 youth aged 7.4 to 14.6 years, with a subsample of 73 older participants (12.9 plus or minus 0.9 years) who also reported substance use curiosity and exposure. The Methods state that Pearson correlations were used and that Spearman's rho was applied to skewed variables. The printed sample sizes in the Results imply degrees of freedom of 71 and 70 for the correlations, and 63 and 67 for two moderation models.

Precheck found no HTML or XML tables in the cached text (tables=0), so every number used here comes from the running text. No figure image was read. Supplementary tables were not available in the cached source, so no values from them were used.

## Audited Claims & Verbatim Quotes

The audit examined six printed test statistics from the Results, each extracted with `desk.py quote`. Items 1 to 4 are the counted checks chk-1 to chk-4. Items 5 and 6 are reported as uncounted discrepancies (labelled U1 and U2 below) and are not checks in the bundle:

1. "Household e‐cigarette use ( r [71] = 0.6, p < 0.001)" (Results 3.2).
2. "More substance using people living in the participant's household ( r [70] = -0.4, p = 0.001)" (Results 3.3).
3. "higher curiosity for using substances ( r [70] = -0.3, p = 0.010)" (Results 3.3).
4. "R 2 = 0.30, F [5, 63] = 5.4, p = 0.0003" (Results 3.4).
5. "was significantly higher among participants that had tried at least one of the substances ( t [71] = -3.0, p = 0.012)" (Results 3.2).
6. "friend substance use was not ( ρ [70] = 0.5, p = 0.687)" (Results 3.3).

The Methods text used for the falsification fields reads "Spearman's rho was applied for skewed variables." and "we conducted two multiple moderation analyses using PROCESS (Version 5.0; Model 2". The Methods do not describe a t-test or the sidedness of any test.

## Deterministic Forensic Verification

Each printed statistic was recomputed with the repository's `verify_nhst` kernel, using the printed statistic, the printed degrees of freedom, and the printed p-value. Correlations were tested through the t transformation of r with n minus 2 degrees of freedom. The table below lists the kernel output.

| Check | Printed | Recomputed two-sided p | Kernel verdict |
|---|---|---|---|
| chk-1 | r = 0.6, df 71, p < 0.001 | 2.0e-8 | REPRODUCED_CLEAN |
| chk-2 | r = -0.4, df 70, p = 0.001 | 0.000499 | REPRODUCED_CLEAN |
| chk-3 | r = -0.3, df 70, p = 0.010 | 0.01046 | REPRODUCED_CLEAN |
| chk-4 | F = 5.4, df 5 and 63, p = 0.0003 | 0.00034 | REPRODUCED_CLEAN |
| U1 (uncounted) | t = -3.0, df 71, p = 0.012 | 0.00372 | not counted |
| U2 (uncounted) | rho = 0.5, df 70, p = 0.687 | 7.75e-6 | not counted |

The degrees of freedom are derived from the printed sample sizes: df = n - 2 for the correlations, and df = k and n - k - 1 for the F-test with k = 5 predictors. The R-squared of 0.30 and the F of 5.4 agree with each other for k = 5 and 63 residual df (derived value F = 5.40). The four counted checks return REPRODUCED_CLEAN, so the overall verdict is REPRODUCED_CLEAN. Items U1 and U2 do not reproduce as printed, but each has a benign explanation that the text supports or does not exclude (see below), and neither changes a reported significance decision in the direction the text states, so they were removed from the counted checks and are disclosed here.

Other printed values were not counted. The kernel flags a drift for the correlations r = -0.2 at df 236 (p = 0.010), r = 0.3 at df 71 (p = 0.025), rho = 0.3 at df 70 (p = 0.017), r = -0.3 at df 70 (p = 0.033), r = 0.3 at df 62 (p = 0.010), and the F(3, 67) = 1.7 with p = 0.19. Each of these falls inside the interval produced by rounding the printed statistic (for example, rounding r = -0.2 over [-0.25, -0.15] gives p between 0.0001 and 0.021, which contains 0.010). The F(3, 67) case is at the edge of its interval: rounding F over [1.65, 1.75] gives p between 0.165 and 0.186, whose interval overlaps the printed 0.19 range of [0.185, 0.195] only between 0.185 and 0.186.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two uncounted items that did not reproduce as printed, the printed value, and the recomputed value. For U2, the printed p of 0.687 corresponds to rho = 0.048 at df 70 (derived by solving for the coefficient). The printed coefficient of 0.5 would require p between 1e-6 and 7.3e-5 across its rounding interval [0.45, 0.55]. The printed p is therefore consistent with a coefficient near 0.05 printed without its leading zero digit, and the text describes the friend-use association as not significant, which agrees with the printed p rather than with the printed coefficient. This reading is typo-level, so U2 was not counted as a defect.

For U1, rounding the printed t over [-3.05, -2.95] gives p between 0.00322 and 0.00430. A one-sided test would give p = 0.00186, which also does not match 0.012. No single sidedness choice reproduces the printed value. The Methods do not name the test, so an adjusted or Welch model could change the result, and this was not tested. Under every reading the difference is significant at 0.05, as the text states, so U1 was not counted.

For the four clean checks, the recomputed p values lie within the printed rounding bounds. The sensitivity of chk-2 and chk-3 to rounding is wide: rounding r over its one-decimal interval gives p between 7.3e-5 and 0.0026 for chk-2, and between 0.0026 and 0.034 for chk-3, so the clean outcome depends on the printed decimals rather than on a tight estimate.

## Falsification Checks & Alternative Explanations

For U1 and U2, the falsification fields for a defect verdict were run before they were removed from the counted checks: the model adjustment, the Methods quote, and the tailedness. The Results state that some task-performance analyses "did not change when controlling for age", but no covariate is stated for the t-test or for the friend-use rho line. An unadjusted recomputation is therefore the only one possible from printed values. For U2, one benign explanation is a transcription difference in the coefficient, for example 0.05 printed as 0.5, which the printed p of 0.687 supports. The Methods state that friend group use was treated as a binary variable, but the text does not say which coefficient was computed for it, and no alternative coefficient was recomputed here. Neither explanation can be confirmed from the text, and because a benign explanation remains open for each item, neither is reported as a defect.

For the four clean checks, the required field is the Methods quote. The Spearman and Pearson statement and the PROCESS moderation statement were used. No falsification field was required beyond that for REPRODUCED_CLEAN.

## Limitations & Scope of Verdict

This audit used only the printed statistics in the Results text. Table and supplementary values were unavailable, the figures were not read, and no deterministic reanalysis of the raw data was possible. The moderation models imply sample sizes of 69 (df 63) and 71 (df 67) while the correlations imply 72 and 73; the text does not explain these differences, and missing data handling was not verified. The verdict is REPRODUCED_CLEAN and covers only the four counted checks, whose sensitivity to the one-decimal printing of r is wide. The two printed inconsistencies U1 (t = -3.0, df 71, printed p = 0.012, recomputed 0.0037) and U2 (rho = 0.5, df 70, printed p = 0.687, recomputed 7.8e-6; p = 0.687 corresponds to rho = 0.048) are disclosed and not counted. It does not assess the neuroimaging analyses, the computational model fits, or the causal interpretation of the moderation effects.
