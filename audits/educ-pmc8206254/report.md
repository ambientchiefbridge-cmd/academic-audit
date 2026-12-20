# Audit Report: Associations between school enjoyment at age 6 and later educational achievement: evidence from a UK cohort study

- Work ID: `educ-pmc8206254`
- Track: `education-policy`
- DOI: `10.1038/s41539-021-00092-w`
- PMCID: `PMC8206254`
- Journal: NPJ Science of Learning

## Target Work & Canonical Source Anchors

The target is an observational analysis of the Avon Longitudinal Study of Parents and Children (ALSPAC), published in NPJ Science of Learning in 2021. It relates school enjoyment reported at about age 6 to age-16 GCSE outcomes. The analysis uses 12,135 children alive at one year with data on sex, month of birth and ethnicity, filled in by multiple imputation (100 datasets, chained equations). The complete-case sample is 2,544 children. The only canonical source is `pmc_pmc8206254` (JATS XML). The study has no trial registration number, so no registry source applies. The precheck lists two supplementary files and one linked code repository. None of these was in the cached sources, so none was examined. The precheck recorded no retracted references and no prior scrutiny notices.

Rows run in this bundle: 16 Table 1 blocks (eight variables, each before and after imputation). Rows sealed: 13. The three post-imputation blocks for ethnicity, social class and opinion of teacher were run and not sealed, for the reasons given in the verification section.

## Audited Claims & Verbatim Quotes

Claim 1, sample flow. The text gives a complete-case sample of 2,544 ("giving a complete case sample of 2544") and an imputed sample of 12,135 ("giving an imputed sample size of 12,135"). The text also gives 9,591 children with at least one missing value, and 9,591 + 2,544 = 12,135 by arithmetic.

Claim 2, Table 1 counts and percentages. Table 1 gives counts and percentages for school enjoyment, sex, month of birth, ethnicity, social class, maternal education, school year and opinion of teacher. Each variable appears once for the complete-case sample (n = 2,544) and once for the imputed sample (n = 12,135). The table also gives the number missing for each variable out of 12,135.

Claim 3, regression estimates. Table 3 and Table 4 give linear and logistic estimates for school enjoyment with 95% intervals and p-values in three models. The model 3 estimate for children who enjoyed school is 14.41 (95% CI 6.90 to 21.93) GCSE points.

Claim 4, a text percentage. The Results state that "63% had a measure of school enjoyment." Table 1 gives 6,816 missing of 12,135 (56%) for the school enjoyment variable.

Claim 5, interval signs in the text. The Results paragraph on linear regression gives negative lower bounds for two mixed-enjoyment intervals. Table 3 prints positive lower bounds for the same rows.

## Deterministic Forensic Verification

Sealed checks (supplement_conservation, denominator_conservation, each sealed as REPRODUCED_CLEAN, n = 13):
- Pre-imputation, n = 2,544: school enjoyment 142 + 363 + 2,039; sex 1,160 + 1,384; month of birth (twelve months, total 2,544); ethnicity 2,460 + 84; social class 420 + 624 + 706 + 794; maternal education 454 + 912 + 740 + 438; school year 535 + 1,567 + 442; opinion of teacher 12 + 101 + 698 + 1,733. All eight sums equal 2,544.
- Post-imputation, n = 12,135: school enjoyment 762 + 1,940 + 9,433; sex 6,254 + 5,881; month of birth (twelve months, total 12,135); maternal education 3,525 + 4,245 + 2,775 + 1,590; school year 2,562 + 7,413 + 2,160. All five sums equal 12,135.

Every printed percentage in these 13 blocks reproduces at its printed precision when computed as count divided by the block denominator. For example, 2,039/2,544 = 80.15% and 9,433/12,135 = 77.7%.

Blocks run and not sealed:
- Post-imputation ethnicity: counts 11,524 + 611 = 12,135. The printed 94.97% for white participants differs from 11,524/12,135 = 94.965%, which rounds to 94.96%. The miss is 0.01 point. Because one printed percentage does not reproduce, the block is not sealed.
- Post-imputation social class: counts 2,485 + 3,573 + 3,001 + 3,076 = 12,135. The printed 20.47% for class IV and V differs from 2,485/12,135 = 20.478%, which rounds to 20.48%. The miss is 0.01 point. The block is not sealed for the same reason.
- Post-imputation opinion of teacher: counts 109 + 538 + 3,566 + 7,920 = 12,133. The block is two short of the printed 12,135. The printed 4.44% for "Sometimes" differs from 538/12,135 = 4.43%. The block is not sealed (see the falsification section).

Missingness percentages in the Table 1 header rows (for example 2,126 of 12,135 = 17.5% for GCSE points, printed 18; 6,816 of 12,135 = 56.2%, printed 56; 67 of 12,135 = 0.55%, printed 1) reproduce at printed precision when computed by hand. No kernel check is sealed on them.

Regression estimates (Tables 3 and 4). The kernel can test regression estimates only when a standard error or t statistic is printed, and neither is printed here. Instead, the standard error was derived by hand from each printed interval, and an approximate p-value was computed. For Table 3 Model 1 mixed enjoyment, the implied p is 0.015 (printed 0.015). For Model 2 mixed enjoyment it is 0.044 (printed 0.044). For Model 3 mixed enjoyment it is 0.125 (printed 0.125). For Table 4 Model 1 mixed enjoyment it is 0.032 (printed 0.031); this derived value is an approximation from rounded endpoints and the row was not sealed. For Table 4 Model 3 mixed enjoyment, the implied p ranges from 0.213 to 0.252 across the rounding of the printed endpoints, which contains the printed 0.226. These derived values were not sealed.

Text checks. The text's 78%, 16% and 6.3% (both, one and neither questionnaire, imputed sample) match Table 1's 77.7%, 16.0% and 6.28% at rounding. The text's 82% with a GCSE measure matches the GCSE missingness of 18%. The text's 64% higher odds (OR 1.64) matches Table 4.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under audit is the sample accounting that the regression tables rely on. The complete-case sample (2,544) and the imputed sample (12,135) are the denominators for every block in Table 1. The thirteen sealed blocks conserve exactly, so the printed counts give no sign that a category was dropped from either sample. A denominator other than 12,135 would not conserve the post-imputation school enjoyment, sex, month, maternal education or school year blocks, so 12,135 is the only denominator that conserves all five.

Rounding bounds. For the school enjoyment category with 2,039 of 2,544, the value is 80.149%, which lies inside the half-unit interval [80.145, 80.155) for the printed 80.15. For the post-imputation mixed-enjoyment category with 1,940 of 12,135, the value is 15.987%, which lies inside [15.95, 16.05) for the printed 16.0. For the post-imputation white category, the value 94.9650% sits 0.00003 point below the lower edge of the interval for the printed 94.97, so it misses by a margin that is far under the 0.2-point threshold but still a miss.

Sensitivity of the opinion-of-teacher block. If the post-imputation denominator were 12,133, the block would conserve, and the printed percentages for the three categories other than "Sometimes" would reproduce. At 12,135, the printed 4.44% for "Sometimes" implies 539 children, and the printed 65.27% for "Always" is consistent with either 7,920 or 7,921. Using 539 and 7,921 gives a sum of 12,135. These implied counts are derived from the printed percentages and are not printed in the paper.

## Falsification Checks & Alternative Explanations

Opinion-of-teacher shortfall. Four readings are open. First, the imputed sample may have two fewer children for this variable, with the table total unchanged, which the paper does not state. Second, one or two cells may carry a typo; the percentages point to 539 for "Sometimes" and to 7,921 for "Always". Third, the denominator may be 12,133 for this variable. The paper states an imputed sample of 12,135 and does not describe any exclusion from the imputation. Under the third reading the block reconciles within tolerance. A fourth reading applies to every post-imputation block. With 100 imputed datasets, the post-imputation counts are most likely averages across datasets, rounded to whole children, while the printed percentages are computed before that rounding. Four rounded category counts can drift from the total by up to 2 (4 x 0.5), which covers the shortfall of two. The same rounding covers the 0.01-point misses: the printed 94.97% needs an average count of at least 11,524.0 (0.94965 x 12,135), and the printed 20.47% needs an average count of 2,484.5 to 2,484.6, both of which round to the printed counts of 11,524 and 2,485. The paper does not state how the imputed counts were pooled, so this reading is not confirmed. The block is therefore listed here and is not sealed as a substantive check.

The 63% text figure. The methods derive the three-category school enjoyment variable from two questionnaires at ages 6 and 6.5, and say that complete-case analysis excluded children missing either measure. The Table 1 missingness of 6,816 (56%) is consistent with that definition, which leaves 44% with both measures. The Results sentence "63% had a measure of school enjoyment" uses a phrase the paper does not define. A definition of "had a measure" as at least one questionnaire would give a different share. The pair is listed here and is not treated as a contradiction.

Interval signs. The Table 3 lower bounds for mixed enjoyment in Models 1 and 2 are printed as 2.42 and 0.22, and their printed p-values (0.015 and 0.044) are consistent with positive lower bounds. The text prints them with minus signs. The table is internally consistent, so the text sign is treated as a typographic difference.

Rounding displays. The text gives the Model 3 odds ratio as 1.29 (0.99, 1.7), while Table 4 prints 1.67 for the upper bound. This is a display rounding difference and is listed for completeness.

Discrepancies seen and left out of the checks, collected here:
- Opinion-of-teacher post-imputation count shortfall of two (described above).
- Post-imputation ethnicity and social class percentages, each 0.01 point from the rounding interval, and the Sometimes percentage (4.44 printed, 4.43 computed).
- The 63% text figure against the 56% missingness in Table 1.
- Two minus signs in the text that the table does not carry.
- Rounding display differences for the Model 3 odds ratio upper bound.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers 13 count-sum reconciliations in Table 1. It does not verify the regression estimates, the multiple imputation procedure (100 datasets from chained equations, which the paper does not reproduce), the GCSE point scores, the interaction tests, or the supplementary tables. Figure 1 was not digitized, and no value was taken from a figure image. The linked code repository and the supplementary files were not examined.

Values in this report come from three sources. Printed values are the counts, percentages, intervals and p-values in the text and tables. Derived values are sums, recomputed percentages, implied standard errors and approximate p-values from printed intervals, and implied counts from printed percentages. These derived values are marked as derived where they appear.

This report makes no claim about the reasons for any discrepancy. The two open items, the opinion-of-teacher shortfall and the 63% figure, are stated as unresolved against the paper's own definitions.
