# Audit Report: Single-cell transcriptional signature of sexual commitment in Plasmodium falciparum

- Work ID: `appl-pmc6143928`
- Track: `parasitology-single-cell`
- PMCID: `PMC6143928`

## Target Work & Canonical Source Anchors

This audit examines a study of single-cell digital gene expression in Plasmodium falciparum blood-stage parasites, which profiles individual cells during the induction of sexual commitment. The canonical source is the PubMed Central full-text JATS record, PMC6143928, retrieved as XML from the NCBI efetch endpoint. The study uses the Pf2004/164tdTom reporter line. Cells were sorted into 384-well plates at three time points after lysophosphatidylcholine depletion, with 336 induced and 48 non-induced cells per time point. After quality filtering, 881 cells remained, and 3,110 genes were retained from 5,686 non-ribosomal genes. The article prints two tables and four figure panels. No trial registry entry is cited, and no supplementary file was retrieved for this audit.

## Audited Claims & Verbatim Quotes

The audit covered the cell and gene filtering arithmetic in the Methods and Results, the commitment-signature enrichment percentage, the Table 1 UMI values quoted in the text, and the overlap statistics in Table 2. Each sealed check is anchored to a verbatim passage from the article's full text, located through the verified quote tool rather than typed from the raw XML.

The Results state that the commitment signature was significantly enriched in 36 percent of all cells, given as 205 of 560 cells. The Methods state that wells were retained as 191 of 384 at 36 to 40 hours, 326 of 384 at 40 to 44 hours and 364 of 384 at 44 to 48 hours, and the Results describe 881 cells meeting the quality criteria. The Methods state that 2,576 genes were removed from 5,686 non-ribosomal genes, leaving 3,110.

## Deterministic Forensic Verification

Two checks were sealed. The enrichment percentage fails. The count 205 divided by 560 is 36.61 percent (derived), which rounds to 37 at whole-percent precision, while the text prints 36. The kernel returned CONTINGENCY_MARGIN_IMPOSSIBILITY for this check.

One flow check passes. The retained well counts 191, 326 and 364 sum to 881 (derived), matching the cell count the Results describe. The gene arithmetic also closes by hand: 2,576 removed and 3,110 retained genes sum to the 5,686 non-ribosomal genes in the Methods (derived). The sealing kernel has no flow unit for genes, so that arithmetic is recorded as untested rather than sealed.

Table 2 was recomputed by hand, although the kernel has no overlap check and these values were not sealed. Using the printed background of 5,800 transcripts, the expected overlaps are 1.29, 0.60, 5.78 and 0.028, and the fold values 6.96, 4.97, 2.42 and 71.73 follow from the printed observed counts. The one-tailed hypergeometric p values are 2.67e-06 for the Poran and bulk pair, 0.0216 for the Poran and single-cell pair, and 0.00175 for the single-cell and bulk pair. These match the printed values to the displayed precision.

Several values were not recomputable from the text and are recorded as untested in the inventory. These include the Fisher test for AP2-G binding sites, the t statistic for rhoptry expression, the R-squared for the bulk comparison, and the percentage of gene-level reads in the top genes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the signature denominator and the percentage relate. The 205 committed cells are one part of 560 cells analysed. The printed 36 percent is reproduced by any count from 199 to 204 cells out of 560 (derived), because those counts give 35.5 to 36.5 percent. The stated count of 205 sits just above that range.

The sensitivity of the headline result to this discrepancy is low. The enrichment percentage is descriptive, and the article's inference about the signature rests on the cluster analysis and the validation experiments, not on the whole-percent figure. A shift of one percentage point changes no reported comparison.

A second sensitivity concern is the denominator. The Methods retain 690 wells across 40 to 48 hours (326 plus 364), while the signature is reported over 560 cells from the same window. The article gives no step that explains this difference. If the 560 reflects an additional filter, the reported 36 percent would describe a different population from the one described in the Methods.

## Falsification Checks & Alternative Explanations

An alternative explanation for the 36 percent figure is a rounding convention that truncates rather than rounds. Truncation would give 36 from 36.6 percent, so this explanation cannot be excluded from the text alone. The article does not state a convention, and the other printed percentages in the paper do not show a consistent truncation pattern that could be tested here.

A second explanation is that the 205 count is a typographical error and the intended count is 199 to 204. The article does not allow this to be settled, since the percentage and the count are both printed.

The flow check was designed to fail if the well arithmetic did not close, and it closed exactly. The overlap recomputation would have failed if the expected overlaps or fold values did not match the printed observed counts, and they matched to the printed precision.

A further alternative is that the 560 denominator reflects a QC step described only in the supplement. The supplementary files were not retrieved, so this alternative remains open.

## Limitations & Scope of Verdict

The verdict covers only the printed text, the two tables and the Methods in the cached full-text record. The supplementary files were not retrieved, so no figure in them was compared. The abstract prints no numerical result. Raw sequencing data were not available, so the gene-level and cell-level statistics could not be recomputed. The t statistic, the Fisher test for AP2-G binding sites and the R-squared value require underlying data that the article does not print in full.

The single sealed discrepancy is a percentage that rounds differently from the printed figure. It does not affect any inference in the article. Whether it reflects a rounding convention, a typographical error or a different denominator cannot be determined from the article alone.
