# Audit Report: Food insecurity among college students during the COVID-19 pandemic: a three-campus survey of 502 respondents in Texas.

- Work ID: `nutr-pmc7551032`
- Track: `nutrition-epi`
- PMCID: `PMC7551032`
- Journal: Nutrients (cross-sectional survey)

## Target Work & Canonical Source Anchors

The paper reports an online survey of students at three campuses of a state-funded Texas university, administered in May 2020. Food security was measured with a two-item screener and, for those who failed it, the six-item USDA Food Security Survey Module. The headline result is that 34.5 percent of respondents were food insecure in the previous 30 days, and the paper reports logistic-regression odds ratios for predictors of food insecurity.

The canonical source is the PMC JATS XML record for PMC7551032, retrieved as structured data and pinned by hash. The record contains five tables and two figures. Table 2 describes respondents, Table 3 gives food security classifications, Table 4 gives bivariate comparisons weighted for sex and race/ethnicity, and Table 5 gives the predictor odds ratios. Figure 2, which plots weekly prevalence, is an image and was not read. The supplementary tables S1 and S2 were not downloaded.

## Audited Claims & Verbatim Quotes

The paper states that the overall prevalence was 34.5 percent, and the abstract gives the odds ratios for living-arrangement change, furlough, layoff and loss of part-time work. Table 2 prints the unweighted and weighted distribution of respondents by campus, with the Dallas share printed as "Dallas 64 12.8 11.3 8.5". Table 3 prints the screener result as "Passed 183 36.4 34.5" and "Failed 319 63.6 65.5", and the overall unweighted food security distribution as "Very low food security 68 13.6 14.3".

Each of these printed unweighted percentages was tested against its count and its denominator of 502 using the printed table totals. The Table 2 campus column sums to 502 and the Table 3 screener and overall blocks each sum to 502, so the denominators are supported by the printed tables themselves.

## Deterministic Forensic Verification

Three contingency checks were sealed, one per printed block. Each check uses only numbers printed in the source, and each binds every table cell, column total and percentage to a verbatim token in the quote.

The first check, chk-1, covers the Table 2 campus column. The four percentages for Denton, Houston, Online and Decline reproduce. The Dallas share does not: 64 of 502 is 12.749 percent, which rounds to 12.7, while the table prints 12.8. The second check, chk-2, covers the screener. The count of 183 passing gives 36.454 percent, which rounds to 36.5, while the table prints 36.4. The count of 319 failing gives 63.546 percent, which rounds to 63.5, while the table prints 63.6. The third check, chk-3, covers the overall unweighted block. The count of 68 very low food security gives 13.546 percent, which rounds to 13.5, while the table prints 13.6. The other overall values, 67.3 and 19.1, reproduce.

Each mismatch is one tenth of a percentage point. All three columns and the overall block are otherwise internally consistent, and the sealed check results are recorded in the proof file.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancies are confined to unweighted cells. The headline figure of 34.5 percent is the weighted overall insecure share, which equals 20.2 plus 14.3 in the weighted column of Table 3. The weighted subgroup shares reconcile with the printed overall weighted values: 34.5 plus 0.655 times 47.3 gives 65.5 for high or marginal security, 0.655 times 30.8 gives 20.2, and 0.655 times 21.9 gives 14.3. The four unweighted cells therefore do not feed the headline result.

Two explanations fit the pattern. The first is a forced-to-100 adjustment. The campus column with correct rounding sums to 99.9, because 12.7 replaces the printed 12.8, and the overall unweighted block sums to 99.9, because 13.5 replaces the printed 13.6. Raising one rounded value by a tenth in each block would restore a total of 100.0. The screener pair is different, because 36.5 and 63.5 also sum to 100.0, so the printed 36.4 and 63.6 are not explained by a total adjustment alone. The second explanation is truncation of the underlying fraction. Neither explanation can be confirmed from the printed text, so the cause is recorded as unexplained.

The Table 5 odds ratios were also tested against their printed intervals. Every geometric midpoint overlaps the printed odds ratio within rounding, and the Wald p values lie within the ranges implied by the printed intervals. These checks give no sign of a headline-affecting problem in the regression output, although the regression itself was not refit.

## Falsification Checks & Alternative Explanations

The footnote on missing data explains the rows whose totals fall short of 502. The sex row totals 498, the race row totals 490 and the class-status row totals 501, and their percentages reproduce on those smaller denominators. This was checked and is not treated as a discrepancy.

The first alternative explanation for the four cells is a legitimate weighting convention. The table footnotes say that the weighted columns are weighted for sex and race and ethnicity, but the unweighted columns are described as unweighted, and no weights are printed for them. An unweighted cell should therefore reproduce from its count, which the four cells do not. A second alternative is that the counts were revised after the percentages were computed. The counts in each row are internally consistent with their column totals, which argues against a count revision.

The Table 4 percentages are weighted, and the counts behind them are not printed, so they were not checked. Table 3 weighted values were checked only through the reconciliation described above.

## Limitations & Scope of Verdict

The finding is limited to four printed unweighted percentages that differ from their counts by one tenth of a point. The verdict classifies these as minor rounding discrepancies and states that they do not affect the headline prevalence or the odds ratios.

The verdict does not evaluate the survey design, the sampling response rate of 4.4 percent, the weighting scheme, the choice of a LASSO model, or the causal interpretation of predictors. The supplementary item-level tables and the weekly figure were not retrieved, so the item frequencies and the weekly trend were not checked. Table 4 weighted percentages cannot be recomputed without the weights.
