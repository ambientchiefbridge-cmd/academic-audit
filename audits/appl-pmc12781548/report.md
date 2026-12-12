# Audit Report: The role of water insecurity in influencing water and sugar-sweetened beverage choices: A scoping review.

- Work ID: `appl-pmc12781548`
- Track: `applied-econ`
- DOI: `10.1371/journal.pstr.0000174`
- PMCID: `PMC12781548`
- Journal: PLOS sustainability and transformation

## Target Work & Canonical Source Anchors

- `pmc_pmc12781548` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12781548&retmode=xml` (SHA-256: `482b17b16e37d065ffc49ac7317a8f658551056b9b0b6f2080c58a495178b895`)

The target is a scoping review published in PLOS sustainability and transformation in 2025 (DOI 10.1371/journal.pstr.0000174). The review searched four databases and included 82 studies from seven geographical regions. Its stated design is a PRISMA-ScR scoping review, so the quantitative content is a set of study counts and percentages rather than effect sizes. The audit used the cached JATS XML only. The review's Table 1 (eligibility criteria) contains no numbers that were tested. Table 2 reports study characteristics with the denominator n=82. Table 3 reports the number of studies showing each association direction by demographic characteristic and beverage type. The supplementary S1 Appendix, which holds the index and reference group definitions for Table 3, was not in the bundle and was not read.

## Audited Claims & Verbatim Quotes

The abstract states the sample size in these words: "which resulted in the inclusion of 82 studies from 7 geographical regions". The Table 2 caption reads "Characteristics of studies included in a coping review of water insecurity and alternative beverage choices (n=82)". The Table 3 caption begins "Number of Studies Showing Variation by Demographic Characteristics in Alternative Beverage Behaviors in Settings of Water Insecurity". The flattened Table 3 text for the Higher row is "Higher 7 1 11 0 4 0 1 1 11 4". The Table 3 footnote reads "Cells in column do not add to 5 due to one study reporting higher selection among adolescents".

The abstract reports the frequency of non-packaged water characteristics as counts with percentages, for example "perceived safety (n = 49; 60%)", "taste (n = 31; 38%)", "convenience/accessibility (n = 29; 35%)" and "cost (n = 18; 22%)". Each of these locators was generated with `desk.py quote` and recorded in `proof.json`.

## Deterministic Forensic Verification

Five contingency checks were run with the `contingency` kernel. Four of them use the printed counts and printed margins. The fifth uses printed percentages only.

1. Table 2 design counts (chk-1). The nine design counts are 8, 4, 3, 2, 37, 1, 5, 15 and 7. They sum to 82, which equals the stated n. The printed percentages are 10, 5, 4, 2, 45, 1, 6, 18 and 9. The recomputed values are 9.76, 4.88, 3.66, 2.44, 45.12, 1.22, 6.10, 18.29 and 8.54. Each recomputed value falls inside the half-unit interval around its printed integer.
2. Table 2 region percentages (chk-2). The seven region counts are 54, 1, 7, 10, 7, 3 and 4. The printed percentages are 66, 1, 9, 12, 9, 4 and 5. The recomputed values against the denominator 82 are 65.85, 1.22, 8.54, 12.20, 8.54, 3.66 and 4.88, all consistent with the printed integers. The region counts sum to 86, so the margin was not tested against 82. The table footnote about studies spanning several regions is the stated reason.
3. Table 3, Women vs Men (chk-3). The cell matrix is 7 and 1, 8 and 0, 3 and 3 for the Higher, Null and Lower rows. The packaged-water column sums to 18 and the SSB column sums to 4. These match the printed per-beverage n values, and the grand total of 22 matches the header n. The uncorrected chi-square statistic computed from this matrix is 6.035. This value is derived and was not printed.
4. Table 3, Higher Income (chk-4). The cell matrix is 11 and 0, 3 and 2, 5 and 1. The column totals are 19 and 3, matching the printed per-beverage n values. The grand total of 22 matches the header n. The uncorrected chi-square statistic is 4.735, derived and not printed.
5. Abstract percentages (chk-5). The counts 49, 31, 29 and 18 give recomputed values of 59.76, 37.80, 35.37 and 21.95 against the denominator 82. The printed values are 60, 38, 35 and 22. All four are consistent with integer rounding.

Across all five checks the verdict was REPRODUCED_CLEAN. The percentages were also checked for the sociodemographic rows of Table 2 (age 49, gender 49, education 34, income 31, race/ethnicity 28). Each of these is consistent with 82 after rounding, and these were computed as a further consistency test but not entered as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is simple. Each study changes a category percentage by 100/82 = 1.22 points, so the printed integers depend on the denominator. The denominator feasibility scan covered integers from 40 to 199. For the nine design percentages, the four abstract percentages and the seven region percentages, the only denominator consistent with every printed integer was 82. The scan was run separately for each set and each returned exactly 82.

The narrowest rounding margin in the design set is for the mixed-methods count. Its recomputed value of 8.537 sits 0.037 points above the lower bound of 8.5 for the printed integer 9. A mixed-methods count of 6 would give 7.32, which rounds to 7 rather than the printed 9, so a one-study change in that row would break the printed integer. The cross-sectional count of 36 would give 43.90, which rounds to 44 rather than the printed 45. The count of 37 is therefore the only integer in the design set consistent with the printed 45 under n=82. Under a denominator of 81 the count 37 gives 45.68, which rounds to 46, so the printed value would not be reproduced at that denominator.

The Table 3 sensitivity was checked by re-summing the cells under each header. For the Women vs Men and Higher Income columns the cell sums equal the printed per-beverage n values exactly. No counterfactual cell change was needed to match the printed totals in those two columns.

## Falsification Checks & Alternative Explanations

Each check used the methods quote required by the `contingency` REPRODUCED_CLEAN verdict, namely the abstract sentence giving the 82 studies and the Table 3 caption. No check produced a margin impossibility or a percentage mismatch, so none of the verdicts were escalated.

The alternatives considered were as follows. First, the percentages might use a different denominator, for example the number of studies with a given attribute. The feasibility scan rules this out for the three printed percentage sets, because only 82 is consistent with all integers. Second, the Table 3 header n might count studies rather than beverage-specific outcomes. Under that reading the per-beverage sums are consistent with the headers for the checked columns. Under the alternative reading, where the header counts outcomes, the same columns also agree. Third, the region and income columns sum to more than 82 in Table 2, which could reflect multi-region or multi-category studies. The footnote supports this for regions. The income column also sums to 86, and the footnote attached to the income heading refers to regions, so the cause for income is not stated in the paper. This was not counted.

Two discrepancies were seen and not counted. The Older Age SSB cells sum to 4 while the header n is 5, which matches the footnote about one study reporting higher selection among adolescents. The Race/Ethnicity header n is 17, while the per-beverage n values are 13 and 6, summing to 19. This is consistent with some studies reporting both beverage types and was not treated as a defect.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of the printed counts and percentages in the abstract and in Tables 2 and 3 of the cached JATS XML. It does not cover the search strategy, screening decisions, data extraction, the classification of studies into association directions, or any supplementary table. The S1 Appendix and the reference-group definitions for Table 3 were not in the bundle. The 2016 publication-year mean and standard deviation could not be recomputed because study-level data were not available. The figure images were not used, and no value was read from a figure.

The five checks share one denominator and one source, so they are not independent tests of the review's conclusions. The clean verdict establishes that the printed numbers reconcile with one another. It does not establish that the review's underlying classification is correct. Printed values are described as printed; derived values include the chi-square statistics, the recomputed percentages, the rounding margins and the feasible-denominator range. The verdict is not provisional and no falsification field was left open.
