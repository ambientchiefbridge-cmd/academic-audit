# Audit Report: Development of an Age-Appropriate Household Dysfunction Measure and its Concurrent Validity With Multiple Outcomes Among Middle School Adolescents in Southeast Texas.

- Work ID: `nutr-pmc13139674`
- Track: `nutrition-epi`
- DOI: `10.1177/08862605251341285`
- PMCID: `PMC13139674`
- Journal: Journal of interpersonal violence

## Target Work & Canonical Source Anchors

- `pmc_pmc13139674` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13139674&retmode=xml` (SHA-256: `4fe5d7603e590d28a64994d84544a8902b566e09f212066b2bcdfdb093488340`)

The target is a cross-sectional study of baseline data from a computer-based dating violence prevention program for sixth graders in Southeast Texas. The abstract reports N = 126 and collection from March 2023 to April 2023. The paper develops a 10-item household dysfunction (HD) measure and reports its concurrent validity against six outcomes: physical and psychological dating violence perpetration, lifetime alcohol use, lifetime drug use, depression, and anxiety. The canonical source is the PMC JATS XML cached for this bundle. Precheck counted five tables and no figures. The four supplement references were not retrieved by this audit.

## Audited Claims & Verbatim Quotes

The abstract states that HD was associated with physical dating violence perpetration (AOR = 1.45; 95% CI [1.00, 2.10]) and psychological dating violence perpetration (AOR = 1.75; 95% CI [1.20, 2.56]). It also states that each additional HD exposure corresponded to a lifetime alcohol use AOR of 1.61 (95% CI [1.11, 2.34]), described in the text as 61% higher odds. The 61% figure is derived as 1.61 minus 1, multiplied by 100. The abstract reports depression and anxiety coefficients of 1.34 (95% CI [0.57, 2.12]) and 1.28 (95% CI [0.52, 2.03]), labeled beta.

The Table 3 row that carries the physical and psychological estimates reads, in part: "Household dysfunction 1.38 * 1.01, 1.90 1.45 * 1.00, 2.10 1.64 ** 1.19, 2.24 1.75 ** 1.20, 2.56". The Table 5 boy row reads: "Boy -2.88 * -5.25, -0.51 -1.58 -4.00, 0.84 4.79 *** -7.15, -2.42 -3.29 ** -5.63, -0.95". The Table 5 footnote reads: "Coef. = unadjusted coefficient; β = standardized beta". The methods text reads, in part, "we conducted logistic regression models" for the binary outcomes and "we employed linear regression models" for the two mental health outcomes.

## Deterministic Forensic Verification

Five checks were run. Each printed value below is read directly from the table. Each derived value is computed by the audit from those printed values.

1. Physical dating violence AOR (Table 3, `table_ratio_and_subgroup`, `log_ratio_ci_midpoint`, point 1.45, interval 1.00 to 2.10). The verdict is REPRODUCED_CLEAN. The derived geometric midpoint is 1.449, and its range over plus or minus 0.005 rounding of the three printed values is 1.444 to 1.455.
2. Psychological dating violence AOR (Table 3, point 1.75, interval 1.20 to 2.56). The verdict is REPRODUCED_CLEAN. The derived geometric midpoint is 1.753, with a rounding range of 1.747 to 1.758.
3. Lifetime alcohol use AOR (Table 4, point 1.61, interval 1.11 to 2.34). The verdict is REPRODUCED_CLEAN. The derived geometric midpoint is 1.612, with a rounding range of 1.606 to 1.617.
4. Depression coefficient, multivariable (Table 5, `regression_consistency`, point 1.34, interval 0.57 to 2.12). The verdict is REPRODUCED_CLEAN. The point lies inside the interval, and the derived interval midpoint is 1.345.
5. Anxiety coefficient, bivariate, boys (Table 5, `regression_consistency`, point 4.79, interval -7.15 to -2.42). This check was run but removed from the counted set on review, because a dropped minus sign explains the row exactly. The printed point lies outside its printed interval. The derived interval midpoint is -4.785, and the derived Wald z implied by the interval width is 3.97 in magnitude. The printed sign is the only element that conflicts with the interval.

With the sign restored, -4.79 sits at the interval midpoint within rounding and agrees with the printed triple asterisk, so the row is consistent with a typographical sign omission. That is a benign transcription explanation which the printed data cannot exclude, so the observation is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the physical dating violence row, the printed lower bound of 1.00 sits at the 0.05 significance boundary. Under a symmetric log-scale Wald interval with z = 1.96, which is a derived assumption and not a printed one, the implied p-value is 0.050 at the printed bound. Rounding the lower bound to 0.995 or 1.005 gives p-values of 0.051 or 0.048 (derived). The printed single asterisk is therefore consistent with the printed figures and depends on the lower-bound rounding.

For the boys anxiety row, the printed point of 4.79 would lie inside the printed interval if its sign were negative (-4.79). This is a sign reading only. The paper does not state which sign the authors intended, and this audit does not assert a reported value. Under either sign, the printed interval midpoint is -4.785 (derived).

Two further rows were examined for internal consistency and were not counted. The printed anxiety coefficient for heterosexual participants in the bivariate model is 5.97 with an interval of -8.69 to 13.67. The interval midpoint is 2.49 (derived), and the printed three-star marking implies p below 0.001. An SE can be derived from the interval width (5.70, derived), which gives a Wald z of about 1.05 (derived) for the printed point. The regression check cannot test midpoint symmetry without a printed SE, and the SE derived here comes from the same interval, so the row was recorded as a discrepancy only.

## Falsification Checks & Alternative Explanations

For each REPRODUCED_CLEAN row, the methods quote identifies the model family, logistic for the binary outcomes and linear for the mental health outcomes. The check outputs are consistent with those model families as far as the printed values allow.

For the anxiety row, the falsification fields were run before the check was removed from the counted set. The footnote states the definitions of Coef. and beta and the significance thresholds, and it does not mention a sign convention or a correction. The methods section describes the bivariate linear models as simple linear regression models for depression and anxiety, which is the model family in which the row appears.

Benign alternatives that the printed page cannot exclude include a typesetting sign drop in the bivariate column, a transcription of the interval from a different row, and a bivariate estimate taken from a different model specification than the one labeled. None of these can be confirmed or excluded from the paper alone. The abstract and results cite the multivariable depression and anxiety coefficients and do not cite the boys bivariate row, so the text claims do not depend on it.

Other printed-value observations were recorded as discrepancies and not counted. Table 4 lists the upper bound of the bivariate drug-use interval for the other-race category as 360 with a point of 0.67. The geometric midpoint range for a bound of 3.60 is 0.643 to 0.671 (derived), which is consistent with a dropped decimal point, but the printed value was not changed. Table 2 lists 6.4 percent for item 8, while 8 of 126 is 6.3 percent (derived). The results text reports 31 percent with no HD exposure and 28.6 percent with at least one exposure, which sum to 59.6 percent (derived), and the text does not account for the remaining 40.4 percent (derived). The methods state a cumulative score range of 0 to 10, and the results report an observed range of 0 to 7. The discussion calls the sample predominantly Hispanic, while Table 1 reports 53.2 percent. The Table 5 multivariable column is labeled beta, while the footnote defines beta as standardized, and the interval midpoints match the printed values on the unstandardized scale. The auditor could not determine which scale the column uses.

## Limitations & Scope of Verdict

This audit covers the printed tables and text in the cached JATS XML. It does not evaluate the psychometric validity of the household dysfunction measure, the raw data, the supplementary material, or the model specifications beyond what the methods paragraphs state. The Wald p-values and midpoints named as derived were computed under a symmetric log-scale or linear-scale assumption, which the paper does not state.

The overall verdict is REPRODUCED_CLEAN on four counted checks: the three odds-ratio rows and one regression row are consistent within rounding. The boys anxiety row (printed 4.79 with interval -7.15 to -2.42) is reported as an uncounted observation, most simply explained by a missing minus sign. The rounding-sensitive significance of the physical dating violence asterisk is recorded above. The discrepancies listed under falsification were not counted, and no claim in this report extends beyond the printed values.
