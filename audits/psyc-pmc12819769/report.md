# Audit Report: The association between interoception and psychopathic traits.

- Work ID: `psyc-pmc12819769`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2025.1669147`
- PMCID: `PMC12819769`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12819769` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12819769&retmode=xml` (SHA-256: `88091075ef305e9074ca168b76499fc4158347f7a00d360f8b2ec896e602ac41`)

The article is an original research report on 114 community and college participants (62% women, mean age about 22) who took a social exclusion task (Cyberball) while skin conductance was recorded. Psychopathic traits were measured with the PPI-R. Analyses use the exclusion group. The JATS record gives received 2025-07-19, accepted 2025-12-11 and published 2026-01-07. The article has one table (Table 1, Pearson correlations and descriptive statistics) and two figures; the figures were not used for any value in this audit.

Sample counts printed in the text: 154 enrolled (Section 2.1); removals of 5, 1 and 2 participants; 114 "used"; 38 inclusion and 121 exclusion assignments; group sizes of 19, 21 and 73 (total 113) for the interoceptive profiles. The ANCOVA error degrees of freedom (109) imply a regression sample of 113 after the one non-binary participant is set aside for gender analyses. The assigned and enrolled counts do not reconcile, as shown below.

## Audited Claims & Verbatim Quotes

Checked statistics, all quoted from the cached JATS text:

- Gender differences on the three PPI-R dimensions, given as t tests (Section 3.1). Quotes are the t (107.90), t (111) for Self-Centered Impulsivity and t (111) for Coldheartedness.
- Three-group ANCOVAs on each dimension with gender as covariate (Section 3.3.2). Each F, df and p is quoted separately, for example "F (3,109) = 4.67, p = 0.004".
- Gender-by-inclusion and race-by-inclusion chi-squared tests (Section 2.2.2): "χ 2 (2) = 0.71, p = 0.700" and "χ 2 (6) = 6.44, p = 0.375".
- Regression coefficients for the mismatch score (Section 3.3.1): "Effects were not significant for Fearless Dominance (ß = 0.06, SE = 0.007, t = 0.68, p = 0.558)".
- Regression coefficients for body-sensation scores (Section 3.2), for Coldheartedness and Fearless Dominance.
- Participant counts (Sections 2.1 and 2.2.2): "A total of 154 participants were enrolled" and "N = 38 inclusion vs. N = 121 exclusion".

The Results text reports the body-sensation correlation with Coldheartedness as r = -0.20, p = 0.035. Table 1 prints -0.21 with one star. Both are retained in the hand checks below.

## Deterministic Forensic Verification

Seventeen kernel checks were sealed: fourteen nhst checks (twelve t and F tests with printed degrees of freedom, and two chi-squared tests) two regression_consistency checks on the mismatch regression (Fearless Dominance and Coldheartedness), and one participant-count check. Fifteen reproduce within the kernel's rounding tolerance. The Fearless Dominance row and the participant count do not reproduce and are sealed as findings. The regression rows use the normal reference, because the residual df of that regression is not printed; the t-reference alternatives are given below.

Printed values, recomputed p values and rounding ranges for the sealed checks, all from the printed statistic and df:

- t (107.90) = -3.13: recomputed two-tailed p 0.00225, printed 0.002.
- t (111) = -2.97: p 0.00365, printed 0.004.
- t (111) = -2.00: p 0.0479, printed 0.048.
- F (3,109) = 4.67: p 0.00415, printed 0.004. F (1,109) = 4.57: p 0.0348, printed 0.035. F (2,109) = 4.87: p 0.00942, printed 0.009.
- F (3,109) = 4.53: p 0.00494, printed 0.005. F (1,109) = 8.41: p 0.00451, printed 0.005. F (2,109) = 2.28: p 0.107, printed 0.107.
- F (3,109) = 3.04: p 0.0321, printed 0.032. F (1,109) = 9.03: p 0.00330, printed 0.003. F (2,109) = 0.09: p 0.914 at the printed F, and 0.909 to 0.919 across the rounding bounds of F, which includes the printed 0.913.
- chi-squared (2) = 0.71: p 0.7012, rounding band 0.6994 to 0.7029, printed 0.700. chi-squared (6) = 6.44: p 0.3757, band 0.3752 to 0.3763, printed 0.375.
- Regression, Coldheartedness (mismatch): t = 0.65, SE 0.020, beta 0.06. The rounding band 0.645 to 0.655 gives a two-tailed p of 0.5125 to 0.5189 under the normal reference used in the sealed record (0.514 to 0.520 under a t reference at df 108); the printed 0.516 lies inside both.
- Regression, Fearless Dominance (mismatch): t = 0.68, SE 0.007, beta 0.06. The rounding band 0.675 to 0.685 gives a two-tailed p of 0.4933 to 0.4997 under the normal reference used in the sealed record, and 0.4948 to 0.5011 under a t reference with df 106 to 111. The printed p is 0.558. This is a sealed finding.
- Participant count: 38 inclusion plus 121 exclusion is 159, against 154 enrolled. The gap is 5 people. This is a sealed finding.

Derived checks (not kernel-sealed, all computed by hand): the nine printed partial eta-squared values reproduce as F times its numerator df divided by (F times numerator df plus 109), to the printed decimals (for example 3 x 4.67 / (3 x 4.67 + 109) = 0.114). Cohen's d for the gender differences recomputes from the printed means and SDs with pooled SD: 0.570, 0.384 and 0.562 against printed 0.57, 0.38 and 0.56. Cohen's d for the pairwise group comparisons reproduces: over-reporting versus control 0.638 (printed 0.64) and over-reporting versus under-reporting 0.860 (printed 0.86). Both use the printed group SDs. The printed beta, SE and t of the two mismatch rows agree with each other: t times SE gives an unstandardized slope, and scaling by the predictor SD over the mismatch SD (1.45) gives standardized values of 0.063 (Fearless Dominance) and 0.060 (Coldheartedness), which round to the printed 0.06.

Rows run but not sealed, with the reason: the body-sensation regression rows (Coldheartedness t = -2.52, p = 0.013; Fearless Dominance t = -0.11, p = 0.911). Their residual df of 108 is derived from N = 113 and four predictors and is not printed, and the kernel requires a bound df. Under the normal reference the Coldheartedness p would be 0.0117, so those rows are not sealed on that reference; checked by hand at df 108 they give p 0.0132 and 0.909 to 0.917, which reproduce. Also not sealed: the Table 1 correlations (no n is printed for Table 1, so the df of the r test is not bound; the text value r = -0.20, p = 0.035 lies inside the band that rounding of r gives for n = 111 to 114), the gender t values (the group sizes are not printed), the regression F values (no df printed), and the standard errors printed to one significant figure (see limitations).

Counts for this report: 17 kernel checks sealed (15 reproduced, 2 findings). Derived and hand checks are listed above and are not part of that total.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The first finding is a single printed p value. The printed t of 0.68 and the printed beta and SE are internally consistent. Recomputing the p value at the printed t gives 0.498 at residual df 108 (t reference) and 0.497 under the normal reference. Over the rounding band of t (0.675 to 0.685) the t-reference p runs from 0.4948 to 0.5011 for df 106 to 111, and the normal-reference p runs from 0.4933 to 0.4997. Thus a p of about 0.50 is the value that the printed t supports under every reference tested. The printed value 0.558 would correspond to a t of about 0.59 at df 108. Integer multipliers used by standard multiplicity corrections (Bonferroni or Holm step-down) do not turn 0.498 into 0.558, and the methods apply Bonferroni correction only to pairwise group comparisons.

The residual df is not printed. It would be 108 for N = 113 and four predictors (gender and three traits), and the sealed record uses the normal reference because the t and normal p values agree to within 0.002 at df 106 or more. Adding age as a fifth predictor, as the Methods wording "age/gender" could indicate, gives df 107 and p 0.495 to 0.501 under the t reference. Using N = 111 (two participants with missing skin conductance) gives df 106 and p 0.495 to 0.501. In every case the printed p of 0.558 is outside the recomputed range. The headline finding for this coefficient is unchanged because both values are above 0.05.

The second finding is a count. An enrolled total of 159 would agree with the assignment, and it would also agree with the printed 61.6% women (98 of 159), which no whole number out of 154 gives. The analyses use the exclusion group only, so the enrolled total does not enter any test statistic.

## Falsification Checks & Alternative Explanations

For the participant count, removals were tested as an explanation. They lower the number assigned, so they cannot make it exceed the number enrolled. The Methods say participants are assigned to either the inclusion or the exclusion condition, so nobody is counted twice, and no later enrollment is described.

Alternative explanations checked for the sealed p value:

- A transcription error in the t value. The printed beta and SE imply a t of about 0.68 (0.00476 divided by 0.007 gives 0.68), so the t is not the mismatch.
- A different df. Residual df from 106 to 111 were each recomputed and give the same range.
- A multiplicity correction. Bonferroni or Holm step-down adjustment multiplies p by an integer (1 to 6 for these families), and 0.498 times any integer gives 0.498, 0.996 or a value capped at 1; none gives 0.558. The regression table does not state a correction.
- An adjusted or one-tailed test. The text reports two-tailed unadjusted t tests for this row. A one-tailed p at t = 0.68 would be about 0.25, which does not match either.

Items that could not be sealed, with the reason:

- Final sample. The text prints removals of 5, 1 and 2 participants and a final sample of 114. 154 minus 8 is 146. The analyses use the exclusion group, and 121 minus 8 is 113, which is also the total of the three profile groups. The paper does not state which group the removals came from, so the final count is not sealed.
- Mean age. The text gives mean age 22.12 for the 114 participants. Table 1 gives an age mean of 22.22 and does not print the n for its rows. The two values print the same quantity, but the sample of Table 1 is not stated, so the mismatch cannot be bound. Both values are reported.
- Gender percentage. "154 participants were enrolled (61.6% women)". No integer count of 154 gives 61.6%: 94 of 154 is 61.0% and 95 of 154 is 61.7%. The denominator of the percentage is not printed. Using 151 as a denominator, 93 of 151 gives 61.6%, which is only one example and is not claimed as the paper's value.
- Race percentages. The seven printed race percentages reproduce exactly when the denominator is 121 (counts 29, 27, 26, 16, 9, 11 and 3, which sum to 121). The printed exclusion group has 121 people, so the percentages may describe that group before removals, but the text attaches them to the sample of 114. No denominator of 114 reproduces the printed percentages.
- Gender t tests. The printed t values depend on the male and female group sizes, which are not printed. Using sizes implied by the 62% figure gives t between 1.97 and 2.00 for Self-Centered Impulsivity (printed 2.00) and 2.85 to 3.02 for Fearless Dominance (printed 3.13). These are inconclusive, not findings.
- Regression F values. The mismatch F of 3.32 with p = 0.006 and the body-sensation F of 5.88 are not bound, because their numerator and denominator df are not printed. At numerator df 4 and denominator df 106 to 109, F = 3.32 gives p 0.013; at numerator df 3 it gives p 0.023. Neither matches 0.006. Treated as a change F, the printed ΔR² of 0.109 with three added predictors and df 108 requires F of at least 3.9, so the printed F of 3.32 cannot be a change F under that df.
- Standard errors printed to one significant figure. For the Self-Centered Impulsivity body-sensation row (beta 0.37, SE 0.001, t 4.19), the SE rounding band spans a factor of two, so the t value cannot be tested. The same applies to the Fearless Dominance row (beta -0.01, SE 0.001).
- Bonferroni pairwise p values (0.029, 0.011 and 0.872). The covariate-adjusted error term is not printed, so the unadjusted p values cannot be recomputed.
- Group means and the overall mean. The weighted mean of the three profile groups (19, 21 and 73 with M = 155.29, 136.07 and 141.83) is 143.02, while Table 1 prints an overall Self-Centered Impulsivity mean of 142.86. The difference is 0.16. The paper does not state whether the group means are raw or covariate-adjusted, so this is inconclusive.
- Correlation between body sensation and Coldheartedness. The text gives r = -0.20 (p = 0.035) and Table 1 gives -0.21 with one star. The two differ by 0.01, which equals the sum of the rounding half-units. For n between 111 and 114, the rounding band for r gives p from 0.029 to 0.040, which includes 0.035.

## Limitations & Scope of Verdict

This audit covers the statistics printed in the text and in Table 1 of the cached JATS record. Raw data were not retrieved, and the paper states that the authors will make raw data available, and none was retrieved, so no record-level recomputation was possible. The figures were not used for any value; the figure legends contain alternative-text values that were not relied on.

Each sealed nhst check uses the printed statistic and its printed df. The two regression checks use the normal reference, with the t-reference alternatives reported above. The verdict is FINDING_CONFIRMED because one kernel-testable p value does not reproduce and the assigned count exceeds the enrolled count. The findings are limited to those two items and do not establish anything about the study's design, data collection or intent. The final sample count, group-size and percentage-denominator items above are reported as unsealed because the paper does not print the counts that would allow them to be tested.
