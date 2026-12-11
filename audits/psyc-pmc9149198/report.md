# Audit Report: A longitudinal analysis of the relationship between housing insecurity and physical health among midlife and aging adults in the United States.

- Work ID: `psyc-pmc9149198`
- Track: `psych-behavior`
- DOI: `10.1016/j.ssmph.2022.101128`
- PMCID: `PMC9149198`
- Journal: SSM - population health

## Target Work & Canonical Source Anchors

- `pmc_pmc9149198` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9149198&retmode=xml` (SHA-256: `9d587b2e71476a4abb6c659cc02111b0eb230b93dc5677cfeec0f5733fcf64f0`)

The target article is a 2022 study in SSM - population health that uses Midlife in the United States (MIDUS) waves 2 and 3 to relate a housing-insecurity scale to self-rated physical health and to the number of chronic conditions. The canonical source is the PMC JATS XML record listed above. The analytical sample is stated as N = 2598, of whom 371 reported any housing insecurity and 2227 reported none (Table 2). The article contains four tables and one figure, and it cites one supplementary file (Supplemental Tables 2 and 3, which were not examined in this audit). The cached editorial metadata give a received date of 2022-02-10, an accepted date of 2022-05-12, and a published date of 2022-05-23. The precheck returned no retraction flags, no registered trial identifiers, and no linked code repositories.

## Audited Claims & Verbatim Quotes

Four groups of printed values were audited. The first is the unadjusted odds ratio (UOR) for any housing insecurity by age and by race in Table 1. The row for any housing insecurity reads "Any Housing Insecurity 14.28 18.7 8.8 0.42 (0.33-0.53) 10.2 36.9 5.13 (4.01-6.56)". The Methods state: "Differences in the prevalence of housing insecurity items were assessed using univariate logistic regression models for both age and race." The second group is the subgroup percentages for self-rated physical health at waves 2 and 3 in Table 2, including the printed row "Poor/fair 12.01 21.83 10.37" for wave 2 and "Poor/fair 18.24 35.31 15.40" for wave 3. The sample size is anchored by the sentence "The final sample comprised 2598 individuals." The third group is the Model 1 odds ratio for housing insecurity in Table 3, printed as "Housing Insecurity (HI) 1.45*** 1.28-1.63". The Methods state: "Binary logistic regression was used to estimate the relationship between housing insecurity and self-rated physical health." The fourth group is the race UOR in Table 1, printed as "5.13 (4.01-6.56)".

## Deterministic Forensic Verification

Six checks were run. Checks 1 through 4 are contingency-table checks. Each uses integer counts reconstructed from the printed percentages and printed or derived group sizes. Checks 5 and 6 are log-scale midpoint checks on printed odds-ratio confidence intervals.

Check 1 (contingency, age by any housing insecurity) uses rows for under 65 and 65 and older, with counts 269 and 102 for any housing insecurity and 1169 and 1058 without it. The row totals 1438 and 1160 are derived: 55.35 percent of 2598 is 1438.1, and 44.65 percent of 2598 is 1160.0, so the totals are 1438 and 1160. The count 269 is the only integer k for which k/1438 rounds to the printed 18.7 percent, and 102 is the only integer for which k/1160 rounds to 8.8 percent. Their sum, 371, equals the printed housing-insecurity sample size.

Check 2 (contingency, race by any housing insecurity) uses White respondents (row total 2202) with 225 reporting housing insecurity, and Black respondents (row total 396) with 146. The Black row total is derived from 15.24 percent of 2598, which is 395.9, rounding to 396. The White row total is 2598 minus 396, which is 2202. The Black count 146 is the only integer that reproduces 36.9 percent of 396. The White count is one of 224 or 225 for the printed 10.2 percent of 2202; the value 225 is the one consistent with the printed total of 371.

Checks 3 and 4 (contingency, housing insecurity by self-rated health) use the printed subgroup sizes of 371 and 2227. For wave 2, the counts are 81 of 371 (21.83 percent) and 231 of 2227 (10.37 percent). For wave 3, the counts are 131 of 371 (35.31 percent) and 343 of 2227 (15.40 percent). The pooled counts, 312 and 474, reproduce the printed overall percentages of 12.01 and 18.24 when divided by 2598.

Check 5 (log-scale midpoint, Model 1 housing insecurity) takes the printed odds ratio 1.45 and interval 1.28 to 1.63. The geometric midpoint of the printed interval is 1.4444. With each printed endpoint allowed to vary by plus or minus 0.005, the midpoint ranges from 1.4394 to 1.4495, and the printed value 1.45 is inside the rounding window at two decimals. Check 6 (log-scale midpoint, race UOR) takes 5.13 with interval 4.01 to 6.56. The midpoint is 5.1289, with a rounding range of 5.1237 to 5.1341.

Computed values from the reconstructed counts, which are not printed in the article, are as follows. The race UOR from counts 146 of 396 and 225 of 2202 is 5.1314, which rounds to the printed 5.13. The age UOR for 65 and older compared with under 65 is 0.4190, which rounds to the printed 0.42. A Wald standard error derived from the printed Model 1 interval is 0.0617, giving a z statistic of 6.03 for the printed estimate. This is consistent with the three-star marker shown in Table 3, although the printed p-value was not used as an input.

All six checks agree with the printed values within rounding. The verdict is REPRODUCED_CLEAN on the basis of these six checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for the checks: printed percentages and sample sizes are converted to contingency margins, and the printed odds ratios are then tested against their confidence-interval midpoints. Only printed values and values computed from them are involved. No figure image was read.

The sensitivity of the race check to the one ambiguous count is the most informative bound. If the White count with any housing insecurity were 224 instead of 225, the race UOR would be 5.1569, which rounds to 5.16 and not the printed 5.13. The printed total of 371 is what selects 225. For the age check, the count of 102 is fixed by the printed 8.8 percent, and the count of 269 is fixed by the printed 18.7 percent; a count of 268 or 270 for under 65 would make the column total 370 or 372, not the printed 371.

The subgroup arithmetic also agrees at the level of Table 1's overall column. The overall count for "Moved in with friends or family to save money" is 146, which is 5.62 percent of 2598. The under-65 count of 104 (7.23 percent of 1438, printed as 7.2) and the 65-and-older count of 42 (3.62 percent of 1160, printed as 3.6) sum to 146. Changing either subgroup count by one would move the overall count to 145 or 147, which round to 5.58 or 5.66 percent and not to the printed 5.62.

For the regression midpoints, the counterfactual that would reproduce a printed value exactly is a geometric midpoint of 1.445 or more for the Model 1 estimate. The rounding-bounded midpoint range of 1.4394 to 1.4495 reaches that threshold only at its upper end, so the printed value is reproduced at the edge of the rounding window rather than at its centre. This is noted as a bound, not as a discrepancy.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the printed percentages are survey-weighted while the odds ratios are estimated from unweighted counts, or the reverse. Under that alternative the integer reconstruction would fail, or the reconstructed odds ratios would differ from the printed ones by more than rounding. Neither occurred: every printed percentage admits a single integer count given its denominator, except the White count, which is fixed by the printed total of 371; the sums to the printed totals hold, and the reconstructed odds ratios match the printed values to two decimals. The article does not state weighting in the extracted text, so this check is a consistency test rather than a proof of the weighting scheme.

The second alternative is that the printed confidence intervals are asymmetric, for example profile-likelihood intervals, in which case a log-scale midpoint would not reproduce the point estimate. For a Wald logistic interval the midpoint on the log scale equals the estimate, and the printed estimates fall inside the rounding windows. The article does not state the interval method, so this is a consistency check and not a determination of the method.

The third alternative concerns the direction of the reference category. The printed UOR for age is 0.42, which matches the odds of 65 and older relative to under 65 (the reference group named in the table footnote), not the reverse. The printed race UOR of 5.13 matches Black relative to White, the reference named in the footnote. Reading the direction the other way would give values near 2.4 and 0.19, which do not match the printed figures.

The fourth alternative is that the row percentages in Table 1 refer to a different denominator, such as respondents with complete items. This is not testable from the article text alone. The exclusions are described in the Methods, and the stated analytical sample of 2598 is used as the denominator in every check. The supplementary tables that document exclusions were not examined, so this alternative remains open.

No falsification check produced a discrepancy beyond rounding.

## Limitations & Scope of Verdict

This verdict covers arithmetic consistency of the printed tables and the printed odds-ratio confidence intervals in the JATS XML record. It does not assess model specification, the choice of covariates, causal interpretation, the handling of survey weights, or the measurement of housing insecurity. The Poisson incidence-rate-ratio models in Table 4 were not included in the kernel checks. The supplementary tables, which document the sample exclusions, were not examined. The underlying MIDUS data were not accessed, and no raw data were analysed.

The 2x2 counts are reconstructed, not observed. They are integers chosen so that each printed percentage and each printed subgroup size is reproduced at the stated decimal precision, and they are presented as derived values. The derivation depends on the printed totals of 2598 and 371 and on the printed percentages. The age and race row totals rely on the printed percentages of the total sample (55.35 and 15.24 percent), and the integer values were established by enumeration rather than read from a published count.

The verdict is REPRODUCED_CLEAN, and it means only that the six checks listed above agree with the printed values within rounding. It does not mean that the statistical conclusions of the article are correct, complete, or free of unmodelled confounding.
