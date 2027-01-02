# The confidence interval for question order in face-to-face interviews

## Target Work & Canonical Source Anchors

Abate, de Brauw, Hirvonen and Wolle (2023) compare household consumption reports collected in person and by phone in urban Ethiopia. This check uses [Section 4.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9711906/#sec4.1), [Table 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9711906/#tbl7) and [Appendix Table A3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9711906/#tblA3) of the [journal article](https://doi.org/10.1016/j.jdeveco.2022.103026). The verification inputs come from the pinned NCBI article XML, version 1.

The same limits and table entries also appear in [IFPRI Discussion Paper 2087](https://hdl.handle.net/10568/143434), printed pages 18 and 32, and [WIDER Working Paper 2022/93](https://www.wider.unu.edu/publication/measuring-consumption-over-phone), printed pages 12, 13 and 26. These are earlier versions of the study. They help rule out a conversion error specific to the journal XML.

## Audited Claims & Verbatim Quotes

Section 4.1 describes the effect of “placing the item later in the questionnaire in the in-person survey” and gives limits of −0.0167 and 0.0016. The model in Table 7, column (2), includes the phone indicator, late placement and their interaction. At a phone indicator of zero, the late-placement coefficient applies to face-to-face interviews. This row reports −0.014 with a standard error of 0.159. The interaction on a different row compares the two modes.

The table describes ordinary least squares with household controls and fixed effects for food items and sub-cities. The sample contains 421 households interviewed in person and 374 by phone after two exclusions. Each of the 795 households contributes 118 food items, giving 93,810 rows. The reported standard errors are clustered by food item. Table 7 specifies no frequency weighting. The household-size weights in Table 5 apply to its separate poverty estimand.

## Deterministic Forensic Verification

A conventional two-sided 95% Wald interval has endpoints equal to the coefficient plus or minus a critical value times its standard error. With a normal reference, −0.014 ± 1.959964 × 0.159 gives approximately [−0.3256, 0.2976]. Its width is 34.06 times the width reported in the text. All finite Student t reference distributions give wider intervals at this confidence level. Using 118 clusters minus one for the degrees of freedom gives [−0.3289, 0.3009].

![The reported and implied limits on a common scale](diagrams/intervals.svg)

The printed interval contains the coefficient. The discrepancy is between the standard error and the limits. Even allowing every printed value to vary by half a unit in the last place, the largest possible width in the text is 0.0184. The smallest conventional normal width is 0.6213. Each endpoint still misses by more than 0.29, well above the verifier's default 0.03 tolerance.

## Counterfactual Mechanism & Sensitivity Analysis

Keep the printed coefficient, standard error and confidence level fixed and substitute the implied interval. Both normal and Student t checks then pass. The original tuple fails at all sixteen corners of the four rounding intervals under either reference. The continuous width bound covers their interiors as well.

A common change of units cannot reconcile the figures. The largest possible absolute coefficient-to-error ratio from the table is below 0.092. Under a symmetric normal construction the center and half-width of the text interval imply a ratio above 1.59. The heading mentions a logarithm, while footnote 20 divides effects by the in-person mean. The check stays on the reported coefficient scale. It does not infer a transformation from the heading.

## Falsification Checks & Alternative Explanations

Appendix A3 uses an indicator of any consumption. Its corresponding in-person coefficient is −0.004 with a standard error of 0.004. This fails the same midpoint and width test. Two other entries each display −0.008 and 0.005. For the limits in Section 4.1, the midpoint is −0.00755 and the implied standard error under a t reference with 117 degrees of freedom is about 0.004620. Both round to that pair. Using the displayed pair directly instead gives [−0.0179, 0.0019] under the same t reference.

Allowing rounding of both endpoints, the implied two-sided p-value lies between 0.1026 and 0.1073 under this t reference. It also exceeds 0.10 under a consistent normal reference. This conflicts with the star on the phone indicator in A3 (1). The interaction in A3 (2) has no star and fits those constraints. This comparison assumes a common reference distribution for tests and intervals. Mixing reference distributions can change the result near the threshold. For example, an illustrative coefficient of −0.00759975 with a standard error of 0.00462017 matches both printed limits under t(117) and gives a normal p-value just below 0.10. The article does not specify such a combination.

Numerical compatibility does not identify the source of the limits. For example, holding −0.00755 fixed and using a standard error of 0.00520 gives the same rounded entry without a star and limits of [−0.0178, 0.0027] under the same t reference. These illustrative inputs do not identify the unrounded estimates. The hypothesis that the interval was copied from Appendix Table A3 is **inconclusive**. Establishing its origin would require evidence linking the unrounded output to the limits in the manuscript.

## Limitations & Scope of Verdict

The result establishes an internal inconsistency for the same coefficient under standard Wald inference. The paragraph specifies no separate estimator or asymmetric procedure for that interval. Original regression output could clarify which quantity the authors intended. This check uses the published article alone for its numerical inputs. It does not use the [Harvard Dataverse replication files](https://doi.org/10.7910/DVN/1YUM6H), re-estimate the models or establish which printed quantity would need correction.

Both intervals include zero. The table allows appreciably larger effects in either direction, weakening the argument that the in-person effect is tightly bounded. The interaction in Table 7 has its own estimate of −0.458 with standard error 0.222 and a two-sided p-value near 0.041 under the illustrative t reference. That evidence of a difference between modes survives this check. The separate consumption and poverty estimates do not depend on the disputed limits.
