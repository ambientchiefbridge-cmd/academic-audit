# Audit Report: Accurate long-read de novo assembly evaluation with Inspector.

- Work ID: `ml-pmc8590762`
- Track: `ml-compbio`
- DOI: `10.1186/s13059-021-02527-4`
- PMCID: `PMC8590762`
- Journal: Genome biology

## Target Work & Canonical Source Anchors

The target is a 2021 methods article in Genome Biology (DOI 10.1186/s13059-021-02527-4; PMCID PMC8590762). It describes Inspector, a reference-free evaluator for long-read de novo genome assemblies, and benchmarks it against Merqury and QUAST-LG on a simulated human genome and on HG002 assemblies produced by several long-read assemblers.

The canonical source is the JATS XML full text, `pmc_pmc8590762`, retrieved from the NCBI E-utilities efetch endpoint. Its SHA-256 is `a5861d4aca44ab4e86f40f3e9a5258d3e6fc0411718f5476a1608943b691aec9`, as recorded in the source snapshot. The XML contains three tables: Table 1 (error identification accuracy on the simulated assembly), Table 2 (evaluation summary of the HG002 assemblies) and Table 3 (false discovery rate of assembly errors in HG002). It also contains four figures. The supplementary files (Additional file 1 and Additional file 2, including Tables S1 and S2) were not retrieved, and figure images were not read. Every number in this report is either printed in the article text or tables, or derived from printed numbers by the arithmetic described below. None was read off a figure.

## Audited Claims & Verbatim Quotes

The audit covers three groups of statements.

1. Table 1, F1 scores. Each row prints recall, precision and F1 for the haploid and the diploid simulation. One printed row, quoted from the table, reads: "Inspector structural - CLR 96.76 100.0 98.35 95.98 98.48 97.21". All six evaluator rows were audited for both ploidies, giving twelve printed F1 values.
2. Results text on Table 1. The text states that Inspector "correctly identified over 95% of simulated errors" for structural errors, that "the precision was over 98%" in both simulations, that small-scale accuracy was "over 99%" with HiFi data, and that Merqury identified "~ 71%" of errors with a precision of "~ 91.6%". The printed structural recall values are 96.76 and 97.64 (haploid) and 95.98 and 97.61 (diploid). The printed structural precision values are 100.0, 100.0, 98.48 and 98.87. The printed small-scale F1 values for HiFi are 99.32 and 99.26. The printed Merqury recall values are 71.01 and 70.92, and its precision values are 91.66 and 91.63. These statements agree with the printed values. The Merqury precision wording is approximate ("~"), and 91.66 rounds to 91.7 at one decimal, so it is treated as approximate wording and is not counted as a matched value.
3. Table 3 and Table 2 statements. The text gives an average false discovery rate of "2.88% and 1.15%" for small-scale and structural errors, which matches the printed Mean row of Table 3. It also makes ranking statements about the assemblers, which are compared with Table 2 in the verification section.

## Deterministic Forensic Verification

Rows run and sealed: twelve. Each printed F1 in Table 1 was tested with the `classification_metric_algebra` mode, using the printed precision and recall as inputs, the printed F1 as the claimed value, and two decimals. All twelve checks returned REPRODUCED_CLEAN. The recomputed value is the harmonic mean 2 x recall x precision / (recall + precision), which the Methods state as the calculation used. Each check also recomputes the rounding bounds: each printed input can differ by half a unit in its last printed digit (0.005), so the derived F1 is bounded over those input ranges. The printed F1 lies inside those bounds in all twelve rows. Examples: structural CLR haploid derives to 98.3533 (bounds 98.3483 to 98.3583; printed 98.35); structural CLR diploid derives to 97.2139 (printed 97.21); small-scale CLR haploid derives to 92.7530 (printed 92.75); Merqury haploid derives to 80.0243 (bounds 80.0192 to 80.0294; printed 80.03). The largest distance between a printed F1 and its derived point value is 0.0060 points (structural HiFi diploid, derived 98.2360, printed 98.23), and the smallest is 0.0010 points (small-scale CLR diploid).

Table 3 column means were recomputed by hand from the printed values. This is not a kernel mode, so these results are not sealed. Small-scale FDR: eleven printed values sum to 31.62, so the mean is 2.8745, and the printed mean is 2.88. Each value can move by 0.005, which moves the mean by at most 0.005, so the unrounded mean lies between 2.8695 and 2.8795. The printed 2.88 covers 2.875 to 2.885, and the two intervals overlap, so the printed mean is consistent within rounding. Structural FDR: nine numeric values sum to 10.39, mean 1.1544, printed 1.15, consistent. Merqury FDR: eleven values sum to 214.62, mean 19.5109, printed 19.51, consistent. QUAST-LG FDR: eleven values sum to 467.26, mean 42.4782, printed 42.48, consistent. The entries marked as not applicable in the Canu rows were excluded from these means.

Table 2 quality value (QV) could not be recomputed. The Methods define QV = -10 log10 E, where E = N_Err / N_asm and N_Err is the total number of bases affected by the error classes. Table 2 prints numbers of structural errors and small-scale errors per megabase, not base counts, so the printed QV values have no deterministic recomputation from the printed values. The QV values were not sealed. Table 2 ranking statements were compared with the printed columns. The statement that Canu introduced the fewest structural errors in CLR (printed 103, against Flye 192 and wtdbg2 158) and in HiFi (printed 5, against hifiasm 18, wtdbg2 251 and Flye 256) is consistent with the printed values. The statement that Canu introduced the fewest small-scale errors in CLR is not consistent with the printed column, which gives 39.82 per Mbp for Canu and 30.88 per Mbp for Flye. The statement that Flye achieved the best continuity in CLR is mixed: Flye has the larger N50 (12.0 Mbp against 7.2 Mbp for Canu), while Canu has the larger maximum contig length (72.0 Mbp against 66.6 Mbp). The statement that Flye was the most accurate Nanopore assembler is consistent with the printed values: Flye has the lowest structural count (481), the lowest small-scale rate (316.46 per Mbp) and the highest QV (34.30).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the arithmetic of the F1 score. F1 depends only on the printed precision and recall, so the printed F1 is reproduced if those two inputs, within their rounding bounds, give a derived F1 that rounds to the printed value. For each of the twelve checked rows the printed F1 lies inside the interval produced by the rounding bounds of its two inputs.

No alternative input would have changed the verdict for these rows. No row is flagged, so no sensitivity threshold is asserted. The Table 3 means are sensitive only to the rounding of the individual entries, and the sensitivity bounds for those means are stated in the verification section.

## Falsification Checks & Alternative Explanations

The methods quote used for each check is "compared to the ground truth to calculate recall, precision, and F1 score", which states that the F1 score was calculated from recall and precision. Three alternatives were considered. First, the printed F1 may have been computed from unrounded precision and recall. This is the case the rounding bounds cover, and all twelve rows are consistent with it. Second, the printed F1 may be an average over classes or over runs. The Methods do not state such an average, and the printed values match the harmonic mean of the printed precision and recall, so this alternative is not supported. Third, the printed recall and precision may come from different runs than the printed F1. The paper prints no counts, so this cannot be tested from the article and is noted as a limitation.

Items not sealed, with the reason for each: the Table 2 QV values (no printed base counts, so no deterministic recomputation); the Table 2 small-scale ranking claim for CLR (a ranking statement, not a kernel-testable value, and the printed per-Mbp column does not support it); the Table 2 continuity claim for CLR (mixed on the printed max and N50 values); the Merqury "~ 91.6%" precision wording (approximate text against a printed value that rounds to 91.7 at one decimal); and the Table 3 means (no kernel mode, though all four were recomputed by hand and are consistent). The Table 2 total-bases statement ("2.7 to 3.0 giga base pairs") is contradicted by two printed entries, HiFi Canu at 3.37 and HiFi hifiasm at 3.07, and is described as "most assemblies" in the text, so it is reported and not sealed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the twelve F1 identities in Table 1, which were sealed as twelve checks, and the hand recomputation of the four Table 3 column means. It does not validate the software's accuracy in general. The checks show that the printed F1 values follow arithmetically from the printed precision and recall; they do not test whether the simulation's ground truth or the error classification is correct.

Not audited: the simulation design and the simulated error counts (2000 structural errors and about 580,000 small-scale errors), which appear only in the text; the QUAST-LG percentages in the text (18% haploid and 36% diploid), which do not appear in the tables; the supplementary tables and figures, which were not retrieved; the figure images; the Inspector source code; and the HG002 high-confidence callsets used for the false discovery rate. The QV values in Table 2 are reported as unsealed for the reason given above.
