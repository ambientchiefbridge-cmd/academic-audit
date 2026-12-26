# Audit Report: Validating a functional near-infrared spectroscopy diagnostic paradigm for Major Depressive Disorder.

- Work ID: `psyc-pmc7298029`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-020-66784-2`
- PMCID: `PMC7298029`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc7298029` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7298029&retmode=xml` (SHA-256: `0fd0f1f21ed6db9b56d12c05037968413a2662008a58f2274ada2d7b12277789`)

The paper is a cross-sectional case-control study. It reports 105 patients with major depressive disorder (MDD) and 105 healthy controls (HC), each measured with a 52-channel NIRS system during an English letter-fluency task. Its printed analyses are one demographic table (Table 1), one sensitivity and specificity table (Table 2), group comparisons of frontal and temporal integral values reported as t statistics with degrees of freedom and 95% confidence intervals, and receiver operating characteristic (ROC) classification. The supplementary information (Supplementary Tables 1 to 4) was not retrieved, so no statement in this report depends on it.

## Audited Claims & Verbatim Quotes

The checked claims are the printed counts, percentages and p values in Table 1; the printed t, df and p statements for education, words generated, HAM-D, GAF and the two integral-value comparisons; and the printed correct-classification percentages for the frontal and temporal classifiers, which appear in the Results and the Abstract. Each quoted passage was taken from the cached JATS XML with the verified quote extractor and is stored in the bundle as the primary source locator of its check. The Table 1 quotes include the header line "MDD (n = 105) HC (n = 105)" and the footnote giving the known-data denominators: handedness n = 98 (HC) and n = 75 (MDD), and family history n = 93 (HC) and n = 102 (MDD). The classification quotes include the printed counts 76/101, 75/101, 78/102 and 79/103.

## Deterministic Forensic Verification

Fifteen checks were run and sealed. Eight are `contingency` checks and seven are `nhst` checks. Fourteen reproduce and one does not.

The check that does not reproduce is the Table 1 p value for family psychiatric history, printed as 0.230. The Methods list family psychiatric history among the categorical variables and state that these were compared with "Pearson’s chi-square test". The printed counts are 27 of 102 (MDD) and 17 of 93 (HC), with the denominators taken from the table footnote, so 75 and 76 participants have no family history (derived). Pearson's test gives p = 0.172 without a correction and 0.232 with the Yates correction (derived). Neither rounds to 0.230. Fisher's exact test, which the paper does not name, gives 0.2297 (derived).

The contingency checks cover the following rows. Ethnicity: five categories by two groups, 10 cells, nine printed percentages, and Pearson chi-square p = 0.052 (uncorrected Pearson gives 0.0517, derived). Handedness: three categories by two groups, six printed percentages with denominators 75 and 98, and Pearson p = 0.235 (uncorrected Pearson gives 0.2347, derived). Gender: two categories by two groups, four printed percentages over 105 (percentages only). Family psychiatric history: two cells and two printed percentages over the footnote denominators 102 and 93 (percentages only). Past admission and pharmacotherapy: two MDD-column rows, two printed percentages over 105. Frontal and temporal classification: two cells and two printed percentages each.

The seventh nhst check covers the correlation between the temporal integral value and the number of available channels in healthy controls: r = -0.222 with n = 103 gives a two-tailed p of 0.0242 (derived), against the printed 0.024. The regression row for the same relation (β = -6.68, SE = 2.92, p = 0.024, adjusted R2 = 0.04) also agrees by hand: the ratio is -2.288, p is 0.024 and adjusted R2 is 0.040 (derived).

The other six nhst checks cover the six printed t statistics with their df and the printed p of 0.001 or less. Education: t = 5.28, df = 186.46. Words generated: t = 4.2, df = 203.62. HAM-D: t = -15.9, df = 123.33. GAF: t = 17, df = 176.21. Frontal integral: t = 4.76, df = 200. Temporal integral: t = 6.99, df = 199.42. Each two-sided p computed from the printed t is below the printed bound.

Across the sealed checks, 27 printed percentages, 3 Table 1 p values and one correlation p value were recomputed, plus the six t-to-p relations. The table rows in the report are listed in the inventory of the bundle, with each row marked as pass, inconclusive or untested.

Hand-computed items that are not sealed are listed below, each with its reason.

1. Table 1 gender p = 0.574. Pearson chi-square without correction gives p = 0.482 (derived). Yates-corrected and Fisher's exact tests give 0.574 (derived). The paper names Pearson's test and states no continuity correction, so the printed value depends on a choice the paper does not state. It is not sealed.
2. Temporal and frontal Cohen's d (0.98 and 0.67). The SDs are not printed. The values that the printed t and group sizes give are 0.98 and 0.67 (derived), which agree. No kernel mode tests d.
3. Table 1 age p = 0.915. No t statistic is printed. The Welch t from the printed means and SDs is -0.11 with df = 208 (derived), giving p = 0.911. Because the SDs are printed as integers, the rounding bounds give p between 0.862 and 0.957 (derived), which contains the printed value. This row is consistent but cannot be sealed without a printed statistic.
4. Temporal integral confidence interval, 68.16 to 139.65. The printed t of 6.99 with df = 199.42 implies a 95% interval of 74.59 to 133.22 about the interval midpoint 103.905 (derived). The printed half-width is 35.745 (derived), which implies t = 5.73 (derived) at the same df. The discrepancy is not sealed. The mean difference is not printed for this row and no sum, difference or ratio of printed tokens gives the midpoint, so the required point estimate cannot be bound to the source.
5. Frontal integral confidence interval, 39.24 to 94.81. The printed t of 4.76 implies 39.26 to 94.79 (derived), which is consistent with the printed interval within rounding. This row was checked by hand and is not sealed for the same binding reason as item 4.
6. Words generated, Cohen's d = 0.63. The pooled-SD d from the printed means and SDs is 0.58, with a range of 0.56 to 0.60 over the printed rounding (derived). The value 0.63 equals the mean difference divided by the healthy-control SD. The other printed d values in the paper use the pooled SD, and the GAF value of 2.35 is consistent with the pooled SD (2.34, derived, within rounding). No kernel mode tests d, so this is listed as unsealed.
7. Temporal positive predictive value, printed 0.77. The printed counts give 78/102 = 0.765, which rounds to 0.76 (derived). The printed negative predictive value of 0.77 reproduces (79/103 = 0.767, derived). No kernel mode tests a predictive value. It is listed as unsealed.
8. Optimal thresholds. The text gives 51 for the frontal and 81 for the temporal classifier. Table 2 lists 50 and 60 for frontal and 80 and 90 for temporal. The rows cannot be matched, so no table comparison is made.
9. Channel-count tests (frontal p = 0.094; temporal p = 0.952) and the ROC area intervals cannot be recomputed from the printed content. They are listed as inconclusive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for the unsealed temporal interval is what interval the printed t and df would produce. Using the interval midpoint as the mean difference, the standard error implied by the printed t is 14.86 (derived), and the 95% interval it implies is 74.59 to 133.22 (derived). The printed interval is 68.16 to 139.65, so each end is about 6.4 units further out than the implied interval. The implied t from the printed interval is 5.73 (derived), against the printed 6.99.

Sensitivity to rounding was tested over the printed precision. Varying t across 6.985 to 6.995 and each interval end across its last-digit rounding box leaves the smallest maximum end gap at 6.41 units (derived). A normal reference in place of the t distribution gives 74.77 to 133.04 (derived). Degrees of freedom from 199 to 500 give expected ends between 74.59 and 133.22 at df = 199 through 199.42 and 74.70 to 133.11 at df = 500 (derived). No choice within these bounds reproduces the printed interval.

The direction and significance of the temporal result do not change under either quantity. Both the printed t and the interval exclude zero, and the printed p of 0.001 or less holds under the t value alone. The discrepancy concerns the width of the interval, not the decision.

The classification counts are the other numerical mechanism. The frontal classifier correctly identifies 76 of 101 patients (75.2%) and 75 of 101 controls (74.3%). The temporal classifier identifies 78 of 102 patients (76.5%) and 79 of 103 controls (76.7%). These percentages reproduce, and the printed negative predictive values reproduce as well.

## Falsification Checks & Alternative Explanations

For the family-history p value, the alternative is that Fisher's exact test was used for the two-by-two rows. Fisher's test gives 0.230 for family history and 0.574 for gender (derived), so it would explain both printed values. The Methods name Pearson's chi-square test for these variables and do not mention Fisher's test, so the printed value does not follow from the stated method, with or without a continuity correction. The finding is about that mismatch between the stated test and the printed p. For gender, the printed 0.574 also matches Pearson's test with the Yates correction. The paper does not say whether a correction was applied, so the gender row is not sealed. The ethnicity and handedness rows match Pearson's test as stated.

For the temporal interval, the alternatives considered were a normal reference, a range of degrees of freedom, and rounding of t and of the interval ends. None reproduces the printed interval. The printed interval is symmetric about 103.905, so for a t-based interval that midpoint is the estimate, and the half-width then implies a t of about 5.7 at any df from 199 to 500, not 6.99. The discrepancy could reflect a transcription error in the interval or in the t statistic, or a different interval method that the paper does not describe. This cannot be determined from the paper alone.

The family-history and Table 1 denominators are explained by the footnote. Over the full groups of 105 the family-history percentages would be 25.7 and 16.2 (derived). The footnote gives known-history denominators of 102 and 93, and the printed 26.5 and 18.3 fit those.

Each of the six t rows prints Cohen's d next to a 95% interval that does not contain it. The intervals are for the mean difference, not for d. The mean differences implied by Table 1 (for example 16.5 minus 14.8 for education) lie inside the printed intervals, so this is not a discrepancy.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one sealed check, the family-history p value in Table 1. The other fourteen sealed checks reproduce. The finding does not affect the headline: the p value is above 0.05 under every test tried, and the integral-value comparisons and classification rates do not use it. The verdict does not cover the unsealed discrepancies listed above, including the temporal interval, which is a discrepancy found by hand and not sealed because no kernel mode accepts the required point estimate as a bound source token. A reader should treat the temporal interval as an open item.

The supplementary information was not retrieved. The individual-level data are stated to be available on request and were not retrieved, so no recomputation from raw data was possible. The figures were not read as images, and no value in this report was read from a figure. Values from figures are not used anywhere in the sealed checks.

The statistical tests named in the Methods are a t test, Pearson chi-square, Kruskal-Wallis for categorical covariates, Pearson correlation, stepwise regression and ROC analysis. The sealed checks test only the parts of these tests that can be recomputed from the printed counts and statistics.
