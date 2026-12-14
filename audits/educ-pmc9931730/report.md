# Audit Report: Examining the validity of the polish short form version of the self-regulated learning-sport practice survey among competitive athletes

- Work ID: `educ-pmc9931730`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1132608`
- PMCID: `PMC9931730`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9931730` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9931730&retmode=xml` (SHA-256: `eee5f21be86500c9b269df0564d003315795d9b479b8043a5534f0ac2465c186`)

The target is a validation study of the Polish version of the 14-item Short Form Self-Regulated Learning for Sport Practice survey (SRL-SP), with 10 metacognitive items and 4 motivational items. The paper reports a confirmatory factor analysis, Spearman correlations with three related scales, and a comparison of four competitive levels. The sample is printed as 324 athletes in the Participants section. The audit used the cached JATS XML of the article. Table 1 prints item means, SDs, SEs, variances, and loadings; Table 2 prints subscale means and Dunn post-hoc statistics; Table 3 prints Spearman correlations.

Every value in this report is printed in the paper, or derived by the auditor from printed values. No values were read off figure images, since the article has no figures in the cached source.

## Audited Claims & Verbatim Quotes

The audit tested three printed statistical claims and their stated sample size:

- Sample size (Participants): "We recruited 324 Polish athletes ( M age = 21.4, n females = 144, n males = 180) from diverse sports"
- Metacognitive Kruskal-Wallis (Results): "A one-way Kruskal-Wallis ANOVA for metacognitive scores was significant, H ( n = 3, 324) = 15.58, p = 0.001, partial eta-square = 0.05."
- Motivational Kruskal-Wallis (Results): "A one-way Kruskal-Wallis ANOVA for motivational scores was significant, H ( n = 3, 324) = 23.22, p < 0.001, partial eta-square = 0.07."
- Item row (Table 1, printed): "1. I try to understand the goal of a practice task before I do it. 5.50 1.33 0.07 1.77 0.56"

The Methods describe the test as "Kruskal-Wallis ANOVA and post-hoc Dunn tests" across four competitive levels.

## Deterministic Forensic Verification

Three checks were run and all three reproduce. The first is a `grimmer` check on item 1 of Table 1 (mean 5.50, SD 1.33, n = 324, integer 1 to 7 scale). The mean and SD are arithmetically feasible at that sample size. The second and third are `nhst` chi-square checks on the two Kruskal-Wallis statistics with df = 3 and the stated total of 324. The metacognitive H of 15.58 gives a chi-square tail p of 0.0014 (derived), which rounds to the printed 0.001. The motivational H of 23.22 gives p of about 0.00004 (derived), consistent with the printed p < 0.001. The df of 3 printed in the text equals the number of groups minus one (four levels), which is the Kruskal-Wallis convention. The nhst df-to-sample-size rule in the desk kernel assumes an ANOVA-style N minus groups df, so it was not applied to these two checks; the paper's own df is consistent with the four-level design.

The partial eta-square values are consistent with H / (N - 1). The metacognitive value is 15.58 / 323 = 0.048 and the motivational value is 23.22 / 323 = 0.072 (derived), which round to the printed 0.05 and 0.07. The paper labels these "partial eta-square"; the formula that reproduces them is the epsilon-squared form used for Kruskal-Wallis, so the label is noted here without being counted.

Further arithmetic checks that all passed (derived): a GRIM pass on all 14 printed item means at n = 324 gave zero failures; the printed SEs match SD / sqrt(324) within rounding bounds for all 14 items; the printed variances match the squared SDs within rounding; the average-score columns in Table 2 match the total score divided by 10 (metacognitive) or 4 (motivational) for all eight rows; the printed totals 54.34 and 22.68 are attainable with 324 integer totals (17606 and 7348, derived); the AVE values from the CFA loadings are 0.351 and 0.446 (derived), matching the printed 0.35 and 0.45.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counterfactual value is asserted, because no check failed. The sensitivity question was whether the printed rounding could hide an inconsistency. For the item SE, the printed SD of 1.17 for item 6 gives SD / 18 between 0.0647 and 0.0653 (derived), so the printed SE of 0.06 is consistent only at the lower end of the rounding interval. This is within the stated bounds and is not counted. For the Kruskal-Wallis checks, the p values are far from the 0.05 and 0.001 thresholds, so rounding of H does not change any printed decision.

## Falsification Checks & Alternative Explanations

The most important alternative reading concerns the Dunn post-hoc p values in Table 2. Recomputed from the printed z statistics with an unadjusted normal tail, the one-sided p values match all 12 printed entries to rounding (derived). The two-sided values differ: the metacognitive Regional-National comparison (z = -1.900) would have two-sided p of about 0.057, the metacognitive National-International Elite comparison (z = -1.914) about 0.056, and the motivational National-International Elite comparison (z = -1.665) about 0.096 (all derived). The Results text describes the metacognitive Regional-National and National-International Elite differences and the motivational National-International Elite difference as significant. The paper does not state a one-sided test, and it does not state a multiplicity correction, so the printed p values match a scheme the paper does not rule out. They are recorded here and not counted.

A second alternative is a sample size other than 324 for the correlations. Table 3 does not print its own n, and the Spearman stars were recomputed with a normal approximation at n = 324 (derived).

Discrepancies not counted (recorded for the reader, excluded from `checks`):

1. Table 1 unrotated proportion. The metacognitive unrotated sum of squared loadings is printed as 4.82, which over 14 items gives 0.344 (derived), while the printed proportion is 0.35. The motivational and cumulative values are consistent with the 14-item denominator. The 4.82 figure appears to come from a different (exploratory) basis than the AVE, so this single cell is not counted.
2. Table 3 significance stars. Using n = 324, the printed Age-MCS correlation of 0.15 with one star has an approximate two-sided p of 0.006, which the footnote would place at two stars. The AOF-MCS correlation of -0.16 has approximate p of 0.004. The decision at the 0.05 level is unchanged, so these are not counted.
3. Table 3 borderline entries. The Age-Metacognitive correlation of 0.11 has approximate p of 0.047 and carries no star; the printed rounding of rho cannot decide that boundary. The AOF-Motivational R-squared is printed 0.06 beside rho 0.26, which would give 0.07 (derived), a borderline rounding case.
4. Table 3 numbering. The row label "21." appears twice (AOD and AOP).

## Limitations & Scope of Verdict

The audit used only the cached JATS XML: printed tables and text. The raw survey responses, the Supplemental Material, and the per-group sample sizes for Table 2 were not available. The Dunn D values (effect sizes) and the weighted grand means in Table 1 therefore could not be recomputed, and the Table 2 subgroup sizes are not printed. The CFA fit indices were not recomputed.

The verdict is REPRODUCED_CLEAN. Three checks were verified as clean, which meets the minimum of two. The verdict does not cover the one-sided Dunn reading or the multiplicity question, which are recorded above as scheme choices the paper does not state. The verdict is limited to arithmetic consistency of the printed values with the printed sample size and test statistics.
