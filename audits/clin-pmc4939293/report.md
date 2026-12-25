# Audit Report: Distinct Brain and Behavioral Benefits from Cognitive vs. Physical Training: A Randomized Trial in Aging Adults.

- Work ID: `clin-pmc4939293`
- Track: `clinical-trials`
- DOI: `10.3389/fnhum.2016.00338`
- PMCID: `PMC4939293`
- Journal: Frontiers in human neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc4939293` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4939293&retmode=xml` (SHA-256: `b7d428ac1d497b54f7132455f1259f453b7cc7fe1345da7d59bbdba3ffe1e740`)

The article reports a randomised comparison of a 12-week cognitive training programme (CT, n = 18) and a physical training programme (PT, n = 18) in cognitively normal adults aged 56 to 75. The Methods also describe a wait-listed control group (n = 19) that is not analysed in the cached tables. The estimation sample is 36 participants. The outcomes are neurocognitive scores (Table 2), physiological measures (Table 3), a voxel-based cerebral blood flow analysis (Table 4 and Figures 1 to 3), and the Table 1 baseline characteristics. The audit covers the cached JATS XML only. The supplementary Figure S1 and Table S1 were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the F-test p-values for the linear and quadratic interaction contrasts printed in Tables 2 and 3, the sample size of 36 stated in the Methods, and the mean age of those participants (63.5, SD 3.8) against the group ages printed in Table 1. Each table row was extracted with `desk quote` against the cached XML. The age check quotes the Methods sentence with 63.5 and the Table 1 age row with the group sizes. The F-test recomputations are reported here and are not sealed.

## Deterministic Forensic Verification

One check is sealed: the weighted-mean check on the age figure, which returns an arithmetic discrepancy. The 42 F-test contrasts (Table 2, 16 outcomes by 2 contrasts = 32; Table 3, 5 outcomes by 2 contrasts = 10) were recomputed by hand. On an inferred error df, 41 give the printed p-value and one (CVLT total, quadratic) does not. None is sealed, because the paper does not print the degrees of freedom.

Method for the F-tests: the statistic is the printed F, tested with 1 numerator and 34 denominator degrees of freedom. The error df is not printed. The 34 is inferred from the design, 36 participants in two groups, for a single within-subject contrast. The footnote says only that the p-values refer to "specified tests of interaction contrasts", so the test is not named. The reading F(1, 34) reproduces 41 of the 42 printed p-values at their printed decimals, including every row with p below 0.05. The same 41 also reproduce at 33, so the match does not identify the df. Each printed p was compared under the rounding interval of the printed F (half a unit at two decimals).

The row that does not match, CVLT total, quadratic contrast: printed F = 2.13 and p = 0.16. Under an assumed F(1, 34), the rounding interval of F gives p between 0.1532 and 0.1541, which prints as 0.15. An error df of 30 or fewer reproduces the printed 0.16. The printed eta-squared of 0.064 points to an error df near 31 for this row (derived from F/(F + df)), and the same calculation gives about 33 for many rows and 22 to 27 for EtCO2 linear. The error df therefore appears to vary by row, and the paper does not state it. The mismatch cannot be separated from that unstated df.

Sealed discrepancy, mean age: the Methods give a mean age of 63.5 (SD 3.8) for the 36 participants. Table 1 gives PT 64.0 (SD 4.3, n = 18) and CT 61.8 (SD 3.3, n = 18). The n-weighted mean of the two groups is (18 x 64.0 + 18 x 61.8) / 36 = 62.90 (derived). The printed means are to one decimal, so the overall mean lies within 62.85 to 62.95. The printed 63.5 differs by 0.60, and the kernel's allowance is 0.10. A shift to a later time point within the 12 weeks would move the implied mean by at most about 0.25 years, to about 63.15, which still does not reach 63.45. No missing data are disclosed for age, and Table 1 gives 18 cognitive exams per group. The pooled SD from the printed group SDs and means is about 3.94 (derived), and the feasible range under rounding is 3.88 to 4.00. The printed SD of 3.8 is outside the half-unit bound of 0.05, but inside the kernel's padded SD tolerance, so it is recorded here and not sealed. The printed 3.8 equals the simple average of the two group SDs, (4.3 + 3.3) / 2, which is an observation about the figure and not a finding.

Count reconciliations (count-only, not counted as checks): 25 + 21 + 21 = 67 randomised; 7 + 3 + 2 = 12 declined; 18 + 18 + 19 = 55 remaining; 36 = 18 CT + 18 PT. The 18 CT participants split as 13 with and 5 without MRI scan, which matches the Table 1 count of 13 pCASL scans.

Prose claims checked against the tables: the immediate and delayed text-memory p-values of 0.01 and 0.007, the TOSL linear p of 0.01, the Daneman Carpenter quadratic p of 0.006, the VO2 Max p-values of 0.17 and 0.15, and the RPE linear p of 0.02 all match Tables 2 and 3 at the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the headline contrast in Table 2, TOSL linear, F = 7.53 gives p = 0.0096 (derived) under F(1, 34), which rounds to the printed 0.01. The rounding interval of F (7.525 to 7.535) moves p only within 0.00960 to 0.00964 (derived), so the printed 0.01 holds across the whole interval. The memory contrasts that the Discussion relies on (WMS immediate and delayed, linear) give p = 0.0108 and 0.0071 (derived), which round to the printed 0.01 and 0.007.

The sensitivity of the results to the degrees of freedom is small for these contrasts. Changing df2 by one in either direction changes p by about 0.0001 for the rows with large F values (for example F = 7.53 gives 0.00974, 0.00962 and 0.00951 at df2 = 33, 34 and 35, derived), and the printed values hold at df2 of 33 and 34 for all rows except the CVLT quadratic row above.

The Discussion reports that CBF correlations with immediate logical memory in the PT group are r = 0.60, p = 0.008 and r = 0.64, p = 0.004. With n = 18 pCASL participants in PT (Table 1), these give p = 0.0085 and 0.0042 (derived). They reproduce at n = 18, but the correlation sample size is not printed in the text, so they are not sealed.

Printed values are the F statistics, p-values, means, standard deviations, group sizes and the sample size. Derived values are the p-values from F(1, 34), the implied overall means and SDs, and the eta-squared ratios. No values were read off a figure image.

## Falsification Checks & Alternative Explanations

Test identity: the table footnote names no test. The F(1, 34) reading is adopted because it follows from 36 participants in two groups and reproduces 41 of 42 printed p-values. It is an inference. The Methods also say "The results are one-tailed", but the printed p-values match the undivided F tail and not half of it.

Multiplicity: the table marks some rows with a section sign for significance at a 10 percent false discovery rate over the set of simultaneous tests. The family of tests is not printed in full, so the FDR marks were not recomputed. The printed p-values were compared with unadjusted F(1, 34) values, and the FDR marks were not used to clear any row.

Eta-squared: the printed eta-squared values are not reproduced by F/(F + 34) in several rows (for example Daneman Carpenter quadratic 0.204 against 0.21, and CVLT quadratic 0.059 against 0.064). The definition used (partial, generalised, or another) is not stated, so these values are recorded as inconclusive and were not sealed.

Table 1 p-values: the test is not stated. Two-sample t-tests on the printed means and SDs give p = 0.094 for age (printed 0.20), 0.181 for IQ (0.18), 0.837 for MoCA (0.82), 0.072 for TICS-M (0.08) and 0.329 for VO2 Max (0.29), all derived. Gender 5/13 against 8/10 gives p = 0.298 (uncorrected chi-square), 0.488 (Yates) and 0.489 (Fisher), against a printed 0.31; a two-sample t-test on 0/1 codes gives 0.31. No stated test reproduces every printed value, and the paper does not say which was used, so these are inconclusive and not sealed. The text says that no differences were found, which holds under every test listed.

Clustering and randomisation: the age figure is a descriptive quantity from the same 36 participants as Table 1. No covariate-adjusted or weighted means are involved, so the conservation rule applies to the raw means.

## Limitations & Scope of Verdict

The verdict covers the printed mean age only. The F-test contrasts in Tables 2 and 3 were recomputed on an inferred error df and are reported for information. The verdict does not cover the CBF voxel analysis in Table 4 and Figures 1 to 3, the hippocampal ROI analysis, the CVR comparison, the global CBF values given only in prose (linear p = 0.05, quadratic p = 0.09, CT versus PT linear p = 0.025), the eta-squared column, the Table 1 p-values, the Gender test, or the Table 4 cluster statistics. The supplementary Figure S1 and Table S1 were not retrieved, so the reported flow and the MRI-versus-non-MRI comparison were not checked against their source.

The trial registration (NCT00977418, cited in the Methods) was not retrieved, so no registry comparison was made.

The sealed discrepancy does not alter the reported comparisons. The age figure is a descriptive mean. The abstract and conclusions do not rest on it.
