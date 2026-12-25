# Audit Report: Changes in plasma CXCL4 levels are associated with improvements in lung function in patients receiving immunosuppressive therapy for systemic sclerosis-related interstitial lung disease.

- Work ID: `clin-pmc5203703`
- Track: `clinical-trials`
- DOI: `10.1186/s13075-016-1203-y`
- PMCID: `PMC5203703`
- Journal: Arthritis research & therapy


## Target Work & Canonical Source Anchors

- `pmc_pmc5203703` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5203703&retmode=xml` (SHA-256: `1b92148ee87cde2a336a110c57da5b4d23e3bd53452d2df56faa4f950a287df1`)
- `ctgov_nct00883129` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00883129` (SHA-256: `da8036f616a538c12d5a8d9fb7189cd96907e349b598b976e7c8bb302f6f6aba`)

The target is a 2016 open-access report of a randomized, double-blind trial in systemic sclerosis-related interstitial lung disease (SLS II, NCT00883129). The analysed sample is 142 randomized adults, of whom 136 had baseline plasma CXCL4 measured, with 67 healthy controls measured once. Patients received oral cyclophosphamide for one year followed by placebo, or mycophenolate for two years. CXCL4 was measured at baseline, 12 months and 24 months. The primary analysis links the change in CXCL4 from baseline to 12 months with the course of forced vital capacity between 12 and 24 months, using a mixed-effects model with 97 patients.

The JATS full text was used for every printed number in this bundle. The registry record was used only to confirm the trial identifier and registration date. A field-by-field comparison of registry outcomes with the published outcomes was not run for this audit.

## Audited Claims & Verbatim Quotes

Three groups of printed statements were audited against Table 1 and the Results text.

1. Table 1 skin-thickening score (mRSS). The all-patient means and SDs are printed for each arm together with the dcSSc and lcSSc subgroup means, SDs and counts. Quote: "Patients with dcSSc 39 41 Mean 20.7 ± 9.9 20.7 ± 8.6". The only subgroup split in Table 1 that carries printed counts is this dcSSc/lcSSc block, so it is the only sibling set to run.
2. Table 1 limited and diffuse percentages. Quote: "% Limited/% diffuse 71 45.1/54.9 65 36.9/63.1". These percentages are checked against the lcSSc and dcSSc counts printed in the mRSS block.
3. Results, share of patients whose CXCL4 decreased. Quote: "CYC: 76% (37/49); MMF: 67% (35/52)" at 12 months, and "CYC: 70% (28/40); MMF: 68% (30/44)" at 24 months. Both the counts and the denominators are printed in the text.

## Deterministic Forensic Verification

Six checks were run and sealed. Five reproduce and one does not. Two are weighted-mean conservation checks on the mRSS block, one per arm, using raw subgroup means and SDs. One is a two-row contingency check on the limited and diffuse percentages, using the printed counts. Two are contingency checks on the 12-month and 24-month decrease percentages, each with two arms. The mRSS checks use the raw (unadjusted) means that Table 1 prints, which is the condition under which this kernel is substantive.

Rows examined by hand but not kernel-bound: the Table 1 auto-antibody percentages (ANA, topoisomerase-1, RNA polymerase III, centromere and Th/To, in both arms) and the female-sex percentages. Apart from the mycophenolate topoisomerase-1 cell described below, these printed percentages are consistent with integer counts over the printed denominators (for example 66/70 for ANA in the cyclophosphamide arm, and 55/71 for female sex), but the counts are not printed in the paper. A contingency check requires printed counts, so these rows are unsealed.

One printed value does not reproduce from its printed denominator. Table 1 prints topoisomerase-1 positivity in the mycophenolate arm as 46.2% with n = 62 patients tested. The integer counts over 62 give 45.2% (28/62) or 46.8% (29/62). The value 46.2% matches 30/65, which corresponds to the arm's overall N of 65. Each patient is either positive or negative, so the percentage must be a whole count over the number tested. The cell is sealed as a discrepancy.

Table 2 correlations were recomputed by hand and are not sealed, because Table 2 does not print a sample size. They reproduce within the rounding of the printed coefficients when each row uses the number of patients with that measure in Table 1. With N = 136, the TLC, FVC and DLCO p values (0.154, 0.304 and 0.345) reproduce. With the 131 patients who have HRCT scores (69 + 62), the QLF and QILD p values (0.763, 0.473, 0.703 and 0.799) reproduce.

Table 3 coefficients are internally consistent by hand. The change-in-CXCL4 estimate of -1.232 is the midpoint of its printed CI (-2.405 to -0.060), and the printed p of 0.040 is close to a normal approximation to that CI (z = 2.06, p = 0.0395, derived); the gap sits at the rounding boundary and cannot be settled without the degrees of freedom. The baseline FVC and treatment-arm rows also reproduce by the same method. The model's degrees of freedom are not stated, and the table prints no standard error or t statistic, so under the kernel rule the regression check is containment-only, is not substantive, and is unsealed.

The Results text reports that CXCL4 was measured in 103 patients at 12 months (50 CYC plus 53 MMF) and in 86 at 24 months (41 plus 45). The final mixed model includes 97 patients, and 39 were excluded, which sums to 136. These count sums reconcile but are not substantive alone.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed check, the rounding bound and the neighbouring counts were computed (derived). The decrease percentages are sensitive to the count. For 37/49, the unrounded value is 75.51, which sits 0.01 percentage points above the rounding boundary at 75.5. The neighbouring counts 36 and 38 would print as 73 and 78. For 35/52 (67.31), the neighbours 34 and 36 would print as 65 and 69. For 28/40 (70.00) and 30/44 (68.18), the neighbours also fail to reproduce.

The weighted-mean checks have a rounding allowance of 0.10 on the mean, because both subgroup means and the total are printed to one decimal. The observed gaps are 0.024 for the cyclophosphamide arm and 0.035 for the mycophenolate arm. The pooled SD ranges derived from the printed subgroup values (10.65 to 10.79 and 10.04 to 10.18) include values that round to the printed totals of 10.8 and 10.1.

The topoisomerase-1 mycophenolate value is the only printed percentage in this audit that fails against its stated denominator. Its sensitivity to the denominator is shown in the paragraph above: with n = 62 the value cannot be produced by any integer count, while with n = 65 it is reproduced. The row prints 62 as the number tested, so the printed percentage and the printed N disagree. The paper does not show which of the two would need to change. The cell is a baseline description and does not enter the CXCL4 analyses.

The 1.6-fold increase stated in the Discussion for SSc-ILD versus controls was compared with the printed group means and medians. The printed means (2699 and 2233 ng/ml) give a ratio of 1.21 (derived), and the printed medians (2480 and 1720) give 1.44 (derived). Neither equals 1.6, and no kernel mode compares a stated fold change with printed means or medians. The statement is therefore recorded as unsealed.

The reported P = 0.019 for baseline CXCL4 in SSc-ILD against controls is not reproduced here. The Methods state that CXCL4 was log-transformed before a two-sample t test, but the printed means and SDs are on the raw scale. Raw-scale Welch and pooled t tests give t values of about 2.2 and 2.2 (derived), with approximate two-sided p values near 0.03. Because the log-scale summary statistics are not printed, the stated test cannot be recomputed from the paper, and the comparison is unsealed.

## Falsification Checks & Alternative Explanations

Alternative denominators were tried for every sealed contingency row. For the decrease percentages, using the 12-month and 24-month CXCL4 counts printed in the Results text (50 and 53 at 12 months; 41 and 45 at 24 months) gives 74.0 and 66.0 for the 12-month rows instead of 76 and 67, so the denominators printed beside the counts (49 and 52) are the ones that reproduce. The 24-month rows were checked against 41 and 45 as well, and they do not reproduce against the printed percentages.

For the topoisomerase-1 cell, the denominator 62 produces no integer count matching 46.2%, and the denominator 65 reproduces the value. The table heads this block "% positive in patients tested" and prints 62 for the row, and no note gives another denominator. The other nine auto-antibody percentages all match whole counts over their printed N, so the discrepancy is limited to this cell.

For the Table 2 correlations, two sample sizes from Table 1 were tried. The lung function rows reproduce at 136 and the HRCT rows at 131, so no discrepancy remains. The rows stay unsealed because the table does not state these sample sizes.

The mixed-model results in Table 3 are interpreted with an unstated degrees-of-freedom term and an unstated covariance structure. Missing 12-month CXCL4 values reduce the model to 97 patients, and the Discussion states that the missing data may bias the estimates. These statements are consistent with the printed numbers, and no kernel check can test the model specification from the printed table.

Alternative explanations for the decrease in CXCL4 were not tested. The paper states that some patients switched to alternative disease-modifying therapy, and it reports no difference between arms in the change. These statements concern interpretation and are outside the scope of a deterministic recomputation.

## Limitations & Scope of Verdict

The verdict is a confirmed finding for one baseline percentage in Table 1. The other five sealed checks reproduce. The verdict does not state that the paper's inferences are correct, and it does not cover the mixed-model analysis, the correlation analysis or the between-arm comparison, which were not kernel-testable from printed values.

The unsealed items are the other auto-antibody and female-sex percentages (consistent by hand but with unprinted counts), the Table 2 correlations (consistent by hand, sample size not stated in the table), the Table 3 regression rows (containment-only, no standard error or t statistic), the Discussion fold-change statement, and the healthy-control P value (log-scale test not reproducible from printed values). Each is listed above with the reason it was not sealed.

Individual-level records were not available. The paper states that the datasets are available from the corresponding author on reasonable request, and they were not obtained for this audit. Every printed number used here comes from the JATS full text of the article. The verdict is therefore limited to arithmetic consistency among the printed values, and it does not rule out errors that are invisible in the printed tables.
