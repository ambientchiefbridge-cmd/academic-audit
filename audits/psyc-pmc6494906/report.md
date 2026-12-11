# Audit Report: Human brain transcriptome analysis finds region- and subject-specific expression signatures of GABA A R subunits.

- Work ID: `psyc-pmc6494906`
- Track: `psych-behavior`
- DOI: `10.1038/s42003-019-0413-7`
- PMCID: `PMC6494906`
- Journal: Communications biology

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of the article, retrieved from NCBI E-utilities and pinned in `source_snapshot.json` with SHA-256 `ead8da3ee3a72a0b08701c3393d186f58b925251d38954cbbd905c599e8203ef`. The article reports four analyses of GABA-A receptor subunit expression: Allen Institute microarray data across 111 brain substructures from six subjects, the Aging, Dementia and Traumatic Brain Injury (ADTBI) RNA-seq set, and the Allen Institute cell-type RNA-seq set from the medial temporal gyrus. The XML contains two tables (Table 1, regional enrichment; Table 2, pairwise correlation summary) and seven figures. The precheck found 13 supplementary files, but no supplementary data were retrieved into the cache, so Supplementary Data 1 through 4 are outside the audited scope. The figure images were not used as a source for any number in this report.

## Audited Claims & Verbatim Quotes

Four correlation statistics printed in the Results text were selected as the recomputable claims. Each was extracted with `desk.py quote` and is reproduced verbatim from the XML. For the microarray analysis, the Results state: "The strongest positive correlation was between α1 and β2 ( r = 0.76; p = 1.8e-22; n = 111 substructures, Supplementary Data 3 )." The same paragraph states a negative correlation for α3 and δ: "strong negative correlations were observed between α3 and δ ( r = -0.71; p = 2.3e-18)." For the RNA-seq set, the Results state: "correlations between subunits known to be assembled in native receptors (e.g., α1 and β2, r = 0.95; p = 2.2e-75; a comprehensive list of r and p values can be found in Supplementary Data 4" and "β1 and β2 subunits were negatively correlated ( r = -0.97; p = 5.9e-88)". The RNA-seq sample size is printed as "n = 143 samples" in the text.

The Table 1 fold-enrichment values were compared with three numbers printed in the text: the text gives "205-fold" for α6 in PV-V, "31-fold" for θ in the dentate gyrus, "13-fold" for ε in the preoptic region, and "10-fold" for γ1 in the central amygdala. The printed Table 1 values are 204.81, 31.41, 13.48, and 10.47. Each text value equals the table value rounded to the nearest integer. This agreement was observed and is not counted as a verification check.

## Deterministic Forensic Verification

Each correlation was checked with the `nhst` kernel using `test_type` "r" and degrees of freedom N minus 2, with a two-tailed test (N = 111 gives df 109; N = 143 gives df 141). The kernel recomputes the Pearson t statistic, t = |r| sqrt(df / (1 - r^2)), and the two-tailed p-value from the t distribution. The printed t values are derived: 12.209 for alpha1-beta2 (microarray), 10.526 for alpha3-delta (microarray), 36.127 for alpha1-beta2 (RNA-seq), and 47.379 for beta1-beta2 (RNA-seq).

The kernel's own verdict was REPRODUCED_CLEAN for all four checks, but that verdict is not informative for these p-values. The kernel rounds the recomputed p to 8 decimal places, so every value below 5e-9 is returned as 0.0, and its match tolerance includes an absolute 1e-9 term, so any printed p below about 1e-9 passes trivially. The substantive comparison was therefore computed separately. Because the printed r has two decimals, its true value lies in a band of plus or minus 0.005. The printed p has two significant figures, so its true value lies in a band of plus or minus half a unit in the second significant digit. The check passes if these two bands overlap.

| Pair (set, n) | Printed r | Printed p | p at printed r (derived) | p over r band (derived) | Bands overlap | r giving printed p (derived) |
|---|---|---|---|---|---|---|
| alpha1-beta2 (microarray, 111) | 0.76 | 1.8e-22 | 3.99e-22 | 1.47e-22 to 1.06e-21 | yes | 0.7640 |
| alpha3-delta (microarray, 111) | -0.71 | 2.3e-18 | 2.67e-18 | 1.20e-18 to 5.81e-18 | yes | 0.7109 |
| alpha1-beta2 (RNA-seq, 143) | 0.95 | 2.2e-75 | 3.74e-73 | 2.65e-76 to 2.60e-70 | yes | 0.9536 |
| beta1-beta2 (RNA-seq, 143) | -0.97 | 5.9e-88 | 1.72e-88 | 5.37e-94 to 7.60e-84 | yes | 0.9695 |

All four printed p-values fall inside the p-range implied by their printed r band. At the printed r itself, the point values differ from the printed p-values, by a factor of about 2 for alpha1-beta2 (microarray) and by about 170 for alpha1-beta2 (RNA-seq). The printed p-values are therefore reproduced only when r is read within its rounding band, and the reproduction is sensitive to the last printed digit of r. The result is recorded as REPRODUCED_CLEAN on that basis.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for each check is which value of r, within its rounding band, would have produced the printed p-value. For the four correlations these values are 0.7640, 0.7109, 0.9536, and 0.9695. Each lies inside the band printed in the table above. Increasing the magnitude of r by 0.001 from the printed value lowers the recomputed p-value by the following derived factors: 1.22 for alpha1-beta2 in the microarray set (r = 0.76), 1.17 for alpha3-delta in the microarray set (r = -0.71), 4.01 for alpha1-beta2 in the RNA-seq set (r = 0.95), and 10.54 for beta1-beta2 in the RNA-seq set (r = -0.97). The RNA-seq p-values are steeper in r because their t statistics are larger (36.127 and 47.379). The printed p-values are therefore informative only at the resolution of the printed correlation, and this is most pronounced for the RNA-seq pairs. The diagram summarises the chain from printed r and n, through the t statistic, to the recomputed p-value and the rounding bands. No value in the diagram is read from a figure image.

## Falsification Checks & Alternative Explanations

The methods statement "Pearson product-moment was used for all the linear correlations" is quoted in the falsification field for every check, and it matches the test used. The correlations are not re-estimated, so the audit verifies only that the printed p-values agree with the printed r and n under a standard two-tailed test.

The main alternative explanation for a mismatch at the printed r is rounding of r, and the bands above address it. A second alternative is that the stated n is not the n used in the test. The text states n = 111 for the microarray pairs and n = 143 for the RNA-seq pairs, and the checks use those values. A third is that the substructures are not independent observations, since they are nested within larger structures and share spatial neighbours. This would make the printed p-values optimistic. The audit reproduces the printed test and does not evaluate the independence assumption.

Several numerical statements in the text disagree with one another, and none was counted as a finding. The ADTBI RNA-seq analysis is described as "N = 143 samples, 3 brain regions, from 52 subjects" in the Figure 5 legend, as "n = 143 samples from 50 subjects" in the Results, and as "n = 56" subjects in the Introduction. The Introduction also lists four regions for the ADTBI set. The Results give 24 glutamatergic and 45 GABAergic neuronal cell-type clusters, which sum to 69, while the same Results refer to "the 76 different cortical cell types" and "each of the 76 cell clusters". The 76 figure is consistent with the 69 neuronal clusters only if seven non-neuronal clusters are included, and the paper does not state that explicitly. These are reported here as discrepancies in the text and are not counted as defects.

## Limitations & Scope of Verdict

The verdict covers four printed Pearson correlations and their printed p-values, checked for agreement within the rounding of the printed r. It does not cover the regional expression values in Table 1 beyond the four fold-enrichment values quoted in the text, the correlation values in Table 2, the proportional-contribution percentages in Figures 3 and 4, or the Results statements that the 11 highest-expressed subunits contribute about 95 percent of GABA-A receptor mRNA and that alpha1, beta2 and gamma2 contribute up to 48 percent, which the text attributes to Figure 1a. The general mean of 5.4 with standard deviation 3.2 is printed in the Figure 1 legend and was not recomputed. Supplementary Data 1 through 4, which hold the full lists of r and p values, were not available in the cache, so the remaining pairs cited there were not checked. The kernel verdict is weak for very small p-values, as described above, and the substantive result is the rounding-band comparison. The verdict states only that the printed statistics reproduce under the stated test and rounding; it makes no statement about the biological interpretation or the validity of the independence assumption.
