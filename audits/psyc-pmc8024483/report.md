# Audit Report: The Effects of a Reading-Based Intervention on Emotion Processing in Children Who Have Suffered Early Adversity and War Related Trauma.

- Work ID: `psyc-pmc8024483`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2021.613754`
- PMCID: `PMC8024483`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a longitudinal intervention study of Syrian refugee and Jordanian non-refugee schoolchildren in Amman, Jordan, testing emotion-recognition bias, trauma and mental-health questionnaires, and optimism across three timepoints. The cached source is the JATS XML of the article. The article reports 94 children at baseline (T1), 71 at the second timepoint (T2) and 47 at the third (T3), with four subgroups: Syrian refugee experimental (27 at T1) and control (22), and Jordanian non-refugee experimental (25) and control (20). The article names an OSF data deposit, which was not retrieved for this bundle. The supplementary material was not in the cache. Table 1 gives sex and age by group and timepoint, Table 2 gives testing locations, Table 3 gives questionnaire and bias means, Tables 4 and 5 give Spearman correlations, and Table 6 gives ANOVA-type statistics for change over time.

## Audited Claims & Verbatim Quotes

The article states that 94 children were enrolled, with 49 Syrian refugees (30 girls) and 45 Jordanian non-refugees (24 girls), aged 7 to 12 years, M = 8.9, SD = 1.3. The quotation reads, in part: "Participants (n = 94) were Syrian refugee ( n = 49, 30 girls) and Jordanian non-refugee ( n = 45, 24 girls) schoolchildren aged between 7 and 12 years old ( M = 8.9, SD = 1.3)". The article also states that data were re-collected "on 71 children at the end of the program". The age-balance test in the Analysis section reads "well matched both in terms of age, F (1,69) = 0.001, p = 0.925, as well as gender, χ 2 (1) = 0.96, p = 0.33", and the same section describes the comparison set as "a separate dataset of 71 children (all Syrian refugees)".

The Table 1 rows checked include the T2 block, which reads "Gender Male 3 (19%) 5 (39%) 12 (54%) 9 (45%) 29 (41%) Female 13 (81%) 8 (61%) 10 (46%) 11 (55%) 42 (59%)" with "T2 n 16 13 22 20 71", and the T1 and T3 blocks, which are quoted in the corresponding check entries.

## Deterministic Forensic Verification

Checks sealed: 11. Passed: 6 sealed checks reproduce; 5 sealed checks are discrepancies (the F test, two T2 percentage rows, one correlation and one subgroup mean).

Contingency checks on Table 1 sex rows. Counts and denominators are taken from each group's printed n. All 16 T1 and T3 percentage cells reproduce under half-up rounding from their own counts and group n, and so do the 4 T2 cells of the Syrian refugee experimental and Jordanian non-refugee control groups. The 4 remaining T2 cells fail, as set out below. Two T2 groups fail and were sealed separately. The Syrian refugee control group (n = 13) prints 5 (39%) and 8 (61%); the exact values are 38.46% and 61.54%, which round to 38 and 62. The Jordanian non-refugee experimental group (n = 22) prints 12 (54%) and 10 (46%); the exact values are 54.55% and 45.45%, which round to 55 and 45. A scan of every integer denominator from 1 to the group n found no base that reproduces either printed pair.

Age averages (subgroup_weighted_mean_conservation, raw means, n from Table 1). The weighted means of the four group means are 8.891 (T1, n = 94), 8.845 (T2, n = 71) and 8.959 (T3, n = 47). Each rounds to the printed total (8.89, 8.85, 8.96). All three are raw unadjusted means, so the check is substantive. The sibling male-share rows, which also print overall values, were run by hand: the weighted shares are 42.7% (T1, printed 43), 40.8% (T2, printed 41) and 38.1% (T3, printed 38), all within one half-unit.

Age balance test (nhst, F). The printed statistic F(1,69) = 0.001 gives a two-sided p of 0.975. Across the rounding bounds of the statistic, p lies between 0.969 and 0.982, and no second degree of freedom from 1 to 500 brings it to 0.925. The degrees of freedom are consistent with the stated design (71 children in two groups, 71 minus 2 equals 69). This is a discrepancy, sealed.

Text against Table 4 (claim_consistency). The Results give the correlation of trauma score with time away from Syria as -0.317 (p = 0.016) and cite Table 4. Table 4 prints -0.234 for that pair. The other three coefficients the text takes from Table 4 (0.343, 0.493 and -0.340) match. This is a discrepancy, sealed.

Baseline questionnaire means (subgroup_weighted_mean_conservation). The text gives the Jordanian insecurity mean as 23.4 (n = 44). Table 3 prints 23.96 and 23.95 for its two subgroups, so any combined mean lies between those values. This is a discrepancy, sealed. The other baseline totals in the text were compared by hand with the Table 3 subgroup means. All agree within rounding except the Jordanian optimism mean: 10.52 (n = 25) and 11.50 (n = 20) give 10.956, printed as 10.9. That row is unsealed because the gap of 0.056 is inside the kernel tolerance of 0.1.

Not sealed. Seven Spearman p values were recomputed. The paper does not state the tails, or whether the number in brackets is n or the degrees of freedom. Reading it as n, one-tailed p values are 0.0079 for 0.343 (printed 0.008), 0.0159 for -0.317 (printed 0.016) and 0.0138 for -0.340 (printed 0.014). Two-tailed values for the combined-group rows are 0.048, 0.024 and 0.005 for -0.21, 0.24 and 0.29 (printed 0.04, 0.02 and 0.006), which agree once the rounding of the coefficients is allowed for. The row 0.493 (p < 0.001) agrees with either tail. The method is unstated, so these rows carry no verdict.

Dropout chi-square values were recomputed from the Table 1 counts with a continuity correction. The Jordanian values reproduce (1.00 and 0.95), and so does the Syrian T2 value (zero, p = 1). The Syrian T3 value does not: 14 of 27 against 13 of 22 children lost gives 0.048 (p = 0.83), or 0.257 (p = 0.61) without the correction, where the text prints 2.46 x 10 to the minus 31 and p about 1. This row is unsealed because p is printed only as an approximation, the compared counts are not stated, and no kernel check tests the statistic alone.

Table 6 prints one df per row. With an infinite second df, all 16 p values reproduce within rounding. The second df is unstated, so the rows were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the age-balance F, a statistic of 0.009 instead of 0.001 gives a two-sided p of 0.925 with df 1 and 69. The text does not say which number is correct, so the discrepancy is reported as a printed-value mismatch. Neither the printed statistic nor its rounding interval reproduces the printed p.

For the T2 Syrian refugee control group, half-up rounding of the exact values gives 38 and 62. The printed counts sum to 13 and the printed percentages sum to 100, so the counts and the percentage total are internally consistent. The half-unit gap lies in the percentage values: changing one count by one moves a percentage by about 7.7 points, far more than the printed gap.

For the T2 Jordanian experimental group, the printed pair 54 and 46 sums to 100 but reproduces from no integer count pair in the printed n of 22. The counts 12 and 10 sum to 22, so the printed counts are internally consistent.

## Falsification Checks & Alternative Explanations

For the F test, the F was not reported with a model, so the check assumes a two-group comparison with no covariates, which the text supports through the stated counts. A two-sided test is the only form an F statistic takes here. Allowing any second degree of freedom did not bring p to 0.925, so the mismatch is not an effect of the df convention.

For the T2 percentages, the two failing groups are small (n = 13 and 22). Percentages rounded to whole numbers from such small groups can differ from the half-up value, but the pattern here is a difference of about half a unit, and neither printed pair matches any integer denominator in range. The paper's outcome analyses use a multilevel model and do not use these percentages, so the sex rows are descriptive. No adjustment or missing-data explanation in the article accounts for the percentages.

For the correlation, no cell of Table 4 prints -0.317, so a row or column slip does not explain the text value, and the sentence cites that table. For the insecurity mean, one of the 45 children has no score; placing that child in either subgroup leaves the combined mean at 23.96.

The Spearman p values are not sealed because the test form is unstated and one reading reproduces them.

The article notes that attrition was high between T2 and T3 and that data are treated as missing at random. Those statements concern the later timepoints and do not explain the T2 percentage discrepancies.

## Limitations & Scope of Verdict

This verdict covers the text, tables and numbers in the cached XML. The article's data deposit and supplementary material were not retrieved, so raw data could not be checked. The Bayesian model outputs, posterior intervals and Figures 1 to 3 (images) were not recomputed. The sealed discrepancies are small arithmetic and statistic mismatches; none of them is tied to the study's primary comparisons, which use the Bayesian model. The verdict FINDING_CONFIRMED is reached by five sealed discrepancies, which are listed above with their printed values. The unsealed rows are listed with the reason for each; the Table 3 asterisks have no printed statistic to test.
