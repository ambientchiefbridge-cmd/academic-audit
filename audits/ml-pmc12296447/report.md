# Audit Report: A single-cell transposable element atlas of human cell identity

- Work ID: `ml-pmc12296447`
- Track: `ml-compbio`
- DOI: `10.1016/j.crmeth.2025.101086`
- PMCID: `PMC12296447`
- Journal: Cell Reports Methods (2025)

## Target Work & Canonical Source Anchors

The audited article introduces Stellarscope, a method that assigns multimapped reads from droplet-based single-cell RNA sequencing to specific transposable element loci, and applies it to human peripheral blood mononuclear cells (PBMCs). The canonical source is the JATS full-text XML for PMC12296447, recorded in the source snapshot. The article's only table is a key resources table listing datasets, software and identifiers. It contains no counts, percentages or statistics. Supplementary files were not downloaded. The article has no registered trial and no ClinicalTrials.gov record.

## Audited Claims & Verbatim Quotes

Two numerical statements about the highly variable feature (HVF) sets and one about differential expression are audited. The Results text states: "The complete set of HVFs (all-HVFs, including CG, HERV, and L1; 12,244 features) yields a projection that distinguishes major PBMC lineages and cell types". It also states that the canonical-gene HVFs (CG-HVFs), with 11,446 features, "make up most of the all-HVF set (93%)". The legend of Figure 3A, which shows the all-HVF projection, states: "UMAP constructed using all highly variable features (HVFs), including CG, HERV, and L1" and "UMAP based on top 40 principal components for 11,750 HVFs." The 12,244 figure in the text and the 11,750 figure in the legend describe the same projection under the same label. That pair is the first discrepancy reported below.

The second concerns HERV subfamilies. The Results text states: "We identified 18 subfamilies with significant differences in one or more cell subtypes", with a threshold of adjusted p below 0.05 and average log2 fold change above 0.25, and cites Figures 4C and 4D. The Figure 4C legend describes a "Heatmap showing relative expression in each cell for 20 HERV subfamily features with significant differential expression", and the Figure 4D legend also gives 20.

## Deterministic Forensic Verification

Printed values are taken from the cached full-text XML of the tables and text. Derived values (percentages, confidence intervals and rounding bounds) were computed from those printed counts. No value was read off a figure image.

Three checks were sealed. Check chk-1 tests the 93% CG-HVF share against the printed denominator of 12,244: 11,446 divided by 12,244 is 93.5%, which rounds to 93% at zero decimals, so the check reproduces. Check chk-2 compares the all-HVF feature count in the text (12,244) with the Figure 3A legend (11,750) as a matched claim. The gap is 494 features, which is 4.0% of 12,244 and well outside the one-feature tolerance for integer counts. The check is recorded as a claim-consistency mismatch of tier 2, table arithmetic, with no effect on the headline result. Check chk-3 compares the number of HERV subfamilies with significant differential expression, 18 in the text and 20 in the Figure 4C and 4D legends, and is recorded in the same way. The verdict is FINDING_CONFIRMED on the basis of chk-2 and chk-3.

Rows and values run: three sealed rows (the 93% share, the 12,244 versus 11,750 feature count, and the 18 versus 20 subfamily count). Further values were checked by hand. The three component counts close exactly: 11,446 + 120 + 678 = 12,244, where 120 is the HERV-HVF count and 678 is the L1-HVF count printed in the Results text and the Figure 3 text. This sum was not sealed as a partition, because the paper introduces its list with "including", which does not establish that the three sets are the whole of the all-HVF set. The sum is nonetheless exact, so no gap exists within the text's own counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the Figure 3A legend's 11,750 were the all-HVF count, the CG share would be 11,446 divided by 11,750, or 97.4%, and the printed 93% would not reproduce. Under the printed text, the 93% share and the component sum both reproduce on 12,244. The 494-feature gap would close if the legend's count were the number of features entering principal-component analysis after a filter. The paper states no such filter, and the legend says the map uses all highly variable features, so that explanation is not supported by the text.

For chk-3, a figure that showed only some of the significant subfamilies would hold fewer than 18, not 20. The Methods give one significance threshold for Figures 4 to 7, the same as the threshold in the Results sentence.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for chk-2 is a filter applied before principal-component analysis, which would give a legend count smaller than the all-HVF count. The legend describes the map as constructed using all highly variable features and the text calls it the complete set, so both statements name the full set. The Methods describe principal component analysis on the highly variable features and name no filter in between. The legend count is also not a sum of any of the printed component counts (11,446, 120 and 678). The mismatch is therefore sealed. For chk-3, the alternative of a looser threshold in the figure is not supported, because the Methods apply one threshold to Figures 4, 5, 6 and 7.

The following values were examined and not sealed, with the reason for each:

- Significant HERV loci: 28 in the text and 27 features in the Figure 5A and 5B legends. The legend does not say that every significant locus is shown, so 27 shown of 28 found is possible.
- HERV subfamilies: 33 with residual variance above 1 in the text and 35 features in the Figure 4B legend. The legend does not say its features are those above that cut-off.
- HERV markers found only in the 3′ data: the text gives 21, and says two of the three 5′ markers were also significant in the 3′ data. Together these make 23, against the 28 loci given earlier for the 3′ data. The shared count is printed only in words and the paper does not say whether the 21 were restricted further, so this is reported here and not sealed.
- Stellarscope UMI shares within the expected bounds (89.1% within, 0.1% above, 10.8% below). These three shares sum to 100.0%, which is consistent, but the number of cells in that analysis is not printed, so no count can be tested.
- scTE (30.2% within bounds, 49.7% above) and soloTE (97.4% above): the cell count is not printed, and the remaining shares are not printed, so no partition can be formed.
- The Discussion's 1.5% underestimated and 98.0% within bounds after the 20% overlap recalculation. These two shares do not conflict with each other, but no count is printed.
- The Stellarscope total of 283,004 UMIs against bounds of 254,964 to 355,895. The total lies inside the printed bounds. The Methods describe the bounds as counts taken from the alignment file, which was not retrieved, so the bounds themselves were not recomputed.
- "About 10%" of cells below the lower bound in the Discussion against 10.8% in the Results. The Discussion uses approximate wording, so the comparison is not a deterministic test.
- The Kruskal-Wallis result (p below 2.2e-16) and the p value of 0.41 for HERV feature counts. The test statistics and degrees of freedom are not printed, so no kernel check can be run.
- The approximately 20,000 PBMCs in the 5′ dataset. The count is approximate and no exact n is printed.
- Median and mean feature and UMI counts per cell, and the bulk and pseudobulk HERV and L1 loads. These values have no printed denominators that could be recomputed.

## Limitations & Scope of Verdict

This verdict covers the printed feature counts and the shares that can be tested against them. It does not assess the method, the statistical models, the atlas, the cell-type annotations or the biological interpretation. The only table is a resources table and was checked for content only. Supplementary figures and files were not downloaded. Three checks were sealed, and the verdict rests on chk-2 and chk-3; chk-1 reproduces and does not by itself establish a clean verdict. The authors may be able to resolve both discrepancies by correcting the text or the legends. The scope of this audit does not extend to that correction.
