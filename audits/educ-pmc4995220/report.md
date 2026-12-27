# Audit Report: The Development and Validation of a Revised Version of the Math Anxiety Scale for Young Children

- Work ID: `educ-pmc4995220`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2016.01181`
- PMCID: `PMC4995220`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc4995220` (`jats_xml`): full-text JATS record for PMC4995220, retrieved from the PMC efetch interface. The cached source was read directly; the original publisher PDF was not downloaded and its hash was not verified.

The study reports a psychometric validation of the Math Anxiety Scale for Young Children (MASYC) and a revised 13-item version (MASYC-R) in a sample of 296 first-, second- and third-grade children. Fifteen children were absent on the math testing day, so 281 were analysed for math performance, and seven were missing gender, so 289 were analysed for gender comparisons. Grade sizes are printed as 114, 98 and 84 in Table 3, which sum to 296.

## Audited Claims & Verbatim Quotes

The central claims are the model-fit statistics of the final MASYC-R three-factor model, chi-square 98.16 with 62 degrees of freedom and p < 0.001, together with RMSEA 0.044, CFI 0.984 and TLI 0.980. The text also reports gender differences in MASYC-R negative reactions (F(1, 287) = 4.69, p = 0.031) and worry (F(1, 287) = 6.30, p = 0.013), the same comparisons after adjustment for general anxiety (F(1, 286) = 1.82, p = 0.18; F(1, 286) = 3.14, p = 0.08), and a grade difference on item 7 (F(2, 292) = 5.23, p = 0.006). Table 6 prints the percentage of children in six score ranges for each grade and scale, and Table 3 prints the grade sizes: "First grade n = 114 Second grade n = 98 Third grade n = 84". Each sealed check quotes the printed value through the quotation tool, and the estimation method is quoted from the Method, where the paper states that the model was estimated with weighted least squares estimation (WLSMV).

The text values for the factor correlations with math performance and the other measures were compared with Tables 7 and 8. They agree within rounding, with two exceptions that sit within tolerance: the text gives the MASYC-R numerical confidence correlation with math performance as -0.07, and Table 7 prints -0.08; the text gives the worry coefficient on math confidence as -0.17, and Table 9 prints -0.16. Both gaps equal the sum of the two half-unit roundings, so both fall inside the rounding tolerance of the two printed values.

## Deterministic Forensic Verification

Nine printed test statistics were run as nhst checks: five F tests and four chi-square tests, each with its printed degrees of freedom. Eight reproduce at the printed precision. One does not. A further 17 grim checks on Table 6 percentages were sealed as discrepancies.

The final three-factor MASYC-R model is reported as chi-square 98.16 with 62 degrees of freedom and p < 0.001. Recomputed as a chi-square tail probability with 62 degrees of freedom, the p-value is 0.0023 (derived). The printed p is therefore not supported by the printed statistic. The check was sealed as a discrepancy. A p-value below 0.001 would require a chi-square of about 102.2 or more on 62 degrees of freedom (derived), which is not the printed value. The paper's other chi-square results reproduce: 212.69 on 54 df (p far below 0.001), 180.57 on 116 df (p = 0.0001, derived), and 106.78 on 64 df (p = 0.0006, derived), each consistent with p < 0.001.

The gender F tests reproduce at the printed precision: F(1, 287) = 4.69 gives p = 0.0312, F(1, 287) = 6.30 gives p = 0.0126, F(1, 286) = 1.82 gives p = 0.1784, F(1, 286) = 3.14 gives p = 0.0775, and F(2, 292) = 5.23 gives p = 0.0059 (all derived). The degrees of freedom of the gender tests match the printed group sizes: 289 analysed, with 2 numerator and 287 or 286 denominator df.

The grade F for item 7 has a denominator df of 292, which implies 295 respondents in a one-way test of three groups. The three grade sizes total 296 and the paper does not state any item-level missing data, so the df is not reproduced from the stated sample. This is not sealed: the discrepancy depends on item-level missingness that the paper does not report. Its p-value is consistent with the printed F and df (derived).

Table 6 percentages were tested as shares of the grade size. Each column has six ranges, so there are 54 cells. Thirty-seven match a whole number of children at the printed precision and 17 do not. The nearest attainable shares are in brackets (derived):

- First grade, negative reactions: 18.5% (range 1.5-1.99; 21/114 = 18.4, 22/114 = 19.3), 6.2% (range 3.5-4; 7/114 = 6.1, 8/114 = 7.0).
- First grade, numerical confidence: 24.5% (range 2-2.49; 27/114 = 23.7, 28/114 = 24.6).
- First grade, worry: 12.1% (range 2.5-2.99; 13/114 = 11.4, 14/114 = 12.3).
- Second grade, negative reactions: 4.0% (range 2.5-2.99; 3/98 = 3.1, 4/98 = 4.1).
- Second grade, numerical confidence: 3.0% (range 3.5-4; 2/98 = 2.0, 3/98 = 3.1).
- Second grade, worry: 27.4% (range 1-1.49; 26/98 = 26.5, 27/98 = 27.6), 24.3% (range 2-2.49; 23/98 = 23.5, 24/98 = 24.5), 10.3% (range 3-3.49; 10/98 = 10.2, 11/98 = 11.2), 4.0% (range 3.5-4; 3/98 = 3.1, 4/98 = 4.1).
- Third grade, negative reactions: 9.6% (range 2-2.49; 8/84 = 9.5, 9/84 = 10.7).
- Third grade, numerical confidence: 43.5% (range 1-1.49; 36/84 = 42.9, 37/84 = 44.0), 8.4% (range 3.5-4; 7/84 = 8.3, 8/84 = 9.5).
- Third grade, worry: 21.5% (range 1-1.49; 18/84 = 21.4, 19/84 = 22.6), 24.9% (range 1.5-1.99; 20/84 = 23.8, 21/84 = 25.0), 10.8% (range 3-3.49; 9/84 = 10.7, 10/84 = 11.9), 12.0% (range 3.5-4; 10/84 = 11.9, 11/84 = 13.1).

All 17 were sealed as grim checks. Some look like digits cut off instead of rounded, such as 3.0 for 3/98 = 3.06. Others, such as 43.5 and 24.9, are not explained that way. The below- and above-midpoint rows are sums of the rounded cells and were not tested as shares.

Table 6 was also checked by summing each column of printed percentages. Expected sum is 100 within rounding of up to 0.3 for six values printed to one decimal. The sums are 100.1, 100.0 and 100.6 for first grade; 99.8, 99.8 and 98.6 for second grade; and 100.2, 90.0 and 100.2 for third grade, in the order negative reactions, numerical confidence and worry. Three columns fall outside the rounding tolerance: first-grade worry (100.6), second-grade worry (98.6) and third-grade numerical confidence (90.0). The below- and above-midpoint rows reproduce from their bins, so the gap lies in the bins themselves. No kernel check sums a percentage distribution without counts, so the column sums are reported and not sealed. The footnote states that columns may not add to 100 due to rounding; rounding cannot produce differences of 0.6 to 10 points.

Counts for this bundle: nine nhst checks sealed, eight passing and one discrepancy, and 17 grim discrepancies in Table 6. The Table 6 column sums are reported as inconclusive. The chi-square difference between the two-factor and three-factor models (7.82, df 2, p = 0.02) is printed as a DIFFTEST value; its p-value is consistent (derived), but the scaled statistic cannot be recomputed from the printed chi-square values, so it is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Results statistics to the recomputed p-values. For the chi-square discrepancy, the printed degrees of freedom and chi-square give 0.0023, and a p-value below 0.001 would require a chi-square of about 102.2 on 62 degrees of freedom (derived from the chi-square distribution). The printed chi-square of 98.16 is far from that value, so rounding of the statistic does not explain the mismatch. A printed threshold of p < 0.01 would be consistent with the derived value; the paper prints p < 0.001.

For Table 6, one child is 0.88 points in first grade, 1.02 in second grade and 1.19 in third grade (derived). The failing cells sit between those steps, by up to about half a step. Moving each to its nearest attainable value changes no above-midpoint share by more than about one point, so the statement that a subset of children in every grade scores above the midpoint is unaffected.

For the grade test, the denominator df of 293 implied by 296 respondents gives p = 0.0059 (derived), the same value at the printed precision as the df of 292, so the p-value check does not depend on this df question.

## Falsification Checks & Alternative Explanations

The estimator is stated as WLSMV. The sealed discrepancy uses the printed statistic and its printed degrees of freedom directly, with the standard chi-square tail probability. An alternative explanation is a different reference distribution for the scaled statistic. No such distribution is stated, and the paper uses the same statistic for all its fit tests, which reproduce, so this explanation was not adopted.

For the Table 6 cells, a smaller number of children per scale was considered, since item answers could be missing. Every sample size from 10 up to the grade size was tried for each column, and none reproduces all six ranges. Weighting was also considered; the paper describes no weights. The cells are therefore sealed.

An alternative explanation for the grade test df is item-level missing data for one respondent. The paper does not state this, so the df mismatch was left unsealed. A second alternative is that 292 reflects a different grouping, but the paper describes three grades with 114, 98 and 84 children.

The gender tests were checked with and without the general-anxiety adjustment. Each reproduces with its printed df. The adjusted tests use 286 denominator df, consistent with one additional covariate on 289 analysed children (derived).

The fit-statistic thresholds were not tested beyond the chi-square values. The paper's close-fit decision for the final model rests on RMSEA, CFI and TLI, which the text reports as 0.044, 0.984 and 0.980. All seven RMSEA values in Table 4 reproduce to three decimals from the printed chi-square, df and a sample of 296 (derived). A kernel mode for RMSEA exists; these passing values were recomputed by hand and not sealed.

## Limitations & Scope of Verdict

The verdict covers nine F and chi-square values in the Results text and the 54 range percentages in Table 6. It does not cover the item-level data, the Mplus output, the publisher PDF, or the supplementary Table S1 for the cognitive interviews, none of which were downloaded. The column sums of Table 6 were not sealed because no kernel check accepts them. The regression tables (9 to 12) and the correlation tables (7 and 8) were checked by hand for R-squared changes and text agreement, but standardised coefficients and semi-partial values cannot be recomputed from printed summaries. The findings concern a p-value that does not match its printed chi-square and 17 small percentage mismatches. They do not change the paper's reported close-fit conclusion, which rests on the RMSEA, CFI and TLI values that the paper prints for the same model.
