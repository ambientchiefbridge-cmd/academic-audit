# Audit Report: Indoor Air Radon Testing Rate and Its Relationships with Various Socioeconomic and Public Health Factors in Georgia, USA.

- Work ID: `appl-pmc13115763`
- Track: `applied-econ`
- DOI: `10.3390/ijerph23040450`
- PMCID: `PMC13115763`
- Journal: International Journal of Environmental Research and Public Health

## Target Work & Canonical Source Anchors

- Full-text JATS anchor for `PMC13115763` (cached from PubMed Central; hash recorded in `source_snapshot.json`).
- The study uses 134,496 short-term indoor radon test results from Georgia, of which 106,264 results from 73 counties above the Fall-Line form the analytic study area. It correlates the county testing rate per 1000 occupied housing units with 104 socioeconomic and public health variables. It then screens 55 variables by bivariate correlation, examines their correlation matrix, runs an ordinary least squares regression on all 55 variables (Table 5), and reruns a regression on factor scores.
- No supplement is listed for this article, and no clinical registry applies.
- Every value below is either printed in the article (Table 2, Table 5, or the Results text) or was derived by the author of this audit from those printed values. No figure image was used.

## Audited Claims & Verbatim Quotes

The Methods state that the regression "was carried out using the radon testing rate as the dependent variable and all 55 independent variables," and that the study was "limited to a total of 106,264 test results" from "the 73 counties above the Fall-Line." The Results describe the regression: "the adjusted R-squared value (0.444) was greatly reduced," and "the F-statistic (1.885) was not significant, with a p -value of 0.217."

Table 5 prints the Median home value row as "Median home value ($) 56.27 27.93 2.015 0.091" and the Population diversity index row as "Population diversity index 25.79 41.09 0.628 0.553". Table 2 prints the Occupation: management row with "0.3062 0.0084" and the Poverty_150 row with "−0.2898 0.0129".

## Deterministic Forensic Verification

Five `nhst` checks were run through `desk.py check` during the seal step.

- chk-1 (F-test, model): F = 1.885, df1 = 55, df2 = 6, printed p = 0.217. The F(55, 6) p-value is 0.2173, which reproduces the printed value. The kernel returned REPRODUCED_CLEAN. The stated design (73 counties minus 56 estimated parameters) would give 17 residual degrees of freedom; this is discussed below and not counted.
- chk-2 (t-test, Population diversity index): t = 0.628, printed p = 0.553. At df 6 the recomputed p is 0.5531. The kernel returned REPRODUCED_CLEAN.
- chk-3 (t-test, Median home value): t = 2.015, printed p = 0.091. At df 6 the recomputed p is 0.0905. The kernel returned REPRODUCED_CLEAN.
- chk-4 (correlation, Occupation: management): r = 0.3062, df 71, printed p = 0.0084. The recomputed p is 0.00842. The kernel returned REPRODUCED_CLEAN.
- chk-5 (correlation, Poverty_150): r = −0.2898, df 71, printed p = 0.0129. The recomputed p is 0.01288. The kernel returned REPRODUCED_CLEAN.

Beyond the kernel, the full Table 5 was recomputed. For all 55 predictors, the printed t-value equals the printed coefficient divided by the printed standard error to within 0.00065. At residual df 6, the printed p-values match the t distribution with a maximum absolute deviation of 0.00079. At residual df 17 the maximum deviation is 0.0325. The constant's printed t of 11.523 exceeds the value implied by its rounded coefficient and standard error (11.500), a gap too small to count.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram compares the printed F-test p-value of 0.217 with two recomputed values. At residual df 6 the F(55, 6) p-value is 0.2173. At residual df 17, which the stated design implies, it is 0.0748. The printed R-squared of 0.945 with 55 predictors yields F = 1.874 at 62 observations and F = 5.311 at 73 observations, each derived. Across the printed R-squared rounding window of 0.9445 to 0.9455, the 62-observation F ranges from 1.857 to 1.893, which includes the printed 1.885. The 73-observation F lies far outside that window.

The adjusted R-squared gives the same pattern. At 62 observations the derived value is 0.4408, and across the R-squared rounding window it spans 0.4358 to 0.4459, which includes the printed 0.444. At 73 observations the derived value is 0.7671.

A sensitivity reading follows directly. If the p-values were computed with 17 residual degrees of freedom, the median home value p-value would be 0.0600 rather than 0.091, and the F-test p-value would be 0.0748 rather than 0.217. No non-constant coefficient is significant at 0.05 under either df; the smallest coefficient p-value at df 17 is 0.060. A counterfactual sample of 62 observations that reproduces every printed value was not searched for.

## Falsification Checks & Alternative Explanations

The design-to-df gap was reviewed as a candidate DF_SAMPLE_SIZE_MISMATCH finding and was not counted. Three explanations were considered. First, the regression may have dropped 11 counties with missing values on one or more of the 55 predictors, which ordinary least squares software does by default under listwise deletion. The article does not state this, so it cannot be confirmed, but it is a common benign cause of a smaller residual df and is consistent with every printed regression quantity. Second, the regression may include parameters not listed in Table 5, such as fixed effects. Seventy-three observations with 67 estimated parameters, 11 more than the 56 listed, would also produce 6 residual degrees of freedom, but no such parameters are printed. Third, the p-values may come from a different test, such as a bootstrap or a robust standard error. The printed t-values equal coefficient over standard error, which points to the conventional t-test, and the F-statistic matches the printed R-squared at 62 observations.

For each alternative, the article text was searched. The words "missing," "fixed effect," "bootstrap," "dropped," and "removed" do not occur in the article, and "exclud" occurs only for the radon test data and for the 49 variables screened out before the regression.

Two further discrepancies were observed and not counted. Table 1 classifies correlations with |r| above 0.281 as significant at p ≤ 0.01. For 73 counties (df 71), the critical value at p = 0.01 is 0.2997, and r = 0.281 corresponds to p = 0.0160. Table 2 also lists three coefficients with |r| above 0.281 and printed p-values of 0.0127 to 0.0132, which fall in the 0.01 to 0.05 range. Each printed p-value reproduces at df 71, so the discrepancy lies in the Table 1 category boundary, not in the p-values. The Table 4 class totals sum to 1485 as stated, but the full 55-variable matrix is not printed, so those class counts were not recomputed.

## Limitations & Scope of Verdict

The audit used only the printed Table 2 and Table 5 values and the Methods and Results text. No individual county data were available, so the regression cannot be rerun. The degrees-of-freedom observation rests on the agreement of four independent printed quantities, the F-test p-value, the coefficient p-values, the adjusted R-squared, and the R-squared-to-F relation, with a single residual df of 6. Those quantities are consistent with each other, but the audit cannot identify the cause.

The verdict is REPRODUCED_CLEAN. Its basis is five counted checks: the model F-test and two coefficient p-values, scored at the residual df of 6 that the printed regression output implies, and the two correlation p-values at df 71. The gap between that residual df and the stated 73-county, 55-predictor design is reported as an uncounted discrepancy, most simply explained by unstated listwise deletion. The Table 1 category boundary, the constant's t-value gap, and the factor-score regression (not audited) were not counted. The audit does not show that any interpretation in the article is wrong.