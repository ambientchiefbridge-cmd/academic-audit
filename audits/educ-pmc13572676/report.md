# Audit Report: The relationship between intolerance of uncertainty and academic burnout among university students: the mediating role of future time perspective and the moderating role of psychological flexibility

- Work ID: `educ-pmc13572676`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1922858`
- PMCID: `PMC13572676`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13572676` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13572676&retmode=xml` (SHA-256: `d9e202c3a75cd75d2cf48093006f2c3646316ec5912cc0f1a556c93e940fd297`)

The article reports a cross-sectional questionnaire survey of 855 Chinese university students from five provinces (Methods). It contains six tables: Table 1 (means, SDs and Pearson correlations, N = 855), Table 2 (PROCESS Model 14 coefficients), Table 3 (conditional indirect effects and the index of moderated mediation), Table 4 (hierarchical regressions in Panels A to C and block-change tests in Panel D), Table 5 (measurement-model fit) and Table 6 (observed-score and latent-variable moderation results). The analysis uses percentile bootstrap intervals with 5,000 resamples for indirect effects and HC3 robust standard errors for regression coefficients. The source used for every quotation is the JATS XML of the published article. No supplementary material was retrieved, and the article text contains no trial registration statement.

## Audited Claims & Verbatim Quotes

Each sealed check quotes the printed statistic from the text or table and the printed residual degrees of freedom or sample size from the table footnote. The quotations are stored in the `source_locator` and `additional_locators` fields of `proof.json`. The main printed values audited were:

- Correlations (Table 1 and Section 3.2, N = 855, two-tailed): r = -0.081 with p = 0.018 (intolerance of uncertainty and psychological flexibility); r = 0.411, r = -0.410, r = 0.485, r = -0.638 and r = -0.376, each with p < 0.001.
- Focal coefficients (Table 2 and Sections 3.3 to 3.5): IU to FTP, B = -0.364, HC3 SE = 0.029, t = -12.725, df 845; IU to academic burnout, B = 0.286, SE = 0.050, t = 5.717, df 842; FTP to academic burnout, B = -0.791, SE = 0.060, t = -13.219, df 842; FTP x PF interaction, B = -0.141, SE = 0.039, t = -3.571, df 842.
- Block-change Wald tests (Table 4 Panel D): chi2(8) = 67.550 for the covariate block and chi2(3) = 846.928 for the IU, FTP and PF block, both printed with p < 0.001.
- Conditional indirect effects (Table 3 and Section 3.5): 0.236 at low, 0.288 at mean and 0.340 at high psychological flexibility; index of moderated mediation 0.051 with percentile-bootstrap CI [0.023, 0.082].
- Simple slopes (Section 3.5): B = -0.648 at -1 SD, -0.791 at the mean, -0.935 at +1 SD of psychological flexibility.
- Latent-variable results (Table 6 and Section 3.6): strict FTP x PF interaction B = -0.173, SE = 0.072, p = 0.016; latent index 0.105, SE = 0.043, p = 0.015.

The text quotations of means, standard deviations and correlations equal the values in Table 1 exactly.

## Deterministic Forensic Verification

Sealed checks: 12 of 12 pass. These are six Pearson correlation tests (two-tailed, df = N - 2 = 853, with N = 855 from the Table 1 footnote); four t tests on focal coefficients (df 845 and 842 from the Table 2 footnote, reported p < 0.001); and two chi-square tests on Table 4 Panel D blocks (df 8 and 3). Each sealed check was run through the verification kernel with its printed statistic, printed df and printed p.

Correlation tests. For r = -0.081 the two-tailed p is 0.01784, which rounds to the printed 0.018 (one-tailed would be 0.00892, so the two-tailed reading is the one the printed p matches; Table 1 states that all p values are two-tailed). For the five other correlations the two-tailed p values are below 1e-30 and match the printed p < 0.001.

Coefficient tests. Each printed t equals B divided by its SE within the rounding bounds of B and SE: for example -0.364 / 0.029 = -12.55 (bounds -12.32 to -12.79, printed -12.725); 0.286 / 0.050 = 5.72 (printed 5.717); -0.791 / 0.060 = -13.18 (printed -13.219); -0.141 / 0.039 = -3.62 (printed -3.571). Every printed t gives a two-tailed p far below 0.001 at the stated df. The interaction t of -3.571 squared gives 12.751, matching the printed block-3 Wald chi2(1) = 12.750 of Table 4 Panel D; that block is the same statistic and is counted once.

Extended run of the t-rows. Beyond the four sealed coefficient tests, all 36 printed t rows of Table 2 and Table 4 Panels A to C were recomputed: 31 rows from Panels A to C, the IU to FTP row from Table 2, and four burnout rows of Table 2 that repeat Panel C. All 36 rows have t values within the rounding bounds of their printed B and SE, and all printed p values (3-decimal or < 0.001) agree with the p implied by the printed t and df within the half-unit rounding of p. Unique statistics: 32.

Correlation rows run: 6 of 6 reproduce. Sealed: 6 correlations, 4 coefficient t tests, 2 chi-square tests; 12 checks sealed, 12 pass.

Derived values, recomputed from printed numbers (not sealed as kernel checks):

- Adjusted R2 (Table 4 Panel D, n = 855, k = 8, 11, 12 predictors): step 1 gives 0.0440 (printed 0.044); step 2 gives 0.4671 at the printed R2 of 0.474, and 0.4676 at R2 = 0.4745, the upper rounding bound, which rounds to the printed 0.468; step 3 gives 0.4736 (printed 0.474). Step 2 therefore reproduces within rounding.
- Cohen's f2 for the interaction = 0.007 / (1 - 0.481) = 0.0135, printed 0.013.
- Standardized betas for linear terms: PF beta = -0.146 x 1.021 / 1.212 = -0.123 (printed -0.123); FTP beta = -0.791 x 0.719 / 1.212 = -0.469 (printed -0.469); IU beta = 0.286 x 0.816 / 1.212 = 0.193 at the central values, and the printed 0.192 lies inside the rounding bounds (0.1920 to 0.1931). These reproduce within rounding from the SDs in Table 1.
- Conditional indirect effects: a = -0.364 and the FTP slope at each level of psychological flexibility b(w) = -0.791 - 0.141 w, with w = -1.021, 0, +1.021 (the SD of psychological flexibility). This gives 0.2355, 0.2879 and 0.3403, printed 0.236, 0.288 and 0.340. The index of moderated mediation a x b3 = -0.364 x -0.141 = 0.0513, printed 0.051.
- Simple slopes at -1 SD, mean and +1 SD: -0.647, -0.791 and -0.935 (printed -0.648, -0.791, -0.935), all within rounding of the printed coefficients and SD 1.021.
- Table 5: chi2/df = 8589.156 / 2131 = 4.031, 6694.055 / 2131 = 3.141, 8718.916 / 2131 = 4.091, matching the printed values. RMSEA = sqrt((chi2/df - 1) / (N - 1)) with N = 855 gives 0.046, 0.044, 0.098, 0.060, 0.050 and 0.060, matching each printed RMSEA at three decimals.
- Table 6: the strict FTP x PF z = -0.173 / 0.072 = -2.403 gives p = 0.0163 (printed 0.016); the latent index z = 0.105 / 0.043 = 2.442 gives p = 0.0146 (printed 0.015); the observed IU x PF model 7 gives z = 0.742 and p = 0.458 (printed 0.461, inside the SE rounding); model 5 gives z = 0.579 and p = 0.563 (printed 0.562). The latent models use robust SEs and a delta-method index as the paper states, so these were not sealed.

Checks not sealed, and why:

- Standardized beta of the FTP x PF product term, printed -0.086 (Table 4 Panel C). The paper states that this beta standardizes the constructed product term, and its sample SD is not printed. The printed value implies an SD of 0.734 to 0.743 for the product, derived from B = -0.141 and SD_Y = 1.212. A normal-theory calculation with r = 0.485 between the predictors would give a product SD near 0.82 and a beta near -0.095, but the distribution of the measured variables is not given, so this cannot be decided deterministically. Unsealed.
- Percentile-bootstrap intervals in Table 3 and the index CI: these cannot be recomputed from printed values.
- Estimate-versus-CI leads generated by the screening step for the Table 3 conditional indirect effects and the index, with their printed Boot SE and percentile CI: 0.236 (Boot SE 0.036, CI [0.169, 0.309]); 0.288 (Boot SE 0.033, CI [0.226, 0.356]); 0.340 (Boot SE 0.036, CI [0.273, 0.416]); index 0.051 (Boot SE 0.015, CI [0.023, 0.082]). Each estimate lies inside its printed interval, so these leads are false positives that do not indicate a mismatch.
- Variance inflation factors (Section 3.1) and the Harman unrotated-factor variance share: the auxiliary R2 values and eigenvalues are not printed.
- CFI, TLI, CR and AVE (Table 5): the baseline-model chi2 and the loadings are not printed.

No check in this bundle found a printed statistic that fails its recomputation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity to the printed rounding: across the rounding bounds of r = -0.081 (-0.0815 to -0.0805), the two-tailed p runs from 0.01715 to 0.01856, which rounds to 0.017 to 0.019. The printed 0.018 lies inside that range and matches the central value (0.01784). One-tailed testing of the same r would give about 0.009, which does not match the printed p, so the two-tailed reading is the one consistent with the printed value, as Table 1 states. For the coefficient t tests, every printed t stays within its rounding bounds and every two-tailed p stays below 0.001 across those bounds.

Mechanism of the reported effect. The indirect path runs from intolerance of uncertainty to future time perspective (a = -0.364) and from future time perspective to academic burnout (b = -0.791 at the mean of psychological flexibility). Psychological flexibility enters the second path through the interaction (-0.141 per unit). The index a x b3 = 0.051 is the change in the indirect effect per unit of psychological flexibility. If the interaction coefficient were zero, the conditional indirect effect would be the same at all three levels (0.288), so the printed low, mean and high values (0.236, 0.288, 0.340) depend on the printed interaction coefficient. The Table 6 latent model gives a larger interaction (-0.173) and index (0.105); both have the same sign as the observed-score estimates.

What would change the conclusion. A printed statistic would need to fail its recomputation for the decision to change. None does in the sealed checks. The only unresolved quantity with a bearing on a reported result is the standardized beta of the product term, and the reported interaction p value (< 0.001) does not rest on that beta. The interaction's incremental effect (Delta R2 = 0.007) is reported as negligible by the paper itself.

## Falsification Checks & Alternative Explanations

Methods quote for each sealed correlation: "All p values are two-tailed and were not adjusted for multiple comparisons." Methods quote for each sealed coefficient test: "HC3 robust standard errors were used to provide heteroskedasticity-consistent inference for the regression coefficients." Methods quote for each sealed chi-square: "HC3 Wald χ 2 tests the robust contribution of each newly entered block, not ΔF."

Alternative explanations considered:

- Unstated degrees of freedom. The residual df for the focal equations are printed (845 and 842) and agree with the counts implied by N = 855 and the listed predictors (8 covariate columns plus the focal terms). The df for the Table 1 correlations is N - 2, with N printed.
- Unadjusted multiple comparisons. The paper states that the Table 1 p values were not adjusted. The coefficient p values are reported without a correction statement; all are below 0.001 and would remain so under any standard correction.
- Tails. For the correlation checks the paper states two-tailed p values. For the coefficient t tests, all printed p values are below 0.001 under either tail, so the tail convention does not affect the result.
- Bootstrap versus analytic intervals. The indirect-effect and index intervals are percentile bootstraps, so their printed limits are not symmetric about the estimate. Each estimate lies inside its printed interval, and the paper states the bootstrap procedure.
- Robust versus classical SEs. The coefficient SEs are HC3 robust; the paper states this. The block Wald statistics are robust Wald tests, not F tests, and the paper says so. The classical Delta R2 is computed from OLS, as stated.
- Sample-specific centering. Future time perspective and psychological flexibility are mean-centered, and the lower-order coefficients are evaluated at the mean of the other variable, as printed. The simple-slope values and conditional indirect effects reproduce under this centering at the printed SD of 1.021.

## Limitations & Scope of Verdict

The verdict covers only the printed statistics that could be recomputed from printed values: correlation p values, focal and covariate t tests with printed df, block chi-square tests, and derived quantities such as adjusted R2, conditional indirect effects, simple slopes and the RMSEA values. The verdict does not cover the raw data, the item-level scoring, the bootstrap draws, the latent-variable models themselves, or the full measurement model. The survey is cross-sectional and self-reported; the verdict makes no claim about causal direction. The unsealed product-term beta and the CFI and TLI values are not decided here, and the correlation-based checks rely on the printed statement that all p values are two-tailed. No supplementary material was retrieved, and the study was not checked against any trial or preregistration record, since none is listed.
