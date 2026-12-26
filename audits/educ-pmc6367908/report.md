# Audit Report: The Relationship Between Morphological Awareness and Reading Comprehension Among Chinese Children

- Work ID: `educ-pmc6367908`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.00054`
- PMCID: `PMC6367908`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6367908` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6367908&retmode=xml` (SHA-256: `a35053ea3072d4c63617aa8c63f0b6ed977d09ddabf345f4b737c661947ea0e8`)

The article reports a one-year longitudinal study of 439 Chinese-speaking children in Grades 1, 3 and 5 (abstract). The Participants paragraph prints T1 sample sizes of 143 (Grade 1), 141 (Grade 3) and 145 (Grade 5), and T2 sample sizes of 140, 136 and 144 for the following year. Table 1 gives means, standard deviations, reliabilities and maxima. Table 2 gives Pearson correlations for each grade at T1 and T2, with a footnote defining one star as p < 0.05 and two stars as p < 0.01, two-tailed. Structural equation models are reported in the text. No supplementary file is listed in the cached source.

## Audited Claims & Verbatim Quotes

The audit examined four claim groups. The abstract states the sample as "a sample of 439 Chinese-speaking students". The Participants paragraph states the grade-level sizes and that "3 (2.10% attrition), 5 (3.54% attrition), 1 (0.69% attrition) children were eliminated". Table 2 prints each correlation with star marks, for example the Grade 5 row "7.T1 HGA 0.33** 0.29** 0.36** 0.42* 0.39** 0.42**". The footnote reads "∗ p < 0.05, ∗∗ p < 0.01, two- tailed". The text also reports structural equation fit statistics and standardized betas, which were checked where a p value is printed.

## Deterministic Forensic Verification

Six checks are sealed as discrepancies. Four concern Table 2 star markers, one concerns the 439 sample count, and one concerns a Grade 3 attrition percentage. Table 2 contains 234 printed correlations. Each was recomputed as a two-tailed Pearson p value over the rounding interval of r at the printed decimals and over the admissible sample sizes for its pair. 230 match their printed star level. One cell, Grade 5 r = 0.21 with two stars, matches once rounding is allowed: at r = 0.215 the p is 0.0094 to 0.0097, below 0.01. The remaining four are sealed.

The sealed correlation discrepancies are as follows (all values derived from the printed r and n). Grade 1, r = 0.28 with one star: at n = 140 the p is 0.00081, and 0.00056 to 0.00101 across rounding and n = 140 to 143, which requires two stars. Grade 1, r = -0.17 with two stars: at n = 143 the p is 0.0424, and 0.0366 to 0.0489 across rounding, which requires one star. Grade 3, r = 0.36 with no star: at n = 141 the p is 1.16e-05, which requires two stars. Grade 5, r = 0.42 with one star: at n = 144 the p is 1.60e-07, which requires two stars.

The sample count check adds the three T1 sizes, 143 + 141 + 145 = 429, against 439 printed in the abstract and the Participants paragraph, a difference of 10. The attrition check gives 5 / 141 = 3.546%, which rounds to 3.55, while the paper prints 3.54. The other two printed attrition values reproduce with the same grade-level denominators: 3 / 143 = 2.098%, printed 2.10, and 1 / 145 = 0.690%, printed 0.69. No whole-number denominator gives 3.54 for 5 children.

Two further checks were run and reproduced but are not sealed. The chi-square values chi2(6) = 7.32 (p = 0.29), chi2(6) = 9.28 (p = 0.16) and chi2(6) = 5.26 (p = 0.51) reproduce from their printed df. The difference tests delta chi2 = 4.032 (df 1) and delta chi2 = 3.171 (df 1) give p = 0.0446 and p = 0.0750 (rounds to 0.07), which match the printed values. Table 1 means and standard deviations were not tested because no sample size is printed for each variable, and the paper states that missing data were handled by maximum likelihood.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each correlation discrepancy was tested over two sources of slack: the half-unit rounding of r at two decimals (plus or minus 0.005) and the range of sample sizes allowed by the paper's printed counts. For the Grade 1 cell with mixed T1 and T2 variables, the admissible n runs from 140 to 143. The Grade 5 cell runs from 144 to 145. Within those bounds, none of the four printed star levels can be reproduced. Across the whole rounding interval the Grade 1 r = -0.17 cell stays at one star (p between 0.037 and 0.049), and it never reaches the printed double star. The one-tailed reading, which halves each p, leaves all four cells unmatched.

The sample-count discrepancy would close with a change of one digit, either 439 to 429 or a tens digit in one grade count, and the paper does not say which count is off. The nine later eliminations do not explain it. If the nine children eliminated at T2 were counted as exclusions from the 439, the sum would be 438 (derived), still not 439. The paper attributes all eliminations to missing values at T2, which are already inside the T1 counts, so no pre-T1 exclusion is stated.

The attrition discrepancy is a last-digit change: 3.55 for 3.54. The sensitivity to the denominator is nil, since no integer denominator from 100 to 200 yields 3.54 for 5 children. Truncation would give 3.54, but it would also give 2.09 for 3 of 143, which the paper prints as 2.10.

## Falsification Checks & Alternative Explanations

The most likely benign explanation for star mismatches is an unstated multiple-comparison correction. A correction raises p values, so it can only remove stars. It cannot produce the Grade 1 r = -0.17 double star, because its unadjusted p (0.042) is already above 0.01. For the Grade 3 cell printed with no star, a correction would need a factor of at least 4,300, far more than the 78 cells in that grade. For the other two printed single stars, a correction could in principle move the p into the printed band, which is why the test of a uniform method across the whole table is needed. A Bonferroni threshold over each grade's 78 cells would leave at least 55 of the 182 printed double-star cells unmarked, even at the most favorable rounding and sample size (16 of 57 in Grade 1, 12 of 65 in Grade 3, 27 of 60 in Grade 5). No standard method applied to the whole table therefore reproduces its printed stars, so the mismatches are not explained by one uniform correction. The remaining 230 cells agree with unadjusted thresholds.

The correlation test is applied with the paper's stated two-tailed convention. No covariates are named for these bivariate correlations, so no partial correlation is assumed. The sample size used for each cell is the smallest admissible value, which favors the paper: a larger n would make the p values smaller and further from the printed stars.

For the count discrepancies, the alternatives considered were a pre-T1 exclusion (not named), a different T1 denominator (no integer fits 3.54%), and an error in one printed count. The figure 439 appears in the abstract, the introduction and the Participants paragraph, so it is not confined to the abstract, and the audit does not assign the gap to any one count. The text also contains a standardized beta with the inequality p < 0.08 for one cross-lagged path. Such an inequality carries no standard error, so it is recorded as untestable rather than sealed.

A separate count is reported but not sealed. The Grade 5 girls fall from 73 at T1 to 71 at T2, yet only one child is eliminated in that grade (145 to 144). That implies the boy count rises from 72 to 73. The paper prints no boy count, so no kernel mode can test the gap, and it is listed as inconclusive in the inventory.

## Limitations & Scope of Verdict

This audit used the article's full text in PMC JATS form. No raw data, analysis code, covariance matrix or supplementary file was retrieved, and none is listed by the article. The structural equation paths and their standard errors are not printed, so the cross-lagged results in the abstract were not recalculated. Table 1 summary statistics were not tested because the sample behind each value is not printed. The sealed discrepancies are arithmetic and printed-value checks; they do not show why the values differ, and the audit makes no claim about the cause. Every number stated here was computed from the printed values, and the derived values are marked as derived. The verdict covers only the checks listed above.
