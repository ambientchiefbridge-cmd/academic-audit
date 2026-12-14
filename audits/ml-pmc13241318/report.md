# Audit Report: Isotropic shrinkage of patterned vacancies enables three-dimensional nanoprecise metastructures for visible light applications.

- Work ID: `ml-pmc13241318`
- Track: `ml-compbio`
- DOI: `10.1038/s41566-026-01896-1`
- PMCID: `PMC13241318`
- Journal: Nature photonics

## Target Work & Canonical Source Anchors

The target is a 2026 research article on isotropic shrinkage of patterned hydrogel structures. The canonical source is the PMC JATS XML full text of PMC13241318, retrieved from the NCBI E-utilities efetch endpoint and pinned by the SHA-256 digest `9bbbc4c7d537f1811bbfd076081e5102713005b17f6574585c218a015a80a73f` recorded in the source snapshot. The precheck found no HTML tables (table count 0) and six figures. The precheck also reported two linked code repositories and one figshare data deposit. Neither the deposit nor the repositories were downloaded for this audit, so no value in this report was taken from them.

The paper reports means with standard deviations and sample counts, for example a shrinkage factor of 4.78 with standard deviation 0.04 for n = 7 areas from 3 gels. These summary values cannot be recomputed from printed numbers alone because the raw measurements are not printed, so they were not audited.

The printed test statistics that can be recomputed are located in two passages of the Results section. Four one-way ANOVA statistics, F (3, 8), appear in the passage at xpath `.//sec[@id='Sec5']`. Two slope t statistics with 22 degrees of freedom, each with a printed coefficient of determination, appear in the passage at xpath `.//sec[@id='Sec4']`. The regression passage describes 24 data points in total, which is consistent with 22 residual degrees of freedom for a simple linear regression with an intercept.

## Audited Claims & Verbatim Quotes

Each quote below was extracted with the desk quote tool and matched against the JATS source.

- ANOVA, input digit 5: "one-way ANOVA, F (3, 8) = 6.77, P = 0.0138"
- ANOVA, input digit 6: "one-way ANOVA, F (3, 8) = 12.16, P = 0.00238"
- ANOVA, input digit 7: "one-way ANOVA, F (3, 8) = 14.74, P = 0.00127"
- ANOVA method description: "analysed using one-way ANOVA followed by post hoc Tukey's HSD tests"
- Depth regression: "coefficient of determination of 0.903 ( R 2 ). The t -test for the slope coefficient ( t (22) = 14.29, P = 1.3 × 10 -12 )"
- Phase regression: "coefficient of determination of 0.924 ( R 2 ). The t -test for the slope coefficient ( t (22) = -16.36, P = 8.5 × 10 -14 )"
- ANOVA, input digit 1 (not counted, see discrepancies): "one-way ANOVA, F (3, 8) = 47.84, P = 0.000018"

The audit does not assert any claim about the physical mechanism, the shrinkage factors, or the resolution values. Only the statistics above were checked.

## Deterministic Forensic Verification

Each F p value was recomputed as the upper-tail probability of an F distribution with (3, 8) degrees of freedom at the printed statistic. Each slope p value was recomputed as two-sided with 22 degrees of freedom. The bivariate R-squared was recomputed as t squared divided by (t squared + 22), which is the identity for a simple linear regression with one slope and an intercept. Rounding intervals are the ranges of values that would print as the printed value at the printed precision. Derived values are computed by the audit; printed values are copied from the source text. No value was read off a figure image.

| Check | Printed value | Derived value | Printed-precision interval | Result |
|---|---|---|---|---|
| F (3, 8) = 6.77 | P = 0.0138 | P = 0.0137995 | [0.01375, 0.01385) | consistent |
| F (3, 8) = 12.16 | P = 0.00238 | P = 0.0023823 | [0.002375, 0.002385) | consistent |
| F (3, 8) = 14.74 | P = 0.00127 | P = 0.0012696 | [0.001265, 0.001275) | consistent |
| t (22) = 14.29 | P = 1.3 × 10^-12 | P = 1.2979 × 10^-12 | [1.25, 1.35) × 10^-12 | consistent |
| t (22) = -16.36 | P = 8.5 × 10^-14 | P = 8.4629 × 10^-14 | [8.45, 8.55) × 10^-14 | consistent |
| R^2 for t = 14.29 | R^2 = 0.903 | R^2 = 0.902743 | [0.9025, 0.9035) | consistent |
| R^2 for t = -16.36 | R^2 = 0.924 | R^2 = 0.924046 | [0.9235, 0.9245) | consistent |

The five substantive checks recorded in the proof are the three F-test checks (chk-1 to chk-3, p value recomputed from F and degrees of freedom) and the two regression checks (chk-4 and chk-5, t statistic, degrees of freedom, and R-squared identity with the printed p value). For the t statistics, the derived two-sided p values with the t statistic rounded by plus or minus 0.005 span 1.2888 × 10^-12 to 1.3070 × 10^-12 and 8.4103 × 10^-14 to 8.5158 × 10^-14. Both spans overlap the printed intervals, and the point values lie inside them. For the R-squared values, the derived spans from the t rounding bounds are 0.902681 to 0.902804 and 0.924003 to 0.924089, both inside the printed intervals.

Discrepancy not counted: F (3, 8) = 47.84 is printed with P = 0.000018. The derived value is P = 1.87157 × 10^-5, and the derived range from the F rounding interval [47.835, 47.845) is 1.87083 × 10^-5 to 1.87230 × 10^-5. At the printed precision this rounds to 0.000019, one unit in the last printed digit away from the printed value. Both values are far below 0.05, so the significance decision does not change. Under the rules for this routine, a p mismatch of this kind that leaves the decision unchanged is recorded here and left out of the checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three steps of the audit: the source anchor, the recomputation of each statistic, and the comparison with the printed precision. The sensitivity analysis asks which printed statistic would have to change for the printed p value or R-squared to fall outside its rounding interval.

For F (3, 8) = 6.77, the printed P = 0.0138 reproduces only for F between 6.7611 and 6.7788. The printed F rounds from [6.765, 6.775), which lies inside that range. For F (3, 8) = 12.16, the printed P = 0.00238 reproduces for F between 12.1558 and 12.1717, and the printed F rounds from [12.155, 12.165), which overlaps that range. For F (3, 8) = 14.74, the printed P = 0.00127 reproduces for F between 14.7213 and 14.7562, and the printed F rounds from [14.735, 14.745), which lies inside it.

For the depth regression, the printed R-squared 0.903 reproduces for a t statistic between 14.2703 and 14.3520 under the simple regression identity. The printed t of 14.29 lies inside that range. For the phase regression, the printed R-squared 0.924 reproduces for a t statistic between 16.2967 and 16.4131, and the printed t of -16.36 lies inside that range.

For F (3, 8) = 47.84, the printed P = 0.000018 would reproduce only for F between 47.987 and 48.700. The printed F of 47.84 and its rounding interval both lie outside that range, so rounding of the F statistic does not account for the one-digit difference noted above; truncation of the derived p does (see the falsification section). The value is recorded as a discrepancy and does not enter the verdict.

## Falsification Checks & Alternative Explanations

The F tests assume a one-way ANOVA with four output regions and no other factor. The printed degrees of freedom (3, 8) imply 12 observations in total if the four groups have equal size. The group sizes are not stated in the passages checked, so the 12-observation count is derived from the degrees of freedom and was not confirmed against a printed sample size. If the groups had unequal sizes or a different model, the printed degrees of freedom would differ, and the recomputed p values would change accordingly. Each of the three F checks reproduced at the printed precision, which is consistent with the stated model.

The Tukey post hoc p values were not recomputed. They depend on the studentized range distribution and on the group means and variances, which are not printed in the text, so they cannot be reproduced from the printed information.

The R-squared check assumes that each regression has one predictor and an intercept. The text describes linear regression between two variables, which supports that assumption. If a multiple regression had been used, the identity t squared over (t squared + df) would not apply, and the match would be coincidental. The printed t and degrees of freedom are consistent with the stated R-squared under the simple model.

The F (3, 8) = 47.84 discrepancy matches a truncation pattern: the derived P of 1.87157 × 10^-5 truncated (not rounded) to six decimals gives the printed 0.000018. The other three printed F p values match rounding, so the truncation reading is not confirmed, but it is a benign explanation the audit cannot rule out. A different degrees-of-freedom pair or a different test would change the p value by more than the one-digit difference, and the text does not state either alternative. The discrepancy is noted without assigning a cause.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the five recomputed statistics listed above. It does not cover the shrinkage factors, the mean and standard deviation values, the feature-size measurements, or the figure content, because those require raw data or figure images that were not used. The deposited figshare data and the two linked repositories were not downloaded, so no value was checked against them.

The check is limited to printed precision. A p value that is consistent at the printed precision can still differ from the value obtained with unrounded inputs, and the audit does not assert that the unrounded inputs match.

The discrepancy for F (3, 8) = 47.84 is recorded but not counted, under the routine's rules for p mismatches that do not change the significance decision. It is a statement about the printed values, not a finding about the paper's conclusions.
