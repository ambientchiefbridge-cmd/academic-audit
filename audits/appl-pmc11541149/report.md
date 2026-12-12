# Audit Report: Updated Surveillance Metrics and History of the COVID-19 Pandemic (2020-2023) in Sub-Saharan Africa: Longitudinal Trend Analysis.

- Work ID: `appl-pmc11541149`
- Track: `applied-econ`
- DOI: `10.2196/53409`
- PMCID: `PMC11541149`
- Journal: JMIR public health and surveillance

## Target Work & Canonical Source Anchors

- `pmc_pmc11541149` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11541149&retmode=xml` (SHA-256: `3cd993d2aebd53b8315520202854615c7b67a2d04665c47094cf025d97b08ee5`)

The target is a longitudinal trend analysis of COVID-19 surveillance data for sub-Saharan Africa, published in 2024 as an updated analysis of the pandemic from 2020 to 2023. The source data are the Our World in Data series, used as an unbalanced panel of 47 countries and territories from December 11, 2020 to May 12, 2023, with GISAID sequence data used for variant timing. The article reports an Arellano-Bond dynamic panel model of daily infections (Table 1), a cross-sectional table of standard surveillance metrics for the week of April 28, 2023 (Table 2), and a table of enhanced metrics (speed, acceleration, jerk, and 7-day persistence) for the same week (Table 3). The article was published online as an Original Paper in the JMIR Public Health and Surveillance journal. The precheck found three printed tables and four figures, plus two supplementary files in the S3 manifest. The supplementary files and the figure images were not parsed, so no value from them is used here.

## Audited Claims & Verbatim Quotes

The Results section states that the Wald test for the regression was significant with a chi-square of 27947.46 on 6 degrees of freedom and P below .001, and that the Sargan test failed to reject the overidentification restrictions with a chi-square of 45 on 540 degrees of freedom and P above .99. These two statements were checked as the two nhst checks in `proof.json`. The Methods state that the 7-day persistence coefficient is estimated on a rolling 120-day window and that a one-sided t-test was run on a rolling 6-month window for a speed threshold of 10. The printed t-test statistics are not in the text, so the t-test results were not recomputed.

The Methods define speed as the rate of new COVID-19 cases per 100,000 population. Table 2 prints an infection rate per 100,000 for the week of April 28, and Table 3 prints a speed for the same week. The Methods also describe the ratio of deaths to transmissions as a proxy for mortality risk. Table 2 prints this as a conditional death rate, and the recomputation in the next section checks its definition.

## Deterministic Forensic Verification

Two `nhst` checks were run and both returned REPRODUCED_CLEAN.

1. `chk-results-wald-chi2-p-value`. The printed chi-square statistic 27947.46 on 6 degrees of freedom gives an upper-tail p-value of 0.0 to eight decimal places (kernel output), which satisfies the printed P below .001 and the significant decision.
2. `chk-results-sargan-chi2-p-value`. The printed chi-square statistic 45 on 540 degrees of freedom gives an upper-tail p-value of 1.0 (kernel output), which satisfies the printed P above .99 and the non-rejection decision.

Both checks cite the Methods sentence that the Wald and Sargan tests examine the validity of the model. The Table 1 coefficients and their p-values could not be recomputed, because the table prints no standard errors or test statistics for the individual coefficients.

Supporting arithmetic computed outside the kernel was also run on Table 2. For the 45 country rows, the conditional death rate equals cumulative deaths divided by cumulative cases, rounded to two decimals, in 45 of 45 rows (computed). This supports the Methods definition of the ratio. It is not counted as a kernel check, because no check type in the kernel set takes a ratio column of this kind.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

This paper has no counterfactual scenarios, so the sensitivity of the verdict is assessed through the rounding of printed values. The p-values of the two tests are insensitive to rounding: the Wald p-value is effectively zero and the Sargan p-value is effectively one, so neither decision changes under any rounding of the printed statistic. The conditional death rate check passes with zero mismatches under two-decimal rounding.

The speed relationship is less stable. Table 3 speed for the week of April 28 is reported as the rate of new cases per 100,000, but Table 2 prints a different infection rate for the same week. For Mauritius the printed values are 17.58 (Table 3 speed) and 18.09 (Table 2 rate). For Cabo Verde they are 3.18 and 4.21. The Table 2 7-day moving average, times the printed rate, divided by the printed new cases, agrees with the Table 3 speed for Cabo Verde (3.176, computed) and for the Democratic Republic of Congo (0.205, computed against a printed 0.20) within rounding, but gives 18.00 for Mauritius (computed) against a printed 17.58, and 0.18 for Botswana (computed) against a printed 0.16. The Methods do not state a formula that maps the two tables onto each other, so these differences are recorded as observations and are not counted.

## Falsification Checks & Alternative Explanations

The two specification tests were checked against their printed statistics and degrees of freedom only. An alternative explanation for a printed p-value that does not match the statistic would be a different degrees-of-freedom convention, but the printed degrees of freedom are 6 and 540 and both checks used them as printed. The Sargan statistic of 45 on 540 degrees of freedom is far below its mean and produces a p-value near one under any rounding, so the decision is not sensitive to the degrees of freedom within any plausible range.

Several text and table relationships were examined and not counted. First, the Methods state an unbalanced panel of 47 countries and territories. Table 2 has 45 rows (computed). Three countries named in the Methods list (Eritrea, Lesotho and South Sudan) do not appear in Table 2, which lists Eswatini as Swaziland, and Table 2 includes the Republic of the Congo, which is not in the Methods list. The Methods list the World Bank group of 47 names, while the table covers the countries reporting in the week of April 28, so the difference may reflect reporting in that week. The paper does not state this exclusion in the text reviewed here. Second, the speed and infection-rate differences described above. Third, the Methods describe the t-test threshold and window, but no t-statistics are printed, so that test is not checked.

## Limitations & Scope of Verdict

This verdict covers two p-value recomputations from the printed Results statistics, and the supporting arithmetic on Table 2. It does not cover the Arellano-Bond model estimates in Table 1, which require the underlying country-day panel that was not parsed here. It does not cover the Table 3 speed formula, the rolling-window t-tests, the variant analysis from GISAID, or the supplementary files. The population denominators behind the printed rates are not printed and were not checked against external sources. The REPRODUCED_CLEAN verdict is based on two substantive verified checks and means only that the printed test statistics reproduce their printed p-values and decisions. It does not assess whether the surveillance data are complete, whether the WHO-declaration interpretation is correct, or whether the endemic classification follows from the data. The text and table differences listed above are recorded for the reader and were not treated as defects.
