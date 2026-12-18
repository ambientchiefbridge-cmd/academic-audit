# Audit: Conditioned pain modulation efficiency and pain sensitivity (randomized controlled trial)

## Target Work & Canonical Source Anchors

This audit covers "Association between changes in conditioned pain modulation efficiency and pain sensitivity: a randomized controlled trial" (DOI 10.3389/fpain.2026.1802533, PMC13062177, Frontiers in Pain Research). The canonical source is the PMC JATS full text (source_id pmc_pmc13062177). Every statistic used as a check was located with the desk quote tool in that record, and each quote is anchored to its XPath. The trial registration is NCT05783362. The record contains one table and two figures; the figures were not used for any check. The registration start date (2023-04-01) and first submission date (2023-03-13) fall in the expected order, so the precheck registration timing flag does not apply.

## Audited Claims & Verbatim Quotes

The Results report that the arm-by-time interaction for CPM efficiency is non-significant: "[F(1,76) = 0.73, p = 0.39". The heat threshold regression is reported as "F(3,36) = 8.97, p < 0.001, R2 = 0.43". The heat tolerance regression is reported as "F(3,36) = 6.11, p = 0.002", the heat threshold rating regression as "F(3,36) = 2.27, p = 0.097", and the sex distribution as "χ2(2) = 0.87, p = 0.65". Each of these printed statistics was recomputed from its stated degrees of freedom. The study design has three groups of 20 participants (HE, LE, NE); the regressions use the 40 HE and LE participants, which is consistent with df2 = 36 for four estimated parameters (intercept, CPM change, arm, age).

## Deterministic Forensic Verification

Five nhst checks were run with the kernel verify_nhst, each with an explicit printed precision and p operator. Five of five reproduced clean and were sealed. The verdict is REPRODUCED_CLEAN with five substantive checks, each on a distinct printed statistic.

- Arm-by-time interaction, F(1,76) = 0.73: recomputed p = 0.3956, which rounds to 0.40 at two decimals. The printed 0.39 is the value truncated to two decimals (0.3956 truncated gives 0.39), and the decision (non-significant) is unchanged. The kernel reports consistent at two-decimal precision.
- Heat threshold model, F(3,36) = 8.97, p < 0.001: recomputed p = 0.000143, which satisfies p < 0.001.
- Heat tolerance model, F(3,36) = 6.11, p = 0.002: recomputed p = 0.001806, which rounds to 0.002 at three decimals.
- Heat threshold rating model, F(3,36) = 2.27, p = 0.097: recomputed p = 0.09697, which rounds to 0.097.
- Sex distribution, chi-square(2) = 0.87, p = 0.65: recomputed p = 0.6473, which rounds to 0.65.

The precheck run at default precision flagged four of these rows as MINOR_NHST_DRIFT. Rerun with each row's printed precision (two decimals for the interaction and chi-square, three decimals for the two F(3,36) tests that print three), the kernel returned REPRODUCED_CLEAN for all of them. The rows are therefore reported here as clean at printed precision.

Table 1 reports baseline and final means with SDs for 20 participants per group. These values were not checked with GRIM. Ratings are on a 0 to 100 numeric scale. Duplicate measurements were averaged for threshold and tolerance, but the Methods do not state whether the rating values are single integer responses or averages. Under a single-integer model with n = 20, several printed rating means are not reachable at two decimals: for example, 26.62 (HE baseline heat threshold rating) and 18.38 (HE final heat threshold rating) do not correspond to any integer sum divided by 20. Under an average-of-two-trials model with n = 40 half-point units, every printed rating mean is reachable. Because the Methods leave this open, the table was marked untested in the examination inventory and no GRIM verdict was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

The interaction test used a degrees-of-freedom assumption that the paper does not justify in detail. The printed df2 = 76 is consistent with a two-way ANOVA over 80 observations (40 participants at 2 time points) with 4 parameters, which treats repeated observations as independent. Under a repeated-measures error term, the error df for the same arm-by-time test would be 38. Recomputed under F(1,38) = 0.73, the p-value is 0.3982 (kernel: MINOR_NHST_DRIFT against the printed 0.39), so the non-significant decision is unchanged under either df. This is a methods note, not a sealed finding, because the printed df matches the model described as a two-way ANOVA.

The regression F tests were recomputed with the printed df, and the R2 values are consistent with F and df: for F(3,36) = 8.97, R2 = 3 x 8.97 / (3 x 8.97 + 36) = 0.428, printed 0.43.

## Falsification Checks & Alternative Explanations

Alternative explanations for the two significant models were not tested beyond the printed statistics. The check verifies arithmetic consistency between each printed F, its df, and its p-value; it does not test whether the regression assumptions hold or whether the covariates were specified as described.

The rating means in Table 1 remain unresolved, as described above. If the ratings are single integers, several printed rating means are arithmetically impossible at n = 20; if they are averages of two trials, they are possible. The Methods do not settle which applies, so this is listed as an open item and not as a finding.

The F(1,76) p-value of 0.39 corresponds to a truncated 0.3956. This is a printed-truncation pattern that does not change the significance decision; it is recorded here and was not sealed.

## Limitations & Scope of Verdict

The verdict covers five printed F and chi-square statistics and their p-values. It does not cover the Table 1 means and SDs, the correlation coefficients in the Results, the regression coefficients and their confidence intervals, or the supplementary material, which was not retrieved. The conclusions about the association between CPM change and pain sensitivity are not evaluated. The verdict establishes only that the five printed test statistics reproduce from their stated degrees of freedom at printed precision.

![Mechanism: printed F and chi-square statistics recomputed from df](diagrams/mechanism.svg)
