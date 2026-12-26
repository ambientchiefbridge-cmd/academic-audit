# Audit Report: Social functioning in Chinese college students with and without schizotypal personality traits: an exploratory study of the Chinese version of the First Episode Social Functioning Scale

- Work ID: `educ-pmc3653910`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0061115`
- PMCID: `PMC3653910`
- Journal: PLoS One (2013)

## Target Work & Canonical Source Anchors

- `pmc_pmc3653910` (`jats_xml`): cached PubMed Central full-text XML for PMC3653910 (the cached copy is the source for every quote in this report).

The study validates a Chinese version of the First Episode Social Functioning Scale (FESFS), a self-report measure of community functioning, in 1576 first-year college students from three Chinese cities. The sample is split at random into Sample A (n = 761, exploratory factor analysis with principal components and varimax rotation) and Sample B (n = 815, confirmatory factor analysis in LISREL 8.7, the Pearson correlations with the Schizotypal Personality Questionnaire, and the comparison of students with and without schizotypal personality features). The authors report a 32-item and then a 27-item six-factor solution, a total-scale Cronbach alpha of .89, and a CFA chi-square of 1097.53 with 309 degrees of freedom.

The article lists no supplementary file in the cached record. Figure 1 (the structural equation diagram) was not retrieved, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited statements are the following. Each is quoted from the cached XML.

1. Fit of the six-factor model: "Minimum fit function chi-square was 1097.53, with 309 degrees of freedom." and "(CFI = 0.93, RMSEA = 0.058)".
2. Sample sizes of the split: "Sample A, n = 761" and "Sample B, n = 815", with the Pearson correlations stated to use Sample B.
3. Correlations between SPQ subscales and total with the six social-functioning factors (Table 2), with the stars defined as "* : p<0.05; ** : p<0.01."
4. The text statement: "SPQ total score correlated significantly with social functioning factors, except for family and friend."
5. The group comparison: "66 participants were classified as individuals with schizotypal personality features (top 10th percentile on SPQ total scores) and 70 were classified as without". Table 3 is headed "non-SPD (n = 66) SPD (n = 70)".

## Deterministic Forensic Verification

Twenty-four checks were sealed. Twenty-three are Pearson correlations from Table 2, each recomputed from r and N = 815 with df = 813 (N minus 2, using the printed Sample B size). One check compares the printed group sizes in the text with Table 3. Printed values are the coefficients, stars, group sizes and means. Derived values are marked as computed.

**Table 2 correlations (24 run, 23 sealed and reproduced, 1 not sealed).** With N = 815, two cells do not have the star level that their r implies:

- SPQ_total with SF_Family and friends, r = -0.074, no star. Two-tailed p = 0.0347 at N = 815 (computed), so one star would be expected. This row is not sealed because it depends on an N the paper does not print. The Methods exclude cases with missing age, gender or social-functioning items, and say nothing about missing SPQ answers. With r taken as printed, every one of the 24 star levels in the table, including this one, is reproduced at any N from 613 to 662 (computed). At N = 660, for example, r = -0.074 gives p = 0.057. The paper's own group sizes point the same way: 66 participants are called the top 10th percentile, which corresponds to about 660 people.
- SPQ_cognitive perceptual with SF_Interpersonal, r = -0.100, printed with one star. Two-tailed p = 0.0043 (computed), which satisfies the one-star footnote (p < 0.05) and would also satisfy the two-star footnote (p < 0.01). At N from 613 to 662 the same r gives a p just above 0.01, which matches the single star (computed). The sealed check tests p < 0.05, which holds at both sizes.

The other 22 cells, including the 14 cells printed with two stars, agree with their printed star levels. The cell with the smallest margin is SPQ_cognitive perceptual with SF_School, r = -0.090, printed with one star: two-tailed p = 0.0102 (computed), which sits just above the two-star threshold. It is consistent with one star and was sealed as REPRODUCED_CLEAN.

**Group comparison (1 discrepancy).** The text assigns 66 participants to the group with schizotypal personality features and 70 to the group without. Table 3 prints n = 66 for the non-SPD group and n = 70 for the SPD group. The same comparison is described in both places, so the two counts are the same quantity and differ by 4 (computed). The check is recorded as CLAIM_CONSISTENCY_MISMATCH. The text, Table 3 and the Discussion all say that the SPD group had lower scores, so only the group sizes are exchanged. The paper does not show which assignment is correct.

**Table 3 t values (not sealed).** Each printed t value falls inside the rounding bounds of the printed means and standard deviations under both a pooled (Student) and a Welch variant, using n = 66 and n = 70 as labelled (computed). For example, the family and friends comparison gives a Welch t of 1.67 at the point estimates, with rounding bounds 1.49 to 1.84 (computed), which contain the printed 1.58. The paper does not name the t-test type, and no degrees of freedom are printed. Under the pooled variant, the degrees of freedom would be 134 (computed from the printed group sizes), and the printed p values follow from the printed t values at that df: p = 0.116 for t = 1.58, 0.0017 for t = 3.20 and 0.030 for t = 2.20 (computed). Because the test type is not stated, these rows were not sealed.

**CFA fit (not sealed; unstated inputs).** The printed RMSEA of 0.058 does not reproduce at the stated Sample B size of 815. From the printed chi-square 1097.53 and df 309, the RMSEA is 0.056 at N = 815 with either N minus 1 or N in the denominator, and its 90% confidence interval is 0.052 to 0.060 (all computed). The printed value and its printed interval (0.054 to 0.062) instead reproduce at N between about 747 and 773 (computed from the RMSEA bounds 0.0575 to 0.0585). The Sample A size is 761. The df of 309 is consistent with a 27-item, six-factor correlated model (378 moments minus 69 free parameters, computed). The paper prints the minimum fit function chi-square and does not say which chi-square or which N the software used for RMSEA, so the 0.002 difference depends on unstated choices and was not sealed.

**Other printed values checked by hand (not sealed).** The sample arithmetic reconciles: 761 + 815 = 1576, 745 + 757 + 74 = 1576, and 1499 of 1576 is 95.1% (all computed). The factor item counts in the Discussion (7, 5, 5, 4, 3 and 3) sum to 27 and match the factor assignments in Table 1 (computed). The item deletions (34 to 32, then 27) agree with the text. The factor alpha values agree between the Results and the Discussion. The loadings in Table 1, the KMO value, the Bartlett chi-square, the alpha values, CFI and SRMR cannot be recomputed because the item covariances, baseline model chi-square and residual matrix are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed inputs (Table 2 coefficients with N = 815, and the group sizes in the text and in Table 3) and the one discrepancy that was sealed.

For the family and friends correlation, the sensitivity test is the sample size. At N = 815 the two-tailed p is 0.0347 and the one-tailed p is 0.0173 (computed). At N of 662 or less the two-tailed p is above 0.05 (computed), and the whole table then fits its printed stars.

For the group comparison, the counterfactual is an exchange of the two sizes. If the Table 3 headers are correct, the text should give 70 for the SPD group and 66 for the other group; if the text is correct, the header sizes should be exchanged. In either case the SPD group has the lower means, so the direction of the comparison is unchanged. The printed t values stay within rounding bounds with the sizes exchanged, because 66 and 70 are close.

For the CFA fit index, the sensitivity is the sample size in the RMSEA denominator. The printed 0.058 would require N near 760, and the stated 815 gives 0.056. The difference of 0.002 leaves the printed conclusion (RMSEA below 0.06) unchanged under either value.

## Falsification Checks & Alternative Explanations

The sealed correlation checks carry the methods quote "To examine the validity of the scale, we conducted Pearson correlation analysis between SPQ scores and FESFS scores using data obtain in Sample B." The paper names no covariates for the correlations, so no adjustment was tested.

Alternative explanations considered:

- A one-tailed reading of the family and friends correlation. It gives p = 0.0173 (computed), still below 0.05.
- A multiple-comparison correction across the 24 cells. Benjamini-Hochberg gives an adjusted p of 0.0438 (computed) and Holm gives 0.208 (computed). Neither correction reproduces all of the printed stars, so neither is treated as the paper's method.
- A different sample size for the correlations. The text states Sample B (n = 815) but prints no count of students with complete SPQ data. An N from 613 to 662 reproduces all 24 star levels (computed), so the family and friends row is not sealed.
- A different sample size for the CFA. The Methods state Sample B. The printed RMSEA is consistent with about 760 cases, close to Sample A, but the paper does not say the CFA used Sample A.
- A size swap in the group comparison. Either the text or the Table 3 header could hold the error, and the paper does not show which.

The sealed group-size discrepancy is not explained by rounding, since the difference of 4 exceeds the two half-units of 0.5 that integer counts allow.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on one of the 24 sealed checks: the group sizes that differ between the text and Table 3 (tier 2, does not affect the headline). The other 23 sealed checks are Table 2 correlations whose printed significance statements hold at the stated Sample B size. The finding was not reviewed against the authors' data, which the cached record does not contain.

The verdict does not cover the CFA fit statistics beyond the RMSEA check described above, the factor loadings, the reliability coefficients, the exploratory factor analysis statistics, the t-test rows of Table 3 (test type not named), the figure of the structural model (not retrieved) or the Discussion's literature comparisons. The cached record lists no supplementary file, and no file was downloaded for this audit.

The study is an exploratory validation in a non-clinical student sample, and the paper says so. Results here concern only whether the printed statistics agree with each other.
