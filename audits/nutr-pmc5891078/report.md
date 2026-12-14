# Audit Report: Common α-globin variants modify hematologic and other clinical phenotypes in sickle cell trait and disease.

- Work ID: `nutr-pmc5891078`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pgen.1007293`
- PMCID: `PMC5891078`
- Journal: PLoS genetics

## Target Work & Canonical Source Anchors

The target is a 2018 PLoS Genetics article on common alpha-globin variants and their association with red cell, kidney, and HbA1c phenotypes in African Americans with sickle cell trait and sickle cell disease. The canonical source is the PMC JATS XML record listed in `source_snapshot.json` (source id `pmc_pmc5891078`, SHA-256 `c39a884cebc1515d8814167839a3173a93d768b5b066420384d7edae94211033`). All quotes in this report were returned by `desk.py quote` against the cached full text of that record.

Four printed tables carry the quantitative results. Table 1 reports trait-level associations with the alpha-globin 3.7 kb deletion copy number, hemoglobin S trait, and hemoglobin C trait. Table 2 stratifies the hemoglobin S trait associations by deletion copy number. Table 3 reports the alpha-globin regulatory variant rs11865131 by deletion status. Table 4 reports clinical complications among HbSS participants with and without alpha-thalassemia, stratified by rs11865131 genotype.

The Methods print two relevant sample sizes. The analysis of alpha-globin status and covariates uses 2,253 HbSS participants, and genotype data for rs11865131 were available for 1,140 of them. The Abstract gives 1,139 patients for the CSSCD analysis. Per-cell N values reconcile across tables: the no-copy, one-copy, and two-copy hemoglobin Ns in Table 2 (1,991, 817, and 106) sum to 2,914, the hemoglobin N printed in Table 1. The rs11865131 strata in Table 4 (374 + 421 HbSS and 97 + 248 HbSS+alpha-thalassemia) sum to 795 and 345, which total 1,140. These sums are derived in this audit and were not counted as checks.

## Audited Claims & Verbatim Quotes

This audit checks four printed odds ratios with 95% confidence intervals and their printed p-values. Each quote is a verified source locator from the cached record.

1. Table 4, stroke, Overall column: OR 0.449 (95% CI 0.288 to 0.701), printed p 0.0004. Quote: "Stroke 0.449 (0.288,0.701) 0.0004".
2. Table 4, stroke, rs11865131 G homozygotes: OR 0.288 (95% CI 0.137 to 0.604), printed p 9.8 x 10 -4. Quote: "0.288 (0.137,0.604) 9.8 x 10 -4".
3. Table 4, priapism, rs11865131 G homozygotes: OR 0.554 (95% CI 0.309 to 0.996), printed p 0.048. Quote: "0.554 (0.309,0.996) 0.048".
4. Table 1, anemia, one copy of the alpha-globin 3.7 kb deletion: OR 1.779 (95% CI 1.477 to 2.142), printed p below 0.0001. Quote: "Anemia 2914 1.779 (1.477, 2.142) <0.0001".

The Methods sentence that defines the estimator for these binary outcomes reads: "For binary traits (anemia, microcytosis, and CKD outcomes) logistic regression was used to estimate odds ratios and 95% confidence intervals (CI)." All four ratios, intervals, and p-values are printed values. No value in this section was read from a figure.

## Deterministic Forensic Verification

Each of the four odds ratios was checked with the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode. That mode tests whether the printed interval is symmetric on the log scale around the printed ratio, and whether the printed p-value agrees with the interval-based decision. The kernel returned no anomaly for each of the four rows.

The following values are derived in this audit from the printed ratio and interval. The geometric midpoint is the square root of the product of the printed bounds. The Wald standard error is (ln upper minus ln lower) divided by 2 times 1.96, and the two-sided Wald p-value follows from the resulting z. The rounding bounds add and subtract 0.0005 to each printed value, and the ranges below cover all combinations.

- Stroke, Overall (chk-1): geometric midpoint 0.44932 against printed 0.449, with rounding range 0.44877 to 0.44987. Derived Wald p 0.000418, with rounding range 0.000395 to 0.000441. The printed p 0.0004 falls inside that range.
- Stroke, G homozygotes (chk-2): geometric midpoint 0.28766 against printed 0.288, with rounding range 0.28702 to 0.2883. Derived Wald p 0.00101, with rounding range 0.000955 to 0.00106. The printed p 9.8 x 10 -4 falls inside that range.
- Priapism, G homozygotes (chk-3): geometric midpoint 0.55476 against printed 0.554, with rounding range 0.55418 to 0.55535. Derived Wald p 0.0479, with rounding range 0.0472 to 0.0487. The printed p 0.048 falls inside that range.
- Anemia, one copy (chk-4): geometric midpoint 1.77869 against printed 1.779, with rounding range 1.77818 to 1.7792. Derived Wald p 1.24 x 10^-9, with rounding range 1.15 x 10^-9 to 1.34 x 10^-9. The printed p is below 0.0001, which agrees.

These four rows are the only checks counted. The Table 1 quantitative rows and the Table 2 and Table 3 coefficient rows give a beta and standard error without a printed interval or t value in the same row, so the kernel has no independent test to apply to them and they were not counted.

Discrepancies seen but not counted:
- The Abstract gives 1,139 patients for the CSSCD analysis and the Methods give 1,140 with genotype data. The difference is one patient and is not counted.
- The Table 4 footnote describes the odds ratios as "estimates of risk difference." The column header and the ratio values are odds ratios. This is wording only.
- The priapism row for rs11865131-A carriers prints its upper interval bound as "2" (0.982 (0.482,2)). The precision is lower than the other entries, and that row is not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each row: the printed ratio and interval give a log-scale midpoint and a Wald standard error, which give a derived p-value that is compared with the printed p-value. The path uses only arithmetic on printed values.

Sensitivity was evaluated with the rounding bounds given above. For each row, the printed ratio lies inside the rounding range of the geometric midpoint, and the printed p-value lies inside the rounding range of the derived Wald p. The priapism row is the closest case: its midpoint rounding range (0.55418 to 0.55535) overlaps the rounding band of the printed 0.554 (0.5535 to 0.5545) only over 0.55418 to 0.5545, so the printed value is consistent but sits at the edge of the range. No value was needed from an alternative denominator, exclusion, or model to reproduce a printed number.

For the Overall stroke row, a crude odds ratio computed from the printed counts (24 of 557 HbSS+alpha-thalassemia affected, 152 of 1,696 HbSS affected) is 0.4574. That crude value is derived in this audit. It differs from the printed adjusted ratio 0.449 by 0.0084, which is expected because the printed ratio is adjusted for age, sex, and HbF. The crude value is reported for context and is not counted.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed intervals are asymmetric because the paper used a profile-likelihood or exact method. The Methods state that logistic regression was used with 95% confidence intervals, and the four intervals are symmetric on the log scale within rounding, so no evidence of an asymmetric method appears in these rows. The Methods do not name the variance estimator, so this is an inference from the printed intervals.

The second alternative is that the printed p-values come from a test other than the Wald test, such as a likelihood-ratio or score test. The derived Wald p-values agree with the printed p-values within rounding for all four rows. A different test would produce a different p-value, and that would not by itself indicate a defect.

The third alternative is that the odds ratios are adjusted and a crude comparison from printed counts would differ. The Table 4 footnote states adjustment for age, sex, and HbF levels, and the Table 1 footnote states adjustment for age, sex, and the first ten principal components of genetic ancestry. The audit uses the printed adjusted values and did not attempt to recompute the adjusted models, because individual-level data are not printed.

The fourth consideration is the difference between the overall and stratified denominators in Table 4. The overall columns use 1,696 and 557 participants, and the rs11865131 strata use 795 and 345. The Methods explain this: genotype data were available for 1,140 of the 2,253 HbSS participants with alpha-globin status and covariates. The affected counts in the strata (74 of 795 HbSS participants and 20 of 345 HbSS+alpha-thalassemia participants, derived) are correspondingly smaller than the overall affected counts of 152 and 24. This difference is explained by the paper's text and is not counted.

The fifth consideration is multiplicity. The paper reports many association tests across traits and strata, and this audit did not evaluate any multiplicity correction.

## Limitations & Scope of Verdict

The verdict covers four printed odds ratios from Tables 1 and 4 and their printed p-values. Those four rows are the only counted checks. The audit did not recompute any adjusted regression model, because individual-level data and the principal components are not printed. The Table 1 quantitative rows, the Table 2 and Table 3 coefficient rows, and the printed interaction p-values were not counted, because each lacks a printed interval or test statistic that the kernel can check.

The audit used the canonical JATS record only. The supplementary data files and the linked data repositories were not used, and the figures were not read. No value in this report was taken from a figure.

The verdict describes internal arithmetic consistency between the printed ratios, intervals, and p-values in these rows. It does not assess study design, selection, confounding, measurement, or the biological interpretation of the associations.
