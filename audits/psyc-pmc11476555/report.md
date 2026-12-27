# Audit Report: Tobacco consumption behavior change during the COVID-19 pandemic is associated with perceived COVID threat.

- Work ID: `psyc-pmc11476555`
- Track: `psych-behavior`
- DOI: `10.1186/s12889-024-20259-5`
- PMCID: `PMC11476555`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

- `pmc_pmc11476555` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11476555&retmode=xml` (SHA-256: `601276b5ddfb4dd311dcbf0c8ce02c8e75bb11eebf1546c493ddba5d0ab5933f`)
- `ctgov_nct04373135` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04373135` (SHA-256: `ba9087a707dfcd6b70e7edc08962aab923682369753f694df01f137877193098`)

The target is a cross-sectional online survey of tobacco and vaping behavior during the COVID-19 pandemic, with recruitment from May 8 to September 30, 2020. The analytic samples are 150 current cigarette users, split into no change (n = 66), smoking more (n = 50) and smoking less (n = 34) in the past 30 days, and 110 current vape users, split into no change (n = 54), vaping more (n = 26) and vaping less (n = 30). The main analysis is a multinomial logistic model of change in smoking, reported as relative risks (RR) for COVID-19 threat (Table 2). The vaping model is in Table 3.

The JATS full text was read in full and its three tables were transcribed. Figures 1 and 2 and Supplemental Tables 1 to 4 were not retrieved, so the CONSORT counts and the figure-read attribution percentages were not checked. The ClinicalTrials.gov record was cached but not compared with the published outcomes in this audit.

## Audited Claims & Verbatim Quotes

Claim 1, Table 1, smoking, no-change column, frequency of use: "Every day 36 (54%) 31 (62%) 12 (35%) 35 (65%) 12 (46%) 18 (60%)". The no-change column header reads "Change ( n = 66)" in the extracted table text, and the column total is 66 including the 5 who did not report.

Claim 2, Results, smoking sample: "of whom 59% identified as female with a mean ± SD age of 51 ± 15 years."

Claim 3, Results, vaping sample: "among whom 45% identified as female, with an average age of 41 ± 13 years."

Claim 4, Results, vaping change: "among those that changed, more respondents reported decreasing their use (53%) than increasing (47%)."

Claim 5, Table 1, vaping sex row: "Sex, n (%) Female 39 (59%) 27 (54%) 22 (65%) 0.62 27 (50%) 8 (31%) 15 (50%) 0.22 Male 27 (41%) 23 (46%) 12 (35%) 27 (50%)" (the 0.62 and 0.22 values are the chi-squared p values for the smoking and vaping sex rows).

Claim 6, Table 2, adjusted threat, more versus no change: "1.75 (1.07, 2.86) 0.03".

Claim 7, Methods: "using Analysis of Variance (ANOVA) for continuous variables and Chi-squared tests for discrete variables."

Claim 8, Methods, missing data: "Because ~ 28% of respondents reporting current smoking had at least one missing datapoint on a covariate of interest for our regression models."

## Deterministic Forensic Verification

Eight contingency and subgroup checks were run through the kernel and sealed. Six are FINDING_CONFIRMED and two pass. Each failing row was sealed as its own check. The overall verdict is FINDING_CONFIRMED. Under the verdict rules, one sound kernel failure is enough, and the six sealed failures all have tier 2 or tier 3 severity with no effect on the headline association.

Sealed findings:

1. Table 1, smoking, no change, Every day, 36 of 66 printed as 54%. The exact value is 54.55%, which rounds to 55%. The kernel returns CONTINGENCY_MARGIN_IMPOSSIBILITY (tier 3).
2. Text, vaping change, decreasing use, 30 of 56 printed as 53%. The exact value is 53.57%, which rounds to 54%. The denominator 56 is the sum of the printed vaping-more and vaping-less counts (tier 3).
3. Text, vaping change, increasing use, 26 of 56 printed as 47%. The exact value is 46.43%, which rounds to 46% (tier 3).
4. Text against Table 1, smoking mean age. The text gives 51 for the 150 current smokers. The printed group means are 46 (n = 66), 41 (n = 50) and 50 (n = 34), which give a weighted mean of 45.24. The kernel returns RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY with a gap of 5.76 against a tolerance of 1.00 (tier 2).
5. Text against Table 1, vaping mean age. The text gives 41 for the 110 current vapers. The printed group means are 43 (n = 54), 40 (n = 26) and 46 (n = 30), which give a weighted mean of 43.11. The kernel returns RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY with a gap of 2.11 (tier 2).
6. Table 1, vaping, sex row, chi-squared p printed 0.22. The Pearson chi-squared on the printed 2 x 3 counts gives 0.2275 (tier 3). See the falsification section for the likelihood-ratio form.

Passing sealed checks: the smoking sex row chi-squared p (computed 0.6171, printed 0.62) with all six percentages reproducing, and the log-scale midpoint of the adjusted threat RR (geometric midpoint 1.7493 against printed 1.75).

Rows run and not sealed: all printed percentages in Table 1 were recomputed against their column n or, where a block of rows sums below the column n, against the block sum. Twelve chi-squared p values for categorical rows were recomputed with Pearson's statistic, and all reproduce at printed precision apart from the vaping sex row sealed above. Sixteen printed relative risks with CIs (Tables 2 and 3) were recomputed. The geometric midpoints of all sixteen fall within rounding of the printed RRs. Wald p values from the printed CIs fall within rounding of the printed p values, with one row at the threshold: the adjusted decreased-use RR (1.72, CI 1.04 to 2.85) gives p = 0.035 at the point estimate, with range 0.034 to 0.036 over rounding, against a printed 0.03. Eight ANOVA p values were recomputed from the printed group n, mean and SD. Six reproduce within rounding of the printed values. Two do not (see the unsealed list below).

Unsealed discrepancies, with the reason for each:

- Vaping total SD. The printed SD of 13 lies below the kernel-feasible range of 14.31 to 15.41. The within-group SDs alone give a pooled lower bound of about 14.2 with rounding. The kernel's pooled-SD tolerance (2 half-units, 1.0) does not flag a gap of 0.81, so the check was not sealed as a failure. The gap is reported here in full.
- ANOVA p for COVID threat, smoking. Printed 0.02; recomputed 0.006 (range 0.005 to 0.007). ANOVA p for COVID threat, vaping. Printed 0.17; recomputed 0.118 (range 0.104 to 0.134). Both depend on per-variable n values for the threat score, which the paper does not print and which the missing-data paragraph implies are smaller than the group n. No kernel check tests a p value from summary statistics, so these are listed as unsealed.
- Anxiety and increased smoking. The Results sentence comparing 76% and 24% ends with P = 0.03, while Table 1 prints < 0.01 for the anxiety row and 0.03 for the depression row. The text does not say which comparison its P value belongs to, so it is not sealed.
- Block shortfalls. In each of the following blocks the printed rows sum to less than the column n and no total is printed. The percentages in each block reproduce on the block sum, which is the denominator a skipped answer would leave. Smoking race (sum 62 of 66, 31 of 34), smoking depression (63 of 66; 36 of 50; 33 of 34), smoking anxiety (65 of 66; 45 of 50), vaping race (25 of 26; 29 of 30), vaping depression (45 of 54; 18 of 26; 29 of 30), vaping anxiety (52 of 54; 25 of 26). The paper does not state why these items are missing, so they are listed, not sealed.
- Approximate missing-data proportion. The text gives about 28% of current smokers with a missing covariate. Table 2 prints N = 118 (unadjusted) and N = 116 (adjusted) of 150, which imply 21.3% and 22.7% missing. The text is approximate, so the difference is listed, not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the smoking age claim, the three printed group means are weighted by their n's. Over the rounding bounds of the group means, the weighted mean lies between 44.74 and 45.74. Any weights over three groups with means 46, 41 and 50 (all printed to the nearest integer) lie between 41 and 50, so the printed 51 cannot arise from these group means under any pattern of missing values. For the vaping age claim, the weighted mean over rounding bounds lies between 42.61 and 43.61. With at most 23 of the 110 vapers missing a covariate (the adjusted model in Table 3 has N = 87), the lowest mean attainable from the printed group means is 41.85, above the printed 41.

For the percentage findings, the printed value is the exact percentage rounded by a rule other than the half-unit rule the kernel uses. The printed 54% for 36 of 66 is consistent with largest-remainder rounding of the four cells of that column (38, 54, 0, 8, which sums to 100). The printed 53% and 47% for 30 and 26 of 56 are not consistent with largest-remainder rounding, which gives 54 and 46. The vaping sex p value of 0.22 is consistent with the likelihood-ratio statistic, which gives 0.2191, but not with the Pearson chi-squared statistic the paper names, which gives 0.2275.

None of the sealed findings changes the reported associations. The headline associations are the adjusted RRs in Table 2, and their midpoints and p values reproduce. The sealed discrepancies are in descriptive Table 1 values and in the text that restates them.

## Falsification Checks & Alternative Explanations

Benign alternatives were rerun where the paper leaves a choice open. For the Table 1 frequency percentage, the alternatives are a denominator excluding the 5 non-responders (61, giving 59%), a denominator of 67 (giving 54%, which the column total does not support), and largest-remainder rounding (giving 54%). Only the last reproduces the printed value. It is a rounding convention the kernel does not recognise and is not listed among the genuine non-findings, so the row is sealed, and the convention is stated.

For the vaping text percentages, the denominator is not printed. The alternatives considered were the total vaping sample (110, giving 25% and 27%), the changed sample of 56 (the only denominator consistent with both counts), and the total of 54 plus 56. None reproduces 53% and 47% together.

For the vaping sex p value, the paper names chi-squared tests without naming a variant. The Pearson statistic is the standard reading and gives 0.2275. The likelihood-ratio statistic gives 0.2191, which rounds to the printed 0.22. The other rows of Table 1 show which form was used: the race p values (0.32 and 0.18) and the vaping anxiety p value (0.14) reproduce with Pearson's statistic (0.317, 0.177 and 0.138) and not with the likelihood-ratio statistic (0.341, 0.132 and 0.130). The Pearson form is therefore applied to the sex row as well and the row is sealed. The decision (no association at 0.05) is the same under both forms.

For the smoking age and vaping age checks, the alternative explanations considered were missing age values, differing weights and a different sample for the overall mean. The paper states that its missingness is attributable to attrition in later sections, and age is collected in Section 1. The bound argument holds for any weighting of the printed group means when the overall mean is computed on the same respondents as the group means, so the smoking finding does not depend on missingness. The vaping finding depends on the paper's disclosed missingness, which is at most 23 values in the models.

The two ANOVA p values for COVID threat do not reproduce from printed summaries, and the paper does not state the per-variable n. They are unsealed for that reason and are not evidence of a finding.

## Limitations & Scope of Verdict

This audit covers the JATS full text and the three printed tables of the article, read in full. It does not cover the figures, the supplementary tables, or the registry record comparison. The percentages attributed to COVID-19 in Figure 2 were not checked. The CONSORT counts in Figure 1 were not checked, so the 568 and the 88% and 39% shares of the lifetime sample were not tested.

Each sealed check rests on printed values and on arithmetic that can be repeated from the paper. The two mean-age findings depend on the group means and n's printed in Table 1 and on the paper's own statement of missingness. The percentage findings depend on the printed n's. The vaping sex p value depends on the paper's use of the Pearson form of the chi-squared test.

The audit states no view on the motives of the authors or the cause of any printed value. It describes only numbers that do not reproduce from other printed numbers.
