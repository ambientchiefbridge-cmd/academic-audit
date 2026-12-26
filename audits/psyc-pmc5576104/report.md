# Audit Report: Psychometric assessment of three newly developed implementation outcome measures.

- Work ID: `psyc-pmc5576104`
- Track: `psych-behavior`
- DOI: `10.1186/s13012-017-0635-3`
- PMCID: `PMC5576104`
- Journal: Implementation science : IS

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5576104, recorded as source `pmc_pmc5576104` (`jats_xml`) with SHA-256 `28ecc9f800cad807b1124617f0b932a486cba5412e63749149bc25a3b8be8675` in `source_snapshot.json`. The paper reports three studies of new measures of acceptability, appropriateness and feasibility of an intervention. Study 1 is a web survey of 63 implementation scientists and mental health professionals (N = 63) that assesses item-to-construct assignment and runs an exploratory and a confirmatory factor analysis. Study 2 is an online vignette experiment with 326 counselors (N = 326) that estimates a three-factor confirmatory model, reliability and known-groups ANOVA. Study 3 re-administers the experiment to a subsample (95 test-retest and 97 sensitivity-to-change respondents) and reports test-retest correlations and regressions of change scores.

The printed tables are Table 1 (item-level Wilcoxon medians and p-values for 31 items, N = 63), Table 2 (ANOVA F, degrees of freedom and partial eta-squared with R-squared for N = 326) and Table 3 (regression coefficients, standard errors and p-values for N = 97). The paper also prints chi-square statistics with fit indices in two figure captions. The paper lists three supplementary files (Additional files 1 to 3); they were not retrieved, and no value from them was used.

## Audited Claims & Verbatim Quotes

The audit covers the chi-square statistics and RMSEA in the two confirmatory-factor-analysis captions, the twelve coefficient rows of Table 3, the fifteen partial eta-squared and two adjusted R-squared rows of Table 2, and the Abstract and Results sentences that repeat the fit statistics. Quotes were extracted from the cached JATS XML.

- Study 1 caption: "χ 2 (87) = 120.6, p =.01; CFI = 0.98 ; RMSEA = 0.08, CI [0.04-0.11]".
- Study 2 caption: "χ 2 (49) = 147.9, p = <.001; CFI = 0.96; RMSEA = 0.079, CI [0.06-0.09]".
- Study 2 Methods: "using maximum likelihood estimation".
- Study 1 Methods: "A three-factor CFA model using robust weighted least-squares estimation was then tested".
- Study 3 Methods: "We assessed sensitivity to change using linear regression models to predict the difference score".
- Table 3 header: "Regression analysis of sensitivity to change, N = 97".

The Abstract's fit values (CFI = 0.98 and RMSEA = 0.08 for the five-item model; CFI = 0.96 and RMSEA = 0.08 for the three-factor model; loadings 0.79 to 0.94 and 0.75 to 0.89) agree with the Results and captions at printed precision, as do the alpha values 0.85, 0.91 and 0.89 in Study 2 and Study 3. Those agreements were compared by hand, and the alpha values are not testable from the printed values alone.

## Deterministic Forensic Verification

Precheck reported three tables, two figures and three supplementary files, with `nhst_scanned` at zero. Because the tables hold regression coefficients, ANOVA statistics and fit indices, they were opened and the paper was not released. The leads run reported no count or percentage leads and no estimate leads.

Ten checks were run and sealed, all REPRODUCED_CLEAN.

1. Study 1 chi-square. chi-square(87) = 120.6 gives an upper-tail p of 0.00999, which rounds to the printed .01.
2. Study 2 chi-square. chi-square(49) = 147.9 gives p of about 7e-12, consistent with the printed "< .001".
3. Study 2 RMSEA. The maximum-likelihood RMSEA sqrt((147.9 - 49) / (49 x (326 - 1))) is 0.0788, which rounds to the printed 0.079. The same formula with N in place of N - 1 gives 0.0787, also 0.079. The kernel run used the paper's printed sample size.
4. Table 3, regression coefficients (N = 97). Seven of the twelve rows were sealed, each with its printed beta, standard error and p value bound to the printed tokens. Residual df is 93 (N = 97 minus four estimated terms: the intercept and three assignment-order indicators), which follows from the printed N and the listed predictors. The kernel accepts a degrees-of-freedom value only from a printed number, so the sealed rows use the normal reference; for these rows the normal and t(93) two-sided p-values differ by 0.003 or less (derived). The sealed rows are the three intercepts, the low-high appropriateness row, and the three high-high rows. Three of them have a negative printed beta (intercept, acceptability; high-high, appropriateness and feasibility). The printed minus sign is a separate character from the number and cannot be matched by the binding, so the absolute value was entered. The two-sided p-value depends only on the size of beta over its standard error, so the result does not depend on the sign. Each sealed row reproduces its printed p value within rounding.

The chi-square degrees of freedom match the model as described. Study 1 has 15 indicators, which gives 120 covariance moments, and 33 free parameters (15 loadings, 15 residual variances and 3 factor covariances), so df = 87. Study 2 has 12 indicators, which gives 78 moments, and 27 free parameters plus 2 added residual covariances, so df = 49. Both printed df values follow from the stated models (derived, not a kernel check).

Table 2 by hand. For each of the 15 printed partial eta-squared values, F x df1 / (F x df1 + 320) rounds to the printed value at printed precision (derived). The residual df of 320 equals 326 minus six estimated terms, which is consistent with the listed effects. Adjusted R-squared computed as 1 - (1 - R^2) x 325 / 320 gives 0.42, 0.36 and 0.41 for R-squared values of .43, .37 and .42, matching the printed adjusted values. These were not sealed, because the kernel has no partial eta-squared or multi-predictor R-squared mode.

Rows not sealed.

- Table 3, five rows printed as p < .0001 (low-high acceptability and feasibility; high-low acceptability, appropriateness and feasibility). The kernel has no operator parameter and tests p by equality, so a bound cannot be sealed. By hand, |beta| over SE is at least 4.87 at the rounding corners of these five rows, and the two-sided p-value on 93 df is below .0001 at every corner (derived).
- Table 3, low-high appropriateness, sealed with the bound 0.0001. The point estimate gives |t| = 4.0, so the two-sided p on 93 df is 0.00013 at the point and below .0001 only at the favourable rounding corner (|t| of about 4.07 or more, which the rounding interval reaches at 4.15). The sealed check compares p rounded to four decimals, so this bound is weaker than the printed one; the row is reported as consistent, not as a strict confirmation of the bound.
- Table 2, feasibility column: F = 4.1 (acceptability factor) and F = 4.9 (appropriateness factor) carry no asterisk, while the key reads "*p < .05". Their uncorrected p-values are about 0.044 and 0.028 on 1 and 320 degrees of freedom (derived). The paper names no correction for these omnibus tests. A multiplicity correction across the five effects of a dependent variable would clear both, and the paper does not rule one out, so the result depends on an unstated method and is not sealed as a finding.
- Study 1 CFA RMSEA of 0.08 with CI 0.04 to 0.11: the study used robust weighted least squares, so the printed chi-square is a scaled statistic that the simple formula does not reproduce. Not sealed.
- Study 1 Table 1 Wilcoxon p-values and medians: the rank statistics and item-level data are not printed. Not testable.
- Study 3 test-retest correlations of 0.80, 0.73 and 0.88 are described as corrected for attenuation by dividing by the square root of the product of alphas. The uncorrected correlations are not printed, and the paper does not state which alpha values enter each correction. Not testable.
- Study 1 item counts. The Measures text gives 12 acceptability, 11 appropriateness and 8 feasibility items. Table 1 lists 12, 10 and 9 items. Both total 31. The matched-claim tolerance at zero decimals (one unit in total) would not flag the one-item gap in each direction, so it is reported here and not sealed.
- Study 1 professional role shares. The text gives 17% administrators and 13% clinicians among 27 mental health professionals. No whole count out of 27 gives either percentage. Counts of 4 and 3 out of 23 give 17.4% and 13.0%, so the role item's denominator is not stated. Not sealed.
- Study 2 ANOVA variance statement. The text gives 42%, 37% and 42% of variance accounted for. The printed R-squared values are .43, .37 and .42, and the adjusted values are .42, .36 and .41. The acceptability figure matches the adjusted value and the appropriateness and feasibility figures match the unadjusted values, so no single reading matches all three. Not sealed.

Derived and consistent values, not sealed as checks. Study 1 percentages reproduce on N = 63: 68% male (43), 94% Caucasian (59), 3% African American and 3% Asian (2 each), 11% Hispanic (7), and 78% of the 36 scientists funded as principal investigators (28). Study 3 counts are internally consistent: 95 plus 97 equals 192, 192 of 296 invited is 65%, and two bivariate outliers reduce the appropriateness test-retest N to 93. Study 2 gender percentages (28% male, 71% female, one non-binary respondent) are consistent with 326 respondents for at least one whole-count combination, so no finding follows.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a chain from printed statistics to printed p-values. The chi-square statistic and its degrees of freedom determine the p-value, and the chi-square, degrees of freedom and sample size together determine the RMSEA. The Table 3 p-values follow from the coefficient and its standard error on 93 degrees of freedom (normal reference for the sealed rows).

For the Study 2 RMSEA, the printed 0.079 would round to 0.080 only if the chi-square were at least about 149.7, which is about 1.8 above the printed 147.9 (derived). Rounding the chi-square to one decimal (plus or minus 0.05) moves the RMSEA by less than 0.00001 (derived).

For Table 3, the acceptability intercept (beta -0.06, SE 0.10) gives a two-sided p-value between 0.496 and 0.602 on 93 degrees of freedom across the rounding interval of beta (-0.065 to -0.055) and SE (0.095 to 0.105) (derived). The printed p-value of .5732 lies inside that interval, so rounding alone accounts for the difference from the point estimate of 0.55.

The two unmarked F-tests in Table 2 are significant without any correction. A multiplicative correction of at least 1.14 (for F = 4.1) or 1.81 (for F = 4.9) would make them consistent with the missing asterisks. A Bonferroni correction over five effects gives 0.22 and 0.14 (derived), so whether the key was applied to these cells depends on the unstated correction, which is why they are not sealed.

## Falsification Checks & Alternative Explanations

Alternative 1, a different degrees-of-freedom convention for the chi-square tests. The printed df values (87 and 49) equal the counts derived from the stated models, so no alternative convention is needed to reproduce the printed p-values.

Alternative 2, a different RMSEA denominator. The RMSEA with N and with N - 1 both round to 0.079, so the choice of denominator does not affect the sealed check.

Alternative 3, the Table 3 p-values use a different degrees-of-freedom count. The residual df of 93 follows from N = 97 and four estimated parameters. A df of 92 or 94 changes these p-values only beyond the fifth decimal place (derived), so the choice does not affect the sealed checks.

Alternative 4, a multiplicity correction applied to the Table 3 p-values. The paper states none, and every sealed Table 3 row reproduces without one, and the five bounded rows are below .0001 without one, so no correction is needed to explain the printed values.

Alternative 5, the Table 2 asterisks reflect a correction. This is the one open alternative. Uncorrected p-values are about 0.044 and 0.028, and any correction across the five effects of a dependent variable (for example Bonferroni or Holm) would make both non-significant, which matches the absence of asterisks. The paper does not state a correction for these omnibus tests, and the Tukey procedure it names applies to pairwise comparisons. The cells are therefore reported as depending on an unstated method.

Alternative 6, the text's Study 2 variance percentages reflect the adjusted R-squared. Acceptability matches the adjusted value, while appropriateness and feasibility match the unadjusted values. Neither reading explains all three, so the sentence cannot be tested without the paper stating which quantity it reports.

## Limitations & Scope of Verdict

The verdict covers the printed chi-square statistics, the Study 2 RMSEA, the seven sealed Table 3 coefficient rows, and the hand computations listed above, including the five Table 3 rows printed as below .0001. It does not cover the item-level survey and vignette data, which are not printed, or the three supplementary files, which were not retrieved. The Study 1 RMSEA, the Table 1 Wilcoxon p-values, the test-retest corrections, and the alpha values cannot be recomputed from the printed values. Two text counts and one denominator are reported without being sealed, because the paper does not state the matching definition or denominator that would make them deterministic. The verdict is REPRODUCED_CLEAN for the ten sealed checks; it is not a statement about the validity of the measures.
