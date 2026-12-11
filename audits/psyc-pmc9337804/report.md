# Audit Report: Sex differences in the genetic architecture of cognitive resilience to Alzheimer's disease.

- Work ID: `psyc-pmc9337804`
- Track: `psych-behavior`
- DOI: `10.1093/brain/awac177`
- PMCID: `PMC9337804`
- Journal: Brain : a journal of neurology

## Target Work & Canonical Source Anchors

The target is a research article in Brain (a journal of neurology) on sex-stratified genetic architecture of cognitive resilience to Alzheimer's disease, published online on 13 May 2022 (DOI 10.1093/brain/awac177). The canonical source is `pmc_pmc9337804`, a JATS XML file from PubMed Central, with SHA-256 digest 0cedf884309b9fbb2486bffcdbf02c94eb331ec993e8097183d7dc4bbc2defec. The source snapshot lists that digest for the PMC record. The XML contains two tables and three figures. The precheck lists one supplement file, a funding group for CurePSP and Mayo Foundation, and 72 reference DOIs. The precheck found no linked code repository. Its reference-retraction lookup returned an HTTP 400 error and checked zero references, so reference integrity was not assessed.

The study reports sex-stratified GWAS on 2093 males and 2931 females, with 5024 participants in the combined analysis, drawn from the A4, ACT, ADNI and ROS/MAP cohorts. It also reports SNP-heritability estimates and sex-difference tests on those estimates (Table 2), and genetic correlation analyses. The audited numbers are the Table 1 demographics, the Table 1 counts and percentages, and the Table 2 sex-difference z-scores.

## Audited Claims & Verbatim Quotes

Table 1 reports continuous variables as mean plus or minus standard deviation, and categorical variables as n (%). The Table 1 footnote states the methods used for group comparisons. Its verbatim text includes: "Categorial values given in n (%); continuous values given in mean ± standard deviation." The chi-square statement in the Results reads: "Amyloid status and Alzheimer’s disease diagnosis significantly differed between sexes based on P-values from chi-square tests."

Table 2 reports SNP-heritability with standard errors and P-values. Its sex-difference z-scores and P-values are described in the Methods and in the table note. The verbatim note reads: "Sex differences test P-values were generated from the normal distribution based on a one-tailed test."

The text reports one interaction effect for rs827389 as β(interaction) = 0.09, with β(females) = 0.08 and β(males) = −0.01. This arithmetic was checked directly and is reported below.

## Deterministic Forensic Verification

Eleven checks were run. Four used the `table_ratio_and_subgroup` subgroup mode to check that the printed male and female means and SDs combine to the printed both-sexes mean and SD. Three used the `contingency` kernel on the printed 2 by 2 counts, with the printed percentages checked against the counts and N = 5024. Four used the `nhst` kernel in z mode on the printed Table 2 sex-difference z-scores and two-tailed P-values.

Printed values are the Table 1 means, SDs, counts, and percentages, and the Table 2 z-scores and P-values. Derived values are the recomputed weighted means, the feasible SD ranges, the chi-square and Fisher P-values, and the two-tailed normal P-values. No value was read from a figure image.

| Check | Kernel | Recomputed result |
|---|---|---|
| chk-01-table1-age-subgroup | table_ratio_and_subgroup (subgroup_weighted_mean_conservation) | Table 1 Age: subgroup-implied weighted mean 76.782 vs printed 76.78; pooled SD feasible range 9.6729 to 9.6829 vs printed 9.68 (no anomalies). |
| chk-02-table1-education-subgroup | table_ratio_and_subgroup (subgroup_weighted_mean_conservation) | Table 1 Education: subgroup-implied weighted mean 16.45 vs printed 16.45; pooled SD feasible range 2.9699 to 2.9813 vs printed 2.98 (no anomalies). |
| chk-03-table1-residual-subgroup | table_ratio_and_subgroup (subgroup_weighted_mean_conservation) | Table 1 Residual: subgroup-implied weighted mean 0.06 vs printed 0.06; pooled SD feasible range 0.8733 to 0.8833 vs printed 0.88 (no anomalies). |
| chk-04-table1-combined-subgroup | table_ratio_and_subgroup (subgroup_weighted_mean_conservation) | Table 1 Combined: subgroup-implied weighted mean 0.022 vs printed 0.02; pooled SD feasible range 0.4001 to 0.4113 vs printed 0.4 (no anomalies). |
| chk-05-table1-amyloid-counts | contingency | Printed counts for amyloid reproduce the printed row totals, the percentages, and N=5024; uncorrected chi-square p = 0.0363, Yates p = 0.0389, Fisher p = 0.0373. |
| chk-06-table1-ad-dx-counts | contingency | Printed counts for ad-dx reproduce the printed row totals, the percentages, and N=5024; uncorrected chi-square p = 0.0666, Yates p = 0.0733, Fisher p = 0.0672. |
| chk-07-table1-apoe-counts | contingency | Printed counts for apoe reproduce the printed row totals, the percentages, and N=5024; uncorrected chi-square p = 0.5217, Yates p = 0.5420, Fisher p = 0.5361. |
| chk-08-sex-diff-z-residual-all-participants | nhst (z, two-tailed) | Sex-difference z = -0.15 gives a two-tailed p of 0.8808 (printed 0.88); the one-tailed value would be 0.4404, so the printed P matches the two-tailed value. |
| chk-09-sex-diff-z-residual-cn | nhst (z, two-tailed) | Sex-difference z = 0.09 gives a two-tailed p of 0.9283 (printed 0.93); the one-tailed value would be 0.4641, so the printed P matches the two-tailed value. |
| chk-10-sex-diff-z-combined | nhst (z, two-tailed) | Sex-difference z = -1.21 gives a two-tailed p of 0.2263 (printed 0.23); the one-tailed value would be 0.1131, so the printed P matches the two-tailed value. |
| chk-11-sex-diff-z-combined-cn | nhst (z, two-tailed) | Sex-difference z = -1.3 gives a two-tailed p of 0.1936 (printed 0.19); the one-tailed value would be 0.0968, so the printed P matches the two-tailed value. |

All eleven checks passed the kernel. The both-sexes means and SDs in Table 1 are consistent with the subgroup values. The printed percentages match the counts to the printed two decimal places. The Table 2 z-scores reproduce from the printed P-values under the two-tailed normal distribution.

Four further derived checks were run outside the kernel. From the printed means, SDs and group sizes, a Welch-type comparison gives t = 11.27 for education (P below 1e-28), t = 8.57 for the combined resilience score (P about 1.4e-17), t = -0.52 for age (P about 0.60), and t = 0.00 for the residual resilience score. The table footnote marks education and the combined resilience score as significant between sexes, and does not mark age or the residual score. These derived results are consistent with the footnote. The interaction arithmetic β(females) − β(males) = 0.08 − (−0.01) = 0.09 matches the printed β(interaction). The female locus P of 5.76 × 10−9 is below the conventional genome-wide threshold of 5 × 10−8, and the female P of 3.65 × 10−7 reported for residual resilience is above that threshold.

The heritability ranges in the text are consistent with Table 2. The male cognitively normal estimates are 25.82% and 44.11%, which the text rounds to 26 to 44 percent. The female estimates are 27.17% and 14.93%, which the text rounds to 15 to 27 percent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path for each check. Printed means, SDs and group sizes feed the feasible SD range and the weighted mean. Printed counts feed the chi-square, Yates and Fisher P-values. Printed z-scores feed the two-tailed normal P-value, which is compared with the printed P at two decimal places.

The sex-difference z-scores can be recomputed from the printed heritability estimates and standard errors. For the residual (cognitively normal) row, the z is (27.17 − 25.82) / sqrt(11.60² + 9.86²) = 0.089, which rounds to the printed 0.09. For the combined row the z is -1.211 against the printed −1.21, and for the combined cognitively normal row it is -1.304 against the printed −1.30. The residual all-participant row gives -0.146, against the printed −0.15. The printed P values equal the two-tailed values for these z-scores. The one-tailed values would be 0.4647, 0.1129, 0.0961 and 0.4419 for the residual cognitively normal, combined, combined cognitively normal and residual all-participant rows, in that order, and none of them equals the printed value.

The chi-square sensitivity was computed on the printed counts. For the Alzheimer's diagnosis comparison, 236 of 2093 males and 381 of 2931 females, the uncorrected chi-square P is 0.0666, the Yates-corrected P is 0.0733, and the Fisher exact two-sided P is 0.0672. The amyloid status comparison, 857 of 2093 and 1287 of 2931, gives an uncorrected P of 0.0363 and a Fisher P of 0.0373. These values differ in whether the Alzheimer's diagnosis sex difference is significant at alpha 0.05, which is discussed under the discrepancies below.

## Falsification Checks & Alternative Explanations

The falsification field for the subgroup and contingency checks is the Table 1 footnote, which states that means and standard deviations are given for continuous variables and counts with percentages for categorical ones. The field for the z-score checks is the table note stating the one-tailed test. The one-tailed note conflicts with the two-tailed P values that the kernel reproduces, so the z checks were run with tails set to 2, because that is the test that reproduces the printed values. This is recorded as a discrepancy and is not counted as a confirmed defect.

Two alternative explanations were considered for the Alzheimer's diagnosis significance statement. The first is that the sex comparison in the text was run on a different analysis sample, or stratified by cohort, so that the printed Table 1 counts would not be the test inputs. The second is that the text refers to a different test than the chi-square tests named in the Results. Neither explanation is stated in the manuscript, and the printed counts alone do not reproduce the significance statement. Because a benign explanation remains possible, the discrepancy is reported for review and is not counted as a finding.

## Limitations & Scope of Verdict

The verdict covers the Table 1 subgroup means and SDs, the Table 1 counts and percentages, and the four Table 2 sex-difference z-scores. The GWAS betas and P-values for individual variants were not recomputed, because the standard errors for those betas are not printed in the text. The P-values for SNP-heritability are likelihood-ratio results that are not described in enough detail to recompute, so they were not checked. The gene-based, pathway-based, and genetic correlation results are in supplementary tables that are not in the source XML, so they were not checked.

Two discrepancies are unresolved. The first is the sex-difference P-values in Table 2, which the text describes as one-tailed but which equal the two-tailed values. Under the one-tailed reading, the four printed P values would be about 0.46 (residual, cognitively normal), 0.11 (combined, all participants), 0.10 (combined, cognitively normal) and 0.44 (residual, all participants), none of which matches the print. This does not change any conclusion, because all four sex differences are non-significant under either reading. The second is the Alzheimer's diagnosis sex difference described as significant, whose printed counts give a chi-square P of about 0.067. A benign explanation may exist in the analysis sample or test specification, which the manuscript does not state. Both items need a human or reviewer decision and are not resolved by this bundle.
