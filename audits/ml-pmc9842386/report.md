# Audit Report: The missing link between genetic association and regulatory function.

- Work ID: `ml-pmc9842386`
- Track: `ml-compbio`
- DOI: `10.7554/elife.74970`
- PMCID: `PMC9842386`
- Journal: eLife

## Target Work & Canonical Source Anchors

- `pmc_pmc9842386` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9842386&retmode=xml` (SHA-256 recorded in source_snapshot.json)

The paper is a research article (Connally, Nazeen, Lee, Shi and Sunyaev, 2022). It compares gene-trait pairs, in which protein-coding variants influence a complex trait or its Mendelian form, with expression quantitative trait loci (eQTL), colocalization, transcription-wide association (TWAS) and chromatin-based methods. The body text reports 220 gene-trait pairs, 147 genes near GWAS peaks, and counts of putatively causative genes by method. Table 1 lists genes and citations by phenotype, Table 2 lists the tissues examined for each trait, Table 3 and Table 4 list alternative explanations and their discussion. No table in the cached source prints a numeric statistic. Supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

The body text states the colocalization result for the 147 genes near GWAS signals as: "only 7 genes out of 147 (4.8%) for coloc", "10/147 (6.8%) for JLIM", and "8/147 (5.4%) for eCAVIAR". The union of putatively causative genes near GWAS peaks is given as "18/147 (12.2%) putatively causative genes". The overall count of 220 gene-trait pairs is given as "our analysis included 220 unique gene-trait pairs".

The 220-pair results are quoted as: "18/220 putatively causative genes (8.2%)", "204/220 (93%) of our genes displayed an eQTL", "107/220 (49%) of our genes", "104 putatively causative genes (47%)", "66/220 loci (30%)" and "only 4/220 (1.8%) genes". The fine-mapped subset of 37 genes gives "32/37 (86%) genes identified this way", "25/37 (68%) when restricting", and "5/37 (14%) of our Mendelian subset". The loci with eQTL correspondence are given as "only 5/25 loci (20%)".

The abstract states three method-specific figures: colocalization implicates 8% of genes, transcription-wide association implicates 2%, and a combination of regulatory annotations and distance implicates 4%.

## Deterministic Forensic Verification

Four contingency checks were sealed, each recomputing a block of printed counts and percentages that share a denominator. Counts and percentages were entered as printed, and each complement (denominator minus count) was derived from the printed denominator and bound through a difference operation. Each printed percentage is checked against its count divided by its denominator, rounded to the printed decimals:

- chk-pct-denominator-147: six rows of the 147-gene block (7, 10, 8, 18, 134 and 76 genes). Rows run: 6. Rows passed: 6.
- chk-pct-denominator-220: six rows of the 220-pair block (18, 204, 107, 104, 66 and 4). Rows run: 6. Rows passed: 6.
- chk-pct-denominator-37: three rows of the 37-gene block (32, 25 and 5). Rows run: 3. Rows passed: 3.
- chk-pct-denominator-25: one row (5 of 25). Rows run: 1. Rows passed: 1.

Rows run in total: 16. Rows passed: 16. Rows sealed as discrepancies: 0. Every row was also recomputed by hand at the printed precision, and each reproduces. The leads screen reported no count or percentage lead and no estimate-against-interval lead for this paper.

The sealed checks are substantive recomputations, and they support the REPRODUCED_CLEAN verdict. They do not test the gene-level assignments, which depend on the fine-mapping, colocalization and TWAS pipelines described in the Methods and the cited software.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No percentage in the body text fails at its printed precision, so no counterfactual count is needed. The denominators are the ones each sentence prints: the 147 genes near GWAS signals, the 220 gene-trait pairs, and the 37 and 25 subsets described in the fine-mapped variant paragraph. Nearby denominators were tested. For the 147 block, no value from 144 to 150 other than 147 reproduces all six rows; the closest alternatives, 146 and 148, reproduce three and four rows. For the 220 block, 219 reproduces all six rows at the printed precision, and 217, 218, 221, 222 and 223 reproduce three rows each. The percentages therefore confirm the 147 denominator, but for the 220 block they do not separate 220 from 219, and the 220 denominator rests on the printed sentences.

The abstract's 4% figure for a combined regulatory-annotation and distance method has no count in the body. A count of 9 out of 220 (4.1%) would reproduce it, but no such count is printed, so that count is not asserted as the source of the figure. The figure is listed as inconclusive.

## Falsification Checks & Alternative Explanations

Three alternatives were tested. First, the printed denominator could be a different number that gives the same rounded percentages. For the 147 block no nearby value reproduces all six rows. For the 220 block, 219 gives the same six rounded values, so the 220 denominator is taken from the printed sentences and not inferred from the percentages alone. Second, the rounding direction could matter for values at a half unit. The values 4.8, 6.8, 5.4, 12.2, 8.2, 1.8, 86 and 68 are not at a half-unit boundary, and 67.57 and 13.51 round unambiguously. Third, the complement counts might not be the sample sizes shown. They are derived by subtraction and used only to form the two-cell rows that the contingency kernel requires.

The 2 percent TWAS figure in the abstract was tested against the body text value of 4/220 (1.8%). It reproduces at whole-percent precision. The body text gives 128 gene-trait pairs representing 121 unique genes in the Mendelian selection and 110 genes from the Backman et al. (2021) set, and states that overlaps bring the total to 220. Those counts are not recomputed here, because the overlap set is not printed.

The null model of 11 genes (95% CI 4.5 to 17.0) was not checked. Its method is not stated in the body text, so its interval cannot be recomputed.

## Limitations & Scope of Verdict

The verdict covers the printed percentages and counts in the cached body text and figure captions. Supplementary file 1 and supplementary file 2 were not retrieved, so the per-gene annotations behind the 37-gene and 25-gene blocks were not checked. Table 1 and Table 2 contain no numbers to recompute. Figure-level values, including the enrichment curves in Figure 1 and its supplements, were not read from images. The verdict concerns the internal arithmetic of the printed values. It does not assess the biology, the choice of gene sets, or the validity of the colocalization, TWAS or chromatin methods.
