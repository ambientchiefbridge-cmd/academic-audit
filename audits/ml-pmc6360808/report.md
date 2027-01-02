# Audit Report: Fast and flexible bacterial genomic epidemiology with PopPUNK.

- Work ID: `ml-pmc6360808`
- Track: `ml-compbio`
- DOI: `10.1101/gr.241455.118`
- PMCID: `PMC6360808`
- Journal: Genome Research

![Audit mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text XML for PMC6360808 (`pmc_pmc6360808`), hashed as recorded in `source_snapshot.json`. The article describes PopPUNK, a software method that clusters bacterial genomes into strains using variable-length k-mer comparisons, and reports comparisons with RhierBAPS, MLST and cgMLST on ten species. It also reports a surveillance test on 4107 Streptococcus pneumoniae genomes and a batch analysis of Escherichia coli isolates. The article has no clinical outcome and no hypothesis test. Its printed quantities are adjusted R-squared and adjusted Rand index values, cluster counts, Silhouette indices, run-time and memory ratios, and reference counts.

Table 1 is the only table. Its cell values are in a page image and not in the XML; they were read from the published table image (304tb01.jpg in the PMC open-access files), and a second reading of that image during review gave the same ten values. Figures 2 to 5 and the supplementary files were not read.

## Audited Claims & Verbatim Quotes

1. Average agreement with RhierBAPS: "the average adjusted Rand index of 0.852 indicated a high level of overlap between the methods" (Results).
2. Scope of the comparison: "For the populations listed in Table 1 the strain definitions resulting from model refinement were evaluated relative to the top level clusters" (Results).
3. Silhouette comparison: "the clustering identified by PopPUNK was typically of similar, or better, quality than that of RhierBAPS" (Results).
4. Cluster counts: "The number of clusters estimated by each method was similar" (Results).
5. Run time: "PopPUNK was between six- and 200-fold faster than Roary" (Results).
6. Surveillance test: "median of 281.5 references (range: 111-477)" and "almost 15-fold reduction" (Results).

The ten adjusted Rand index values that the first claim refers to are printed in Table 1 as follows, in the row order of the table: 0.852, 0.965, 0.999, 0.924, 0.478, 0.775, 0.921, 0.102, 0.766 and 0.914, for S. aureus, E. coli, S. enterica, L. monocytogenes, H. influenzae, N. meningitidis, N. gonorrhoeae, S. pyogenes, S. pneumoniae and M. tuberculosis.

## Deterministic Forensic Verification

One check was sealed. It is a discrepancy.

- `chk-ari-average-0852` (table_ratio_and_subgroup, subgroup_weighted_mean_conservation, ten populations with weight 1 each): the unweighted mean of the ten printed values is 0.7696, which is 0.770 at three decimals. The printed average is 0.852. The gap is 0.082, and the rounding bound on the mean is 0.0005 (the mean lies between 0.7691 and 0.7701). The kernel records a weighted-mean conservation violation.

Rows run: ten Table 1 adjusted Rand index values, entered as the subgroups of one sealed check. Rows passing: none individually; the discrepancy is on their average. Sealed checks in total: one, recorded as a discrepancy.

Checks run by hand, not sealed:

- Silhouette comparison: PopPUNK is higher than RhierBAPS level 1 in 7 of 10 species (S. aureus, S. enterica, L. monocytogenes, H. influenzae, N. meningitidis, S. pyogenes, S. pneumoniae). It is lower in E. coli (0.40 against 0.41), N. gonorrhoeae (0.21 against 0.36) and M. tuberculosis (0.41 against 0.61). The text's statement of similar or better quality is consistent with this.
- Surveillance reduction: 4107 / 281.5 = 14.6, consistent with "almost 15-fold". The four per-run reference counts that give the median are not printed, so the stated range of 111 to 477 cannot be tested.
- Methods equation for k-min: the printed equation gives 12.09 for a genome of 1 Mb and 13.59 for 8 Mb. These match flooring to integers (12 and 13). Under the same equation, a k-min of 12 at 1 Mb gives a random match probability of about 5.6 percent, above the 5 percent bound the text states. The rounding convention is not stated in the main text, so this is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

The average in the first claim was tested under each averaging scheme that could plausibly be meant. Unweighted mean of the ten values: 0.7696. Mean weighted by the species sample sizes (284, 1508, 847, 128, 75, 882, 1102, 675, 616 and 219; total 6336): 0.8107. Median: 0.883. Mean excluding the lowest value (S. pyogenes, 0.102): 0.8438. Mean of the first five rows: 0.8436. Mean excluding the two lowest values: 0.8895. None of these equals 0.852 at three decimals. The printed 0.852 is the value in the first row, S. aureus.

One reading outside the stated population does reach 0.852. The table footnote says L. monocytogenes was compared at the second RhierBAPS level, while the text describes a comparison with the top level. If that species is left out, the median of the other nine values is 0.852; their mean is 0.752. The same median results from leaving out any one of the five species above 0.852. The text refers to the populations listed in Table 1, states no exclusion, and does not say that the average is a median, so this reading is noted as a possible source and not as what the paper reports.

A different source for the ten values would change the result only if the text and the table came from different runs. The text does not say so, and the sketch sizes in the text apply to M. tuberculosis (10^5) and the other species (10^4). The table values are the ones the text describes as the populations of Table 1.

The Silhouette and cluster-count statements depend on the same table. A different reading of the RhierBAPS level (level 1 or level 2) changes some cluster-count ratios. For L. monocytogenes the table footnote states that the second-level clusters are analysed, and this audit uses that convention.

## Falsification Checks & Alternative Explanations

The first claim's discrepancy is not explained by rounding: the half-unit bounds on the ten values give a mean between 0.7691 and 0.7701. It is not explained by a subgroup denominator: the ten populations are those listed in Table 1, and the paper states no exclusion. No footnote changes the ARI column. The table footnote states how the Silhouette index and the adjusted Rand index are calculated, and it does not mention a different average.

The adjusted R-squared values in Table 1 were not recomputed. They need the number of pairs per species, which the paper does not print, so no kernel test applies.

The speed and memory ratios (six- to 200-fold, 15- to 74-fold, 5- to 45-fold, 10- to 100-fold) depend on Supplemental Table S2, which was not retrieved. The abstract's "up to 200-fold" and the Results' "six- and 200-fold" comparisons use different comparators and are not compared with each other as the same quantity.

The Rand index values above 0.9997 and the median above 0.99 for batch consistency come from Figure 5C, whose values are not printed in the text. The figure was not read.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one sealed discrepancy: the average adjusted Rand index stated in the text does not equal the average of the ten values printed in Table 1. The headline impact is recorded as does_not_affect_headline because the abstract does not cite the agreement with RhierBAPS. The lower mean of 0.770 does weaken the sentence that describes a high level of overlap, and the two lowest values (0.102 and 0.478) show that agreement varied by species.

The table values come from an image and are not in the JATS XML, so the sealed check cannot bind them to quoted text. Figures 2 to 5, Table S1 to S8 and the supplementary data were not read. No benchmark or run-time claim was tested.
