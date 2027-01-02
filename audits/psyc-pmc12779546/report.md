# Audit Report: Microglia modulate Aβ-dependent astrocyte reactivity in Alzheimer's disease.

- Work ID: `psyc-pmc12779546`
- Track: `psych-behavior`
- DOI: `10.1038/s41593-025-02103-0`
- PMCID: `PMC12779546`
- Journal: Nature neuroscience

## Target Work & Canonical Source Anchors

The target is a 2026 cross-sectional study in Nature Neuroscience. Its primary sample is 101 participants aged 50 years or older from the TRIAD cohort, with amyloid PET ([18F]AZD4694), TSPO PET ([11C]PBR28) and plasma GFAP. A secondary sample of 251 participants from WRAP and TRIAD used CSF sTREM2. The canonical source is `pmc_pmc12779546` (`jats_xml`, SHA-256 `1cc4699c414ddd9564e458374fd9d23b4106ee162a8e8fefccf00be05a0c4678`). The Table 1 caption, its footnotes and the Extended Data legends were read from the cached full text. Supplementary Tables 1 to 12 were not retrieved, and the Extended Data figure images were not inspected. Values taken from legends and the text were checked as printed. Nothing in this bundle depends on a supplementary table.

## Audited Claims & Verbatim Quotes

The audited numbers are the Table 1 counts, percentages, means and standard deviations, and the regression estimates reported in the Results and figure legends. The Table 1 rows were quoted with their group sizes:

- "No. 101 62 39 Age (years) 71.9 (6.5) 72.3 (5.8) 71.2 (7.5)"
- "Male, no. (%) 33 (32.7) 14 (22.6) 19 (48.7)"
- "35 (34.7) 15 (24.2) 20 (51.3)"
- "Microglial activation positivity, no. (%) 51 (50.5) 29 (46.8) 22 (56.4)"
- "Education (years) 15.3 (3.6) 15.6 (3.8) 14.8 (3.3)"
- "242.3 (119.8) 222.8 (115.8) 273.2 (120.8)"
- "Aβ PET SUVR 1.74 (0.60) 1.48 (0.39) 2.16 (0.65)"
- "Tau PET SUVR 1.13 (0.71) 0.86 (0.10) 1.57 (0.99)"
- "TSPO PET SUVR 1.31 (0.14) 1.28 (0.13) 1.34 (0.15)"
- "MMSE score 28.2 (2.8) 29.3 (0.9) 26.4 (3.7)"

The footnote "Continuous variables are presented as mean (s.d.)." defines the statistics. The footnote "Assessed in a subset of 93 individuals." applies to the plasma p-tau217 row. The text states "a total of 62 were cognitively unimpaired, and 39 were cognitively impaired", and the Table 1 footnote gives 26 MCI and 13 AD dementia for the impaired group. Regression results are quoted in the text as estimates with 95% confidence intervals and two-sided P values, for example the microglial-activation-positive interaction term (β = 0.528, 95% CI 0.172 to 0.883, P = 0.004) and the sTREM2 interaction (β = 0.013, 95% CI 0.005 to 0.021, P = 0.001).

## Deterministic Forensic Verification

Precheck found one table, no printed test statistics recognised by the NHST scanner, and no retraction or expression of concern. The leads scan returned no count, percentage, estimate or confidence-interval leads.

The sealed checks are:

1. One `contingency` check on the three binary Table 1 rows. It covers 9 printed percentages: 6 group-level cells (14/62, 19/39, 15/62, 20/39, 29/62, 22/39) and 3 overall cells (33/101, 35/101, 51/101). Each row's two group counts sum to the printed overall count. All 9 percentages reproduce at one decimal.
2. Seven `table_ratio_and_subgroup` checks in `subgroup_weighted_mean_conservation` mode, one for each continuous Table 1 row: age, education, plasma GFAP, Aβ PET SUVR, tau PET SUVR, TSPO PET SUVR and MMSE. Each check carries the printed mean and SD for the two diagnostic groups (n = 62 and n = 39) and the overall mean and SD (n = 101), as raw, unadjusted values.

Rows run: 10 of the 11 Table 1 rows (3 count rows with 9 printed percentages, and 7 continuous rows with 7 means and 7 SDs). Rows passed: 10 of 10. Checks sealed: 8 (one contingency check for the count rows, seven subgroup checks for the continuous rows). The one row not run is the plasma p-tau217 row, listed as unsealed below.

Every n-weighted mean and pooled SD was computed by hand from the printed values, then bounded over the rounding interval of each printed value (half a unit at the printed decimals). The bounds, taken over all sign combinations of the group means and SDs, are:

- Age: weighted mean 71.825 to 71.925 against printed 71.9; pooled SD 6.442 to 6.548 against printed 6.5.
- Education: weighted mean 15.241 to 15.341 against printed 15.3; pooled SD 3.565 to 3.674 against printed 3.6.
- Plasma GFAP: weighted mean 242.211 to 242.311 against printed 242.3; pooled SD 119.663 to 119.780 against printed 119.8.
- Aβ PET SUVR: weighted mean 1.7376 to 1.7476 against printed 1.74; pooled SD 0.5966 to 0.6101 against printed 0.60.
- Tau PET SUVR: weighted mean 1.1292 to 1.1392 against printed 1.13; pooled SD 0.7011 to 0.7121 against printed 0.71.
- TSPO PET SUVR: weighted mean 1.2982 to 1.3082 against printed 1.31; pooled SD 0.1346 to 0.1464 against printed 0.14.
- MMSE: weighted mean 28.130 to 28.230 against printed 28.2; pooled SD 2.717 to 2.837 against printed 2.8.

All seven rows have a weighted-mean range that overlaps the printed rounding window, and all seven pooled-SD ranges overlap theirs. The TSPO row is the closest to its limit. Its printed overall mean is 1.31, and the weighted mean from the printed group values is 1.3032 at the centre of the rounding bounds, so the printed value is reached only if both group means sit near the top of their rounding intervals. That is possible, so the row passes and is not a finding.

Text and table counts were also checked. The 62 and 39 group sizes match the Table 1 footnote (26 MCI plus 13 AD dementia). The Extended Data Fig. 6 legend gives 50 MA−TSPO and 51 MA+TSPO participants, with 11 and 22 males, which sums to 101 and 33 and matches the Table 1 male count. Its mean ages (71.4 and 72.4) weight to 71.905, which matches the printed overall age of 71.9. The Fig. 2 legend gives 93 = 101 − 5 − 3, and the Extended Data Fig. 9 legend gives 90 = 93 − 3, with 47 + 43 = 90. The Extended Data Fig. 10 legend gives 49 + 13 = 62. The secondary sample counts 116 + 135 = 251 in Extended Data Fig. 6(b). These counts are not percentage checks, so none is a substantive check on its own.

The printed regression estimates were checked against their confidence intervals. For each β with its 95% CI, the interval midpoint matches β within half a unit at the printed decimals. This was checked for 16 printed estimates, across Fig. 1a, Fig. 1f, Fig. 1g, Fig. 2a, Fig. 2b and Extended Data Fig. 6. The standard errors and t statistics are not printed, so these estimates are not substantive checks.

For each printed regression P value, the two-sided P implied by the printed interval was computed over every degrees-of-freedom value from 1 to 299 and the normal limit, and over the rounding bounds of the estimate and interval. Every printed P lies inside that range. For example, the exact P = 2.01 × 10−4 in the Fig. 1a legend lies inside the range 8.07 × 10−5 to 0.025, and the exact P = 2.96 × 10−4 in the Fig. 2a legend lies inside 1.14 × 10−4 to 0.026. Both are consistent with an unstated degrees-of-freedom value, and neither is a finding. At the degrees of freedom implied by the sample size and model terms (94 for Fig. 1a, 87 for Fig. 2a), the CI-implied P values are 1.34 × 10−4 and 1.86 × 10−4. The Methods also state that a false-discovery-rate correction was applied to primary analyses, and the legends do not say which P values are adjusted. Either reading is consistent with the printed values, so no finding is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No printed Table 1 value fails its kernel check. The only value that sits near a boundary is the TSPO PET mean, discussed above. The diagram shows the three stages: the printed values, the eight recomputed checks, and the result. Nothing was inferred from a figure image. Every number above was computed from printed text, the table, or a legend.

A counterfactual for the TSPO row would require both group means at the top of their rounding intervals (1.285 for cognitively unimpaired and 1.345 for impaired), which gives a weighted mean of 1.3082. The printed 1.31 needs at least 1.305. The rows therefore reproduce at the limit of rounding, not outside it.

## Falsification Checks & Alternative Explanations

The rows most open to an alternative explanation were tested against the alternatives the paper does not rule out.

The plasma p-tau217 row (footnote b) is assessed in a subset of 93 people, not 101. The subgroup counts inside that subset are not printed, so a weighted-mean check cannot be run. The overall mean of 0.09 (SD 0.08) is consistent with group means of 0.06 and 0.14 over any split that gives a cognitively unimpaired share between about 56% and 69%. That range is not a test of the printed value, so this row is unsealed.

The sex interaction and the TSPO and sTREM2 interactions were tested by CI midpoint and CI-implied P value, as above. None fails. The sTREM2 sex interaction in MA+TSPO individuals (β = −0.019, 95% CI −0.030 to −0.007, P = 0.002) gives a CI-implied P between 5.1 × 10−4 and 0.033 across degrees-of-freedom values, which includes the printed P.

Extended Data Fig. 1 and Supplementary Table 2 were not available, so the flowcharts for the primary and secondary samples could not be checked against the printed exclusions. The Methods report two GFAP outliers excluded from the primary sample, and three further participants excluded for p-tau217 outliers. The arithmetic of 101, 93 and 90 holds.

The exact P value of 5.00 × 10−4 in the Fig. 1e legend is not reproduced by the stated method. The Methods state 1,000 null maps from the variogram-matching model. A count-based P from 1,000 maps can only take multiples of 0.001 (or of 1/1001 with a +1 correction), so 5.00 × 10−4 cannot come from that count. The legend's P is reported as printed, and it is unsealed because the procedure for an exact P from this null is not described. The text reports P < 0.001 and r = 0.253, and those are consistent with the legend.

## Limitations & Scope of Verdict

The verdict covers Table 1 percentages and means, the count arithmetic of the sample sizes, and the internal consistency of the regression estimates with their printed intervals. It does not cover the regression models themselves: standard errors, t statistics and degrees of freedom are not printed, so those estimates were not recomputed from model output. The structural equation models (RMSEA, SRMR, CFI and variance explained) are not checked, because their model-implied correlations are not printed.

Supplementary Tables 1 to 12 and the Extended Data figures were not retrieved as images, so the sex-stratified, cohort-stratified and region-wise results were not checked beyond their legend text. The p-tau217 row is unsealed for the reason given above. The Fig. 1e exact P is unsealed. The reported statistics are those printed in the cached full text; no external dataset was used.

The verdict is REPRODUCED_CLEAN: eight substantive checks reproduce the printed Table 1 percentages and means within rounding, and the unsealed items above are listed with their reasons.
