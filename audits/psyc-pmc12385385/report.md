# Audit Report: The declining mental health of the young and the global disappearance of the unhappiness hump shape in age.

- Work ID: `psyc-pmc12385385`
- Track: `psychology`
- DOI: `10.1371/journal.pone.0327858`
- PMCID: `PMC12385385`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

- `pmc_pmc12385385` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12385385&retmode=xml` (SHA-256: `1ee124fea88e5a5f6334a504f29714ea0a231fb87538663e6ddf3ffe3e2140c2`), retrieved 2026-12-26T16:16:22Z.

The target reports despair and distress measures from three sources: BRFSS (United States, 1993 to 2024), the UK Annual Population Survey (anxiety scores) and the Global Minds Project (44 countries, 2020 to 2025, ages 18 to 74). The cached JATS XML prints eleven tables. This audit used Table 1 (US despair percentages by year and age group), Table 7 (distress proportions by age and country), Table 8 (distress by gender for under-25s in each country), and Table 9 (regression footnotes). The regression tables print coefficients and t statistics only, so they were not run through the regression kernel. Supplementary material, including S1 Table, was not downloaded.

## Audited Claims & Verbatim Quotes

The audit compared printed values with the values stated in the text and methods where both report the same quantity. The passages used as locators are these.

- Methods, variable Q4: "Distressed, a (1,0) dummy to identify those distressed based on MHQ score from -100 to <-50. Mean = .13."
- Table 7, All row and All column (pooled 44-country rate): "... .035 .086 .046 .028 .039 .047 .060 N 38,115 47,956 22,664 59,103 95,754 12,779 69,695 34,659 1,605.760".
- Results text: "Overall, the (weighted) incidence of despair nearly doubled from 3.7% (N = 100,090) in 1993 to 6.7% in 2023/24 (N = 450,264)."
- Table 1, 1993 row: "1993 3.64 3.21 2.50".
- Table 1, 2023/4 row: "2023/4 6.63 9.32 6.63".
- Results text on under-25 trends: men rose "from 3.0% to 6.6%" and women "(5.6% to 9.3%)".
- Methods, sample: "1,702,498 (84% of the overall sample of 1,912,156)".

## Deterministic Forensic Verification

Distress mean (Methods, Q4). The Methods report a mean of .13 for the distressed dummy, defined as an MHQ score from -100 to <-50, for ages 18 to 74 in 44 countries over 2020 to 2025. Table 7 prints .060 for the same population in its All row and All column. The matched-value comparison used a tolerance of 0.0055 (half a unit in the last printed place of each value combined) and found a difference of 0.070, so the check returned CLAIM_CONSISTENCY_MISMATCH. Across the 44 printed country rates in that row, the largest is .098 (Mexico) and the smallest is .019 (Italy). A pooled rate cannot lie above the largest country rate, so the printed .13 cannot be an average of the printed country values for that population.

Sample share (Methods). The sentence gives 1,702,498 observations as "84% of the overall sample of 1,912,156". The two counts give 89.0 percent (derived). This is sealed as a finding. The Table 7 total, read as 1,605,760, would give 84.0 percent (derived), so the percentage may describe the sample restricted to ages 18 to 74.

Overall despair, 1993 and 2023/24 (not sealed). The text gives 3.7 and 6.7 percent. Table 1 prints 3.64 and 6.63, which round to 3.6 and 6.6. The gaps of 0.06 and 0.07 points are slightly above the rounding tolerance of 0.055. The text labels its figures weighted and Table 1 does not state its weighting, so the pairs may be different estimates.

Under-25 trends. The text's values for men (3.0 and 6.6) and women (5.6 and 9.3) match Table 1 at one decimal (2.99, 6.63, 5.63 and 9.32). The ratio for women is 9.32 / 5.63 = 1.66, which the text describes as almost doubling. This is wording and was not sealed as a numerical claim.

Gender pattern. Table 8 prints distress for under-25s in 44 countries, with female and male values for each. All 44 pairs show a higher female value, consistent with the text's statement that women are worse off in every country. The table's measure label is 'Feelings of distress', while the text names despair and suicidality, so the test applies to the printed measure only.

Country sample sizes. The 44 country sample sizes in Table 7 sum to 1,606,300. The printed All value is 1,605.760, which is not an integer count. Reading the value as 1,605,760 gives a difference of 540 from the country sum. The printed literal cannot be bound to the numeric kernel without changing it, so this total was not sealed. It is listed as inconclusive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Q4 value, the printed .13 corresponds to a population-wide rate above the largest printed country rate. The most direct explanation is that the Methods value describes a subgroup rather than ages 18 to 74. The printed 13.4 percent under-25 distressed share (Table 2 bracket) rounds to .13, so the Methods value may describe that group. Under that reading the Methods' population label would be incorrect, which is a documentation error rather than a computational one. The Table 9 footnote defines distressed as MHQ below 0, which is a different cut-off and does not produce .13 either.

For the 1993 and 2023/24 values, the gaps are 0.06 and 0.07 points. A weighted estimate in the text against an unweighted estimate in the table would produce gaps of this size. The text labels its figures weighted, while Table 1 has no weighting label. The table does not state its weighting, so the cause cannot be established from the paper. Under either reading the text's description of a near doubling (1.81 times on the text's figures) is unchanged.

Sensitivity to the cut-off. The Methods define distressed as -100 to <-50, the Table 2 bracket uses the same range, and the Table 9 footnote uses MHQ below 0. Under the MHQ-below-0 definition the rate would be larger, not smaller, so the footnote does not explain a lower printed value. None of the readings tested reproduces .13 from the 18 to 74 population.

## Falsification Checks & Alternative Explanations

- matched_context (Q4 check): both values are the proportion in the distressed category (MHQ -100 to <-50), 2020 to 2025, ages 18 to 74, 44 countries, unadjusted. The Methods define the category explicitly. Table 7's caption reads only 'distress'; the same -100 to <-50 category is labelled 'Distressed' in Table 2.
- alternative_explanation_checked (Q4 check): a pooled rate cannot exceed the largest country rate, so a population-wide mean of .13 is not consistent with the printed country rates. The under-25 subgroup explanation is the one the printed numbers suggest, and it is recorded as an unresolved documentation question.
- Overall despair in 1993 and 2023/24, not sealed: weighting in the text and not in the table. The table does not state its weighting.

Items recorded in the examination inventory and not sealed, with reasons:

- Table 7 N total. The printed literal 1,605.760 cannot be bound to the numeric kernel, and the country sum is 1,606,300.
- Overall despair in 1993 and 2023/24. The weighting of Table 1 is not stated.
- Distressed definition. The Table 9 footnote and the Methods define the same variable differently. No kernel mode compares definitions.
- Gender measure label. The Table 8 label differs from the text's wording. The printed values were tested as labelled.
- Supplementary material. Not downloaded.

## Limitations & Scope of Verdict

The verdict covers the printed values in Tables 1, 7, 8 and 9, the text values that correspond to them, and the cached JATS XML retrieved 2026-12-26T16:16:22Z. The regression tables were not run through the regression kernel because they print coefficients and t statistics without standard errors or p-values. The verdict does not assess the survey instruments, the cut-offs used to define distress, or the causal interpretation of the trends.
