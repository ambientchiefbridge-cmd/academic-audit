# Audit Report: COVID-19 vaccine acceptance among adults in four major US metropolitan areas and nationwide.

- Work ID: `appl-pmc8569192`
- Track: `applied-econ`
- DOI: `10.1038/s41598-021-00794-6`
- PMCID: `PMC8569192`
- Journal: Scientific reports (2021)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC8569192, pinned in source_snapshot.json as `pmc_pmc8569192` (SHA-256 `2b6b051fbce62fffd1a29f1f20978ccf5b9676a39983d564a24ae183986c870c`). The study is a cross-sectional online survey of adults in New York, Los Angeles, Dallas and Chicago metropolitan areas and a national sample, reported with weighted percentages, weighted chi-squared tests, weighted logistic regressions and a COVID-VAC acceptance score. The article has four tables and no figures. Precheck reported one supplement, which was not retrieved. Precheck reported no retracted references and no retraction flag on the article.

## Audited Claims & Verbatim Quotes

Six discrepancies are sealed. The first concerns the Dallas 95% confidence interval for the COVID-VAC odds ratio. The Results paragraph reads "Dallas (OR = 12.18; 95% CI 7.55-19.16)", and Table 4 prints "12.18 (7.75,19.16)" in the Dallas column. The point estimate and upper bound agree; only the lower bound differs.

Two more text ranges disagree with the tables. The Results text gives self-protection as a reason to vaccinate for "metropolitan areas 38.5-50%", while the Table 2 row prints 45.5, 38.5, 36.2 and 50, so the lowest value is 36.2 (Dallas). The text also describes the conservative share outside Dallas as "(13-17.2%)", while Table 1 prints 17.4 for NY, 13 for LA and 15.7 for Chicago.

Three Table 3 items do not fit the rest of the table. The national row for income $75,000-$150,000 prints "0.2 (0.16, 0.52)". The New York shares unwilling to vaccinate by COVID-19 test status are 9.8, 7.1, 1.9 and 1.9, all below the New York overall share of 10.1. The national geographic rows print "Rural 79.1" and "Non-rural 78.5" in a table of unwillingness whose overall value is 21.4.

A label difference is recorded but not sealed. The Results text links the same odds ratios to "actual or planned vaccination", while the Table 4 row is labelled "predictor of unwillingness to vaccinate". The printed numbers are identical in both places, but the direction of the odds ratio cannot be resolved from the print.

The other percentages, ranges and odds ratios that the Results text repeats from Tables 1, 2 and 4 were compared with those tables and agree within printed rounding, including the abstract's "more than 20%" against the 21.4% national unwilling share, the regional unwillingness shares of 10.1, 11.5, 11.2 and 19.7, the attitude percentages and ranges in the Results, and the national and metro odds ratios other than Dallas.

## Deterministic Forensic Verification

Rows run and sealed are stated as follows. Table 1 was reconciled at the level of each column total: 39 rows in ten blocks, 195 cells, of which 0 are sealed. Table 1 prints no total N, so each block was checked against its own column sum. Twenty-five rows contain at least one cell that is not exact at the block total. Thirty-seven of those 195 cells lie inside the rounding band implied by the printed counts (each count is rounded by up to 0.5, and each block sum by up to 0.5 per row). Those cells are not sealed because the footnote states that n and percentages are weighted and the weights are not printed, so the percentages cannot be recomputed exactly from the counts.

Five cells lie outside that band. They are the New York race column: counts 448, 159, 249, 110 and 150 sum to 1,116, while the printed percentages 44.5, 15.8, 24.7, 10.9 and 14.9 sum to 110.8%. All five percentages reproduce exactly with a denominator of 1,007, the NY total implied by other blocks. The paper does not state that race categories are mutually exclusive, so this is not sealed as a partition failure.

The Table 1 age block sums to 2,021 nationally against a national total of 2,020 implied by the sex, political-view and vaccine-status blocks, and to 1,008 in NY against 1,007. The national percentages reproduce with either denominator. This one-unit excess is recorded and not sealed.

Table 4 was checked as 50 agree/unsure count and percentage pairs (five items, five columns). Twenty-two pairs differ from count over total by at most 0.10 percentage points, which lies within the rounding band of the printed counts, so none is sealed. The row "COVID-19 can be prevented by vaccination" omits the Dallas and Chicago counts and cannot be bound. Table 2 items are multi-select with no printed denominators. Table 3 prints adjusted odds ratios and percentages without counts, so the models cannot be refitted, but two tests are possible. First, each odds ratio was compared with the log midpoint of its interval; only the income row in chk-4 misses. Second, each block of subgroup shares was averaged with the Table 1 counts and compared with the overall share. The age, education, income, employment and political-view blocks reproduce it within 0.1 points in every column. The sex and race blocks leave out a Table 1 category and were not treated as partitions.

Six checks are sealed in proof.json, and all six are findings:

- chk-1: Dallas lower bound, 7.55 in the text against 7.75 in Table 4.
- chk-2: lowest metropolitan share for self-protection, 38.5 in the text against 36.2 in Table 2.
- chk-3: highest conservative share outside Dallas, 17.2 in the text against 17.4 in Table 1.
- chk-4: national odds ratio 0.2 against an interval of 0.16 to 0.52, whose log midpoint is 0.288.
- chk-5: New York COVID-19 test rows, which average 3.8% against the printed overall 10.1%.
- chk-6: national rural and non-rural rows, which average 78.6% against the printed overall 21.4%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed values are 7.55 and 7.75 for the lower bound. Both values are printed, not derived. The gap of 0.20 is derived by subtraction. At two printed decimals the matched kernel's tolerance is 0.01, half a unit per side, so the gap exceeds the tolerance by a wide margin. At one decimal the tolerance would be 0.10, and the gap still exceeds it. The upper bound 19.16 and the point estimate 12.18 are printed identically in both places, so they contribute no discrepancy. The log midpoint of 7.55 and 19.16 is 12.03, and that of 7.75 and 19.16 is 12.19, so the table value fits the printed 12.18 better.

Both lower bounds are above 1, so the interval excludes the null under either reading. The printed significance is therefore unchanged. For chk-3, 17.2 is the New York value printed one row below the conservative row. For chk-4, an odds ratio of 0.29 would fit the interval; reading 0.2 as a one-decimal value (0.15 to 0.25) still does not reach the midpoint range of 0.283 to 0.294. For chk-5, the negative or not-tested share would need to be about 10.9 to give 10.1 overall, and the printed 1.9 repeats the cell above it. For chk-6, the complements of 79.1 and 78.5 are 20.9 and 21.5, and these average to 21.4, so the two rows appear to print the opposite outcome from the table title.

No figure image was used; the paper contains no figures, and every number above was read from the tables or the text. No value in this section was asserted as a rounding bound without computation.

## Falsification Checks & Alternative Explanations

The matched context was tested first. The Results sentence and the Table 4 row report the same odds ratio and the same upper bound for the Dallas column of one COVID-VAC analysis, so the two lower bounds are treated as two printings of one estimate. The outcome labels differ, as noted above, and that difference was deliberately not used to match or to separate the values.

Rounding was tested as an alternative explanation. A 0.20 gap cannot be produced by rounding at one or two printed decimals. A different interval method could give a different lower bound, but the paper states no alternative method for the text sentence, and the upper bound is identical in both places, which points to a single estimate with two lower limits. The kernel cannot determine which printed lower bound is the correct one. The check therefore records the disagreement between the two printed values only, and it makes no claim about the underlying model.

For chk-2, the other two ranges in the same sentence include all four areas, so leaving Dallas out is not the text's convention. For chk-4, the paper states weighted logistic regression and no interval method that would be asymmetric on the log scale. For chk-5 and chk-6, the Table 1 categories sum to the column totals of 1,007 and 2,020, so no missing group can explain the gap, and the conclusion does not depend on the weights because the overall share lies outside the range of the subgroup shares.

Benign alternatives for the unsealed items were also considered. For the New York race column, a non-exclusive race classification would explain counts above the total. Table 1 does not state that classification. The Methods weighting list includes a "multiple/other" class, which suggests one class per respondent, but it does not describe Table 1, so the item is left open. For the age block, a one-unit excess can arise from rounding or a missing-data convention; no total N is printed, so the convention cannot be identified. For Table 4, the weights are not printed, which is the main unrecorded input.

## Limitations & Scope of Verdict

This audit used the PMC JATS XML and the published tables and text only. Individual-level survey data, the weights, and the supplementary tables S2 and S3 were not available, so no regression, chi-squared test or weighted percentage was refitted. The verdict is limited to the six checks described above and to the descriptive text-to-table comparisons. It does not evaluate the survey design, the sampling frame, the weighting scheme, or the validity of the COVID-VAC scale. The label conflict between the Results text and Table 4 is not resolved here. The verdict FINDING_CONFIRMED is provisional: it rests on six printed disagreements in secondary cells and ranges, and the other items recorded above remain open for review against the microdata or the authors' corrected tables.
