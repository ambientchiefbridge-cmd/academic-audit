# Audit Report: Effect of a whole food plant-based dietary intervention on cancer progression and inflammatory markers.

- Work ID: `clin-pmc12578507`
- Track: `clinical-trials`
- DOI: `10.1093/oncolo/oyaf294`
- PMCID: `PMC12578507`
- Journal: The oncologist

## Target Work & Canonical Source Anchors

The target is a 2025 secondary analysis in The Oncologist of a randomized trial registered as NCT03045289. The canonical sources are the PMC JATS full text (`pmc_pmc12578507`, SHA-256 `1a87ed657279be141d1910ec3b24ce310c80b3173e10b8677faf5fbaf3850a97`) and the ClinicalTrials.gov record (`ctgov_nct03045289`, SHA-256 `6596ba9b094f0a543a68a6b40ea86a67aa3aba76540e5e41e0261f3bd4a1624e`). All three numeric tables and the Results text were taken from the JATS full text. The four figures are images; no value was read from any figure, and the supplementary Tables S1 and S2 were not available in the cache.

The Methods state that 21 participants were randomized to the whole food plant-based (WFPB) arm and 11 to usual diet. The Results state that 32 were randomized, that one control and one intervention participant were lost, and that 31 completed baseline and 30 were evaluable. Table 1 prints a baseline total of 31, with 10 control and 21 intervention participants. The Abstract gives 20 and 10 as the group sizes. These statements reconcile: the Abstract and the post-baseline analyses use the evaluable counts of 20 and 10, and Table 1 uses the baseline counts of 10 and 21. No discrepancy is counted for this reconciliation.

## Audited Claims & Verbatim Quotes

Three kinds of claim were audited. The first is the baseline composition in Table 1. The Results sentence "The characteristics of the 31 subjects who completed baseline assessments are shown in Table 1" sets the denominator for the count-sum checks. The second is the baseline balance between arms for five continuous variables, which the Methods describe as randomized in blocks of 4 ("Randomization was in blocks of 4."). The third is the serum biomarker inference in Tables 2 and 3 and the Abstract. The Abstract states "TNF-α decreased significantly by week 8 (P < .05)". Table 2 prints the intervention-arm week 8 change in TNF-alpha with p = .051, and the Results sentence "IL-8, IL-6, TNF-alpha, and leptin (all P ≤ .05)" repeats the significance claim. The Results also state that 94.7% of intervention participants were adherent, and they give Pearson correlations with printed p values.

## Deterministic Forensic Verification

Two substantive checks were run and are recorded in `proof.json`. The first is a contingency reconciliation of the Table 1 marital-status block, testing printed counts against the arm totals of 10 and 21, the overall n of 31, and the printed percentages at one decimal. The second is a Carlisle-Stouffer baseline balance test (`baseline_carlisle`) on five continuous rows (age, BMI, age at first diagnosis, years since first diagnosis, years since metastatic diagnosis), using the printed means, SDs, and arm sizes of 10 and 21. The kernel returned REPRODUCED_CLEAN for both checks. The ethnicity block was reconciled arithmetically but is not counted, because the intervention 'No answer' count of 1 is printed only as the percentage 4.8% with a footnote marker, so the count is derived from the percentage.

Scope of the Table 1 pass. Six categorical blocks were examined: race, ethnicity, marital status, employment status, hormone receptor status, and location of metastases. I recomputed all 46 printed count and percentage pairs across these blocks, and each reproduces at the printed precision. Race and employment sum exactly to 10 and 21, but the paper does not state that these categories are mutually exclusive, and race and employment status can be multi-select, so they were not counted as conservation checks. Marital status is a single-choice item and was counted. Hormone receptor status and metastatic location are not partitions and were not used for conservation. The five continuous rows were covered by the balance test. GRIM was not run on the means in Table 1 because at one decimal with n of 10 or 21 those checks are not substantive.

Serum biomarkers. Table 2 prints 7 biomarkers and Table 3 prints 11, each with a within-arm p and a between-group p. No standard deviation, standard error, or test statistic is printed for any of them, so no p-value could be recomputed and none was counted. Rows that sit near or beyond the significance boundary are listed in the discrepancies below.

Correlations. The Results give Pearson R and P pairs for CA15-3, TNF-alpha, and MPC1. The sample size for the correlations is not stated. I derived the sample sizes that each printed pair implies with a two-sided test. The pairs TNF-alpha with angiopoietin-2 (R = 0.36, P = .06) and TNF-alpha with HGF (R = 0.36, P = .06) are consistent only with n of 28 or 29. TNF-alpha with MPC1 (R = 0.45, P = .01) is consistent with n of 29 or more. The pairs taken together are consistent with a common n of 29, and at n = 30 the R = 0.36 pairs would print P = .05 rather than .06. The correlations were not counted because the n is unstated and the mismatch is within what a different n or missing-data rule could produce.

## Discrepancies Not Counted

1. TNF-alpha, intervention arm, week 8. The printed p is .051 (Table 2). The Abstract and the Results describe the change as significant at P < .05. The printed p is above .05, so the significance decision differs from the printed value. No test statistic or SD is printed, so the p cannot be recomputed. The Methods state that a nonparametric sensitivity analysis was run and that both parametric and nonparametric methods supported the conclusions. If the significance statement rests on the nonparametric result, the printed parametric p is not in conflict with it. This row is recorded here and not sealed as a finding.

2. Adherence of 94.7%. The intervention arm has 20 evaluable participants (30 evaluable minus 10 controls), and k/20 gives 95.0 or 90.0. k/21 gives 95.2 or 90.5. The printed 94.7 is reproduced by 18/19 (94.74). Under a denominator of 20 the row would flag: the difference of 0.3 point exceeds 2 times the half-unit at one decimal (0.1 point). A denominator of 19 is not stated anywhere in the paper, and the mismatch disappears under it, so under the rule for benign alternative denominators the row is recorded here and not counted. The denominator is an open question for the authors.

3. Correlation sample size. See the derivation above. The printed P at n = 30 is .05 for the two R = 0.36 pairs, against a printed .06. The pair fits n = 29. This is a p-value drift that does not change any printed significance decision and is not counted.

4. Units. Table 2 labels its change column "pg/mL" although the Methods state that values were log transformed, and the Methods describe the transform as a "− 2 log transformation". Table 3 labels its column "pg/mL" with a footnote that CA15-3 is in U/mL. These are labeling issues and are not counted.

5. MIF. The Discussion describes significant intervention-arm changes in MIF. Table 2 prints the week 8 intervention p as .098. The Results describe a significant week 4 change, but the week 4 p is not printed in the main text and Table S1 was not available.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for the Table 1 checks. Printed counts are compared with printed arm totals and the overall n of 31, then printed percentages are recomputed at one decimal. The balance check runs separately on five continuous rows. All quantities in this section are either printed in the paper or derived from printed values by the code in the audit folder.

Sensitivity of the adherence row. Denominator 20 gives 95.0 and denominator 21 gives 95.2. Denominator 19 gives 94.74, which rounds to the printed 94.7. The printed value sits outside the 95.0 rounding interval of [94.95, 95.05), so the printed value is not produced by the evaluable intervention count. The derived implied denominator is 19, and that value is not in the paper.

Sensitivity of the TNF-alpha row. A printed p of .051 under a two-sided paired test would need a t statistic near 2.1 with 19 or 20 degrees of freedom. Because no SD or SE is printed, the t statistic cannot be derived and no counterfactual p can be computed.

## Falsification Checks & Alternative Explanations

For the Table 1 marital-status check, the alternative denominators considered were the randomized counts (21 and 11) and the evaluable counts (20 and 10). The printed percentages match the baseline counts of 21 and 10 at one decimal, and the 31 total matches the Results. The printed control percentages (100.0% for 10 of 10) require a denominator of 10; the randomized denominator of 11 would give 90.9%, so the baseline counts are the operative denominators.

For the balance test, the printed SDs are given to one or two decimals. The test was run on the printed values as printed. It returned no anomaly, which is consistent with the randomization described in the Methods (blocks of 4).

For the serum biomarker and correlation discrepancies, benign alternatives the paper does not rule out include a nonparametric test (stated in the Methods), a different n for the correlations, and an unstated adherence denominator. Each of these would account for the printed values, so none is counted as a finding.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to two substantive checks: one count reconciliation of the Table 1 marital-status block and one baseline balance test. Because only two checks are counted, the verdict rests on the minimum required. It does not assess the serum biomarker inferences, which carry the paper's main conclusions. Those inferences could not be recomputed because the tables print p-values without SDs, standard errors, or test statistics. The supplementary Tables S1 and S2 were not available, and the four figures were not read. The paper describes its analysis as exploratory and hypothesis-generating, with 10 control participants and no false discovery rate correction, and the audit does not evaluate those design choices. The discrepancies listed above, especially the TNF-alpha significance statement and the 94.7% adherence denominator, are recorded for the authors and reviewers and are not resolved by this verdict.
