# Forensic audit: An atlas of epithelial cell states and plasticity in lung adenocarcinoma

Status: FINDING_CONFIRMED (UNDECLARED_SUBSET_DEPENDENCE). In Figure 2h of Han et al. (Nature, 2024), both correlation scatterplots print Pearson correlation coefficients computed across only 606 tumor-derived KRT8+ alveolar intermediate cells (KACs) rather than the declared Spearman rank correlation across 1,440 KACs. Re-executing the authors' Figure2.r script and deposited RDS tables drops all 834 normal-lung KACs (57.9% of the KAC population) and substitutes linear Pearson correlation, shifting the printed KAC-versus-KRAS coefficient downward from Spearman rho = 0.5193 to R = 0.45.

## Target work & canonical source anchors

We audited Han, Sinjab, Kadara, Wang, Chen et al., "An atlas of epithelial cell states and plasticity in lung adenocarcinoma," published online in Nature on February 28, 2024 (received May 10, 2022; accepted January 24, 2024), DOI 10.1038/s41586-024-07113-9, PMCID PMC10954546, OpenAlex W4392231446, under CC BY 4.0. Canonical JATS XML, the March 18, 2024 Author Correction (DOI 10.1038/s41586-024-07277-4, PMCID PMC10990920), high-resolution figure images, Nature Reporting Summary (MOESM2), Peer Review File (MOESM3), Supplementary Tables 1-12 (MOESM4), and Source Data workbooks (MOESM5-MOESM10) were fetched from NCBI E-utilities and PMC Open Access S3.

Analysis scripts and processed R data objects were fetched from the authors' public GitHub repository guangchunhan/LUAD_Code at commit 45cdc8ab57fb84c6638388387afd4cf29d3872f2 via immutable Git tree and blob SHA-1 objects (Figure2.r blob bd64654b00a2da9d074a940c8b7764edcbb3ee1b and Input_Data RDS files).

## Audited claims & verbatim quotes

In the caption to Figure 2h (PMC10954546 JATS XML), the authors state: "h , Expression (top) and correlation (bottom) analyses of KAC, KRAS and alveolar signatures. n = 1,440 (KACs), 8,593 (other AICs), 146,776 (AT2) and 25,561 (AT1). R , Spearman's correlation coefficient. P values were calculated using Spearman's correlation test." Figure 2h prints R = 0.45 (P < 2.2 x 10^-16) for KAC versus KRAS signature scores and R = -0.77 (P < 2.2 x 10^-16) for KAC versus alveolar signature scores.

Three companion primary records commit the paper to Spearman rank correlation and zero exclusions. The Statistical analyses section states that Spearman's correlation coefficient assessed associations between continuous variables such as gene signature scores. MOESM3 (pages 27, 65, and 66) tells reviewers that P-values in this panel used Spearman correlation test and that R denotes Spearman correlation coefficients. MOESM2 (page 6) states under Data exclusions: "No data were excluded from this study."

![Mechanism comparing declared Spearman n=1440 protocol against executed Pearson n=606 tumor-only code](diagrams/mechanism.svg)

## Deterministic forensic verification

Sandboxed re-execution and code inspection of repro.py against SHA-256-verified copies of Figure2.r, Fig2k_scatterData.rds, and Fig2k_VlnPlotData-v1.rds establish two unstated departures from the published methods in lines 203-231 of Figure2.r. First, lines 212 and 230 pass method = "pearson" to ggpubr::stat_cor() alongside geom_smooth(method = lm, se = FALSE) instead of calling Spearman rank correlation. Second, Fig2k_scatterData.rds contains 5,934 rows that are 100% Field.x == "tumor" cells (606 KACs, 1,068 other AICs, 370 AT1, and 3,890 AT2). All 834 normal-lung KACs (103 adjacent, 298 intermediate, and 433 distant) present in Fig2k_VlnPlotData-v1.rds (182,370 cells total, summing across 1,440 KACs, 8,593 other AICs, 146,776 AT2, and 25,561 AT1) are absent from Fig2k_scatterData.rds, and Fig2k_VlnPlotData-v1.rds omits the ownKRAS column altogether.

On the n = 606 tumor KACs plotted by Figure2.r, Pearson correlation reproduces the printed Figure 2h labels to two decimal places: r = 0.454921 (rounds to 0.45, P = 2.75 x 10^-32) for krt8_tp100 versus ownKRAS, and r = -0.774528 (rounds to -0.77, P = 3.01 x 10^-122) for krt8_tp100 versus AT2_altlas. Running the declared Spearman estimator on those same 606 tumor KACs shifts the KAC-versus-KRAS coefficient from R = 0.45 to rho = 0.519283 (P = 3.80 x 10^-43, shift +0.0644; alveolar Spearman rho = -0.776488, P = 3.00 x 10^-123). Both exact Pearson P-values fall below R's 2.2e-16 reporting floor, matching the printed threshold labels.

Four independent verification checks on non-scatter results in the same paper passed without defect. Re-execution of Fig2g_KACFrac_data.rds (n = 16, 15, 16, and 16 donor samples across tissue regions) reproduces the Figure 2d Kruskal-Wallis statistic H = 19.282449 (P = 2.3899 x 10^-4 vs 2.4e-4 published). Two-sided Fisher's exact contingency testing on Figure 2e (606 tumor and 834 non-tumor KACs vs 1,068 tumor and 7,525 non-tumor other AICs) yields P = 3.164 x 10^-140 (< 2.2e-16). OOXML checks on MOESM4 and MOESM8 passed without tamper anomalies, and MOESM8 reproduced Extended Data Figure 9f (TCGA Mann-Whitney P = 1.210 x 10^-8 for n = 52 vs 52; matched premalignancy exact Wilcoxon P = 4.272 x 10^-4 and 1.526 x 10^-3 for n = 15).

## Counterfactual mechanism & sensitivity analysis

Testing alternative subset and column definitions isolates the exact mechanism behind the published Figure 2h coefficients. Computing correlations across all 5,934 tumor alveolar rows in Fig2k_scatterData.rds yields Pearson r = 0.472673 and Spearman rho = 0.386639 for KAC versus KRAS, and Pearson r = -0.652383 and Spearman rho = -0.473409 for KAC versus alveolar signature, ruling out the pooled tumor cohort as the plotted sample. Substituting the alternative 50-gene KAC signature column (krt8_tp50) yields Spearman rho = 0.535555 against ownKRAS on tumor KACs. Extended Data Figure 6g separately reports 311 KM-LUAD and 295 KW-LUAD tumor KACs (sum 606) against 719 + 721 = 1,440 total KACs in Extended Data Figure 6f.

## Falsification checks & alternative explanations

We tested two innocent explanations: an undisclosed tumor-only exclusion rule in supplemental materials or a subsequent correction notice. Neither holds against the primary record. MOESM2 page 6 records zero exclusions, no tumor-only restriction appears in Figure 2h's caption or Methods, and Author Correction 10.1038/s41586-024-07277-4 (PMC10990920) modified only the color palette of the top-right panel in Figure 4a. Additional controls matched expectations without issue: donor-level CytoTRACE means across 14 cases in MOESM4 Table 4 (fig1f_g_violnPlot-v1.rds), MOESM5 inferCNV tests, editorial turnaround (624 days), MOESM1 uncropped western blots, and full-text prompt-residue scans. Minor formatting defects in MOESM4 (Excel date serial numbers in Tables 7 and 8 and 32 duplicated annotation rows in Table 10) do not affect Figure 2h or any statistical conclusion.

## Limitations & scope of verdict

The GitHub deposit guangchunhan/LUAD_Code releases processed RDS inputs rather than donor-level FASTQ/BAM sequencing reads (held under controlled access at EGA EGAS00001005021). Because ownKRAS signature scores for the 834 normal-lung KACs are absent from both Fig2k_VlnPlotData-v1.rds and Fig2k_scatterData.rds, no external auditor can compute the all-KAC Spearman correlation coefficient across all 1,440 cells from public files alone. Among the 606 tumor KACs, both Spearman rank correlation and Pearson correlation remain positive for KRAS activation and negative for alveolar lineage score. The published Figure 2h panel nonetheless misstates both the statistical estimator (Pearson reported as Spearman) and the analyzed sample count (606 tumor KACs reported as 1,440 KACs).

## License & AI-assistance disclosure

This audit report is released under CC0-1.0, and accompanying reproduction scripts and verification code are released under Apache-2.0. Initial verification screening, RDS XDR extraction, XML quote anchoring, and draft structuring were assisted by the model identifier antigravity-hourly under deterministic local and CI kernel checks.
