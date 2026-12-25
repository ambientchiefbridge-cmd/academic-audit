# Audit Report: The Behavioral Inhibition System/Behavioral Activation System Scales: Measurement Invariance Across Gender in Chinese University Students

- Work ID: `educ-pmc8712760`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2021.681753`
- PMCID: `PMC8712760`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8712760` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8712760&retmode=xml` (SHA-256: `77c70724cc998e1d2498f3348421b63d81b196d76f1138c25808a2e0f4d9d033`)

The study is a cross-sectional psychometric analysis. Convenience sampling distributed 1,105 questionnaires to undergraduates at four universities in Changsha, of which 1,085 were valid (98.19%). The sample has 265 men (24.42%) and 820 women (75.58%). The Chinese 18-item BIS/BAS scale was analysed with confirmatory factor analysis of four competing models, then with multi-group measurement invariance tests across gender. Gender differences in the four factors were tested with independent-sample t-tests (Table 6). The main text contains six tables. The precheck found no supplementary files, so the source is the main article only.

## Audited Claims & Verbatim Quotes

The sample claim is quoted from the Methods: "a total of 1,105 questionnaires were distributed in December 2019" and "There were 265 men (24.42%) with an average age of 18.73 ± 1.05 years and 820 women (75.58%)". The abstract states "Convenience sampling was employed to recruit 1,085 subjects". Table 2 prints 153 correlations among the 18 items, with the footnote "**p < 0.01". Table 3 prints the RMSEA with 90% confidence intervals for the competing models. Table 5 prints the invariance models, including group-level RMSEA values for males and females. Table 6 prints the BIS and BAS means, standard deviations, t values and Cohen's d. The Methods state that the robust maximum likelihood with SE and mean adjustments estimator (MLM) was used: "the robust maximum likelihood with SE and mean adjustments (MLM) estimator was used to analyze the non-normal data".

Printed values were used directly. Derived values are marked as such: the RMSEA values computed from printed chi-square, df and N, and the correlation p-values and t-test ranges computed by hand from printed inputs.

## Deterministic Forensic Verification

Eight checks were sealed, and all reproduced. They are two contingency checks on printed counts and percentages (265 men at 24.42% and 820 women at 75.58% of 1,085; 1,085 valid of 1,105 distributed at 98.19%), four single-group RMSEA checks from Table 3 (chi-square, df and N = 1,085: two-factor 0.074, Li four-factor 0.065, Tian four-factor 0.062, and the Tian model with items 2 and 4 correlated 0.059), and two group-level RMSEA checks from Table 5 (males 0.058 with N = 265; females 0.062 with N = 820). Rows run: 8. Rows sealed: 8. The verifier returned ok: true with the verdict REPRODUCED_CLEAN.

The rows below were not sealed. First, the 152 decimal correlations in Table 2, each printed with a two-star marker. Recomputed by hand as Pearson r with N = 1,085 (df 1,083, two tails), every decimal cell gives p < 0.01; the largest computed p is 0.0024, for r = 0.092. The kernel's r-test requires df1 = N - 2, and the printed N ("1,085") carries a thousands comma. The difference binding that derives 1,083 cannot parse that operand, and no comma-free 1085 appears in the source, so no bound df1 exists. These rows are reported here as unsealed because the printed N cannot be bound. Second, the cell in row 17, column 14, printed as "0,364" with a decimal comma. Third, the Table 6 t-tests and effect sizes, and the Table 5 nested chi-square difference, described below.

The Table 6 t-tests cannot be settled because the Methods say only "independent-sample t-tests" and do not give the form used. The printed BIS t of -4.271 lies inside the Welch range implied by rounding of the printed means (-4.24 to -4.35, computed) and outside the pooled-variance range (-4.55 to -4.67). The printed BAS Reward Responsiveness t of -2.938 lies inside the pooled range (-2.86 to -2.96) and outside the Welch range (-2.71 to -2.81). The printed Cohen's d values do not follow one formula: 0.314 for BIS matches the average-variance formula, and 0.212 for BAS Reward Responsiveness matches neither pooled SD (0.206) nor average variance (0.200).

The Table 5 nested chi-square difference for configural to metric invariance is printed as 30.384 (df 14). The difference of the printed chi-square values is 29.493 (815.394 minus 785.901), which is 0.891 short. The other two differences in that column (24.672 and 28.801) equal the simple differences exactly. The Methods state MLM estimation, under which scaled differences are normally reported, so this may be a method effect, but the paper does not report which test was used. No kernel mode covers nested chi-square differences.

Computed by hand and not sealed: the multi-group RMSEA values in Table 5 (0.062, 0.061, 0.060, 0.059) equal sqrt(2 x (chi2 - df) / (df x (N - 1))) to three decimals, a two-group formula the paper does not state. The Delta CFI, Delta TLI and Delta RMSEA entries equal the differences of adjacent printed values to 0.001.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three steps used. First, printed values are taken from the source. Second, each printed statistic is recomputed from printed inputs: an RMSEA from chi-square, df and N, or a Pearson r from N. Third, the result is compared with the printed value at its printed precision. For the correlations, the recomputation was done by hand and is not a sealed check. The largest computed p-value among the 152 decimal cells is 0.0024, so no printed star could be contradicted at the 0.01 level. The correlation markers therefore cannot distinguish an accurate r from a slightly different one, and the Table 2 evidence is limited to the markers.

Rounding bounds: a printed RMSEA of 0.074 is consistent with chi-square 929.640, df 134 and N = 1,085 under either N or N - 1 in the denominator (0.07401 and 0.07398). The Table 5 group values compute to 0.05826 (males, N = 265, df 128) and 0.06217 (females, N = 820, df 128), and each rounds to its printed value under either denominator.

For the t-tests, the printed BIS t of -4.271 lies outside the pooled-variance range implied by rounding of the printed means (-4.55 to -4.67, computed) and inside the Welch range (-4.24 to -4.35, computed). The BAS Reward Responsiveness pattern is the reverse. The paper does not state which convention was used, so no counterfactual value is offered for these rows. The sealed checks needed no adjustment.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, a different RMSEA denominator: each sealed RMSEA was computed with N and with N - 1. Both reproduce every printed value, so the sealed results do not depend on the choice.

Alternative explanation 2, a different df for the correlations: the cells were also recomputed by hand with df = N (1,085) as well as N - 2. Both give p < 0.01 for every decimal cell, so the markers hold under either choice; this is a hand computation, not a sealed check.

Alternative explanation 3, the estimator for the nested chi-square differences: under MLM, a scaled difference test would be reported. The printed differences for the second and third comparisons match the simple difference exactly, which points toward unscaled differences in those rows. The first comparison does not match, and the paper does not state the test used, so the row is reported as unsealed rather than as a finding.

Alternative explanation 4, the t-test convention: the Methods say "independent-sample t-tests" and cite SPSS 26.0, which reports both forms, without saying which is shown. The BIS and BAS Reward Responsiveness rows match different conventions, so the table cannot be reproduced under one stated rule. Degrees of freedom were not sealed for the same reason.

Alternative explanation 5, a typographical comma: the 0,364 cell is most likely a decimal comma for 0.364. Read that way, the cell would also carry p < 0.01 (computed), but it was not bound, because the printed string is not a numeric token.

## Limitations & Scope of Verdict

The verdict covers the eight sealed checks: the Methods sample statements, the Table 3 and Table 5 RMSEA values, and the Methods percentages. It does not cover the 152 Table 2 correlations, which were recomputed by hand but could not be bound, the CFA model specification, the modification indices, the measurement-invariance conclusion as a whole, the Table 4 factor correlations, or the Table 1 skewness and kurtosis, because no kernel mode recomputes them from the printed values. CFI and TLI in Table 3 and Table 5 need baseline-model chi-square values that are not printed.

The sealed checks establish that the printed sample counts, percentages and RMSEA values reproduce from printed inputs. They do not establish that the invariance conclusion holds, because the nested chi-square difference for one step does not match the printed inputs and the test convention behind it is not stated. The gender t-tests and effect sizes are reported as inconclusive for the same reason. The verdict is REPRODUCED_CLEAN for the eight sealed rows only; the inconclusive rows are listed in the examination inventory and are not counted as passes.
