# Audit Report: Distributed neural representation of saliency controlled value and category during anticipation of rewards and punishments

- Work ID: `appl-pmc5714958`
- Track: `applied-econ` (as scaffolded)
- DOI: `10.1038/s41467-017-02080-4`
- PMCID: `PMC5714958`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

The target is an fMRI study of value, saliency and category coding during the anticipation of rewards and punishments, by Zhang Z, Fanning J, Ehrlich DB, Chen W, Lee D and Levy I, published open access in Nature Communications in 2017. The canonical source is the PMC JATS full-text XML, recorded in the bundle snapshot with SHA-256 `bf5ef5b7d72b84e7671e48f515d64e08faebaba1856e86a09572eed908eca6da`. The precheck found two tables, seven figures, no clinical trial identifiers and one linked code repository, `zhihao13/Zhang_et_al_17`. The code repository was not opened, and no figure image was read.

The design uses a multi-category cue paradigm with four outcome categories (pleasant faces, electric shocks, monetary gains and monetary losses) at four magnitude levels each. The Methods report 29 volunteers recruited, of whom 11 were excluded, leaving 18 in the fMRI analyses. The principal component analysis of the vmPFC and ventral striatum ROIs is reported with 17 participants, and the reported degrees of freedom of 16 are consistent with that count. The statistical tools in the text are one-sample and paired t-tests, mixed-effects linear regressions on principal component scores, a three-way repeated-measures ANOVA with Greenhouse-Geisser correction, and Mauchly chi-square tests of sphericity.

## Audited Claims & Verbatim Quotes

Each check quotes one printed statistic string taken from the Results or the Methods text, extracted with the verified quote tool. The analysis-level anchors are as follows.

- Whole-brain and ROI value and saliency slopes, with 17 degrees of freedom: "(17) = 3.82, p = 0.0014" for PPC, "(17) = 4.23, p = 0.00056" for the right OFC, "(17) = 2.35, p = 0.031" for the left OFC, and "(17) = 1.39, p = 0.18" for the left OFC saliency term.
- Striatum, anterior insula and rACC contrasts: "(17) = 5.14, p = 0.0001" for the anterior insula saliency term, "(17) = 2.52, p = 0.022" for the vmPFC value term, "(17) = 3.11, p = 0.0064" for the ventral striatum value term, and "(17) = 3.48, p = 0.0029" for the ventral striatum saliency term.
- Principal component regressions, with 16 degrees of freedom: "(16) = 2.44, p = 0.027", "(16) = 2.425, p = 0.028", "(16) = 2.304, p = 0.035", "(16) = 1.805, p = 0.09", "(16) = 1.801, p = 0.09", "(16) = 0.98, p = 0.34", "(16) = 1.07, p = 0.30" and "(16) = −0.138, p = 0.89".
- Three-way repeated-measures ANOVA on pleasantness ratings: "91.877, p < 1e−6" for the valence by magnitude interaction, "(1.415, 24.059) = 0.908, p = 0.38" for the three-way interaction, "(2.219, 37.726) = 1.601, p = 0.21" for the modality by magnitude interaction, and "(1,17) = 28.11, p = 6e−5" for the valence by modality interaction.
- Mauchly sphericity tests: "(5) = 30.563, p = 0.000012", "(5) = 11.122, p = 0.049" and "(5) = 12.546, p = 0.028".

The Methods sentences used as the methods quote are "paired t-tests between conditions, or t-tests against zero" for the ROI tests, "PCA were run on the β coefficients for the 16 cue conditions in various ROIs" for the principal component regressions, "Greenhouse–Geisser correction was applied to the degrees of freedom of F statistics" for the F tests, and "Mauchly’s test of sphericity indicated that the assumption of sphericity had been violated" for the chi-square tests. All four were confirmed with the quote tool.

## Deterministic Forensic Verification

Each of the 24 printed statistics was passed to the `nhst` check with its test family, statistic, degrees of freedom and printed p value. Two-tailed p values were used for t statistics, because the printed p values match the two-tailed reading and not the one-tailed one (see the falsification section). Upper-tail p values were used for F and chi-square statistics. The recomputed values below were calculated with SciPy 1.18.1 and are derived. The printed values are as printed.

| Check | Printed p | Recomputed p (derived) |
|---|---|---|
| t(17) = 3.82 | 0.0014 | 0.001370 |
| t(17) = 4.23 | 0.00056 | 0.000564 |
| t(17) = 2.35 | 0.031 | 0.031110 |
| t(17) = 1.39 | 0.18 | 0.182463 |
| t(17) = 0.58 | 0.57 | 0.569523 |
| t(17) = 5.14 | 0.0001 | 0.000082 |
| t(17) = 2.52 | 0.022 | 0.022026 |
| t(17) = 3.11 | 0.0064 | 0.006367 |
| t(17) = 3.48 | 0.0029 | 0.002866 |
| t(16) = 2.44 | 0.027 | 0.026702 |
| t(16) = 2.425 | 0.028 | 0.027514 |
| t(16) = 2.304 | 0.035 | 0.034969 |
| t(16) = 1.805 | 0.09 | 0.089927 |
| t(16) = 1.801 | 0.09 | 0.090580 |
| t(16) = 0.98 | 0.34 | 0.341673 |
| t(16) = 1.07 | 0.30 | 0.300496 |
| t(16) = −0.138 | 0.89 | 0.891962 |
| F(2.219, 37.726) = 91.877 | < 1e−6 | 8.8e-16 |
| F(1.415, 24.059) = 0.908 | 0.38 | 0.384503 |
| F(2.219, 37.726) = 1.601 | 0.21 | 0.213304 |
| F(1, 17) = 28.11 | 0.00006 | 0.000059 |
| chi-square(5) = 30.563 | 0.000012 | 0.000011 |
| chi-square(5) = 11.122 | 0.049 | 0.049014 |
| chi-square(5) = 12.546 | 0.028 | 0.028026 |

All 24 checks agree with the printed p value at the printed precision. The fractional degrees of freedom of the three-way and modality ANOVAs are the Greenhouse-Geisser corrected values printed in the text, and they were used as printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow used for every check: a printed statistic is converted to a recomputed p value, which is then compared with the printed p at the printed precision. Six printed p values fall outside the naive printed-precision comparison but are compatible with the printed statistic and p value under their joint rounding. Four printed p values are not compatible under joint rounding. All ten are listed below as discrepancies, and none is counted as a finding.

Joint rounding was tested as follows (derived). For each printed t, the statistic was allowed to vary by half of its last printed digit, and the two-tailed p range was computed at the printed degrees of freedom. The printed p was allowed to vary by half of its last printed digit. Two intervals that overlap are compatible.

Discrepancies compatible under joint rounding, not counted: t(17) = 1.26 with printed p = 0.23 (recomputed 0.224692; stat range [0.222937, 0.226458]; printed interval [0.225, 0.235]); t(17) = 1.18 with printed p = 0.26 (recomputed 0.254249; overlap present); t(17) = 2.76 with printed p = 0.014 (recomputed 0.013384; overlap present); t(17) = 1.97 with printed p = 0.066 (recomputed 0.065352; overlap present); t(17) = 1.84 with printed p = 0.084 (recomputed 0.083295; overlap present); and t(16) = 3.40 with printed p = 0.0036 (recomputed 0.003660; overlap present).

Discrepancies not compatible under joint rounding, not counted: t(17) = 2.45 with printed p = 0.037 (recomputed 0.025413; printed interval [0.0365, 0.0375]). The difference is about 1.2 percentage points, but the significance decision is unchanged because both values are below 0.05. t(17) = 4.27 with printed p = 5.8e-4 (recomputed 0.000517); t(17) = 3.66 with printed p = 0.0021 (recomputed 0.001939); and t(17) = 5.01 with printed p = 0.00013 (recomputed 0.000107). In each of these three the difference is under 0.02 percentage points and no decision changes.

Sensitivity: at 17 degrees of freedom, a two-tailed p of 0.0365 to 0.0375 would need a t value between about 2.2565 and 2.2701 (derived). The printed t of 2.45 has a rounding range of [2.445, 2.455], which gives a two-tailed p between 0.025156 and 0.025673 (derived). No rounding of the printed statistic reproduces 0.037, so the difference is not explained by rounding. The paper does not describe a different df, correction or averaging scheme that would produce 0.037, so the mismatch is recorded here and not counted.

## Falsification Checks & Alternative Explanations

Each check carries a methods quote, which is the only field required for a REPRODUCED_CLEAN verdict on this check type. Tailedness was tested directly for the t tests. For t(17) = 1.39 the one-tailed p is 0.091232 (derived), which does not match the printed 0.18, while the two-tailed value 0.182463 matches. For t(17) = 2.35 the one-tailed p is 0.015555 (derived), which does not match the printed 0.031. Two-tailed tests are therefore the reading consistent with the printed values.

The alternatives considered were a different degrees-of-freedom convention, a multiple-comparison correction and a different sample. The df for ROI and regression tests (17 and 16) match the stated sample sizes of 18 and 17. The Methods describe the ROI tests as one-sample and paired t tests and the F tests as Greenhouse-Geisser corrected, so the printed df were used as printed. No correction for multiple comparisons is described in the Methods for the printed statistics, and the uncorrected values reproduce the printed p values at printed precision, so no correction was applied. Exclusions are described in the Methods (eleven of 29 participants), and the reported df reflect the final 18 participants. The raw data and the GitHub repository were not examined, so an exclusion that was not disclosed in the text cannot be ruled out.

## Limitations & Scope of Verdict

The verdict covers the 24 printed inferential statistics in the Results and Methods text that could be recomputed from a reported statistic with its degrees of freedom. It does not cover the z-statistics of the whole-brain representational similarity maps, the Talairach coordinates, the mean beta values or the principal component variance percentages, because none of these is a p-value check. The four figures and the supplementary figures were not read, so no value in this report was read from an image. The GitHub repository and the supplementary materials were not opened.

Values in this report are printed in the text, derived by the recomputations stated above, or derived as rounding bounds from the printed precision. The ten discrepancies listed under the counterfactual heading are recorded and not counted. The audit makes no statement about whether the experimental design supports its interpretation or about the validity of the saliency and value operationalisation.
