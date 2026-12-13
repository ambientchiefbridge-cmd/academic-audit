# Audit Report: Cell-based polygenic risk scores predict clinical progression and prioritize network-based therapeutic targets in Alzheimer's disease.

- Work ID: `nutr-pmc13640970`
- Track: `nutrition-epi`
- DOI: `10.1002/alz.71895`
- PMCID: `PMC13640970`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

The audited source is the JATS full-text record for PMC13640970, retrieved 2026-12-12 (UTC 23:16) and recorded as `pmc_pmc13640970` (`jats_xml`, SHA-256 `f89d3d5c52cba803c1c2c285e6b43eb5f5706d011a1c71aadd97c7366eaac3bc`). The paper reports a cell-type co-expression network analysis: 48 ROSMAP donors (24 AD, 24 control) supplied the discovery single-nucleus data, 21 donors from a second bank supplied validation, 1,414 ADNI 1-3 participants and 8,481 Framingham Heart Study participants supplied polygenic-score association data, and four hiPSC-derived astrocyte drug conditions were tested. The JATS record lists two printed tables and four figures. Table 1 lists the four preserved networks; Table 2 lists odds ratios with 95% confidence intervals and p-values for ADNI endophenotypes.

Every value in this report is either printed in the JATS tables or text, or derived from printed values by the computation described in each section. No value was read off a figure image. Supplementary tables (S1 to S35) were located in the source manifest but were not retrieved, so no result that depends only on a supplementary table is checked here.

## Audited Claims & Verbatim Quotes

Four statements were selected because each can be recomputed from printed numbers without any unpublished input.

1. Correlation between a donor-level module eigengene and diagnosis for the Oli-M50 network. The text reports r = 0.284 and p = 0.050, with 48 donors. The printed numbers are the r value, the p value, and the donor count from the Methods.
2. ADNI odds ratio for memory score in the Oli-M45 network, MCI stratum: printed as 0.41 (0.25, 0.66), p = 3.01 x 10^-4 in Table 2.
3. ADNI odds ratio for global amyloid in the Ast-M2 network, MCI stratum: printed as 3.72 (2.52, 5.78), p = 4.21 x 10^-10 in Table 2.
4. ADNI odds ratio for global amyloid in the Oli-M45 network, cognitively normal stratum: printed as 1.99 (1.29, 3.19), p = 0.003 in Table 2.

The Table 2 footnote states that the odds ratios come from logistic regression, and the Methods state that endophenotype associations were evaluated by logistic regression. The Methods do not name the confidence-interval method. The correlation claim is tied to the Methods sentence describing the donor-level eigengene correlation across 48 donors.

## Deterministic Forensic Verification

Four checks were run with the repository kernels. Each check is recorded in `proof.json`.

- chk-1 (`nhst`, test type r): stat r = 0.284, df = N - 2 = 46, two-tailed, printed p = 0.050 at three decimals. Recomputed p = 0.05044 (t = 2.0089). The kernel returned REPRODUCED_CLEAN with an absolute difference of 0.00044, inside the half-unit rounding tolerance of 0.0005. Derived: the rounding range on r (plus or minus 0.0005) gives p from 0.05002 to 0.05086.
- chk-2 (`table_ratio_and_subgroup`, log-ratio midpoint): OR 0.41, CI 0.25 to 0.66, decimals 2, printed p 3.01 x 10^-4. The kernel returned REPRODUCED_CLEAN. Derived: asymmetry statistic 0.0376. Wald p from printed values 3.18 x 10^-4; rounding range 1.73 x 10^-4 to 5.55 x 10^-4, which contains the printed value.
- chk-3 (`table_ratio_and_subgroup`): OR 3.72, CI 2.52 to 5.78, printed p 4.21 x 10^-10. The kernel returned REPRODUCED_CLEAN. Derived: asymmetry statistic 0.1209; Wald p 5.53 x 10^-10, rounding range 4.63 x 10^-10 to 6.58 x 10^-10. The printed p is below that range, so this row is counted for its interval symmetry and its decision only.
- chk-4 (`table_ratio_and_subgroup`): OR 1.99, CI 1.29 to 3.19, printed p 0.003. The kernel returned REPRODUCED_CLEAN. Derived: asymmetry statistic 0.0831; Wald p 0.00289, rounding range 0.00263 to 0.00317, which contains the printed 0.003.

Across the four checks, the printed odds ratios lie inside their intervals, the intervals are symmetric on the log scale within the kernel tolerance, and each printed p-value agrees with its interval about the significance decision. The Bonferroni thresholds quoted in the Results were also recomputed as derived values: 0.05 divided by 18 gives 2.78 x 10^-3, matching the stated 2.8 x 10^-3, and 0.05 divided by 4 gives 0.0125, matching the stated 1.25 x 10^-2 for four networks. These are arithmetic checks on stated thresholds and are not counted as verified checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path each row took. A printed odds ratio and its interval were converted to a log-scale midpoint and a Wald standard error, then tested for symmetry and for agreement between the interval and the p-value decision. Rounding bounds of plus or minus 0.005 were applied to each printed value. Every corner of that rounding box gave the same verdict for the four counted rows, and the asymmetry statistic stayed between 0.003 and 0.141 for row chk-2, between 0.108 and 0.134 for chk-3, and between 0.060 and 0.106 for chk-4. A value that would flip any of these verdicts would need an interval far more asymmetric than the printed one.

Several printed p-values differ from their Wald-implied values beyond rounding. These are reported but not counted. For the Ast-M2 network, MCI stratum, global amyloid row (chk-3), the printed p of 4.21 x 10^-10 is below the rounding range of 4.63 x 10^-10 to 6.58 x 10^-10 implied by the printed odds ratio and interval. The same pattern appears in the Oli-M45 MCI global amyloid row, with printed 1.12 x 10^-9 and a rounding range of 1.17 x 10^-9 to 1.63 x 10^-9. For the AD stratum, Wald-implied p values are larger than the printed values: Ast-M2 global amyloid, printed 0.441 against a range of 0.463 to 0.472; Oli-M45 global amyloid, printed 0.699 against 0.714 to 0.723; Oli-M45 memory, printed 0.250 against 0.279 to 0.282; Oli-M45 executive function, printed 0.097 against 0.109 to 0.111. All of these are consistent with a p-value method that differs from the Wald approximation, such as a likelihood-ratio test. The paper does not name the method, so the magnitude differences are not treated as defects.

The table's AD stratum rows for entorhinal cortex thickness print a lower confidence bound of 0 (Ast-M2, OR 0.07, CI 0 to 0.43; Oli-M45, OR 0.03, CI 0 to 0.34). A Wald interval cannot have a zero lower bound, but a rounded value below 0.005 is possible, and the implied p-value is then sensitive to that unprinted bound. These rows are not checked.

The Oli-M45 AD executive function row (OR 4.44, CI 1.01 to 39.15) is the one row where the kernel reports an arithmetic impossibility under its symmetric-interval assumption, with an asymmetry statistic of 0.373 against a kernel threshold of 0.35. The asymmetry is stable across the rounding corners (0.369 to 0.377). Because the paper does not state its interval method, this row is listed as an open question and is excluded from the verified set rather than recorded as a confirmed defect.

## Falsification Checks & Alternative Explanations

Alternative explanation for the Table 2 asymmetry: intervals on the odds-ratio scale can be asymmetric on the log scale when they come from a profile-likelihood or other non-Wald method, which is common when a stratum has few cases. This explanation cannot be tested from the printed values alone. It is the reason the Oli-M45 AD executive function row and the AD-stratum p-value differences are not counted.

Alternative explanation for the correlation check: the one-tailed reading of the r test would give p near 0.025, which does not match the printed 0.050. The two-tailed reading reproduces, so the verified check assumes a two-tailed test.

Discrepancies between Table 1 and the text were observed and are not counted. Table 1 lists the Ast-M2 network with an estimate of -9.00 and FDR p of 4.13 x 10^-18, and the Oli-M50 network with an estimate of 18.13 and FDR p of 1.96 x 10^-71. The footnote describes these as t-statistics from a differential eigengene analysis. The text reports donor-level eigengene correlations with diagnosis for the same networks of r between -0.090 and 0.051 (Ast-M2, Ast-M10, Oli-M45) and r = 0.284 (Oli-M50). If the Table 1 t-values had 46 degrees of freedom, they would imply r of -0.799 and 0.937, far from the text values. The Table 1 analysis is not described with a degrees-of-freedom value, and it may be a different (for example nucleus-level) analysis, so the two sets of numbers cannot be reconciled from the paper as printed.

Text claims that were recomputed and not counted: the text says the Oli-M45 MCI amyloid odds ratio more than doubled that of the CN stratum. From the printed values the ratio is 3.72 divided by 1.99, or 1.87, which is below two. The Ast-M2 comparison (3.72 divided by 1.61, or 2.31) does meet the claim. The text also reports that beta-estradiol reduced target-gene expression by 37.52 percent (APOE33) and 41.32 percent (APOE44) and describes the reduction as more than twofold. Those percentages correspond to fold decreases of 1.60 and 1.70, which are below two. The paper does not state whether the twofold wording refers to a subset of genes or to a different summary, so this is listed as a discrepancy and not counted.

The Ast-M2 and Oli-M45 networks share an ADNI mean and SD of 23.38 (1.99) in Table 1. The text reports a correlation of 0.994 and 55 shared loci out of 58 to 59, which gives a shared fraction of 0.932 to 0.948. The shared mean is consistent with near-identical scores and is not counted as a discrepancy.

Citation integrity checks could not run because the reference lookup returned HTTP 429 (too many requests), so no reference-level retraction check is reported.

## Limitations & Scope of Verdict

The verdict covers four recomputed statistics from printed values: one correlation and three odds ratios in Table 2. It does not cover the Cox hazard ratios (reported without confidence intervals, so their p-values cannot be recomputed), the voxel-based morphometry results, the bulk RNA-seq comparisons, the enrichment and drug-perturbation analyses, or the hiPSC-derived astrocyte qPCR results, because those rely on unpublished data or supplementary tables that were not retrieved.

No raw data were available, so no model was refitted. The verdict is therefore a statement about internal arithmetic consistency of the printed values, not about whether the associations hold in the underlying cohorts. Within that scope, the four checked statistics reproduce within printed rounding. The open questions, which are the interval method for Table 2, the degrees of freedom behind the Table 1 t-statistics, and the twofold wording in the drug-validation text, are reported above and are not resolved by this audit.
