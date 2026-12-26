# Audit Report: Self-Concept Clarity and Loneliness among College Students: The Chain-Mediating Effect of Fear of Negative Evaluation and Self-Disclosure

- Work ID: `educ-pmc10967751`
- Track: `education-policy`
- DOI: `10.3390/bs14030194`
- PMCID: `PMC10967751`
- Journal: Behavioral sciences (Basel, Switzerland), 2024

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML full text of the article (source identifier pmc_pmc10967751; SHA-256 recorded in source_snapshot.json). Every quotation, count and coefficient in this report was taken from that file. The article reports a cross-sectional online survey of 1145 Chinese college students, with four measures (self-concept clarity, fear of negative evaluation, self-disclosure and loneliness) analysed by a chain-mediation model (PROCESS Model 6) with gender, only-child status and place of origin as covariates. No supplementary material is listed in the cached source, so no supplementary value is checked here.

![Mechanism of the audit checks](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the sample composition in Section 2.1, the Table 1 correlation matrix with its significance stars, the Table 2 regression coefficients and model fit values, and the Table 3 indirect effects. The Abstract, the Results text and the tables state the same sample size, the same coefficients and the same reliability values, and these were compared where they overlap.

Sample size and composition. Section 2.1 states "1145 (M = 21.46 years" as the valid sample, "595 (51.97%) males and 550 (48.03%) females", "911 (79.56%) undergraduates and 234 (20.44%) postgraduates", "609 (53.19%) only child and 536 (46.81%) non-only child", and "709 (61.92%) from urban areas and 436 (38.08%) from rural areas".

Table 1 correlations. The claim under test is the star level on the correlation between self-concept clarity and place of origin, printed as "−0.06 **" with the footnote "* p < 0.05, ** p < 0.01" and n = 1145.

Table 1 correlations used as checks: fear of negative evaluation with self-concept clarity, "−0.67 **"; loneliness with fear of negative evaluation, "0.50 **".

Table 2 model fit. The loneliness model prints "R 0.59, R² 0.34, F 99.97" with six predictors; the fear-of-negative-evaluation model prints "R 0.68, R² 0.46, F 241.08"; the self-disclosure model prints "R 0.36, R² 0.13, F 33.40".

Table 2 and Table 3 coefficients are quoted in the Results text, for example "β = −0.89, t = −30.48" and "mediation effect = −0.111, SE = 0.018, bootstrap 95% CI: [−0.145, −0.075]". The text and Table 2 give the same values for every coefficient that appears in both places.

## Deterministic Forensic Verification

Eight checks were run and all eight are sealed in proof.json: two FINDING_CONFIRMED discrepancies (MINOR_NHST_DRIFT and CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY) and six REPRODUCED_CLEAN.

1. Self-concept clarity with place of origin, r = -0.06 printed with two stars. With n = 1145 the two-tailed p is 0.042 (derived; t = -2.03 on 1143 df). The one-tailed p is 0.021 (derived). Across the printed rounding range (-0.065 to -0.055), the two-tailed p runs from 0.028 to 0.060 (derived). No value in that range reaches p < 0.01, so the printed two stars do not match under either tail. The single star would match. The significance decision at 0.05 is unchanged. This check is a sealed discrepancy.
2. Fear of negative evaluation with self-concept clarity, r = -0.67 with two stars: consistent (derived two-tailed p below 0.001). REPRODUCED_CLEAN.
3. Loneliness with fear of negative evaluation, r = 0.50 with two stars: consistent (derived two-tailed p below 0.001). REPRODUCED_CLEAN.
4. Gender, 595 and 550 of 1145: 595/1145 = 51.97% and 550/1145 = 48.03% (derived), matching the printed percentages at two decimals. REPRODUCED_CLEAN.
5. Level of study, 911 and 234 of 1145: 79.56% and 20.44% (derived), matching. REPRODUCED_CLEAN.
6. Only-child status, 609 and 536 of 1145: 53.19% and 46.81% (derived), matching. REPRODUCED_CLEAN.
7. Place of origin, 709 and 436 of 1145: 61.92% and 38.08% (derived), matching. REPRODUCED_CLEAN.
8. Table 2, self-disclosure model, place of origin. The printed coefficient is 0.06 and the printed t is -1.25, which have opposite signs. Ordinary least squares on the Table 1 correlations and standard deviations gives a slope of -0.054, with a feasible range of -0.075 to -0.032 (derived). The other four coefficients (0.12, -0.08, 0.14, -0.16) and the R-squared of 0.13 reproduce. This check is a sealed discrepancy, tier 2.

Rows run and sealed: all 28 Pearson correlations in Table 1 were run through the same two-tailed r-test with df = 1143 (derived from n = 1145 minus 2). Twenty-seven agree with their printed star levels. The one mismatch is check 1. Of these 28, the three checks above are sealed (checks 1 to 3); the remaining 25 were run and are not sealed separately. The lower-triangle correlations with no star (for example gender with place of origin, 0.02) have derived p values above 0.05, as printed.

Table 2 coefficient reproduction. Using the Table 1 correlation matrix (two-decimal rounding), ordinary least squares reconstructs the three R-squared values within rounding: fear of negative evaluation 0.459 (feasible 0.451 to 0.468), self-disclosure 0.127 (0.121 to 0.134) and loneliness 0.346 (0.337 to 0.356). The printed 0.46, 0.13 and 0.34 lie inside those intervals. The printed coefficients are unstandardized: the standardized self-concept clarity coefficient recomputed from the matrix is -0.666, which becomes -0.89 when multiplied by SD(fear of negative evaluation)/SD(self-concept clarity) = 1.05/0.79 (derived). The printed t statistics need standard errors, which are not printed.

Table 3 products. Path 1 is -0.89 × 0.12 = -0.107 (derived), within the rounding range of the coefficients (-0.102 to -0.112) that contains the printed -0.111. Path 2 is 0.14 × -0.15 = -0.021 (derived), within the range (-0.0196 to -0.0225) containing the printed -0.020. Path 3 is -0.89 × -0.16 × -0.15 = -0.021 (derived), within its range (-0.0199 to -0.0229). The printed total indirect effect -0.152 is the sum of the three printed paths.

Rows run and sealed: 8 run, 8 sealed (2 discrepancies, 6 clean).

## Counterfactual Mechanism & Sensitivity Analysis

The place-of-origin coefficient in the self-disclosure model would agree with its t statistic and with Table 1 if a minus sign were restored. Place of origin is a covariate and its t of -1.25 is not significant, so no conclusion depends on it.

The star-level discrepancy changes one printed star level and leaves the correlation itself unchanged. Its significance decision at 0.05 is the same at the printed value and at the recomputed value. The correlation between self-concept clarity and place of origin is a covariate relationship in this model; place of origin is one of three covariates and is not a focal predictor. Changing its star level does not change any coefficient reported in Tables 2 or 3, because those coefficients come from the regression models, not from the Table 1 star labels. The mediation results in Table 3 are therefore unaffected.

Under a one-tailed reading the p value is 0.021, still above the two-star threshold, so the discrepancy holds under either tail. The printed two stars would be consistent only with a p value below 0.01, which no two-tailed or one-tailed reading of r = -0.06 with n = 1145 supplies.

For the loneliness model, dropping the printed R-squared rounding from 0.34 to 0.345 changes the implied F by about 2.3 percent (derived: F at R-squared 0.34 is 97.7, against the printed 99.97). This is the item left unsealed below, not a change to the sealed result.

## Falsification Checks & Alternative Explanations

For the place-of-origin coefficient, three alternatives were tested. Rounding of the correlations cannot make the slope positive. Reversing the coding of the variable would change the sign of the coefficient and the t statistic together, so it cannot explain opposite signs. A different sample is ruled out because Tables 1 and 2 both print n = 1145.

Alternative explanations were also tested for the star-level discrepancy. A different correlation coefficient (for example Spearman rho, or a point-biserial coefficient for the binary covariate) was not used; the paper states Pearson correlation analysis for each variable, so the Pearson test is the one stated in the methods. A different sample size would change the p value only slightly: at n = 1145 the threshold for p < 0.01 requires |r| of about 0.08, far above 0.06. Rounding of the printed r to two decimals (range -0.065 to -0.055) does not reach that threshold either.

Whether the stars refer to a multiple-testing correction is also tested. The paper does not state a correction; the stars follow the footnote thresholds of 0.05 and 0.01 with no adjustment named. A multiple-testing correction only raises p values, so it cannot turn a two-tailed p of 0.042 into p < 0.01; the mismatch cannot arise from a correction.

The sample-composition checks reproduce exactly, so the denominator 1145 used in the percentages is the analysed sample stated in the Methods. No missing-data footnote is printed for these rows.

## Limitations & Scope of Verdict

The verdict covers the numbers in the JATS full text of the article. No supplementary material is listed in the cached source. The Table 2 t statistics and the Table 3 bootstrap intervals cannot be recomputed without printed standard errors or the bootstrap samples, so they are reported as consistent or untested rather than confirmed.

The loneliness model F statistic (99.97) is not consistent with its printed R-squared (0.34) at the stated rounding. The kernel has no mode that tests an F statistic against an R-squared, so this item is not sealed. It is recorded in the examination inventory as inconclusive. The discrepancy is a rounding-level difference of about 0.005 in R-squared and does not affect the reported coefficients or the conclusions.

The verdict does not address the cross-sectional design, the causal interpretation of the mediation model, the sample composition (a convenience online sample), or the common-method-variance test.
