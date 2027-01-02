# Audit Report: New insights from uncultivated genomes of the global human gut microbiome.

- Work ID: `ml-pmc6784871`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-019-1058-x`
- PMCID: `PMC6784871`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc6784871` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6784871&retmode=xml` (SHA-256: `9a958c3f4930c7bb0f33ba148902a7fe3cc577853ad88dab4ccb0e1887692a52`)

The paper reports metagenome assembly and binning of 3,810 human gut metagenomes, yielding 60,664 medium-quality metagenome-assembled genomes (MAGs), a species-level clustering of 23,790 operational taxonomic units (OTUs), the IGGsearch profiling tool, a metagenome-wide association screen of ten case-control studies, and a comparison of genome size and predicted functions between cultured and uncultured OTUs. The full-text XML was parsed from the cached JATS source. The one table, Extended Data Table 1, is present in the XML only as a caption, a footnote and an image file; the cell values were read from that image. Supplementary tables were not retrieved, so no count in them was checked.

## Audited Claims & Verbatim Quotes

Two percentages were recomputed from contig counts printed in the Methods and both reproduce. Both are quoted verbatim from the cached source: "removed 5,251,859 contigs (7.13% of total)" and "totalled 73,632,219 contigs (22% of total assembled)". The denominator 333,661,332 is quoted from "333,661,332 contigs longer than 200 bp". The text also states "Overall, we identified 2,283 associations between species and disease (at a false discovery rate of <1%)" and "716, 404 and 326 disease associations" for three comparison tools. These figures are compared with the table in the next section.

## Deterministic Forensic Verification

Kernel checks run: 2 (both `contingency`, both passed, both sealed as REPRODUCED_CLEAN). chk-1 tests 5,251,859 / 73,632,219 = 7.1326%, which rounds to the printed 7.13. chk-2 tests 73,632,219 / 333,661,332 = 22.068%, which rounds to the printed 22. Both denominators are printed in the Methods; the 7.13% check assumes that "of total" refers to the 73,632,219 contigs of the 152,591 MAGs printed in the preceding paragraph, and the Methods text supports that reading.

Hand recomputations, not sealed: 20,821.2 Mb divided by 310.7 x 10^9 bp (310,700 Mb) is 6.7014%, printed as 6.70. 310.7 divided by 453.5 is 68.51%, printed as 69. The reference-genome totals reconcile exactly: 61,713 + 139,389 = 201,102; 127,419 + 18,498 + 7,983 = 153,900; 127,419 + 18,498 = 145,917; 152,279 + 10,036 = 162,315; 271 + 233 = 504.

Table reading. Extended Data Table 1 was read from the image. Per-disease counts are given below as printed. Ref-only and new-only are IGGsearch columns; the remaining three are other tools.

| Disease (citation) | IGGsearch ref-only | IGGsearch new-only | MIDAS | mOTU | MP2 |
|---|---|---|---|---|---|
| Liver cirrhosis (Qin 2014) | 548 | 325 | 367 | 227 | 149 |
| Atherosclerotic CVD (Jie 2017) | 429 | 197 | 222 | 104 | 93 |
| Ankylosing spondylitis (Wen 2017) | 304 | 199 | 98 | 40 | 47 |
| Colorectal cancer (Feng 2015) | 112 | 118 | 14 | 20 | 15 |
| Type II diabetes, Chinese cohort (Qin 2012) | 23 | 9 | 11 | 11 | 19 |
| Rheumatoid arthritis (Zhang 2015) | 11 | 1 | 4 | 1 | 0 |
| Obesity (Le Chatelier 2013) | 1 | 4 | 0 | 0 | 0 |
| NAFLD (Loomba 2017) | 1 | 1 | 0 | 1 | 3 |
| Parkinson's disease (Bedarf 2017) | 0 | 0 | 0 | 0 | 0 |
| Type II diabetes, Swedish cohort (Karlsson 2013) | 0 | 0 | 0 | 0 | 0 |

Column sums from the image: ref-only 1,429; new-only 854; ref-only plus new-only 2,283, matching the text. MIDAS 716, mOTU 404 and MP2 326, also matching the text. These are count-only sums and were not sealed as checks. The table prints no totals row, so the reconciliation rests on the text.

Printed p-values in the table are minimum corrected values and cannot be recomputed without a test statistic or sample size. The text value for the ankylosing spondylitis new-only OTU, adjusted P = 5.3 x 10^-28, matches the table cell 5.3E-28.

Rows run by script: 2 kernel rows, 2 passed, 2 sealed. Hand-recomputed values: 5 (6.70%, 68.51% rounding to 69, 14.5% of 24,345, 96% of 2,058, and 69% of 2,058). Rows not testable: 4 (21.5%, 33.4%, 27.7%, and the "nearly fivefold" ratio).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sealed contingency checks on the contig counts and the reconciliation of the table columns to the text totals. No counterfactual value is needed for a REPRODUCED_CLEAN verdict. Sensitivity to the denominator choice is stated directly: if "of total" in the 7.13% sentence referred to a different contig total, the check would not reproduce, so the check holds only under the stated reading. Rounding bounds: the exact 7.13256 lies inside the interval that prints as 7.13, [7.125, 7.135). The exact 22.068 lies inside the interval that prints as 22 at zero decimals, [21.5, 22.5).

Unsealed, with both values listed:

- "Nearly 40% of the disease associations corresponded to the newly identified OTUs": 854 of 2,283 is 37.4%. Within 5 points of a round ten, so listed unsealed.
- "nearly fivefold fewer ... on average": 2,283 / 482 = 4.74; mean of the per-tool ratios 5.28.
- "eight orders of magnitude more significant than any previously known species": ankylosing spondylitis new-only 5.3E-28 against ref-only 2.9E-20 gives about 7.7 orders.
- 21.5% of 1,492 KEGG orthology groups: the total tested is not printed. Integer totals consistent with the rounding bounds are 6,924 to 6,955.
- 33.4% richness and 27.7% relative abundance: no counts or totals are printed.

## Falsification Checks & Alternative Explanations

Benign alternative denominator for chk-1: if 7.13% were computed on the 333,661,332 contigs assembled in total, the value would be 1.57%, which does not reproduce. The 73,632,219-contig MAG total is the printed denominator that reproduces 7.13%. For chk-2 the printed contig total of the assembly (333,661,332) is the denominator itself, so no alternative was needed.

The text says ten case-control studies and names nine diseases in the Methods; the two type II diabetes cohorts account for the tenth. The table lists ten rows, and four carry an asterisk. The text says six of ten studies were not used for MAG recovery, which matches the six unstarred rows. No discrepancy was found in that matching.

The text states that IGGsearch gave the most predictive model for eight of ten diseases. The bold marks in the table are consistent with eight: liver cirrhosis, atherosclerotic CVD, ankylosing spondylitis, colorectal cancer, type II diabetes (Chinese), rheumatoid arthritis, obesity and NAFLD. Parkinson's disease and the Swedish type II diabetes cohort are not. The text says IGGsearch gave "considerable improvements ... for type 2 diabetes"; for the Chinese cohort (AUC 0.79 against 0.73, 0.67 and 0.74) this holds, but for the Swedish cohort IGGsearch (0.56) tied with mOTU (0.56) for the lowest value, below MIDAS (0.59) and MP2 (0.69). The text does not mention that cohort.

Reference citation checks were not completed: the cached integrity lookup returned an HTTP rate-limit error and 0 references were checked. Crossref lists one review record for the DOI, which is not a retraction or correction.

## Limitations & Scope of Verdict

The verdict covers two contig-count percentages and the listed text-table comparisons. It does not cover the association p-values, the random-forest AUC values, the genome-size and functional analyses, or any supplementary table, none of which were retrieved. The table image is low resolution (708 by 291 pixels), so some cells may be misread; the column sums reconcile with the text totals, which supports the reading. The REPRODUCED_CLEAN verdict rests on two substantive checks, both simple percentage recomputations, and is therefore a thin clean verdict. It does not assess whether the MAG recovery pipeline is correct, and it makes no claim about data quality beyond the printed numbers.
