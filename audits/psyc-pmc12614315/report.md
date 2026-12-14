# Audit Report: Cultural influences on camouflaging and autistic burnout: Examining the experiences of Latino autistic young adults.

- Work ID: `psyc-pmc12614315`
- Track: `psych-behavior`
- DOI: `10.1177/13623613251380340`
- PMCID: `PMC12614315`
- Journal: Autism : the international journal of research and practice


## Target Work & Canonical Source Anchors

- `pmc_pmc12614315` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12614315&retmode=xml` (SHA-256: `b4c8a5eab518bf6057702e6df3acc98cb372c12f6e70ef94144d35116f8ba250`)

The target is a pilot cross-sectional study in the journal Autism (cached publication date 2025-10-24; DOI 10.1177/13623613251380340). It examines camouflaging (CATQ), autistic burnout (ABSI), acculturation, Mexican American cultural values (MACVS), adaptive functioning (ABAS-3), depression (PHQ-9), and anxiety (GAD-7) in 56 Latino young adults aged 18 to 25 with autism spectrum disorder who were enrolled in the ¡Iniciando! la Adultez program. The cached JATS full text contains five tables and no figures. Table 1 gives participant demographics, Table 2 gives descriptive statistics, Table 3 and Table 4 give correlation matrices, and Table 5 gives regression results. The sample size of 56 is stated consistently across the text and the tables. The text reports a power analysis that names 55 as the required sample size for one predictor at f squared = 0.15, alpha = 0.05, and power = 0.80. That value was reproduced by this audit: a noncentral F calculation with lambda equal to f squared times N gives power of 0.805 at N = 55 and 0.798 at N = 54 (computed).

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 categorical counts and printed percentages, the Table 5 t and F statistics with their printed p values, and three correlation significance statements in the Results text. The text statement is quoted verbatim: "r = .31, p < .05 and r = .29, p < .05, respectively", and the second statement reads "(r = −0.34, p < 0.05)". The Table 1 caption reads "Table 1. Participant demographics (N = 56)". The regression table caption reads "ABSI and CATQ total scores predicting outcomes." Each claim was tied to its verified source locator. The analysis section states "All reported p-values were two-tailed." Degrees of freedom were taken from the printed overall-model F(2, 54), since the text does not state them separately.

## Deterministic Forensic Verification

Sixteen checks were sealed, and all sixteen returned REPRODUCED_CLEAN. Three are contingency checks on Table 1 counts with printed percentages, using denominators equal to N = 56: gender (13 female, 42 male, 1 other, printed 23, 75, and 2 percent), educational attainment (7, 46, and 3, printed 13, 82, and 5 percent), and living situation (50, 4, and 2, printed 89, 7, and 4 percent). Each set sums to 56 and every printed percentage reproduces at its printed precision. The contingency kernel was run on one-row tables because these are single-sample distributions.

Eight are nhst checks on the Table 5 t statistics with 54 degrees of freedom. The recomputed two-tailed p values are 0.00397 (conceptual, printed 0.004), 0.00974 (social, printed 0.010), 0.00601 (practical, printed 0.006), 0.00469 (global adaptive composite, printed 0.005), 0.00482 (GAD-7, printed 0.005), 0.01800 (DERS-SF, printed 0.018), 0.13435 (ABSI to PHQ-9, printed 0.134), and 0.15284 (ABSI to GAD-7, printed 0.153). Two are nhst checks on the overall-model F statistics: F(2, 54) = 4.70 gives p = 0.01313 (printed 0.013) for PHQ-9, and F(2, 54) = 5.58 gives p = 0.00627 (printed 0.006) for GAD-7. Three are correlation checks in which the recomputed two-tailed p from r and N = 56 is 0.0201 for r = .31, 0.0302 for r = .29, and 0.0104 for r = −0.34. Each is below the stated 0.05 threshold. Degrees of freedom are N − 2 = 54 in each case.

Degrees of freedom of 53 were also tried, because a two-predictor model with an intercept and N = 56 would have 53 residual degrees of freedom. For every t row listed above, the rounded p value is the same at 53 and 54. The critical values for N = 56 are r = 0.263 at alpha 0.05 and r = 0.341 at alpha 0.01 (computed). The text-cited correlations and the single-starred r = −0.34 in Table 4 are consistent with those thresholds. Only these spot-checked entries were tested against the thresholds; the remaining asterisks in Tables 3 and 4 were not reviewed one by one.

No figure images were read. No supplementary files were found. Raw data are stated to be available on request and were not accessed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Several printed values do not reproduce, and they were recorded without being counted. The overall-model F p values for the conceptual, social, practical, global composite, and DERS-SF rows differ from the recomputed values by 0.001 to 0.002 (recomputed 0.0150, 0.0288, 0.0220, 0.0177, and 0.0304, against printed 0.016, 0.030, 0.023, 0.019, and 0.031). None of these changes a significance decision at alpha 0.05. The CATQ coefficient for PHQ-9 has a printed t of 2.59 and a recomputed two-tailed p of 0.0123 at 54 degrees of freedom. The rounding interval of the printed t (2.585 to 2.595) gives p between 0.0122 and 0.0125, so the printed 0.013 is not reproduced. This does not change the decision either.

The overall-model R-squared column does not match the printed F statistic under the standard relation R-squared = 2F / (2F + df) for an ordinary least squares model with two predictors. For the conceptual row, F = 4.54 implies R-squared = 0.144 at 54 degrees of freedom, against the printed 0.13. Across 50 to 56 degrees of freedom the implied value stays between 0.140 and 0.154. Other rows show the same direction: social implies 0.123 against 0.10, practical 0.132 against 0.11, global composite 0.139 against 0.13, PHQ-9 0.148 against 0.12, and DERS-SF 0.121 against 0.10. The GAD-7 row implies 0.171 against 0.18. Stated the other way, a printed R-squared of 0.13 with 54 degrees of freedom would correspond to F = 4.03 (computed). No kernel check type covers a multi-predictor R-squared against its F statistic, so this lead was not counted and is flagged for review.

Table 1 employment and marital percentages do not round from the printed counts under the usual rule. Employment counts of 24 and 17 correspond to 42.9 and 30.4 percent (printed 42 and 31), and marital counts of 3 and 2 correspond to 5.4 and 3.6 percent (printed 6 and 3). The printed percentages in each group sum to 100, which is consistent with rounding to a total of 100. The largest miss against a rounding interval is 0.36 points: 42.86 lies 0.36 points above the interval of 41.5 to 42.5 implied by a printed 42. These rows were not run as kernel checks, and the pattern was not counted.

## Falsification Checks & Alternative Explanations

The Table 2 subscale means add to their printed totals, which is an exact identity for these sums: 17.99 + 18.09 + 28.31 + 20.74 = 85.13 for the ABSI, 38.52 + 37.48 + 36.09 = 112.09 for the CATQ, and 23.03 + 18.44 + 16.79 = 58.26 for familism. The Mexican American values mean of 121.27 is within rounding of the sum of its component means (computed). These identities are consistent with the printed values and are not discrepancies.

The Table 2 mean of 17.99 for the ABSI exhaustion subscale is not reachable as an integer sum divided by 56, since the nearest values are 17.98 and 18.00 (computed). That would be an arithmetic impossibility only if the subscale is an integer item sum with complete data for all 56 participants. The scoring rule and the missing-data handling are not described, and the stated seven-point scale does not obviously match the subscale maxima of 28 and the total maximum of 140. The claim therefore cannot be settled from the text, and it was not counted.

The text gives the familism support standard deviation as 5.56, while Table 2 gives 5.57. This is a single-cell difference within rounding and was not counted.

## Limitations & Scope of Verdict

The verdict covers the sixteen sealed checks only: Table 1 categorical counts and printed percentages, the Table 5 t and overall-model F p values, and three correlation significance statements. The Table 5 R-squared values, the adjusted regression models, and the correlation coefficients in Tables 3 and 4 were not recomputed beyond the checks listed. The discrepancies described above are recorded and not counted, including the R-squared lead, which is the one most in need of review by the author or an independent reviewer. The verdict does not address the instruments, the recruitment of a treatment-program sample, or the causal and cultural interpretations in the Discussion. The pilot design, the absence of multiple-comparison correction, and the stated exploratory status are noted in the paper and are not evaluated here.
