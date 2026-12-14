# Audit Report: Vulnerability and resilience to pandemic-related stress among U.S. women pregnant at the start of the COVID-19 pandemic

- Work ID: `psyc-pmc7474815`
- Track: `psychology`
- DOI: `10.1016/j.socscimed.2020.113348`
- PMCID: `PMC7474815`
- Journal: Social Science & Medicine (2020)

## Target Work & Canonical Source Anchors

This audit covers Preis, Mahaffey, Heiselman and Lobel (2020), a short communication in Social Science & Medicine (`10.1016/j.socscimed.2020.113348`, `PMC7474815`). The study reports an online survey of 4,451 pregnant women in the United States recruited through social media between April 25 and May 15, 2020, and models two pandemic-related stress outcomes, Preparedness Stress and Perinatal Infection Stress, with a binary multivariate logistic regression.

- `pmc_pmc7474815` (`jats_xml`): PubMed Central full-text XML, SHA-256 `02d1c0a9e6d814d386b2e17a97f96bc5b2997dd770cd686c993ff978c6844a88` (recorded in `source_snapshot.json`).

The audit reads the main-text statistics and the single regression table (`tbl1`). The paper's supplementary material was not in the cached source. Precheck found one table, no figures, no supplements and no retraction flags.

## Audited Claims & Verbatim Quotes

1. Sample size and recruitment (abstract and Methods): "Between April 25 and May 15, 2020, 4,451 pregnant women in the U.S. were recruited via social media."
2. Sample composition (Results): "Approximately four-fifths of the sample ( n = 3,651; 82%) identified themselves as Non-Hispanic/Latino and White; one-fifth ( n = 800; 18%) identified as Hispanic/Latino."
3. Stress prevalence (Results): "Nearly 30% of participants reported high levels of Preparedness Stress (27.2%) and Perinatal Infection Stress (29.1%), with 17.9% of the sample reporting high levels of both."
4. Regression model (Table 1 caption): "Binary multivariate logistic regression predicting high levels of Pandemic-related Pregnancy Stress ( N = 4,451)."
5. Table 1 entries for four odds ratios, reported with 95 percent confidence intervals, were checked as listed under the verification section below.
6. Adjusted-model text: nine factors significant for Preparedness Stress, with AORs described as 1.19 to 1.78, and three protective factors with AORs described as 0.63 to 0.94.

## Deterministic Forensic Verification

Four checks were sealed. Each takes one Table 1 odds ratio and its 95 percent interval and tests whether the printed odds ratio equals the geometric mean of the two bounds, which is the log-scale midpoint that symmetric (Wald-type) intervals imply. All four cells passed at the printed precision.

| Check | Cell | Printed OR (CI) | Log-scale midpoint (derived) | Result |
|---|---|---|---|---|
| chk-1 | Perceived risk, Preparedness, unadjusted | 1.27 (1.18, 1.36) | 1.267 | Consistent |
| chk-2 | Outdoor space, Perinatal, unadjusted | 0.53 (0.43, 0.64) | 0.5246 at printed endpoints; 0.519 to 0.529 across endpoint rounding windows | Consistent |
| chk-3 | Appointment altered, Perinatal, adjusted | 1.49 (1.30, 1.71) | 1.491 | Consistent |
| chk-4 | Healthy behaviors, Preparedness, unadjusted | 0.76 (0.71, 0.82) | 0.763 | Consistent |

Percentages in the text were also recomputed against N = 4,451 by hand and are listed in the next section. The printed values are the counts, the percentages, N, the four odds ratios and their intervals, and the star markers. Derived values are the log-scale midpoints, the Wald-implied p-values and the implied count ranges. No value was read off a figure image, and the paper has no figures.

## Counterfactual Mechanism & Sensitivity Analysis

The sample percentages are arithmetically consistent with N = 4,451. Primiparas, 2,270, give 51.0 percent (printed 51.0). The Non-Hispanic White group, 3,651, gives 82.0 percent (printed 82). The remaining 800 give 18.0 percent (printed 18), and 3,651 plus 800 equals 4,451 exactly. The race subgroup counts sum to 993, more than 800, which the paper explains as multiple endorsement. The remaining printed percentages match their counts: 53 gives 1.2, 1,483 gives 33.3, 2,037 gives 45.8, 2,376 gives 53.4, 4,002 gives 89.9 and 2,492 gives 56.0.

The printed stress prevalences imply count ranges of about 1,209 to 1,212 for Preparedness Stress at 27.2 percent, about 1,293 to 1,297 for Perinatal Infection Stress at 29.1 percent, and about 795 to 799 for both at 17.9 percent (all derived from the one-decimal rounding bounds). These ranges are consistent with one another but the counts themselves are not printed.

The text's summary ranges match Table 1. The nine significant adjusted Preparedness Stress factors have AORs from 1.19 to 1.78, and the three protective factors have AORs from 0.63 to 0.94, as the text states. Changing a single count in the sample composition moves the percentage by about 0.02 points at N = 4,451 (100/4451 = 0.0225, derived), so the printed one-decimal values are sensitive to small count changes only at the rounding edge.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted, under the bundle rules:

- Previously abused, Preparedness, adjusted: OR 1.32 with interval 1.11 to 1.85. The log-scale midpoint is 1.433 (derived), about 8 percent above the printed odds ratio, and the star marker is three stars where the interval implies a Wald p near 0.03. The paper does not state its interval method. Profile-likelihood intervals are asymmetric in this way, and this pattern is consistent with that method, which the paper does not rule out. The significance decision is unchanged, so this is not counted.
- Medicaid or uninsured, adjusted, both outcomes: OR 1.09 with intervals 0.86 to 1.33 (midpoint 1.069, derived) and 0.89 to 1.38 (midpoint 1.108, derived). Both midpoints fall outside the rounding window of 1.09 and are attributed to the same interval method as above.
- Patient with COVID-19 diagnosis, Perinatal, adjusted: OR 0.98 with interval 0.53 to 1.89 (midpoint 1.001, derived). Wide intervals of this kind are sensitive to the interval method, so this is not counted.
- Star-level differences that leave the significance decision unchanged: maternal age, Perinatal, unadjusted, printed one star with interval 0.97 to 0.99 (Wald p near 0.0001 implied, with a rounding window whose maximum is near 0.01); chronic illness, Perinatal, adjusted, printed two stars with a Wald p near 0.016; COVID-19 income loss, Perinatal, adjusted, printed two stars with a Wald p near 0.0006. Under the rules these p-level differences are not counted.

Alternative explanations that this audit does not test: the recruitment through social media produces a self-selected sample, and the regression coefficients describe that sample. Printed R-squared values of 0.15 and 0.08 were not checked, because the paper does not print the fitting procedure or the deviance needed to reproduce them.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on four Table 1 odds ratios and their intervals, checked for log-scale consistency at the printed precision. The verdict is limited to arithmetic consistency of the printed main-text values. It does not assess the validity of the survey, the scale, the sampling, the choice of cut-offs at 4 or above, or the interpretation of adjusted odds ratios. Only one table was present and no supplementary files were available. Derived values are labelled in the text, and no value was read off a figure image.

![Mechanism and verification summary](diagrams/mechanism.svg)
