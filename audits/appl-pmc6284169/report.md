# Audit Report: Nursing Home Employee and Resident Satisfaction and Resident Care Outcomes

- Work ID: `appl-pmc6284169`
- Track: `applied-econ`
- DOI: `10.1016/j.shaw.2017.12.002`
- PMCID: `PMC6284169`
- Journal: Safety and Health at Work

## Target Work & Canonical Source Anchors

The target is an original article in Safety and Health at Work (2018). Its canonical source is the PubMed Central JATS XML record for PMC6284169, the anchor recorded in `source_snapshot.json` for this bundle. The study uses facility-level data from 175 skilled nursing facilities in one corporate chain in the eastern United States, covering 2005 to 2009. The outcomes are a combined resident and family satisfaction score (0 to 100 after rescaling) and four facility-level injury rates from the Minimum Data Set: falls, falls with injury, medically unexplained weight loss, and pressure ulcers. The exposure is an employee satisfaction score built from a 21-item survey. Models are ordinary least squares and multilevel linear regressions for satisfaction, and simple and multilevel Poisson regressions for injury rates.

The article has seven tables and no figures. Tables 3 and 4 print F statistics with degrees of freedom and R-squared values for the satisfaction models. Table 6 prints Poisson rate ratios with Wald 95 percent confidence intervals. Table 1 prints descriptive means and standard deviations. Tables 2, 5, and 7 print a factor analysis, multilevel summaries, and multilevel Poisson summaries.

The bundle metadata lists a published date of 2018-01-08. The bundle metadata leaves the published date empty, and the cached editorial record lists 2018-01-08. No discrepancy was found in the bibliographic anchors.

## Audited Claims & Verbatim Quotes

Every quote below was extracted with `desk.py quote` and its source locator is stored in the matching entry of `proof.json`.

The methods sentence for the satisfaction models reads: "The association between employee satisfaction and resident satisfaction was examined with multiple and multilevel linear regression." The methods sentence for the injury models reads: "Associations between employee satisfaction and the rates of pressure ulcers, weight loss, and falls were examined with simple and multilevel Poisson regression."

The seven printed model statistics are F (3, 170) = 14.93 for Table 3 model 3a, F (3, 171) = 30.12 for model 3b, F (3, 171) = 31.68 for model 3c, F (3, 171) = 20.46 for Table 4 model 4a, F (3, 171) = 22.43 for model 4b, F (3, 171) = 33.84 for model 4c, and F (3, 171) = 25.06 for model 4d. Each is printed with p < 0.0001.

The five Table 6 rows for overall employee satisfaction print the following Exp(beta) values with Wald 95 percent confidence intervals: all injuries 0.811 (0.793, 0.830); all falls 0.877 (0.854, 0.900); falls with injury 1.167 (1.095, 1.244); unexplained weight loss 0.793 (0.754, 0.834); pressure ulcers 0.446 (0.413, 0.482).

The text states that a one-point increase in overall employee satisfaction "was associated with a 19% decrease" in combined injuries, a "17% increase" in falls with injury, and a "55% decrease" in pressure ulcers. Those percentages are checked below.

All values in this report are one of three kinds. Printed values are copied from the article. Derived values were computed from printed values by a separate Python calculation or by the verification tooling. No value in this report was read off a figure image, because the article contains no figures.

## Deterministic Forensic Verification

Seven nhst checks (Tables 3 and 4). Each printed F statistic with its degrees of freedom was converted to an analytical p-value (derived). The derived p-values are 1.1e-8 for model 3a, 1.1e-15 for 3b, 2.5e-16 for 3c, 2.2e-11 for 4a, 2.7e-12 for 4b, 3.2e-17 for 4c, and 1.7e-13 for 4d. All are below the printed bound of 0.0001, and all seven reproduce the reported significance statement.

Five table_ratio checks (Table 6). For a Wald interval on the log scale, the point estimate should sit at the geometric midpoint of the interval limits. The derived geometric midpoints are 0.8113 (printed 0.811), 0.8767 (printed 0.877), 1.1671 (printed 1.167), 0.7930 (printed 0.793), and 0.4462 (printed 0.446). Each agrees with the printed estimate within its three-decimal rounding bound, and all five intervals contain their point estimates.

Text percentages (derived from the Table 6 point estimates). The change implied by 0.811 is a 18.9 percent decrease, which the text prints as 19 percent. The change implied by 0.877 is a 12.3 percent decrease (text: 12 percent). The change implied by 1.167 is a 16.7 percent increase (text: 17 percent). The change implied by 0.793 is a 20.7 percent decrease (text: 21 percent). The change implied by 0.446 is a 55.4 percent decrease (text: 55 percent). Each text percentage is the rounded value of the derived one.

Coefficient t-tests (derived, not counted). Each printed coefficient and standard error in Tables 3 and 4 was converted to a t-statistic and a two-sided p-value using the printed model degrees of freedom. The rounding range was found by moving the coefficient and the standard error each by plus or minus 0.005. Examples follow. Model 3a, Medicaid days: t = -2.158, derived p = 0.0323, range 0.03205 to 0.03258, printed 0.0324. Model 3a, FTE hours: t = 1.804, derived p = 0.0730, range 0.06875 to 0.07741, printed 0.0708. Model 3c, FTE hours: t = 1.486, derived p = 0.1392, range 0.1299 to 0.1487, printed 0.1370. Table 4 model 4d, FTE hours: t = 2.487, derived p = 0.0139, range 0.0122 to 0.0157, printed 0.0133. Table 4 model 4d, Medicaid days: t = -3.843, derived p = 0.00017, printed 0.0002. Each of the eleven coefficient rows with a printed p lies inside its rounding range. These coefficient checks are listed here and not in the checks array because the printed table does not give a confidence interval, and the nhst check needs a point t-statistic that the rounding of the printed inputs would move.

F and R-squared consistency (derived, not counted). For a regression with three predictors, F equals (R-squared divided by 3) divided by ((1 minus R-squared) divided by the error degrees of freedom). Using printed R-squared values with a rounding range of plus or minus 0.0005, the derived F ranges are 14.93 to 15.02 for model 3a (df 170), 30.09 to 30.22 for 3b, 31.58 to 31.72 for 3c, 20.39 to 20.50 for 4a, 22.33 to 22.44 for 4b, 33.84 to 33.98 for 4c, and 24.96 to 25.07 for 4d. Each printed F lies inside its range.

Table 1 arithmetic (derived, not counted). The printed all-injury mean for the five-year period, 892.3, equals the sum of falls (646.3), unexplained weight loss (170.2), and pressure ulcers (75.8). Each annual column sums to within 0.1 of its printed total, which is within the rounding of three separately printed values. The employee response counts 54,094, 114,490, and 114,820 sum to the printed 283,404, and their shares (19.09, 40.40, and 40.51 percent) round to the printed 19, 40, and 41 percent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed F statistics and R-squared values to the recomputed checks, with the two uncounted discrepancies noted below.

Sensitivity of the Table 6 ratios. Moving each printed interval limit by its half-unit rounding bound (0.0005) changes the derived geometric midpoint by at most about 0.0005 in every row, which is the size of the printed rounding bound itself. The five containment and midpoint results therefore do not depend on the rounding choice.

Sensitivity of the model 3a F statistic to the error degrees of freedom. With the printed R-squared of 0.209, an error degree of freedom of 170 reproduces the printed F of 14.93 within rounding (derived 14.97, range 14.93 to 15.02). An error degree of freedom of 171 gives a derived F of 15.06, range 15.02 to 15.11, which does not contain 14.93. The printed df therefore implies 174 observations for model 3a, not the 175 facilities stated in the Table 1 footnote. This is an uncounted discrepancy. The significance decision is unchanged under either df, since both give p below 0.0001.

Printed-truncation pattern (uncounted). The text states that falls with injury represented "about 18% of all falls." The Table 1 values give 120.3 divided by 646.3, or 18.6 percent. The derived value is 0.6 points above the printed figure, which matches a truncated rather than rounded reading. This is recorded and not counted.

Scale conversion wording (uncounted). The text says the 17.4-point change corresponds to "a one-half point increase" on the original 0 to 3 scale. The derived conversion is 17.41 times 0.03, or 0.52. The text says the 7.4-point change corresponds to "about one-quarter point." The derived conversion is 0.22. Both are approximate descriptions, and neither is a printed statistic.

## Falsification Checks & Alternative Explanations

The methods sentences above state the test families used. The F statistics and the Table 6 intervals reproduce under those stated families, and no alternative denominator or exclusion was needed to reproduce them.

Table 1 combined row against the text (uncounted). The text says the mean combined five-year resident and family satisfaction score was 2.11, with a low of 1.96 in 2005. Table 1 prints the combined five-year mean as 2.10, and the combined 2005 value as 2.03. The 2.11 figure matches the resident-only five-year row, and the 1.96 figure matches the resident-only 2005 row. The 2.15 high for 2009 matches the printed combined value. The mismatch disappears when the resident-only row is substituted, so the text appears to cite that row under the combined label. This is recorded as an uncounted discrepancy. The difference is 0.01 on the 0 to 3 scale for the mean and 0.07 for the 2005 low.

Model 3a exclusion (uncounted). The Table 1 footnote states that 175 facilities had nonmissing data for all regression variables. The printed error degrees of freedom for model 3a, 170, imply 174 observations. A single missing resident-only score would produce this, but the article does not state it. The discrepancy is recorded and not counted, since the printed p-value reproduces under both degrees of freedom.

Clustering and multilevel structure. The multilevel models in Tables 3 (model 3d), 5, and 7 use center as the second level, and the yearly observations are nested in facilities. The printed multilevel summaries are not sufficient to re-estimate those models, so they were not checked.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers the twelve counted checks: seven F statistics from Tables 3 and 4, and five Poisson rate-ratio intervals from Table 6. The verdict does not extend to the coefficient tables, the multilevel models in Tables 3, 5, and 7, the factor analysis in Table 2, or the reliability coefficients, because those cannot be recomputed from the printed summaries. No facility-level data are available in the bundle, and the supplement count recorded in the precheck is zero.

The article includes claims about a 52,300-resident sample, the national share of family respondents, and turnover as a possible mediator. The sample size and the family share are not recoverable from the printed tables, and the mediator is not tested in the article. These claims are outside the scope of this audit.

Two uncounted discrepancies bear on wording rather than on any test decision. The first is the Table 1 combined-row mismatch in the text. The second is the printed-truncation pattern in the falls-with-injury share. A third issue, the model 3a degrees of freedom, is an undisclosed exclusion that does not change the significance decision.

Within the counted checks, the reported F statistics and rate-ratio intervals are internally consistent. This report makes no statement about the adequacy of the modeling choices, the measurement of employee or resident satisfaction, or the causal reading that the article gives to its associations.
