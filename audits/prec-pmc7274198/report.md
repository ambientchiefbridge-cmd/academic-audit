# Audit Report: Atheroprotective roles of smooth muscle cell phenotypic modulation and the TCF21 disease gene as revealed by single-cell analysis.

- Work ID: `prec-pmc7274198`
- Track: `preclinical-bio`
- DOI: `10.1038/s41591-019-0512-5`
- PMCID: `PMC7274198`
- Journal: Nature Medicine (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc7274198` (`jats_xml`): cached full text at `.desk/cache/prec-pmc7274198/PMC7274198_fullText.xml`, parsed for the Results, the Statistical Methods, and the figure legends.
- Figure images: `.desk/cache/prec-pmc7274198/figures/` (author-manuscript JPEGs, files f0001 to f0010).

The target is a single-cell RNA-sequencing study of atherosclerotic lesions in mice and human coronary arteries, with lineage tracing of smooth muscle cells, knockout of Tcf21 in smooth muscle cells, and correlation analyses of TCF21 expression with CAD-associated SNPs. The paper contains no data tables. Its quantitative claims appear in the Results text, the figure legends, and the Statistical Methods. The paper reports a Pearson correlation with p-values for two SNP analyses, chi-square and t-test p-values for mouse comparisons, and Mann-Whitney p-values for cell-line qPCR. One supplement file is listed by the precheck and was not examined.

## Audited Claims & Verbatim Quotes

The Statistical Methods state: "Pearson correlation coefficient r and p -value of significance were calculated using cor.test in R."

The Results report the haplotype analysis as "haplotypes accumulating greater numbers of risk alleles were associated with progressively lower TCF21 expression (p = 0.114, R = -0.41, Fig. 6b)" and the STARNET analysis as "each risk allele was also correlated with lower TCF21 expression from that allele (Fig. 6c, p = 0.013, R = -0.41)."

The sample sizes are stated as: "For HCASMCs, n=52 cell lines with 16 distinct haplotypes were analyzed. For STARNET data, n=36 SNPs were analyzed."

The Results also report a chi-square comparison: "48% in WT vs 16% in KO, chi-square p = 2.2e-16" (Fig. 3c).

## Deterministic Forensic Verification

Two checks were run, both with the `nhst` kernel in the `r` mode. Both returned REPRODUCED_CLEAN.

1. Fig. 6c (STARNET, n = 36 SNPs, df = 34). Printed R = -0.41 and p = 0.013. The derived two-sided p-value at R = -0.41 is 0.0130. Across the rounding range of R (-0.415 to -0.405) it runs from 0.0118 to 0.0143, which contains the printed 0.013.
2. Fig. 6b (haplotypes, n = 16, df = 14). Printed R = -0.41 and p = 0.114. The derived two-sided p-value at R = -0.41 is 0.1147, and across the rounding range it runs from 0.1100 to 0.1197, which contains the printed 0.114. The text's n = 52 cell lines would give p = 0.0025 at the same R, so the printed p corresponds to the 16 haplotypes, which the Methods say were averaged before analysis.

Values in this section are printed (R, p, n, df stated by the Results text) or derived (t, p-values, bounds). No value was read from a figure image; the figures were viewed only to classify the precheck leads described below.

Other claims were recorded and not counted. The chi-square p-value of 2.2e-16 for the Fig. 3c proportions cannot be recomputed, because the cell counts behind 48 percent and 16 percent are not printed. The value 2.2e-16 is the double-precision machine epsilon that R reports as a display floor, so it is a bound rather than a computed result. The mouse comparisons (Student's t-tests with p-values of 0.01, 0.003, 0.001, 0.008, 0.01, and 0.34) and the qPCR Mann-Whitney comparison (n = 6 per group) do not print test statistics, so they cannot be recomputed from the text. The Extended Data and figure-panel sample sizes (for example WT = 16, KO = 17 in Fig. 3d) are internally consistent with the stated cohort of 17 WT and 22 KO mice, but the per-panel p-values cannot be checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the two correlations on one scale. Both report R = -0.41 at different sample sizes, which produce the different p-values. The p-value depends on the sample size through the t-statistic: for R = -0.41, n = 36 gives t = -2.62 and n = 16 gives t = -1.68. The printed p-values are reproduced by these two sample sizes and not by the other sample size the text reports (n = 52 gives p = 0.0025). Under the rounding range of R, the n = 16 p-value spans 0.1100 to 0.1197 and the n = 36 p-value spans 0.0118 to 0.0143.

The precheck screen reported 13 within-figure subpanel matches, across figure files f0002, f0004, f0005, and f0010. Under the same rounding and kernel settings, the matches have structural similarity values between 0.73 and 0.92 and RANSAC inlier counts between 35 and 156. The flagged regions were viewed. In each case the two regions are t-SNE scatter layouts with the same cell coordinates, recolored by a different gene or score (for example CNN1 and FN1 in f0004, or the joint clustering and highlighted cluster panels in f0010). The shared coordinates produce the high similarity values. No flagged pair was a microscopy image. The matches were therefore not counted as duplication, and the subpanel_duplication check was not run.

## Falsification Checks & Alternative Explanations

The required falsification field for REPRODUCED_CLEAN in the `nhst` check is the methods quote, which is the Statistical Methods sentence stating that Pearson r and p-values were computed by cor.test. The alternative explanation for a mismatch would be a different test, such as a mixed model or a rank correlation. The Methods also state that linear mixed models were used to compute the smooth local regression, and the Pearson r and p-value are stated as the outputs of cor.test. The recomputed p-values match the printed values under the Pearson interpretation, so this reading is supported by the arithmetic, but the mixed-model step itself was not recomputed.

For the haplotype analysis, the alternative is an analysis at the cell-line level with n = 52. That alternative does not reproduce the printed p-value. The Results text also states that haplotypes were averaged, which supports n = 16. For the SNP analysis, the alternative n is not stated, and n = 36 is the only sample size the text reports for that analysis. The figure-based duplication screen had alternative explanations (shared embedding layouts, color-scale reuse) that were checked by viewing the figures, as described above.

## Limitations & Scope of Verdict

The verdict covers two correlation p-values stated in the Results text and the Statistical Methods of this paper. The overall verdict is REPRODUCED_CLEAN with two verified checks. The mouse and qPCR comparisons, the chi-square comparison in Fig. 3c, and the mixed-model smoothing step were not recomputed, because their statistics and cell counts are not printed in the cached text. The supplementary file listed by the precheck was not examined. The figure images were used only to classify the precheck duplication leads and no numeric value was read from them. The verdict is a statement about the arithmetic of the printed values and does not assess the biology or the experimental design. No conclusion is drawn about the authors' intent.
