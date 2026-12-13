# Audit Report: Effects of personal and interpersonal factors on changes of food choices and physical activity among college students

- Work ID: `educ-pmc10343029`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0288489`
- PMCID: `PMC10343029`
- Journal: PLoS ONE (2023)

## Target Work & Canonical Source Anchors

The target is a two-wave longitudinal study of 431 Chinese college students with a mean baseline age of 19.15 plus or minus 0.61 years and 45.7 percent male. The canonical source is the PMC JATS XML record `pmc_pmc10343029`, cached locally with the efetch anchor. The paper uses latent profile analysis to identify food-choice and physical-activity profiles at Time 1 and Time 2, latent transition analysis to describe change, and multinomial logistic regression to relate covariates to change. The precheck found five tables and four figures. Table 1 gives demographic counts and percentages at Time 1. Table 2 gives latent profile fit statistics for food choice, and Table 3 gives the same for physical activity. Table 4 and Table 5 give odds ratios with 95 percent confidence intervals and significance stars for the food-choice and physical-activity transition models.

The sample size of 431 appears in the text and in the Table 1 header. The Table 1 category counts sum to 431 in each of the gender, residence, parental education, and BMI blocks. The latent class sizes printed in the text (5.1 and 94.9 percent for food choice; 51.0, 26.0, 15.3, and 7.7 percent for Time 1 physical activity; 48.7, 25.5, 17.2, and 8.6 percent for Time 2 physical activity) convert to whole counts of 22 and 409, 220, 112, 66, and 33, and 210, 110, 74, and 37. Those derived counts sum to 431 in each case, and they match the smallest-class counts printed in Tables 2 and 3.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 gender and residence rows, the odds ratio of 4.22 with interval 1.28 to 13.94 in Table 4 (text: "OR = 4.22, p = 0.018"), and the odds ratio of 0.41 with interval 0.24 to 0.69 in Table 4 (text: "OR = 0.41, p < 0.001").

The Table 1 gender and residence rows are quoted from the table as: "Female 234 54.3 Male 197 45.7 Residence Urban 354 82.1 Rural 77 17.9". The Results text gives the Table 4 gender estimate as "( OR = 4.22, p = 0.018; relative to those remaining in the Varied diet group)" and the body text gives the body shape-related belief estimate as "( OR = 0.41, p < 0.001)". The methods sentence quoted in the falsification fields is "Latent profile analysis, latent transition analysis, and multinomial logistic regression analysis were used to analyze the data."

Table cells and text values are printed values. Class totals, row totals, percentages, log-scale interval midpoints, the implied p values from the intervals, and the information-criterion arithmetic are derived in this audit. No value in this report was read from a figure image. The four figures were not used in the verdict, and the text values attributed to Figure 2 and Figure 4 (transition percentages) were not checked against the image.

## Deterministic Forensic Verification

Four checks returned consistent results at the printed precision.

Check chk-1 (table_ratio_and_subgroup, log_ratio_ci_midpoint) tested the odds ratio 4.22 with interval 1.28 to 13.94. The log-scale midpoint is 4.224, which rounds to the printed 4.22 at two decimals.

Check chk-2 (table_ratio_and_subgroup, log_ratio_ci_midpoint) tested the odds ratio 0.41 with interval 0.24 to 0.69. The log-scale midpoint is 0.407, which rounds to the printed 0.41.

Check chk-3 (contingency) tested the gender row of Table 1. The counts 234 and 197 sum to 431. The percentages are 54.29 for female (printed 54.3) and 45.71 for male (printed 45.7). Both match at one decimal.

Check chk-4 (contingency) tested the residence row of Table 1. The counts 354 and 77 sum to 431. The percentages are 82.13 for urban (printed 82.1) and 17.87 for rural (printed 17.9). Both match at one decimal.

Two further arithmetic checks were run but are not recorded as checks because the check types do not cover latent profile fit statistics. In Table 2 and Table 3, the difference between BIC and AIC divided by (ln 431 minus 2) gives an integer parameter count that rises by a fixed step per class. For Time 1 food choice the counts are 12, 19, 26, 33, and 40 across one to five classes, a step of 7. The aBIC minus AIC differences give the same counts for the first three food models (12, 19, and 26). For Time 1 physical activity the counts are 10, 16, 22, 28, and 34, a step of 6. These internal relations are consistent with the printed rows that were checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how the printed counts and interval endpoints feed the percentage and odds ratio checks. The sensitivity question is whether any printed value, once read within its rounding interval, would produce a verdict different from the one recorded.

For the odds ratio 1.67 with interval 1.22 to 2.28 in Table 5 (Moderate activities, parental education), the Wald p implied by the printed interval ranges from about 0.0011 to 0.0016 across the rounding bounds. The table flags this estimate with three stars and the text states p less than 0.001. The printed interval therefore implies p slightly above 0.001 at every point of the rounding bounds. The significance decision at 0.05 is unchanged, so this is recorded as a discrepancy and not counted.

For the odds ratio 0.41 with interval 0.24 to 0.69 in Table 4, the implied p ranges from about 0.0006 to 0.0015 across the rounding bounds, so the statement p less than 0.001 is consistent with the printed interval at the point estimate but not at every point of the bounds. This is not counted.

For the odds ratio 1.88 with interval 1.13 to 26.32 in the Activities row of the Residence block in Table 5, the printed lower limit of 1.13 excludes 1 and yet the cell has no significance star. The log-scale midpoint of that interval is 5.45, which is far from the printed 1.88. The adjacent cell in the same row, 1.88 with interval 0.13 to 26.32 in the Moderate activities column, has a log-scale midpoint of 1.85, consistent with the printed value within rounding. The two cells share the same odds ratio and upper limit, so the lower limit of 1.13 is best read as a single-cell typo contradicted by the other cell. Under the rules this is not counted. If the printed lower limit were correct, the cell would be a significance mismatch, and the verdict would need re-examination with the source table.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the Table 5 cells is a typographic error in the lower limit, which the adjacent cell supports, as described above. A second explanation for the p discrepancies is that the reported p values come from a different test, a different covariance estimate, or a different rounding convention. The paper does not disclose its variance estimator for the multinomial model, so this cannot be ruled out, and no check was counted on that basis.

For the Table 1 percentages, the printed values could have been computed from a denominator other than 431, such as the number with complete data. The counts sum to 431 in every block, so no missing-data explanation is needed for these rows.

For the latent class percentages in the text, the paper reports transition probabilities from a latent transition model. The text gives 63.6 percent of the Avoiding staples group shifting to Varied diet, and 63.3 percent of the same group shifting in a later sentence. The count 63.6 percent corresponds to 14 of 22 participants, whereas 63.3 percent is not a whole-number fraction of 22. The text also gives 90.9 percent remaining in the same profile and 6.3 percent of the Varied diet group shifting, and these do not reconstruct to whole counts from the printed class sizes. These are model-based probabilities and may not be count proportions, so they are recorded as unsure and not counted.

Several printed percentages in Tables 2 and 3 differ from the count divided by 431 by between 0.0004 and 0.095 percentage points, including 32 (7.52) in the physical activity block at Time 2 where the count gives 7.42. Those misses are below the 0.2 point threshold and the cell may be a single-cell typo, so they are not counted.

## Limitations & Scope of Verdict

The verdict covers only the recomputable parts of the paper: the Table 1 gender and residence rows, two Table 4 odds ratios, and the arithmetic relations among the fit statistics. The individual data, the latent profile and latent transition model output, the Figure 2 and Figure 4 transition probabilities, and the multinomial models for most covariates were not recomputed. The variance estimator and the test used for the odds ratio p values are not disclosed, so the p value comparisons are limited to the printed interval.

The REPRODUCED_CLEAN verdict rests on four substantive checks, two of which are odds ratio interval checks and two of which are percentage checks on Table 1 rows. Several discrepancies were recorded and not counted, as the rules require: the Table 5 p value and star level for the moderate activities estimate, the transition percentages in the text, the Table 3 percentage misses, and the Table 5 lower limit that appears to be a single-cell typo. None of these changes the verdict as recorded, but the Table 5 lower limit would need checking against the source table before any finding could be drawn from it.
