# Audit Report: Increased soluble urokinase plasminogen activator levels modulate monocyte function to promote atherosclerosis.

- Work ID: `nutr-pmc9754000`
- Track: `nutrition-epi`
- DOI: `10.1172/jci158788`
- PMCID: `PMC9754000`
- Journal: The Journal of clinical investigation

## Target Work & Canonical Source Anchors

The target is a research article that combines human genetics, cohort epidemiology and mouse experiments on soluble urokinase plasminogen activator receptor (suPAR), a circulating protein, and atherosclerosis. The paper reports a multi-ancestry genome-wide association meta-analysis of suPAR levels in 12,937 participants from four cohorts, a Mendelian randomization analysis in the UK Biobank, cohort analyses in the Multi-Ethnic Study of Atherosclerosis (MESA), and mouse experiments with a transgenic line overexpressing suPAR.

The canonical source is the PubMed Central JATS XML for PMC9754000, cached as `PMC9754000_fullText.xml`. It contains one table, whose markup holds only a caption (Table 1, top GWAS variants), and six figures. The cell contents of Table 1 are presented as an image and were not extracted, so no value in this report was taken from Table 1. The editorial metadata gives received 2022-01-27, accepted 2022-09-29 and published 2022-12-15. One supplementary item is referenced (Supplemental Figure 4 and Supplemental Tables). These were not part of the cached source and were not examined.

## Audited Claims & Verbatim Quotes

Four statements were checked. The first is the sample composition of the multi-ancestry GWAS, which reads "on 16.6 million variants in 12,937 participants of 4 cohort studies with European ( n = 9,869), African ( n = 1,363), East Asian ( n = 623), and Hispanic ( n = 1,082) ancestries." The second and third are the hazard ratios reported for cardiovascular events, which read "1.46-fold higher (95% CI 1.29-1.65) for each 2-fold higher suPAR level and 1.77-fold higher (95%CI 1.42-2.19) for participants with suPAR greater than 3.0 ng/mL". The fourth is the burden-test odds ratio, which reads "Aggregate burden of rare damaging coding variants was associated with 41% lower odds of ischemic heart disease (95% CI 7%-63%)." Each quote was produced by the verified `quote` tool.

The methods statements used as falsification anchors are "We used stepwise multivariable-adjusted Cox’s proportional hazards modeling" for the cohort ratios, "Single-variant association analyses were performed using linear regression in PLINK" for the GWAS, and "we performed a collapsing analysis of rare variants in PLAUR" for the burden result.

## Deterministic Forensic Verification

Four checks were run. The sample-size check is a contingency margin check. The ancestry counts 9,869, 1,363, 623 and 1,082 sum to 12,937, which equals the printed total. This check reproduces exactly.

The three ratio checks use the kernel's log-scale midpoint test. For a ratio estimated on the log scale with a symmetric Wald interval, the geometric midpoint of the confidence limits should equal the point estimate. The geometric midpoint of 1.29 and 1.65 is 1.4589, and the printed 1.46 has a rounding range of 1.455 to 1.465. The geometric midpoint of 1.42 and 2.19 is 1.7635, against a printed 1.77 with a rounding range of 1.765 to 1.775. The third ratio is derived from the printed percentages. A 41% reduction gives 0.59, and the 7% and 63% reductions give upper and lower limits of 0.93 and 0.37. The geometric midpoint of 0.37 and 0.93 is 0.5866, against a printed 0.59 with a rounding range of 0.585 to 0.595. All three midpoints fall within the printed rounding ranges once the endpoints are allowed their own rounding bounds.

Printed, derived and figure-based values are distinguished as follows. The sample sizes, ratios and confidence limits are printed in the text. The 0.59 and its limits are derived from printed percentages. Nothing was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity of each midpoint check to endpoint rounding was computed directly. For the 1.46 ratio, each endpoint can vary by up to 0.005, which moves the geometric midpoint over the interval 1.4539 to 1.4640. This range overlaps the printed rounding range of 1.455 to 1.465 across most of its width, so the statement is insensitive to endpoint rounding.

For the 1.77 ratio, the geometric midpoint over the endpoint rounding bounds is 1.7586 to 1.7687. The printed rounding range is 1.765 to 1.775. The overlap is therefore only 1.765 to 1.7687, which is the upper part of the endpoint-rounding range. The printed value is consistent with the CI, but only in that narrow region. If both endpoints sat at the lower end of their rounding bounds, the midpoint would be about 1.759 and the printed 1.77 would not be reproduced. This was not treated as a defect, because the overlap is nonempty.

For the 0.59 ratio, the midpoint range over endpoint bounds is 0.5811 to 0.5921, which overlaps the printed rounding range of 0.585 to 0.595 across most of its width. The percentage-derived endpoints carry an additional half-percentage-point rounding, which the same bound already covers.

## Falsification Checks & Alternative Explanations

The cohort ratio checks were run against the Cox proportional hazards method stated in the Methods. The check tests internal consistency between a point estimate and its interval on the log scale. It does not establish that the model was correctly specified, that the cohort met the stated assumptions, or that the adjustment set was appropriate. Those points are outside a deterministic recomputation.

The burden result is the least certain of the four. The printed statement is "Aggregate burden of rare damaging coding variants," which describes aggregate rare variants across the analysis. The Methods sentence that was used as the falsification anchor refers to "a collapsing analysis of rare variants in PLAUR," which is a gene-restricted analysis. The text does not state whether the 41% result comes from the PLAUR analysis or from a broader analysis. The check reproduces the arithmetic of the printed interval, but the link between the printed result and the named method is unresolved. This is recorded as an uncertainty for review.

Two further readings were considered for the 1.77 ratio. One is that the printed value was rounded from an endpoint-consistent value near 1.7635, which would print as 1.76 under half-up rounding. This reading would make the printed 1.77 inconsistent with the printed interval unless the point estimate was taken from a different model. The other is that the printed value and interval come from the same model and the interval endpoints were rounded toward the upper side, which the overlap above supports. The second reading is the more economical, but the paper does not state which holds. This was not counted as a defect.

## Limitations & Scope of Verdict

The verdict covers four checks: one sample-size margin and three ratio midpoint checks. It does not cover the mouse experiments, the cohort association estimates that have no printed interval, the incidence rates, or any figure. The mouse plaque volumes (n = 21 transgenic and n = 18 wild-type, with means of 1.55 and 0.90 mm3) are reported as means without an SEM or SD, so the Student t-test results cannot be recomputed. The incidence rates of 9.0 and 2.8 events per 1,000 person-years, with their intervals, have no event counts in the text, so they cannot be recomputed deterministically.

Other printed values were noticed and not counted. The MESA race percentages (28%, 11%, 22% and 38%) sum to 99%, and no denominator is given, so the discrepancy cannot be tested. The additive CAC estimate of 28.7 arbitrary units with interval 8.0 to 49.5 has a midpoint of 28.75, which is compatible with the printed 28.7 only under endpoint rounding; the kernel check for additive midpoints was not run.

The verdict is REPRODUCED_CLEAN within this narrow scope. It makes no statement about the biological mechanism, the causal claims from Mendelian randomization, the mouse results, or the clinical relevance of suPAR. The uncertain link between the burden result and its named method should be reviewed before the bundle is treated as more than an arithmetic check of the printed values.
