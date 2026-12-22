# Audit Report: Whole-blood transcriptomic response to whole-body hyperthermia in participants with major depressive disorder.

- Work ID: `clin-pmc13089122`
- Track: `clinical-trials`
- DOI: `10.1016/j.bbih.2026.101225`
- PMCID: `PMC13089122`
- Journal: Brain Behavior & Immunity - Health

## Target Work & Canonical Source Anchors

- `pmc_pmc13089122` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13089122&retmode=xml` (SHA-256: `ee7a8b797430f8a00b22dda2d9391ee7492c224fdb7a2ab79f09cd97fc139fca`)
- `ctgov_nct01625546` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01625546` (SHA-256: `52bc9dcd9d2504c68a15395408f5a80ae9ee3993a8b7a8769f2e96ce9291046c`)

The paper is a secondary analysis of a sham-controlled trial of whole-body hyperthermia (WBH) for major depressive disorder. The paper states that "Out of 34 participants enrolled, 16 underwent WBH and 14 underwent sham WBH procedures." This analysis uses whole-blood RNA sequencing 30 minutes after the intervention. The JATS full text gives received 2025-07-16, accepted 2026-03-25 and published 2026-03-27. The source contains four tables and two figures. The supplementary files are linked but are not in the cache, and no value was read from a figure image. The expression data are deposited at GEO accession GSE301868, which was not accessed.

## Audited Claims & Verbatim Quotes

Claim 1, Table 1 sample characteristics (nine participants per arm). The table reports "Women, No. (%) 6 (67) 4 (44) 0.24", "Participants with prior antidepressant use, No. (%) 6 (66.67) 3 (33.33) 0.15" and "White, non-Hispanic, No. (%) 4 (44.44) 4 (44.44) 0.36". The continuous rows report "Age, mean (SD) in years 43.75 (15.33) 37.78 (12.70) 0.39", "Baseline HDRS, mean (SD) 20.63 (4.21) 21.89 (4.08) 0.54", "Length of current episode, mean (SD) in months 5.33 (2.07) 4.86 (2.34) 0.71" and "Past antidepressant exposures, mean (SD) 1.22 (1.20) 0.44 (0.73) 0.12". The footnote names "a Fisher's Exact Test" and "b two-tailed Student's t-test".

Claim 2, sample accounting. The Methods state that "9 participants randomized to WBH and 9 randomized to sham WBH provided blood", that "two samples within the WBH group were identified as outliers and were removed from further analysis", and that "The final results represent the transcriptomic response of participants who underwent the WBH condition (n = 9) compared to sham WBH (n = 9)". The sex strata are "female-only (WBH, n = 6; Sham WBH, n = 4) and male-only (WBH, n = 3; Sham WBH, n = 5)". The HDRS analysis reports "8 WBH and 9 sham participants".

Claim 3, differential expression. The paper reports that "Seventeen genes were identified as differentially expressed with an FDR-adjusted p-value (q-value) < 0.01", and that "Genes encoding heat shock proteins represented 41% of DEGs". The Discussion gives "8 out of 17; 47 %". The GSEA input is "All genes in the data set (N = 28,278)".

Claim 4, IL-6 mRNA. The paper reports "a log2 fold change of 1.05", "a log fold standard error of 0.56", and "an unadjusted p-value of 0.1093" for IL-6 mRNA at 30 minutes.

Claim 5, gene sets. The paper reports 88 biological processes at q < 0.05 (Benjamini-Hochberg), and 17 processes at FWER-adjusted p < 0.05 in Table 4. The Table 4 list contains 17 rows.

## Deterministic Forensic Verification

Method. Three Table 1 percentage rows were run through the kernel `contingency` check. Each row was entered as a two-row count table with the printed denominators of nine per arm, and the printed percentages were recomputed at the printed precision. All three return REPRODUCED_CLEAN and are sealed: women (6 of 9 = 67 percent; 4 of 9 = 44 percent), prior antidepressant use (6 of 9 = 66.67 percent; 3 of 9 = 33.33 percent) and White non-Hispanic (4 of 9 = 44.44 percent in each arm). The printed Fisher p-values were not used as comparators in the sealed checks, because they do not reproduce (see below).

Rows run. The sealed rows are the three percentage reconciliations. The remaining printed statistics were checked by hand, as described in the following paragraphs, and were not sealed.

Table 1 Fisher p-values (derived by me; not sealed). Recomputed two-sided Fisher exact p-values are 0.637 for women (printed 0.24), 0.347 for prior antidepressant use (printed 0.15) and 1.000 for White non-Hispanic (printed 0.36). The printed values equal the hypergeometric probability of the observed table alone: 0.242, 0.145 and 0.363. A Fisher test p-value also adds the probabilities of equally or more extreme tables, so the printed numbers are point probabilities and not test p-values. None changes a significance decision at 0.05 under either value.

Table 1 two-sample t-tests (derived by me from the printed means and SDs; not sealed). With nine per arm, the pooled-variance test gives p = 0.382 for age (printed 0.39), 0.528 for baseline HDRS (printed 0.54), 0.658 for length of current episode (printed 0.71) and 0.115 for past antidepressant exposures (printed 0.12). With eight WBH participants, age gives 0.394 and baseline HDRS gives 0.541, which match the printed values. The WBH means point the same way: 43.75 is 350/8 and 20.63 is 165/8 (20.625), and no whole-number total over nine gives either mean. For episode length, 5.33 and 4.86 fit six and seven participants (32/6 and 34/7), and those sizes give p = 0.711, matching 0.71. The table heading states nine per arm and does not disclose these smaller denominators. No recomputed p-value crosses 0.05.

Table 2 weekly comparisons (derived by me; not sealed). The printed means are described as "adjusted for baseline", so the printed p-values come from an adjusted analysis that the paper does not describe in enough detail to recompute. Using the printed raw means and SDs with nine per arm and an unadjusted pooled t-test, the p-values are 0.024 (week 1; printed 0.020), 0.035 (week 2; printed 0.031), 0.193 (week 4; printed 0.192) and 0.767 (week 6; printed 0.770). The printed Cohen's d values, 1.17, 1.08, 0.64 and 0.14, reproduce from the printed raw means and SDs with an equal-weight pooled SD. None of the four p-values changes a decision at 0.05.

Differential expression q-values (derived by me; not sealed). The Benjamini-Hochberg q-value for each printed DEG row was inverted to give the family size m that reproduces it, using the rank at which each q-value is attained. Ranks 1 to 17 give implied family sizes between 14,974 and 15,079, which means the printed q-values are consistent with a family of about 15,000 tests. Under the printed GSEA gene count of 28,278 instead, the same 17 p-values give q-values of 0.0099 at rank 15, 0.0127 at rank 16 and 0.0133 at rank 17. Only 15 genes would pass q < 0.01, not 17. A benign explanation is DESeq2's independent filtering, which removes low-count genes before the multiple-testing step and would produce a family near 15,000. The paper does not report the filtered family size, so the 17-gene count depends on an assumption that the paper does not state.

IL-6 row (derived by me; not sealed). A Wald-type two-sided p-value from the printed log fold change and standard error is 1.05 / 0.56 = 1.875, p = 0.061. The printed unadjusted p-value is 0.1093. The paper names DESeq2, whose default test for a two-group contrast is the Wald test, so the printed p-value is not explained by the named tool. The paper does not name the test for this row.

Heat-shock gene share (derived from the text; not sealed). The Results give 41 percent of DEGs as heat-shock genes, which is 7 of 17. The Discussion gives 8 of 17, or 47 percent. The gene category is not defined in the paper, so neither count can be checked against Table 3.

Sample accounting (derived from the text; not sealed). The Methods state that nine WBH and nine sham participants provided blood, and that two WBH samples were removed as outliers. Nine minus two is seven, but the analysis reports n = 9 for WBH, and the sex strata (6 + 3 for WBH and 4 + 5 for sham) sum to 18. The HDRS analysis reports 8 WBH and 9 sham participants, and the text states that one WBH participant had no HDRS data. The Results also refer to "18 participants in the WBH RNA-seq study", which the text does not reconcile with the nine WBH samples described in the Methods. The sex-stratified total of 18 matches the main-text analysed N, so the printed totals are internally consistent. The outlier statement does not reconcile with the printed counts, and this is recorded for author clarification.

Gene set results. The text states that 88 biological processes reach q < 0.05, and Table 4 lists 17 processes at FWER-adjusted p < 0.05, which matches the text. The text says the "remaining 14 significantly enriched BPs" appear in Figures S5.1 to S5.14, which is consistent with 17 minus the three panels shown in Figure 2. The NES, ES and SIZE values are not recomputable from the cached source.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for the sealed checks: the printed count and printed percentage, with the denominator taken from the printed nine per arm, and the recomputed percentage compared at the printed precision. The three sealed rows pass at their printed precision, so no counterfactual count is needed for them.

For the Table 1 Fisher p-values, no change to the counts is needed: the printed 0.24, 0.15 and 0.36 follow from the printed counts as single-table probabilities. For the DEG family size, the printed q-values reproduce at a family near 15,000, and the full family of 28,278 would reduce the count from 17 to 15 genes. For the IL-6 row, a printed p of 0.1093 would require a standard error of about 0.66 for the printed fold change, against the printed 0.56.

Every number in this section is either printed in the paper or derived by me from printed values as stated above. No values were read from figure images.

## Falsification Checks & Alternative Explanations

Test variant. The Table 1 footnote names the Fisher exact test for categorical rows and the two-tailed Student t-test for continuous rows, and the recomputed values use those tests. The categorical p-values match only the point probability of the observed table, and the age, HDRS and episode-length p-values match only when missing participants are allowed for. A Welch test changes the past antidepressant exposure p-value only slightly (0.119 against 0.115) and does not change any decision.

Denominator for the DEG q-values. Two families are considered: the full 28,278-gene family, which would give 15 DEGs, and a DESeq2 independent-filter family near 15,000, which reproduces the printed 17. The paper does not disclose the filtered count, so the second is an assumption and not a verified fact.

Test for the IL-6 row. A likelihood-ratio test would give a different p-value from the Wald test, but the paper does not name the test used for this row, so no kernel check is run on it.

Outlier accounting. An undisclosed replacement of the two removed WBH samples would reconcile the printed count of nine, but the paper does not describe any replacement, so this alternative is not supported by the text.

Multiplicity. The paper states a Benjamini-Hochberg correction for the DEGs and a family-wise error correction for the GSEA follow-up. No additional correction is assumed for Table 1 or Table 2.

## Limitations & Scope of Verdict

The verdict covers the three sealed percentage reconciliations and the printed values in the cached JATS full text. It does not cover the RNA-seq count data, the DESeq2 output, the GSEA ranking, the supplementary files, or the GEO deposit (GSE301868), none of which is in the cache. The DEG and GSEA results are not verified by this audit. The REPRODUCED_CLEAN verdict means that the three percentage reconciliations reproduce. These are simple reconciliations on nine participants per arm and carry limited weight. The verdict does not mean that the Table 1 Fisher p-values, the IL-6 p-value, the heat-shock share or the sample accounting reproduce. A reader who relies on the DEG list should check the filtered family size, and a reader who relies on the sample size should check the number of WBH samples analysed against the GEO deposit and the authors' outlier procedure.
