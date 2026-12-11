# Audit Report: PancanQTL: systematic identification of cis-eQTLs and trans-eQTLs in 33 cancer types.

- Work ID: `appl-pmc5753226`
- Track: `applied-econ` (bundle metadata; the paper is a cancer genomics database article)
- DOI: `10.1093/nar/gkx861`
- PMCID: `PMC5753226`
- Journal: Nucleic acids research

## Target Work & Canonical Source Anchors

The target is a database article describing cis and trans expression quantitative trait loci (eQTL) mapped in 9,196 tumor samples from 33 cancer types in The Cancer Genome Atlas (TCGA). The canonical source is the PMC JATS XML record `pmc_pmc5753226` (`jats_xml`, SHA-256 `22c6fa1cd58c1d73962c076a2ed045894709c89ea5ab6041193e810f62d3833b`), cached locally as the full text from which every quote in this bundle was extracted with `desk.py quote`. The article is a resource description rather than a hypothesis test. Its numeric content that can be recomputed deterministically is concentrated in Table 1, which gives, for each cancer type, the number of samples, genes, genotypes, and the cis and trans pair, egene, and eQTL counts. Table 1 is the only machine-readable numeric table in the article, so it is the single basis for every recomputation in this report.

The article also reports survival-associated eQTL counts (22,212), GWAS-overlap counts (337,131), and median P-value thresholds. These depend on per-SNP results and on the supplementary Table S1, neither of which is in the cached source, so they are outside the scope of this audit. No supplementary file was analyzed, and no figure image was read.

## Audited Claims & Verbatim Quotes

The article makes four claims that were recomputed from Table 1 and two methods statements that fix the definitions used.

The first claim is the cis correlation, quoted as: "The number of cis -eQTLs was significantly correlated with the number of samples (Spearman correlation Rs = 0.93, P- value = 2.97 × 10 -15 )." The second is the matching trans statement: "The number of trans -QTLs is also significantly correlated with the number of samples ( Rs = 0.74, P- value = 6.84 × 10 -7 )." The third is the pair total from the abstract: "we identified 5 606 570 eQTL-gene pairs in the cis -eQTL analysis and 231 210 eQTL-gene pairs in the trans -eQTL analysis." The fourth is the range statement from the results: "The number of trans -eQTLs ranged from five in lymphoid neoplasm diffuse large B-cell lymphoma (DLBC) and uterine carcinosarcoma (UCS) to 20 466 in BRCA."

The methods statement that defines the counted variable is: "eQTL analysis was performed by Matrix eQTL ( 27 ) in linear regression model. SNPs with false discovery rates (FDR) < 0.05 were defined as eQTLs." This sentence matters for the analysis because Table 1 has two count columns under each heading: a "Pairs" column and an "eQTLs" column. The methods define an eQTL as an SNP, so the "eQTLs" column is the SNP count and the "Pairs" column is the eQTL-gene pair count, which is consistent with the abstract's use of "eQTL-gene pairs" for the 5,606,570 and 231,210 totals.

## Deterministic Forensic Verification

Table 1 was parsed from the JATS table-wrap element, giving 33 cancer-type rows with nine numeric columns and no missing cells. Spearman rank correlations were computed with scipy, and two-sided P values use the t approximation with n minus 2 equal to 31 degrees of freedom. This is the same analytical form that the `nhst` kernel applies to a correlation statistic.

Two `nhst` checks were recorded in `proof.json`. Check chk-1 tests the cis statement using the unrounded recomputed Spearman coefficient of 0.932475 for the cis eQTL count column against samples, which gives a P value of 2.969e-15. The printed value is Rs = 0.93 and P = 2.97e-15, so the printed values are consistent with the recomputation under rounding (rounding bounds for Rs are 0.925 to 0.935, and the recomputed value lies inside; rounding bounds for P are 2.965e-15 to 2.975e-15, and the recomputed value lies inside). Check chk-2 tests the trans statement with recomputed Rs = 0.744338 and P = 6.840e-7 (recomputed value 6.83988e-7), against printed Rs = 0.74 and P = 6.84e-7. Both checks return REPRODUCED_CLEAN.

The choice of count column matters. Using the cis "Pairs" column instead gives Rs = 0.9365 and P = 1.18e-15, and the trans "Pairs" column gives Rs = 0.7905 and P = 4.44e-8. Neither matches the printed P values, so the printed correlations are computed on the SNP-level eQTL count, as the methods sentence states.

Printed totals were also reproduced. The sum of the cis "Pairs" column is 5,606,570, which equals the printed cis total. The sum of the trans "Pairs" column is 231,210, which equals the printed trans total. The sum of the sample column is 9,196, which equals the printed sample total. The sum of the cis eQTL (SNP) column is 4,490,716 and the trans eQTL column sums to 125,294; neither sum is printed, so these are derived values only.

Several printed ranges were also checked. The mean number of genes per cancer type is 17,813.7, which the article prints as 17,814. The gene range is 16,758 (UVM) to 18,790 (TGCT), matching the printed range. The sample range is 36 (CHOL) to 1,092 (BRCA). The cis eQTL range is 11 (CHOL) to 659,323 (THCA), matching the printed values. The cis egene range is 2 (CHOL) to 11,859 (BRCA). The trans egene maximum is 6,013 (BRCA) and the trans eQTL maximum is 20,466 (BRCA). The printed trans minimum does not match; see the counterfactual section.

The printed mean of 4,480,214 genotypes per cancer type does not match exactly. The exact mean of the table column is 4,480,214.67 (147,847,084 divided by 33), so the printed value is a truncation, while rounding to the nearest integer gives 4,480,215. The difference is one unit in the last digit and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual that matters for the correlations is the choice of count variable. If the cis correlation were computed on the pair column instead of the SNP column, the coefficient would be 0.9365 rather than 0.9325, and the P value would be 1.18e-15 rather than 2.97e-15. The printed P value therefore identifies the SNP-level column as the one used, and this is the basis for the mapping in the diagram.

Leave-one-out sensitivity was computed for each correlation. For the cis eQTL count, dropping one cancer type changes Rs between 0.9259 (dropping CHOL) and 0.9399 (dropping THYM), and the P value between 1.54e-15 and 3.19e-14. For the trans eQTL count, dropping one cancer type changes Rs between 0.7196 (dropping BRCA) and 0.8285 (dropping CHOL), and the P value between 4.80e-9 and 3.46e-6. The trans statistic is therefore more sensitive to a single cancer type, and the printed value of 0.74 sits near the low end of that range.

A second counterfactual concerns the trans minimum. The text gives five trans eQTL-gene pairs for UCS. Table 1 gives six for UCS, five for DLBC, and five for UVM. If the UCS value were five, the trans pair total would be 231,209 instead of the printed 231,210. The printed total therefore agrees with the table value of six, and the text value of five appears to be a transcription difference. The printed text does not mention UVM in this range statement, so the minimum is shared by DLBC and UVM in the table.

The article's approximate figure of about 81 billion tested SNP-gene pairs was also compared with the table. The mean across cancer types of the product of genotype count and gene count is 79.7 billion, derived from Table 1. The difference is about 1.6 percent. The article does not state the denominator used for the figure, so the difference is recorded and not counted as a discrepancy.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the correlations were computed on the pair column. This was tested directly. The pair-column coefficients (0.9365 cis and 0.7905 trans) and their P values do not match the printed values, while the SNP-column coefficients do, so this explanation is not supported.

The second alternative is a different correlation coefficient, such as Pearson on raw counts. The printed label is Spearman, and the recomputed Spearman values reproduce the printed rounded coefficients and P values to three significant figures. A Pearson coefficient was not computed, and the exact permutation P value for Spearman was not computed; the comparison uses the analytical t approximation, which is the form the printed P values match.

The third alternative is that the text range for the trans minimum is correct and the table is wrong. The table value for UCS (six trans pairs and six trans eQTLs) is consistent with the printed trans total of 231,210 as computed above, and the text value would alter that total by one. The mismatch is a single-count transcription difference and does not affect the verdict, so it is not counted as a finding.

The fourth alternative concerns the sample totals. The sample column matches the printed total of 9,196, and the range statements for samples match. The Methods text read for this audit describes no sample exclusion that would change the count used in the correlations, so no alternative count was tested.

Items that cannot be recomputed from Table 1 were not checked. These include the survival-associated count (22,212), the GWAS-overlap count (337,131), the median P-value thresholds, the HWE and imputation filters, and the Supplementary Table S1 contents.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the two Spearman statements in the results and the two pair totals in the abstract, all recomputed from Table 1. It does not evaluate the validity of the eQTL pipeline, the imputation and quality-control choices, the linear regression covariates, the FDR procedure, the survival analysis, or the GWAS overlap, because none of these can be recomputed from the cached article text.

The `nhst` kernel adds an absolute tolerance of 1e-9 to its P-value comparison. For P values below about 1e-9 this tolerance is larger than the P value itself, so the kernel comparison alone does not discriminate those values. The agreement for the cis P value (2.969e-15 against printed 2.97e-15) is therefore based on the direct recomputation above, not on the kernel tolerance.

The unrounded correlation coefficients in the checks are derived values, not printed values. The printed values are the rounded ones. Each derived value was checked against the rounding bounds given in the deterministic section.

The text-table mismatch for the UCS trans minimum and the approximate 81 billion figure are recorded as discrepancies that were not counted. The bundle's track label of applied-econ does not describe this cancer genomics article; the label is part of the repository metadata and was not changed.
