# Audit Report: The effects of negative life events on college students' problematic online gaming use

- Work ID: `educ-pmc11658982`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1426559`
- PMCID: `PMC11658982`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The article reports a cross-sectional survey of university students in four grades, using the Adolescent Self-rating Life Events Checklist, a basic psychological needs scale, the GAD-7 anxiety scale, a DSM-5 gaming criterion set and a boredom proneness questionnaire. Its Participants section states that 1,102 questionnaires were valid, that students with gaming experience were filtered to 881, and that the analysed sample contained 457 females and 424 males. The Results report a gender t test, a grade one-way ANOVA, hierarchical regression (Table 5) and moderated serial mediation (Table 7).

The audited source is the PMC JATS XML of the article (`pmc_pmc11658982`, SHA-256 `3244636e645cba307b7f1dac0ceedb391ec77089b66d11830f5bc44f21c77470`), read from the cached copy. Table 1 prints no sample size, so the correlation check uses n = 881 taken from the Participants text. Supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

Participants text, quoted from the sample description: "Among them, there were 457 females (60.1%) and 424 males (39.9%)". The same section states that the filtered sample was "totaling 881 participants" and that the questionnaire was "yielding an effectiveness rate of 98.88%" from "1,102 valid questionnaires", after data collection from "1,115 students".

Table 2, quoted from the gender t test: "Male 1.29 1.89 -6.15 <0.001 Female 2.23 2.58". Table 1, quoted from the correlation table: "POGU 1.74 ± 2.30". Table 7, quoted from the Anxiety block: "NLE × BP 0.01 0.00 4.68 *** 0.01 0.03". The Results text gives the grade ANOVA as "F (3,877) = 1.24, p = 0.295". The Statistical approach section states that "Model 85 was utilized for the assessment of moderating effects".

The Results text also states that males "exhibit significantly higher levels" of problematic gaming than females. Table 2 prints the male mean as 1.29 and the female mean as 2.23, with t = -6.15. Under the printed order the male mean is the lower one, so the text and the table disagree on direction. This is not a numeric recomputation and is listed as unsealed below.

## Deterministic Forensic Verification

Five checks are sealed in `proof.json`. Four are FINDING_CONFIRMED and one reproduces.

- chk-1 (contingency, CONTINGENCY_MARGIN_IMPOSSIBILITY): the female and male counts 457 and 424 sum to the printed 881, but their printed shares do not follow from it. 457 of 881 is 51.9% and 424 of 881 is 48.1%, against printed 60.1% and 39.9%. Both percentages fail.
- chk-2 (grim on the response rate, ARITHMETIC_IMPOSSIBILITY): with n = 1,115 and a proportion printed to four decimals, no whole count gives 0.9888. The nearest counts give 0.9883 (1,102) and 0.9892 (1,103). The check fails.
- chk-3 (regression_consistency, REGRESSION_CI_STAT_IMPOSSIBILITY): the Table 7 Anxiety-block coefficient for NLE × BP is printed as 0.00, but its own 95% interval is 0.01 to 0.03. A point estimate outside its interval fails the containment test under any rounding, because the largest value that rounds to 0.00 (below 0.005) is smaller than the smallest lower bound that rounds to 0.01 (0.005).
- chk-4 (table_ratio_and_subgroup, subgroup mean conservation, RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY): the gender means in Table 2 (1.29 for 424 males, 2.23 for 457 females) weight to 1.778 for the 881 analysed students. Table 1 prints 1.74. The tolerance for two-decimal means is 0.01. The gap is 0.038 at the printed values and at least 0.030 across the rounding bounds.
- chk-5 (nhst, REPRODUCED_CLEAN): the grade ANOVA F(3, 877) = 1.24 gives p = 0.294 at the printed value and 0.292 to 0.296 across the rounding bounds of F. The printed p = 0.295 lies inside that range.

Rows run and sealed. Hand recomputation covered every correlation star in Table 1 (20 coefficients at n = 881; all stars reproduce), the Table 2 t value (pooled and Welch magnitudes 6.13 and 6.20 against printed 6.15), the Table 6 proportions (all five match the printed total effect of 0.019), the Table 7 t values against their printed intervals (24 rows; the 21 rows without a printed coefficient were tested against their intervals and seven grade rows disagree, listed below; the three NLE × BP rows were tested with their printed coefficients, two are consistent and one is sealed as chk-3), the chain-model coefficients in the Results text (t values consistent with their SE and CI within rounding), and the simple-slope values (consistent within rounding). Five checks were sealed, as listed above; the other rows were recomputed by hand and are not sealed.

Sibling-variable rule. The gender split of the overall mean was run. The grade split (Table 3) was not run, because Table 3 prints no group n.

Exactly one leads-tool item was raised (Table 7, NLE × BP on anxiety, estimate outside its interval) and it is sealed as chk-3. The leads tool did not flag the Participants percentages or the response rate, which are printed in text rather than in a table; both were found by reading and are sealed as chk-1 and chk-2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, no whole count out of 881 gives 60.1% (the range 60.05% to 60.15% needs a count between 529.0 and 529.9) and none gives 39.9% (the range needs a count between 351.1 and 351.9). The two printed counts are consistent with each other, so the printed percentages are the defective values. Denominators that would reproduce the female share are 760 or 761; those that would reproduce the male share are 1,062 or 1,063. No single denominator does both, so no benign denominator rescues the check.

For chk-2, no whole count out of 1,115 gives 98.88% (the range needs a count between 1,102.4 and 1,102.5), and no whole denominator between 1,000 and 1,200 gives 98.88% from 1,102. The printed count pair gives 98.83%. A single digit change (98.88 printed where 98.83 would match) would close the gap, but the paper does not say so, and this is stated as a possibility only.

For chk-3, the printed t of 4.68 with the printed interval implies a standard error of about 0.0051 and a coefficient of about 0.024, which would print as 0.02. The printed 0.00 is therefore one digit away from the value the interval and t support. The t value gives p = 3.3 × 10⁻⁶ (df 877), so the significance of this interaction is unchanged by the printed-value defect. This is a sensitivity statement and is derived, not printed.

For chk-4, the sensitivity is set by the two-decimal rounding of the means: a tolerance of 0.01 (two half-units of 0.005). The implied gap is 0.038. A female count of 422 (with 459 males) would give 1.740 and reproduce Table 1. That count contradicts the printed 457 females. An exchange of the Male and Female labels in Table 2 explains the gap better: (457 × 1.29 + 424 × 2.23) / 881 = 1.742, which prints as 1.74. Three other passages support that reading. The Results text says males score higher, Table 4 codes Male = 1, and the gender coefficients on problematic gaming in Tables 5 and 7 are positive. The paper prints no correction, so the finding stands as a conflict between the printed tables, with swapped labels as the likely cause.

Pooled standard deviation. The Table 1 SD of problematic gaming (2.30) differs from the 2.32 that the Table 2 means and SDs imply for the same 881 students (computed as the pooled within and between sum of squares). No kernel mode tests a pooled SD, so this is unsealed.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under the alternatives the paper does not rule out. For chk-1, the alternatives were other plausible denominators (1,102 valid, 1,115 collected, 881 analysed) and a swapped count order; none reproduces both printed shares. For chk-2, every integer denominator and count was tested, and none reproduces 98.88%. For chk-3, the alternative is an asymmetric or bootstrap interval, but the methods name PROCESS Model 85, and no bootstrap is stated for these coefficients; a point estimate outside its own interval is also not reported for any other Table 7 row. For chk-4, the alternative is an unstated missing-data rule; the paper states none for the 881 students, and the sum of the printed group counts equals 881. Swapped gender labels in Table 2 would remove the gap (1.742 against 1.74); that is a printing error in the table, so it explains the finding and does not clear it.

Unsealed items, with the reason for each:

1. Direction of the gender effect. The text says males show higher problematic gaming, while Table 2 prints a lower male mean (1.29 against 2.23) with a negative t value. This is a claim-direction conflict and no kernel mode tests it. The label exchange described for chk-4 would resolve it.
2. Pooled SD of Table 1 (2.30 printed; 2.32 implied). No kernel mode tests a pooled standard deviation.
3. Table 5 F tests. Equation 1 (F = 48.44, R² = 0.10, two predictors) reproduces within rounding (48.78 at R² = 0.10; range 46.1 to 51.5). Equation 2 (F = 37.68, R² = 0.14, four predictors) does not: 35.65 at R² = 0.14, with a range of 34.2 to 37.1 across the rounding of R². The text says grade dummies were in the model, but Table 5 lists no grade rows, so the model df cannot be stated and the test is not sealed.
4. Table 7 coefficients with no printed β. For seven grade rows the printed t disagrees with the value implied by the printed interval, assuming the interval is symmetric around the coefficient: BPN grade 1 (printed 0.83, implied 0.57), BPN grade 2 (0.04 against -0.01), BPN grade 3 (0.27 against 0.81), anxiety grade 1 (-3.23 against -2.72), anxiety grade 2 (-2.27 against -2.51), anxiety grade 3 (-2.44 against -2.51), and POGU grade 3 (2.24 against 2.45). The methods do not state that these intervals are symmetric, so no finding is sealed.
5. Table 3 grade means. No group n is printed, so no weighted check is possible.
6. Participant age (18.86 ± 1.35), daily gaming hours and Cronbach's alpha values. Not testable from the printed values.

Rows near a threshold. The POGU NLE × BP row (t = 1.91, interval 0.00 to 0.01) agrees with its interval only inside the wide rounding bounds of a two-decimal interval, so it is left unsealed. The BPN grade 1 row (printed t 0.83) is the largest unsealed gap among the grade rows.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED for four printed values: the female and male shares, the response rate, one interaction coefficient in Table 7, and the gender means against the overall mean. None of the four changes the significance of the moderated serial mediation, because the t values and intervals that carry that significance are internally consistent for the interaction on anxiety (t = 4.68, p ≈ 3 × 10⁻⁶).

The audit uses only the printed text and tables of the cached JATS XML. The raw questionnaire data, the SPSS outputs, and the supplementary material were not examined. The abstract's two counts (1,102 surveyed and 881 selected) match the Participants text. The n of 881 is taken from the Participants text; if the correlation table or the regressions used another n, the star and F checks would change, but chk-1 and chk-4 use it directly, and chk-5 uses the printed df of 877 from the text. Table 7 is a standardized analysis, so its coefficients are not comparable with the unstandardized chain-model coefficients in the Results text. Figures were not used as numeric sources.
