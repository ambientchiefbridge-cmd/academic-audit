# Reconciling the lung cancer tables with the slide measurements

## Target Work & Canonical Source Anchors

Howard et al., Nature Communications (2021), DOI 10.1038/s41467-021-24698-1, PMC8292530. This audit uses the final article, Supplementary Tables 1 and 2, the Source Data ZIP and the six public split annotation files. The snapshot gives hashes, direct links and licensed aggregate extracts. The supplementary PDF supplies both lung cohort headings. Figure 3 source measurements permit an independent check of Figure 4 statistics. Figure 6 addresses the separate question of predictive performance.

## Audited Claims & Verbatim Quotes

The supplementary analysis is “Limited to sites submitting over 20 slides.” The question is whether its statistics describe the indicated cohorts. A second check addresses the paper's central comparison of standard validation with a design that holds entire submitting sites out together. The published percentages refer to outcomes detectable by standard validation. They have a different denominator from the full set of tasks.

## Deterministic Forensic Verification

In Supplementary Table 2, pages 12–13, match 20 rows and five columns by feature and preprocessing choice. The lung adenocarcinoma (LUAD) and squamous cell carcinoma (LUSC) sections have identical values in all 100 positions. Against figure4.csv, every printed LUAD cell disagrees at one decimal place. All 100 LUSC entries agree. One repeated block generates 100 linked discrepancies. These are correlated checks of the same table.

To establish which set the measurements support, group figure3.csv by dataset, normalization and two-character TCGA site code. Compute between-site and within-site mean squares by one-way analysis of variance for each feature. The 355 LUAD and 306 LUSC slides each span eight sites. All 200 recomputed F statistics agree with figure4.csv to one decimal place, with maximum absolute deviation below 0.00004. Baseline red intensity gives 46.41098 for LUAD and 20.14532 for LUSC. The supplementary table prints 20.1 for both.

A separate comparison of figure2_data.csv with figure2_stats.csv recovers 58 of 59 sample totals and Pearson chi-squared statistics at displayed precision. For breast cancer, the 15 rows labeled BRCA1_driver sum to 1,004 and give 10.300 with 14 degrees of freedom, unadjusted p about 0.740. The results file and Supplementary Table 1 list BRCA1 with 931 and 29.561. Those counts cannot produce that summary directly.

![Recalculation for the two lung groups and the separate performance comparison](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Replacing the LUAD block with the source values changes the magnitude of site variation. For example, the baseline red statistic more than doubles, while the value after Macenko normalization falls from 21.2 to 12.9. Both cohorts retain substantial evidence of site differences. Their descriptive table does not enter the arithmetic of the independent validation comparison.

In figure6_1.csv, subtract held-site AUROC from standard AUROC within each baseline task. The 58 differences average 0.068984 and span −0.041712 to 0.290858. Fifty-three are positive. Among the 56 initially significant tasks, 51 decline (91.1%) and 20 lose significant detection (35.7%). The mean decline remains positive in all six other preprocessing conditions. The corrected probability columns agree with their significance indicators throughout 406 rows.

## Falsification Checks & Alternative Explanations

The independent estimates distinguish a duplicated table block from a common underlying distribution. Grayscale channels can share values by design, which cannot account for the full pattern. A table assembly error would fit the observations. The BRCA1 comparison is conditional on the pairing of the only BRCA1-related field in each companion file. A different mutation definition or undocumented filtering could account for the gap. Clarifying that mapping is necessary before drawing an inference about the gene.

## Limitations & Scope of Verdict

For 57 paired annotation columns, no assigned site spans multiple preserved folds, while every standard column has a crossing site. Assignment missingness differs across columns. These files cannot establish identical analytic samples for all 58 tasks. This audit does not reproduce slide acquisition, neural network training or individual prediction tests. The released results support a validation gap. Cohort composition and biological variation could also contribute to that gap.
