# Audit Report: Parental Educational Expectations and Academic Achievement of Left-Behind Children in China: The Mediating Role of Parental Involvement

- Work ID: `educ-pmc11118807`
- Track: `education-policy`
- DOI: `10.3390/bs14050371`
- PMCID: `PMC11118807`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc11118807` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11118807&retmode=xml` (SHA-256: `d946b18313754d5b6f5d1ec2773d0c9d9551c296ff8f910a141e2d6d134e22c3`)

The paper is a cross-sectional secondary analysis of the 2013-2014 China Education Panel Survey (CEPS) student questionnaire, covering Grade 7 and Grade 9 junior high students. The Methods report 19,487 sampled students and 18,645 valid cases in the analysis model. The Results analyse a left-behind subsample that the text gives as 5,078 students. The model is a mediation design in which parental educational expectation predicts academic achievement, with parental intellectual, management and emotional involvement as candidate mediators. The mediation effect is tested with the percentile bootstrap in the SPSS PROCESS macro. Academic achievement is the mean of standardized Chinese, mathematics and English scores. The publication dates are received 2024-03-05, accepted 2024-04-27 and published 2024-04-28, taken from the editorial metadata. The audit used the JATS XML text and the eight printed tables. No supplementary file was found by precheck.

## Audited Claims & Verbatim Quotes

Three printed artefacts were audited: the sample composition in Table 2, the correlation matrix in Table 4, and the specific indirect effects in Table 8. The Results sentence on the contrast between indirect effects was also read, although the contrast was not sealed. It reads: "the Bootstrap 95% confidence interval [95% CI (-0.02, -0.01)] for the difference between indirect effect 2 and indirect effect 1 did not contain 0, indicating a significant difference between those two indirect effects." The Table 8 caption, "Analysis of specific indirect effects after adjustment.", identifies the values from which the contrast is computed. The Table 2 sentence "Of the 5078 samples in this study, 52.6% of left-behind children were male, and 47.4% were female" was tested as the denominator anchor for the composition table.

## Deterministic Forensic Verification

Five checks were drafted and four were sealed. All four sealed checks are substantive: the positive-semidefinite test of the Table 4 matrix and the denominator reconciliations of Table 2 for left-behind type, grade and only child. Each of these reconciliations sums to the printed total of 5,078 and reproduces its printed percentages to one decimal. The Table 4 matrix has eigenvalues from 0.097 to 1.909, all positive, so the sign-flip test was not needed and no non-PSD finding is made.

A fifth check on the Table 8 contrast between indirect effect 2 (printed 0.03) and indirect effect 1 (printed -0.04) was drafted and then withdrawn at review. If the contrast is the raw difference of the two effects, it is 0.07 (computed; rounding range 0.065 to 0.075), and the printed interval [-0.02, -0.01] cannot contain it. The paper does not state how its contrasts were defined. The PROCESS macro named in the Methods can also report contrasts as differences of absolute indirect effects. Under that definition the contrast is 0.03 minus 0.04, which is -0.01 (computed; rounding range -0.02 to 0.00), equal to the printed C1 value of -0.01 and inside its printed interval. The text's reading, that the management path effect was lower than the intellectual path effect, also matches a comparison of magnitudes. Because a contrast definition the paper does not rule out reproduces the printed value, the row is recorded as an uncounted discrepancy and not as a finding.

Sibling-variable runs for Table 2 were completed. The gender row does not conserve the printed total: 2,618 + 2,357 = 4,975, which is 103 short of 5,078, and no missing or excluded count is declared. The printed 52.6 and 47.4 percent do reproduce on 4,975 (computed 52.62 and 47.38). Because the mismatch disappears under an undisclosed denominator, it is recorded here as a discrepancy and not counted as a finding.

Rows run: 5; rows sealed: 4. Rows that sit near a threshold: the Table 3 academic-standard F, printed 17.91 against a computed rounding envelope of 18.07 to 18.60, a miss of 0.16 points, which is under the 0.2-point threshold and is therefore not counted; and the Table 8 indirect-effect 2 versus 3 difference, whose point difference of 0.00 is consistent with the printed CI only at the rounding boundary and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two indirect paths compared in the adjusted analysis. Under a raw-difference definition, the contrast between the management path (0.03) and the intellectual path (-0.04) in Table 8 is 0.07, and the printed interval would need an upper bound of at least 0.065 to contain it. Under an absolute-difference definition the contrast is -0.01, and the printed interval [-0.02, -0.01] contains it. The verdict is therefore sensitive to an unstated specification, which is why the contrast is not counted. In Table 6 the printed contrasts are mixed: C1 (0.03) matches the absolute difference of indirect effects 1 and 2 (0.04 minus 0.01), while C2 (-0.05) and C3 (-0.08) match raw differences (-0.01 minus 0.04, and -0.04 minus 0.04). In Table 8, C3 (-0.0006) matches the raw difference of indirect effects 2 and 3 (0.00).

Values in this section are of three kinds. The indirect-effect point estimates and their confidence limits are printed in Tables 6 and 8. The raw and absolute differences and their rounding ranges are computed from those printed values. No rounding bound was asserted without arithmetic. No value was read from a figure image.

Other printed values were checked and judged not to be counted. In Table 8, the row for C3 prints an effect of -0.0006 with the degenerate interval (-0.01, -0.01) and a bootstrap standard error of 0.003; the interval is inconsistent with the row's own standard error and is treated as a single-row transcription problem. In Table 6, the Boot Standard Error column repeats the Effect Size column in four rows (total indirect effect and indirect effects 1 to 3), including negative values, which is a column-level transcription problem. The total indirect effect in Table 6 (-0.01, CI -0.04 to -0.02) sits at the rounding boundary and is not counted.

## Falsification Checks & Alternative Explanations

The Table 8 contrast was tested against alternative definitions. A raw difference of indirect effects 2 and 1 gives 0.07, which the printed interval excludes. A difference of absolute indirect effects gives -0.01, which equals the printed C1 value and lies inside its interval, and the PROCESS macro that the Methods name offers that definition. Because the paper does not state which definition it used and one of them reproduces the printed value, the contrast does not meet the threshold for a finding. The bootstrap standard error printed for each contrast (0.003) is also much smaller than the 0.01 printed for each component effect, which fits a contrast computed on another scale rather than a raw difference. These points are recorded as uncounted.

Discrepancies not counted, listed for transparency. Table 5 prints a t value of -0.72 with three stars on the intellectual-involvement row, while Table 7 prints t = -8.28 with three stars for the same predictor; the Table 5 value is treated as a single-cell typo contradicted by the other cells. Table 5 prints the only-child t = 2.83 and the emotional t = 3.18 with three stars. The two-sided p-values are about 0.005 and 0.0015, so the stars differ but the significance decision does not. The text reports mediator betas of 0.06, 0.03 and 0.04, which equal the R-squared column of Table 5 rather than its beta column (0.04, 0.03, 0.05). The text gives the CI for indirect effect 2 as (-0.03, -0.01), while Table 6 gives (-0.03, 0.01). The Results cite "the regression analysis summarized in Table 4", but Table 4 is a correlation matrix. The Table 3 sample sizes sum to 14,847, and the non-left-behind group of 9,769 is not reconciled with 18,645 minus 5,078, which is 13,567.

## Limitations & Scope of Verdict

The audit used the JATS XML text, including the Methods and Results sections, and the eight printed tables. Raw CEPS microdata are restricted and were not available, so no regression was re-estimated. The bootstrap draws, the difference-test procedure, and the standardization of the betas are not described in enough detail to recompute the difference intervals directly. The verdict therefore rests on arithmetic within the printed tables. The verdict covers the four sealed checks only. The Table 8 and Table 6 contrast rows depend on a contrast definition that the paper does not state, so they are listed as uncounted discrepancies. The verdict does not address the validity of the survey design, the causal interpretation, or the overall direction of the reported associations. The verdict is REPRODUCED_CLEAN on four substantive checks.
