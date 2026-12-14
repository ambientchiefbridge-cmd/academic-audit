# Audit Report: Microglia-mediated T cell infiltration drives neurodegeneration in tauopathy

- Work ID: `alzh-pmc10258627`
- Track: `alzheimers-neuro`
- DOI: `10.1038/s41586-023-05788-0`
- PMCID: `PMC10258627`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc10258627` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10258627&retmode=xml` (SHA-256: `cc9f84d974d3960749c8959e20c96ee2889dad6165d56f93febb82e2740bc509`)

The work is a 2023 Nature article (published 2023-03-08) on single-cell immune sequencing of CD45-positive cells from the brain parenchyma and meninges of mice in several genotypes. The canonical source is the PMC author manuscript identified above. This audit uses four cell-composition tables from that source: the table headed "Extended Data Table 3" (brain parenchyma, Fig. 1f, table id T3), the table headed "CD45 Total immune cell number per cluster in meninges" (Fig. 1h, id T4), the table headed "T cell number per cluster in brain parenchyma and meninges" (Fig. 3b, id T5), and the table headed "Microglia number per cluster in brain parenchyma" (Fig. 4a, id T8). Two further tables (Fig. 3d and Fig. 3g CD4 and CD8 T-cell counts, ids T6 and T7) print counts without a percentage column and were used only for the count-sum observations in the falsification section.

## Audited Claims & Verbatim Quotes

The text states that unsupervised clustering identified 12 robust cell types of CD45 Total cells in the parenchyma of E4, A/PE4 and TE4 mice, and the figure legend for the meninges describes 12 cell types. The text also states that T cells were categorized into 15 subgroups, and that CD8 T cells were assigned to 10 cell types. The table titles are quoted from the source: "CD45 Total immune cell number per cluster in meninges" and "T cell number per cluster in brain parenchyma and meninges". The text further describes naive CD8 T cells (subgroup 11), Folr4 CD4 T cells (subgroup 4) and regulatory T cells (subgroup 13) as highly enriched in meninges, and effector CD8 T cells (subgroups 3, 8 and 10) as preferentially enriched in the parenchyma. It also states that T cells were not obviously increased in A/PE4 mice compared with TE4 mice. These statements were compared with the printed percentages and counts in the tables above.

The cluster counts match the stated numbers of clusters: table T3 has rows 0 to 11 (12 clusters) for each sample, table T4 has rows 0 to 11 (12 clusters), table T5 has rows 0 to 14 (15 subgroups), and table T8 has three rows. For the enrichment statements, the printed percentages are consistent with the direction described. Subgroup 11 is printed at 1.4 percent of parenchyma T cells and 9.2 percent of meningeal T cells. Subgroup 4 is printed at 5.9 and 14.4 percent, and subgroup 13 at 1.5 and 5.7 percent. For the parenchyma-enriched subgroups, subgroup 3 is printed at 8.8 and 6.0 percent, subgroup 8 at 5.3 and 0.3 percent, and subgroup 10 at 4.4 and 3.1 percent. The gap for subgroup 10 is small. For the T-cell comparison, the printed parenchyma T-cell percentages are 2.2 and 4.3 for E4, 2.7 for A/PE4, and 8.7 and 11.1 for TE4. These are printed values. The tables report no test statistics for these comparisons, so no significance claim is assessed here.

## Deterministic Forensic Verification

Four checks were run with the repository's contingency kernel (`verify_contingency`). Each check tests whether the column sums of the printed cluster counts equal the printed totals, and whether each printed percentage reproduces from its count and denominator at the printed precision. Check chk-1 uses table T3: 12 clusters by 5 samples (E4 Rep1, E4 Rep2, A/PE4 Rep1, TE4 Rep1, TE4 Rep2), with 60 printed percentages. Check chk-2 uses table T4: 12 clusters by 5 samples, with 60 printed percentages. Check chk-3 uses table T5: 15 subgroups by 2 regions (parenchyma and meninges), with 30 printed percentages. Check chk-4 uses table T8: 3 clusters by 5 samples, with 15 printed percentages. All four checks returned REPRODUCED_CLEAN with no anomalies.

The printed values, the derived values, and the figure-read values are kept separate. The cluster counts, totals and percentages are printed values read from the source tables. The exact percentages (count divided by denominator, multiplied by 100) are derived values computed in Python. The rounding bound for one-decimal values is plus or minus 0.05 points. The largest absolute gap between an exact derived percentage and its printed value was 0.0483 points in chk-1, 0.0469 points in chk-2, 0.0461 points in chk-3 and 0.0470 points in chk-4. All 165 printed percentages fall inside the 0.05 bound. The column sums of cluster counts equal the printed total in every sample and region, with no residual. The printed percentage columns sum to between 99.9 and 100.2, which is what rounding of 12, 15 or 3 values produces.

Cross-table consistency was also checked as a descriptive reconciliation, not as a counted check. The totals and the microglia and T-cell counts in Extended Data Table 1 (sample information for the CD45 Total samples) match the corresponding rows of T3 and of the meninges table for all five samples. The meninges microglia row in T4 (950, 1358, 593, 80, 653) matches the Table 1 values for the same samples.

Derived values used in the text comparison were computed from the counts. The meningeal share of subgroup 11 is 464 of 5040, or 9.21 percent (printed 9.2). The parenchymal share is 255 of 18565, or 1.37 percent (printed 1.4). The ratio of these shares is 6.70, with a bound of 6.68 to 6.72 if each count is allowed a plus or minus 0.5 integer range. The parenchymal T-cell share for A/PE4 is 263 of 9869, or 2.665 percent (bounds 2.660 to 2.670; printed 2.7). For TE4 Rep1 it is 745 of 8570, or 8.693 percent (printed 8.7), and for TE4 Rep2 it is 700 of 6305, or 11.102 percent (printed 11.1).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the tables is a simple ratio. Each printed percentage equals a cluster count divided by the printed total for that sample or region, multiplied by 100 and rounded to one decimal. The diagram in this bundle shows that path. No counterfactual value is needed to reproduce a printed percentage, because each printed value matches its recomputed value at the printed precision.

For sensitivity, the repository kernel flags a row only when the derived value and the printed value differ by more than twice the half-unit of the printed precision. For one-decimal percentages that threshold is 0.10 points. The largest observed difference across the 165 checked percentages is 0.0483 points, so no printed percentage in the four checked tables crosses that threshold. This statement describes the computed gaps. It does not assert that any value would have been flagged in a different analysis.

The tables print no test statistics or p-values, so no sensitivity analysis on significance decisions was possible. The denominator used for each percentage is the printed total column for the same sample. Because the printed total column reproduces every printed percentage in these tables, the printed totals are the denominators the source used, and no alternative denominator is needed to account for the values. The only other microglia total in the tables is the Table 8 total, discussed below; its within-table composition also reproduces exactly.

## Falsification Checks & Alternative Explanations

Each check carries the methods sentence that describes how the single-cell libraries were prepared and loaded, which is the method under which the cluster counts were produced: "After counting and analyzing single cell integrity, 8,000-16,000 individual single cells per sample were loaded onto a 10X Genomics Chromium platform." The sentence does not define the percentage calculation itself, so the reproduction of percentages rests on the printed totals, not on a stated formula.

The first alternative explanation considered is that the percentages use a different denominator, such as a gated subset of CD45 cells, that happens to coincide with the printed totals. The recomputation shows that the printed totals reproduce every printed percentage at one decimal, so this alternative is not needed to account for the values in these tables. A second alternative is that the cluster counts are subsets of a larger pool. The column sums equal the printed totals exactly, so every cell belonging to the printed total is assigned to a listed cluster.

Discrepancies seen but not counted, as the audit rules require, are listed here:

1. The table headed "CD4 + T cell number per cluster in brain parenchyma" (Fig. 3d, id T6) has two rows both labelled "0 Egr1 + Rep1", with counts 319 and 229. The printed total of 2319 equals the sum of all twelve rows including both rows. The label on one of the two rows is therefore probably incorrect, but the count-sum is consistent. No percentage column is printed, so this is not counted.
2. Table T7 (Fig. 3g, CD8 T cells) prints a total of 9447 for each replicate label. The sum of all twenty rows across both replicates equals 9447, which is consistent with a pooled denominator. The sum for Rep1 alone is 5177 and for Rep2 alone is 4270. No per-replicate denominator is printed, and no percentage is printed, so this is descriptive only.
3. Table T8 (Fig. 4a, microglia) prints totals of 16951, 2901, 7502, 6210 and 3341 for the same genotype and replicate labels that Table 1 and T3 give as microglia counts of 20547, 4107, 9216, 7210 and 4915. The ratios range from 0.68 to 0.86 (derived). The Fig. 4a analysis may use a different microglia set, but no rule for the difference is printed in the tables. This is not counted. The within-table composition of T8 reproduces exactly.
4. A figure-level similarity lead was returned by the subpanel routine for the figure file nihms-1898299-f0007.jpg. It has two pairs of regions in the 1350 by 1800 pixel image, each pair about 880 pixels apart vertically: the parenchyma feature plots for Xcr1 and Fn1 (panel c, second row) and the meninges feature plots for Gata3 and Mpo (panel e, second row). The routine's similarity scores are high. Visual review at this resolution shows that all four panels use the same UMAP coordinate layout in grey, so most of the pixel match is expected from the shared layout. The red expression overlays fall in similar regions of the embedding, but no identical overlay was established at this resolution, and the figure legend does not state whether the panels are meant to match. The lead is unresolved and is recorded here, not counted.

No whole-row duplication was found in the four checked tables or in the count tables T6 and T7, and no repeated value tuple was found across rows of T3, T4, T5 or T8 (the only repeated label, in T6, carries different counts).

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the internal consistency of four printed cell-composition tables. It means that the cluster counts sum to the printed totals and that the printed percentages reproduce from those counts at one decimal. It does not assess the biological interpretation, the choice of clustering method, the animal design, or the statistical handling of the comparisons, because the tables print no test statistics.

The supplementary files reported by the precheck (one supplement file) were not examined. The sequencing data, the raw cell counts and the figure images were not used to test any value beyond the figure-level lead described above. The Extended Data Table 2 patient information (ages, Braak scores, post-mortem intervals) was parsed but not checked, because it has no recomputable statistic. The text's results sections were read for claims about the tables. No text statistic was tested, since the precheck found no printed test statistics in the sections read.

Two discrepancies in the table labels and one denominator difference are recorded above and not counted. Their resolution would require the authors' data or clarification in the source. The audit is limited to the source files cached at the canonical anchor listed above.
