# Audit Report: Ambulatory function in spinal muscular atrophy: Age-related patterns of progression.

- Work ID: `nutr-pmc6019250`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0199657`
- PMCID: `PMC6019250`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc6019250` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6019250&retmode=xml` (SHA-256 recorded in the bundle manifest)

The study is a longitudinal natural-history analysis of 6-minute walk test (6MWT) distance in 73 ambulatory participants with 5q spinal muscular atrophy, drawn from three national networks (US, Italy, UK). Participants are split into SMA type 3A (onset before age 3, n = 52) and type 3B (onset after age 3, n = 21). The printed tables are Table 1 (baseline characteristics by subtype), Table 2 (mean annual rate of change overall, by subtype and by age group), and Table 3 (pairwise age-group comparisons). The Methods describe linear mixed-effects slopes and t-tests for baseline comparisons. A supporting XLSX file is listed in the paper; it was not analysed because the checks below use only printed values.

Row count for this run: four substantive checks were run on printed Table 1 values, and all four were sealed. Each returned REPRODUCED_CLEAN.

## Audited Claims & Verbatim Quotes

The audited printed values are the Table 1 overall and subtype means and standard deviations for age and 6MWT distance, and the subtype and sex percentages. The verbatim Table 1 text includes "Age (years) 7.9 (6.9) 27.3 (12.4) 13.5 (12.4)" and "6MWT Total distance (m) 257.1 (107.3) 390.2 (144.0) 295.4 (132.6)". The Study and sex rows read "Male (%) 42.3 85.7 54.8" and "PNCRN 36.5 42.9 38.4 Italian SMA Network 23.1 57.1 32.9 SMA REACH UK 40.4 0 28.8". The Results text states "Seventy-three ambulatory participants (33 female)". The Methods state that baseline 6MWT means were compared "using t-tests".

## Deterministic Forensic Verification

Four kernel checks were run with the repository's table-ratio and contingency kernels.

1. Age, subgroup weighted-mean and pooled-SD conservation (raw means, unadjusted). The implied overall mean is 13.481 (derived), against a printed 13.5. The feasible overall SD range is 12.369 to 12.501 (derived), containing the printed 12.4. REPRODUCED_CLEAN.
2. 6MWT distance, subgroup conservation (raw means). The implied overall mean is 295.389 (derived), against a printed 295.4. The feasible overall SD range is 132.585 to 132.714 (derived), containing the printed 132.6. REPRODUCED_CLEAN.
3. Study by subtype, denominator reconciliation (contingency). Integer counts 19, 12 and 21 (3A, n 52) and 9, 12 and 0 (3B, n 21) reproduce the printed study percentages at those denominators. The overall counts 28, 24 and 21 (n 73) reproduce 38.4, 32.9 and 28.8. Row and column sums match the printed denominators. REPRODUCED_CLEAN.
4. Sex by subtype, denominator reconciliation (contingency). Counts 22 of 52, 18 of 21 and 40 of 73 reproduce the printed male percentages 42.3, 85.7 and 54.8. The derived female counts 30 and 3 sum to 33, matching the printed female count. REPRODUCED_CLEAN.

Each count in checks 3 and 4 is the only integer that reproduces its printed percentage at its printed denominator, so the counts are derived and not assumed. Values printed in the paper: all inputs. Values derived: implied means, SD ranges, integer counts, and chi-square and Fisher p-values (not compared, since no p is printed for those tables). No value was read from a figure.

Near-threshold rows, listed because each sits close to a boundary:

- Table 2, 6 to 10 years: p = 0.05 printed; the normal approximation from the printed CI gives 0.047 (derived). Significance at 0.05 is not in question at printed precision, but the margin is small.
- Table 3, 6 to 10 versus 11 to 19 years: p = 0.008 printed, against a Bonferroni threshold of 0.05/6 = 0.0083 stated in the Methods. The CI-based approximation gives 0.0078 (derived). This comparison is the one the text calls most prominent.
- Results, age and 6MWT: r = 0.25 with p = 0.04 printed. At r = 0.25 with n = 73, the derived two-sided p is 0.033. Over r in [0.245, 0.255] it ranges 0.029 to 0.037 (derived). Printed p = 0.04 requires r at the top of its rounding interval.
- Sex difference in 6MWT: the pooled t-test from the printed means and SDs gives a CI upper bound of 126.97 at the point estimate (derived). The printed upper bound is 126. The feasible range over rounding is 125.7 to 128.2 (derived), so the printed value is reachable, but only at the lower end.

Rows run: 4 substantive kernel checks. Near-threshold comparisons listed above were not run as kernel checks. Rows sealed: 4.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the reconciliation chain shown in the diagram: the printed subtype n, mean and SD entries are combined into an overall mean and SD, and the printed percentages are matched to integer counts at the printed denominators. Under rounding, the implied overall 6MWT mean (295.389) lies within 0.05 of the printed 295.4, and the feasible SD range (132.585 to 132.714) contains the printed 132.6, so both printed values remain feasible.

Sensitivity of the sex-difference CI. Using the printed means (325 and 259) and SDs (137 and 121) as rounded values, the derived CI lower bound ranges from 3.8 to 6.3 and the upper bound from 125.7 to 128.2 (derived). The printed 5 to 126 lies inside these ranges. A Welch test, which the paper does not name, would give a different interval; the pooled-variance t-test reproduces the subtype-difference CI of 72 to 194 (derived, 71.9 to 194.3), so the paper's t-tests are consistent with the pooled form for that comparison.

What would change the verdict: a printed count that differed from the integer reconstruction, a printed SD outside its feasible range, or a percentage that no integer at its denominator reproduces. None occurs in the printed values.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN verdict requires a methods quote. The Methods state that baseline 6MWT means were compared "using t-tests" and that the mixed models estimate slopes; the subgroup and percentage checks do not depend on the mixed-model estimates.

Alternative explanations considered:

1. Integer counts were chosen to fit the percentages. This was ruled out by uniqueness: each printed percentage has exactly one integer count at its denominator, and the cell counts sum to the printed denominators.
2. The subgroup means are covariate-adjusted or weighted. The Methods describe the means as raw baseline values. The Table 1 values are therefore raw, and the conservation check applies. The checks would not be substantive for adjusted or survey-weighted means, and none were used for those.
3. A sibling split fails while the other passes. Both subgroup checks include every split printed in Table 1 (3A and 3B for age and 6MWT), and both pass.
4. The printed p-values in Tables 2 and 3 come from mixed models whose covariance is not printed. The CI-based approximations reproduce most printed p-values to rounding, but they are not counted as checks, because the slope covariances are not available.

## Limitations & Scope of Verdict

The verdict is limited to the printed Table 1 values and the four checks above. It does not cover the mixed-model slopes in Table 2, the pairwise comparisons in Table 3, or the text p-values for gender (p = 0.51) and subtype (p = 0.78) differences, because the covariance terms that produce them are not printed. The supporting XLSX was not analysed. The verdict does not claim that the natural-history cohorts are representative.

Discrepancies seen but not counted, each judged within rounding or outside the scope of a deterministic check:

- Results p = 0.04 for r = 0.25 (see near-threshold rows). Derived p is 0.033 at the point estimate; reproduced only at the top of the r rounding interval. Significance at 0.05 is unchanged.
- Table 2 overall p = 0.009: the normal approximation from the printed CI gives 0.0084 (derived). A t distribution with 72 degrees of freedom gives 0.0091 (derived), which matches the printed value. Not counted.
- Table 3 differences equal the differences of the Table 2 slopes within rounding (derived for all six rows; for example, the 6 to 10 minus under 6 difference is -17.7 at the printed values, with a rounding range of -17.8 to -17.6 that contains the printed -17.8). Not counted, because the slopes come from mixed models.
- Table 2 N column sums to 73 across subtypes (52 and 21) and across age groups (24, 24, 10 and 15). The age-group N values are printed; the sums reconcile, but the table reports no percentages, so this is not counted as a percentage reconciliation.
- The Results text describes "Overall" mean age as 13.5 with range 2.6 to 49.1. The range cannot be checked from the printed summary values.
