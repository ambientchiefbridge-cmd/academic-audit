# Audit Report: Determination and Validation of the Project for Educational Research That Scales (PERTS) Survey Factor Structure

- Work ID: `educ-ej1131721`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Journal of Educational Issues

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1131721` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1131721.pdf` (SHA-256: `0598c041844730a4f017d87f88075fdb087bff13e9fc33eb0738b75619137db2`)

The target is a 19-page article by Janet Hanson (Azusa Pacific University) in the Journal of Educational Issues, volume 3, number 1 (2017). It reports an exploratory factor analysis of the 15-item PERTS academic-mindset survey, with four proposed scales: sense of belonging, self-efficacy, task relevance, and individual mindset. The data are self-reports from 2,908 students in grades 3 through 8 at three elementary schools and two middle schools in one rural district, collected in April 2016 with an 84 percent response rate. The article also reports 224 teachers, 9 other certificated staff, and 11 administrators, although the printed tables use the student and classroom samples only. The printed dates are received December 20, 2016, accepted January 24, 2017, and published January 29, 2017.

Text extraction of the PDF garbles the column layout of Tables 2 through 4, so those tables were read from rendered images of PDF pages 12 through 14. Every value taken from those images is treated as a printed value that was read off a figure image. The statistics used in the verified checks are the F values, degrees of freedom, and p values printed in the running text and in the Table 3 note, plus the 6 by 6 correlation matrix in Table 3. Derived values in this report were computed in Python with SciPy and NumPy from those printed values.

## Audited Claims & Verbatim Quotes

Three printed statistics were selected for recomputation. The first is the one-way ANOVA of the ethnicity classification on student self-efficacy, which the text reports as "F (9, 2,898) = 3.030, p = .001" (PDF page 13). The second is the F(1, 118) = 11.819 test cited in the Table 3 note, with the legend "** p = .001" (PDF page 13). The third is the Table 3 component correlation matrix, whose cells include the printed entries ".551**" and ".466**" for sense of belonging against task relevance and self-efficacy (PDF page 13). The methods text states that "correlation analysis was performed between the scales" (PDF page 11), and the analysis section states that "Statistical analysis was performed to explore the interdependence of the demographic data variables and to identify statistically significant differences (p < .05)" (PDF page 13).

The paper's stated research questions are the factor structure of the instrument and whether the reliability indices fall within predetermined parameters. The claims tested here are narrower: that the printed F tests carry the p values printed beside them, and that the printed correlation matrix could be a real correlation matrix. The reliability claims (Cronbach alpha values of .820, .830, .820, and .772 in Table 2, and a total alpha of .801 in the conclusion) were not recomputed, because the item-level covariance matrix is not printed and cannot be rebuilt from the printed loadings alone.

## Deterministic Forensic Verification

Rows run: 3. Rows sealed: 3. The verdict is REPRODUCED_CLEAN, resting on three substantive checks.

- chk-1, nhst, F(9, 2898) = 3.030, reported p = .001. The recomputed upper-tail p is 0.00131, which rounds to .001 at three decimals. This row is near its threshold: the interval that rounds to .001 is p from 0.0005 up to but not including 0.0015, and the F value would have to fall below 2.9898 before the recomputed p reached 0.0015. Verdict: REPRODUCED_CLEAN.
- chk-2, nhst, F(1, 118) = 11.819, reported p = .001. The recomputed upper-tail p is 0.00081, which rounds to .001. The F value would have to fall below 10.5678 or rise above 12.816 to change the rounded result. Verdict: REPRODUCED_CLEAN. The df2 of 118 implies 120 classroom-level observations, which matches the N column of Table 4.
- chk-3, correlation_matrix_forensics, psd_feasibility on the Table 3 matrix at three decimals. The matrix is symmetric with unit diagonal. Its eigenvalues are 1.9893, 1.0468, 1.0214, 0.9385, 0.5652, and 0.4388, so the matrix is positive definite at the printed values. Under rounding, each printed off-diagonal entry can move by at most 0.0005, so the perturbation has Frobenius norm at most 0.0027. By Weyl's inequality the smallest eigenvalue moves by no more than that, so the matrix stays positive semi-definite across the whole rounding box. Verdict: REPRODUCED_CLEAN.

Discrepancies seen but not counted, and kept out of the checks list:

- Table 4, Total row mean 4.5784. The subgroup rows (N = 70 at M = 4.6502 and N = 50 at M = 4.4650) give a weighted mean of 4.5730. The miss is 0.0054, far below the 0.2-point threshold, so it is not a finding.
- Table 4, Total row SD 0.74745. The two subgroup SDs (0.26516 and 0.32376) and the mean difference imply a pooled SD of about 0.3039 under any split of the 120 observations. The total row is the only row that disagrees with the others, so under the single-cell rule this is recorded here and not counted. A reviewer may wish to weigh it separately.
- Table 4 note gives n = 2,905, while the text and Table 4 give 2,908. The F(9, 2898) df is consistent with 2,908.
- Table 3 note gives eta-squared = .014. For F(1, 118) = 11.819, eta-squared is F/(F + df2) = 0.091, so the printed effect size does not match the printed F. The definition or model behind .014 is not stated, so this is not counted.
- Table 2 percent-of-variance row (31.765, 11.563, 7.030, 5.051) does not match the sums of squared printed loadings per factor divided by 15 (15.01, 14.76, 14.68, 10.94). The totals agree (55.41 against 55.39), but the split across factors does not. The eigenvalue row (5.208, 2.176, 1.477, 1.179) is also not consistent with the percent row under any single denominator. No kernel mode covers this, so it is recorded only.
- Methods text is inconsistent on rotation: section 4.1.1 says maximum likelihood with oblique rotation, and section 4.1.2 says maximum likelihood with Varimax rotation.
- Individual mindset alpha is printed as .772. A one-factor standardized alpha from the three printed loadings (.787, .765, .630) gives about .769. This is a derived value from a model assumption, so it is descriptive only.

Not run: the Cronbach alpha bounds check, because the item correlations needed for mean inter-item r are not printed. The Table 3 significance stars were not run as nhst rows, because no p values are printed for those cells.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation pathway. The two F tests are sensitive to the F value only in a narrow band, and the matrix check is far from its boundary. For chk-1 the printed p = .001 would fail to reproduce if the F value were below 2.9898 (p reaches 0.0015) or above 3.3091 (p falls below 0.0005). For chk-2 the corresponding F bounds are 10.5678 and 12.816. Rounding the printed F by its last printed digit (0.0005 for each of F = 3.030 and F = 11.819) moves the recomputed p by less than 0.00001 in both tests, so rounding of the statistic does not change the verdict.

A sample-size change does not move the result either. If the df2 were 2,895, which corresponds to the n = 2,905 printed in the Table 4 note, the recomputed p for chk-1 would be 0.00131 to five significant figures, unchanged. The F and p values are therefore internally stable under the plausible denominators the paper mentions.

For the matrix check, the smallest eigenvalue is 0.4388. By Weyl's inequality, any change to the printed entries with spectral norm below 0.4388 cannot make the matrix indefinite. The rounding bound computed above is 0.0027, so the positive semi-definite conclusion has a margin of more than a hundredfold over the rounding bound.

## Falsification Checks & Alternative Explanations

The F tests are described in the text as one-way ANOVA with no covariates, so the recomputation uses the unadjusted F distribution. If the authors had applied a covariate or a different model, the printed F would have a different p, but the text does not describe one, and the recomputed p matches the printed p. The F distribution is upper-tailed by construction, so no tailedness choice was needed. The df values are consistent with the sample sizes the paper reports: df2 = 2,898 implies 2,908 students, and df2 = 118 implies 120 classroom observations, which matches the Table 4 N column.

Alternative explanations for the Table 4 and Table 2 inconsistencies were considered and not adopted. A different denominator, such as the 2,905 in the Table 4 note, does not repair the Total SD or the weighted mean. A different extraction method could in principle produce different per-factor variance shares, but the paper states a single method and the printed loadings do not reproduce its per-factor percentages. None of these alternatives changes the three checks counted here, and none converts the discrepancies into counted findings.

The correlation matrix check depends on the printed entries being full-precision correlations among the scales. Gender and ethnicity are coded numerically in Table 3, so their Pearson values reflect the coding scheme the paper does not describe. That coding does not affect whether the matrix is positive semi-definite, because any real-valued symmetric matrix with unit diagonal and eigenvalues above zero is a valid correlation matrix of some data set.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on three substantive checks: two F tests and one positive semi-definiteness check. It does not assess the factor structure, the reliability conclusions, or the validity claims in the paper. Those claims depend on the item-level covariance matrix, which is not printed and was not available as a supplement. The alpha values, the factor loadings, and the eigenvalue rows were read from page images, and the loadings were not re-estimated.

The discrepancies listed in the Deterministic Forensic Verification section were not counted under the brief's rules. The Total SD in Table 4 is the closest call, because it is a single printed cell that the other cells of the same table contradict, and the brief excludes that category. A reviewer who treats it as a substantive defect would need to revise the verdict separately; this bundle does not do so.

The raw survey data are not public, and no supplementary data file was located. The classroom-level and student-level samples are not separately identified in the printed tables, so the recomputations use the N values exactly as printed. The verdict is limited to the printed statistics in the paper as published in the 2017 PDF, and it makes no claim about the district data or about any version of the instrument other than the one described.
