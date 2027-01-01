# Audit Report: A hidden menace? Cytomegalovirus infection is associated with reduced cortical gray matter volume in major depressive disorder.

- Work ID: `appl-pmc8140068`
- Track: `applied-econ`
- DOI: `10.1038/s41380-020-00932-y`
- PMCID: `PMC8140068`
- Journal: Molecular psychiatry

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC8140068 (NIH author manuscript of the 2021 article by Zheng and colleagues), retrieved from the NCBI efetch endpoint. Its SHA-256 digest is recorded in the source snapshot (`25a204e92dd12c680af2622dd1c25e8ce6905b5b9671745f017dcab49906fe1b`). The article reports two independent samples. Sample 1 recruited 303 participants (179 with major depressive disorder and 41 healthy controls after exclusion of 83). Sample 2 recruited 462 participants (124 with major depressive disorder and 148 healthy controls after exclusion of 190). The analysed total is 492, out of 765 recruited. The article's main analysis is a regional comparison of 87 gray matter volumes between human cytomegalovirus (HCMV) seropositive and seronegative participants, using inverse probability of treatment weighting (IPTW). The article prints two tables (Table 1, covariate balance after weighting; Table 2, standardized beta coefficients with 95% confidence intervals and uncorrected p values for each region) and three figures. The PMC source lists one supplement, which was not retrieved. Precheck found no retraction, correction or external scrutiny notice in the cached source, and recorded no clinical-trial registration. Publication dates are not populated in the cached metadata, so no turnaround figure is given.

## Audited Claims & Verbatim Quotes

The claims examined are these. Each is stated with the location in which the article prints it.

1. Correlation of HCMV IgG with gray matter volume in the MDD group alone, sample 1 (Results, Correlations): "Sample 1 results were similar in the MDD group alone: left fusiform gyrus (r=-0.22, p uncorrected =0.029); right supramarginal gyrus (r=-0.16, p uncorrected =0.122)." Both values are sealed as checks (see below).
2. Sample sizes and group counts (Results, Study population; Table 1): the printed HCMV+ count for sample 1 MDD is 101, printed as "101 (101.84)" in the weighted-population row, with the weighted total given in parentheses. The printed counts of 78, 101, 26 and 15 in sample 1, and 67, 57, 79 and 69 in sample 2, add to 179, 41, 124 and 148 as stated in the text.
3. Correlations of HCMV IgG with volume in the combined HCMV+ group, sample 1 (Abstract; Results): left fusiform gyrus r = -0.19 with p = 0.049, and right supramarginal gyrus r = -0.19 with p = 0.043. The sample size for these two correlations is not printed. They are discussed under unsealed items.
4. Regional main effects (Abstract; Table 2): the abstract gives standardized beta values of -0.26 and -0.25 (sample 1) and -0.32 and -0.51 (sample 2). Each is the printed value in Table 2 for the same region and sample.
5. Table 1 un-medicated percentage, sample 2, depressed HCMV+ group, printed as "49.1 (69.2)" with weighted n "57 (57.1)". This cell is discussed under unsealed items.

## Deterministic Forensic Verification

Two kernel checks are sealed. Both test the two correlations reported for the MDD group alone, using N = 101 (the printed count of MDD HCMV+ participants). For r = -0.22, the kernel's rounding range for r (-0.215 to -0.225) gives two-tailed p values from 0.0237 to 0.0308, which contains the printed 0.029. For r = -0.16, the range (-0.155 to -0.165) gives p values from 0.0992 to 0.1217, and the printed 0.122 is reproduced only at the upper edge, where r is about -0.1550 (derived). Both checks use the two-tailed convention that the Methods state ("set an uncorrected p<0.05 (two-tailed) as the threshold").

Counts for this bundle, taken from the final seal: kernel checks sealed, 2; correlation tests run on the text values, 4, of which 3 reproduce at the sample size given (the two MDD-only values and the right supramarginal value at N = 116) and 1 does not (left fusiform at N = 116). Table 1 percentage cells run, 16; reproduced at printed precision, 15; not sealed, 1 (listed below). Table 1 standardized mean differences run, 31 continuous rows (the HCMV IgG rows were not run); reproduced within printed rounding, 31 of 31, using the root mean of the two group variances as the pooled SD. The article does not state this formula, so these rows are not sealed. Table 2 rows run, 36; CI midpoint equal to the beta within rounding, 36 of 36; p value consistent with the CI-implied normal reference within rounding, 36 of 36. E-value values run, 4; reproduced, 4. Abstract beta values compared with Table 2, 4; matched, 4.

The Table 2 rows are not counted as substantive. No standard error, t statistic or degrees of freedom is printed for them, so the regression kernel performs only a confidence-interval containment test. The check was done by hand as a consistency test between each beta, its interval and its p value. The E-values (1.82, 2.56, 1.85 and 2.01) were recomputed with the conversion RR = exp(0.91 d), then E = RR + sqrt(RR(RR - 1)), applied to the printed standardized beta values; all four match to two decimals. The EValue package's conversion is not described in the article, so this is recorded as a hand recomputation and not sealed.

Unsealed items, with reasons:

- Table 1, sample 2, depressed HCMV+ group, un-medicated row: printed 49.1 (69.2%) over weighted n 57.1. The printed count over the printed weighted n gives 86.0%. The count that 69.2% of 57.1 implies is 39.5. No printed denominator reproduces 69.2% (49.1 / 124 = 39.6%; 49.1 / 57 = 86.1%). The counts are weighted and non-integer, and the contingency kernel accepts only integer counts, so no kernel mode can test this cell. It is reported as a discrepancy found by hand, not as a sealed finding. The other 15 percentage cells in Table 1 (eight sex cells and seven un-medicated cells) reproduce within rounding.
- Correlations of HCMV IgG in the combined HCMV+ group, sample 1. The sample size is not printed. With N = 116 (the sum of the printed sample 1 HCMV+ counts, 101 and 15), the right supramarginal value p = 0.043 is reproduced, but the left fusiform value p = 0.049 is not; its rounding range is 0.036 to 0.047. With N = 114, or with the weighted total of about 111.5, both values are reproduced. Because the degrees of freedom depend on an unstated sample size, neither value is sealed.
- Table 1 p values for the covariates. The article says only that a two-tailed t-test was used for continuous variables and a chi-square test for categorical ones. It does not say whether weighted or raw counts were used, or whether the test was Student or Welch. Using Welch's test on the printed weighted means, SDs and weighted n, sample 1 depressed age gives p = 0.71, against a printed 0.73. This depends on the unstated method and was not sealed.
- Regional counts in the Results text (67 of 87 regions reduced in sample 1; 73 of 87 reduced and seven significant in sample 2). Table 2 prints only the six sample 1 regions and their sample 2 values, so these counts cannot be checked.

All 36 Table 2 rows were also checked for text-to-table agreement. The text values given in the Results (for example left pars orbitalis -0.38, 95% CI -0.68 to -0.07) agree with the table cells.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the MDD-only correlations, the sample size of 101 is the only input that the bundle derives, and it is taken from a printed count. Changing it changes the result. With N = 99 the left fusiform value would give p = 0.0287 and the right supramarginal value p = 0.1137; with N = 103 they would give p = 0.0256 and p = 0.1064 (all derived). The right supramarginal printed value of 0.122 requires r of about -0.1549 at N = 101. At N = 179 (the full depressed group) the left fusiform value would give p = 0.0031, far from the printed 0.029. The printed values are therefore consistent with N near 101 and not with the full depressed group.

For the combined correlations, the sample size controls whether the printed p values reproduce. At N = 116, the left fusiform p of 0.049 lies outside its rounding range, while at N = 114 it lies inside. The article does not state which sample size was used.

For the un-medicated cell in sample 2, no sample size or denominator the article prints reproduces 69.2%. The implied count for 69.2% of 57.1 is 39.5, against a printed 49.1. Neither a single-digit change nor a change in denominator closes the gap, so the discrepancy is reported as found and not explained away.

All reported rounding limits are derived from the printed decimals of each value. The kernel's rounding range for each correlation is r plus or minus half a unit in the second decimal, and the p value range follows from that. Values described as weighted are read from the printed weighted counts; no figure images were used.

## Falsification Checks & Alternative Explanations

For the two sealed correlations, the alternative explanations considered were a one-tailed test, a different sample size, and a covariate-adjusted model. A one-tailed test would give about half of each two-tailed value and does not reproduce 0.029 or 0.122. The article names no covariate for these correlations, and the result is checked as an unadjusted bivariate correlation, as the article describes it, so no adjustment is assumed. A different sample size is the main alternative: N = 101 reproduces both MDD-only values, while N near 179 (the whole depressed group) would give a much smaller p for the left fusiform value. The article describes the correlations as limited to HCMV+ participants, which supports N = 101.

For the combined correlations, the alternatives are the same: an unstated sample size (N = 114 or the weighted total of about 111.5 reproduces both values), a one-tailed test, and a correction for multiple comparisons. The article reports uncorrected p values for these correlations and names no correction, so no correction is assumed. Because the sample size is not stated, these values are not sealed.

For Table 1, the alternatives considered were rounding, weighting and a different base for the percentages. Fifteen of sixteen percentage cells reproduce within printed rounding, which indicates that the weighted n values are the base used for the rest of the table. The un-medicated cell in sample 2 does not reproduce on any base the article prints, so a change of base does not explain it.

No adjustment for multiple comparisons was assumed in any sealed check. The article states that a false discovery rate correction was applied to the regional analysis, but the correction is applied to Table 2 results that are not sealed here.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two sealed correlation checks, and it should be read with the unsealed items above. The verdict does not cover the regional estimates of the main analysis, which were checked only for internal consistency within their confidence intervals. It does not cover the unadjusted model, the sample 1 and sample 2 regional counts in the Results, or the full set of 87 regions, because those are not printed in the cached source. The supplement was not retrieved. The Table 1 un-medicated cell in sample 2 is a discrepancy found by hand that no automated check can test at this time, and it is reported so that a reader can examine it. The article states that the full analysis code and datasets are available from the corresponding author on request; they were not retrieved and were not used. The E-value and standardized-mean-difference conversions described above are recomputations with stated assumptions, not reproductions of the article's own software output.
