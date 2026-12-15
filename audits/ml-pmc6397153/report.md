# Audit Report: A multi-task convolutional deep neural network for variant calling in single molecule sequencing.

- Work ID: `ml-pmc6397153`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-019-09025-z`
- PMCID: `PMC6397153`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC6397153, fetched from the NCBI efetch endpoint and hashed as recorded in the scaffold anchor (SHA-256 4e9187819a8e2adfd2c28cdab7f1d180cef56d0daa63c2226496a0eea5fcc625). The paper describes Clairvoyante, a multi-task convolutional network that calls variants from single-molecule reads (PacBio, Oxford Nanopore and Illumina). Performance is benchmarked against the GIAB truth set at common variant sites from the 1000 Genomes Project phase 3 catalogue. The JATS record contains four tables and four figures. The editorial metadata give a received date of 2018-04-29, an accepted date of 2019-02-15 and a published date of 2019-03-01. Table 1 reports training time per epoch and holds no quantity that can be recomputed from its own cells.

This audit covers the benchmark tables (Tables 2 to 4), the results paragraphs that quote values from them, and the F1 definition given in the Methods. Nothing was read off a figure image. Every value below is either printed in the source, derived by the arithmetic stated here, or a count of rows in the extracted tables.

## Audited Claims & Verbatim Quotes

The Methods state the metric definitions, including the F1 definition used for every table: "F1-score is the harmonic mean of the precision and recall." Four printed claims were selected for recomputation. The Results text for the Illumina table reads "with 0.25% FPR, 0.41% FNR, 99.75% precision, and 99.67% F1-score." The PacBio paragraph reads "with 2.17% FPR, 6.06% FNR, 97.70% precision, and 95.78% F1-score." The ONT paragraph reads "The best F1-score, 90.53%, is achieved at 1999-epoch, with FPR 2.96%, FNR 14.78%, and precision 96.55%." The comparison with the cited DeepVariant study reads "reported 97.25% precision, 88.51% recall (11.49% FNR), and 92.67% F1-score." Each quoted sentence matches the corresponding printed table row, and each table row was located with the desk quote tool.

## Deterministic Forensic Verification

Four checks of kernel type `stem_metrics_forensics`, mode `classification_metric_algebra`, were run with `is_percent` set to true and `decimals` set to 2. Each check takes the printed precision and recall and compares the printed F1 with the harmonic mean. Recall is printed directly in the DeepVariant text and is derived as 100 minus the printed FNR in the three table rows. The kernel reports REPRODUCED_CLEAN for all four.

The PacBio row for the HG001 model at 1499 epochs (precision 97.70, derived recall 93.94) gives a central F1 of 95.7831 against a printed 95.78. The Illumina row for the HG001 model at 999 epochs (precision 99.75, derived recall 99.59) gives 99.6699 against a printed 99.67. The ONT row at 1999 epochs (precision 96.55, derived recall 85.22) gives 90.5319 against a printed 90.53. The DeepVariant text (precision 97.25, printed recall 88.51) gives 92.6744 against a printed 92.67. Allowing each printed input its half-unit rounding bound of 0.005, each central value sits inside a feasible F1 range that contains the printed value.

A wider sweep applied the same comparison to every printed precision, FNR and F1 triple in the overall, SNP and indel column groups of Tables 2 to 4. The sweep covered 150 triples. Three column groups were excluded because their cells held dashes. For every triple the feasible F1 range overlaps the rounding interval of its printed F1, so the sweep records no discrepancy. The sweep is reported as a summary and is not counted as one of the substantive checks.

Several printed statements were recomputed and reproduce. The PacBio text reports a DeepVariant recall of 90.73 percent if its 91k indels were all correct, which is 3.21 points below the Clairvoyante recall of 93.94. The text reports a 0.09 point F1 difference between 99.61 and 99.52, which is exact. The SNP F1 values of 99.28 and 99.30 quoted for PacBio match Table 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a single chain. Printed precision and printed FNR give derived recall, which with printed precision gives a recomputed F1 that is compared with the printed F1. Rounding can move the recomputed value. For a two-decimal F1 the half-unit is 0.005, so a central-value rule with a threshold of two half-units would flag a row whose central value differs from the printed F1 by more than 0.01 points. Under that rule one row would be flagged. It is the Table 4 SNP group for GATK HaplotypeCaller on HG001, with printed precision 76.73 and printed FNR 98.48. Its central F1 is 2.9809 against a printed 2.97, a difference of about 0.011 points. Because recall here is 1.52 from a two-decimal FNR, a half-unit change in FNR moves F1 by up to about 0.01 points. The feasible F1 range for that row is 2.9713 to 2.9906, which overlaps the rounding interval of the printed 2.97 (2.965 to 2.975). The row is therefore not counted.

For the PacBio row, the printed 95.78 is the central value itself. The 1999-epoch row in the same table also prints 95.78, and its central value is 95.7826. Every printed F1 in the sweep is consistent with its printed inputs within their rounding bounds.

## Falsification Checks & Alternative Explanations

A different averaging scheme could explain a mismatch between printed F1 and printed precision and recall. The paper states the single harmonic mean for every table, and the four checks reproduce it. A different denominator for FPR would not affect F1, which uses only TP, FP and FN, so no alternative denominator is needed to explain the printed F1 values.

Two wording issues are recorded and not counted. The paragraph on Illumina results states that the FNR gap between Clairvoyante and GATK UnifiedGenotyper on HG001 is 0.68 percent (3.11 against 2.43). These are the printed indel FNR values, and the text does not name the column. The same paragraph gives a gap of 3.27 percent (5.80 against 2.52) on HG002. The printed values give 3.28, and 3.27 lies inside the rounding range of 3.27 to 3.29, so it is consistent. The PacBio text names the 1499-epoch model as best. The 1999-epoch row prints the same F1 of 95.78, so the two rows tie at the printed precision, and the text gives no tie-break.

The Table 3 GATK UnifiedGenotyper row for HG001 prints an overall FNR of 99.92 and precision of 8.19 (F1 0.15), and a SNP FNR of 99.91 with precision 8.19 (F1 0.17). These very low recall values reproduce arithmetically. The audit did not evaluate them against the underlying reads.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of the printed benchmark numbers with the F1 definition stated in the Methods. The audit did not rerun the caller, the RTG vcfeval scoring, the truth sets, or the linked GitHub repositories. False-positive rates were not recomputed because the true-negative counts that define FPR are not printed. Confusion-matrix counts were therefore not supplied, and the confusion-matrix step of the kernel was not run. Supplementary Table 1 and the supplementary notes that the text cites are not contained in the canonical source and were not checked. Table 1 holds timing values only. The verdict makes no statement about whether the caller is accurate on data beyond the printed benchmarks.
