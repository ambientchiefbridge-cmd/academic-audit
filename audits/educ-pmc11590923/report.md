# Audit Report: Personal Relative Deprivation and Online Aggression in College Students: A Moderated Mediation Model of Revenge Motivation and a Violent Attitude

- Work ID: `educ-pmc11590923`
- Track: `education-policy`
- DOI: `10.3390/bs14111108`
- PMCID: `PMC11590923`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The target is a 2024 article in Behavioral Sciences on personal relative deprivation (PRD), revenge motivation, a violent attitude, and online aggression among Chinese college students. The canonical source is the PMC JATS XML record `pmc_pmc11590923` (`jats_xml`, SHA-256 `ea3340b84cbe48a13c2015c8f1e08bd14977337d86e88b95e437c8cd86e05be8`). The Methods section reports 1,009 recruited students, 5 incomplete cases removed, and 1,004 retained. The printed sex split in the participant paragraph is 262 male and 742 female, and the mean age is 19.65 years. Analyses were run in SPSS 24.0, Mplus 8.3, and Hayes' PROCESS macro (Model 5).

Only printed values were used. These are Table 1 (means, standard deviations, correlations), Table 2 (PROCESS coefficients, R-squared, F), and coefficients stated in the Results text. No supplement or raw data was available, and the figure images were not used for any number. Every derived value below was computed from these printed values with half-unit rounding bounds.

## Audited Claims & Verbatim Quotes

Three printed statistics were selected for deterministic recomputation:

1. Violent attitude main effect (Results 3.3 and Table 2). The text reads "β = 0.402, 95% CI = [0.350, 0.455], p < 0.001". Table 2 prints t = 14.943 for the same coefficient.
2. PRD by violent attitude interaction (Results 3.3 and Table 2). The text reads "β = 0.076, 95% CI = [0.040, 0.112], p < 0.001". Table 2 prints t = 4.195.
3. Gender difference in revenge motivation (Results 3.1). The text reads "t = -0.693, p = 0.488".

Statements that do not reproduce, or that conflict with the paper's own figures, were recorded as discrepancies and are not counted. They are the indirect effect "an indirect effect of 0.130 (SE = 0.006, 95% CI = [0.019, 0.042])", the gender test "t = 2.385, p = 0.015", the sex totals "consisting of 262 males (26.1%) and 742 females (73.9%)", the school ratio "180 (30.6%)/409 (68.93%)", and the gender coding statement "Gender was coded as a dummy variable, with 1 for male and 2 for female," which conflicts with the Table 2 note "Gender was dummy-coded such that 1 = female and 0 = male."

## Deterministic Forensic Verification

Three checks were counted toward the verdict (see `proof.json`).

- chk-1, `regression_consistency`, violent attitude row. Printed β = 0.402 and 95% CI [0.350, 0.455], with printed t = 14.943 and N = 1,004 (df 998). The SE implied by the CI is (0.455 - 0.350) / (2 x 1.96) = 0.02679, which gives an implied t of 15.01. Allowing half-unit rounding on β and both CI limits, the implied t falls between 14.85 and 15.17. The printed t of 14.943 lies inside that interval, so the row reproduces.
- chk-2, `regression_consistency`, PRD by violent attitude row. Printed β = 0.076 and 95% CI [0.040, 0.112], with printed t = 4.195. The implied SE is 0.01837 and the implied t is 4.14, with bounds 4.05 to 4.22. The printed t lies inside, so the row reproduces.
- chk-3, `nhst`, gender difference in revenge motivation. Printed t = 0.693 (sign removed for a two-tailed test) at df 1002 (N - 2). The recomputed two-tailed p is 0.4885, which rounds to the printed 0.488.

Computed but not counted:

- Table 2, Model 1. R-squared = 0.147 with three predictors (gender, age, PRD) and N = 1,004 gives F = 57.44, with bounds 57.22 to 57.67. The printed F of 57.228 lies inside these bounds, so it is consistent.
- Table 2, Model 2. R-squared = 0.412 with the five listed predictors (gender, age, PRD, violent attitude, PRD x violent attitude) gives F = 139.9, with bounds 139.6 to 140.1. The printed F is 116.447, which does not match. Six predictors give F = 116.43, with bounds 116.19 to 116.67, which does match. The table lists five, so a sixth term appears to be in the model without being printed.
- Table 1 correlation stars. Each correlation's significance label agrees with a two-tailed test at N = 1,004. For example, r = -0.075 gives t = -2.38 and p = 0.0175, consistent with one star. These are not counted because they restate the same printed statistics.

Discrepancies seen and not counted:

- Indirect effect. The text prints 0.130 with SE = 0.006 and 95% CI [0.019, 0.042]. The printed estimate lies outside its own interval. The CI midpoint is 0.0305, and the CI width implies an SE of 0.0059, so the printed interval and SE point to a center near 0.031. This is a single-cell discrepancy and is not counted as a finding.
- Gender test for PRD. The printed t = 2.385 with p = 0.015. The recomputed two-tailed p at df 1002 is 0.0173. The difference is 0.002, and the decision at p < 0.05 is unchanged, so it is not counted. Table 1 gives r = -0.075, which implies t = -2.381.
- Sex counts. The per-university male counts (180, 30, 50) sum to 260, not 262, and the female counts (409, 150, 185) sum to 744, not 742. The totals of 589, 180, and 235 match the sums of the two sexes at each site, and the grand total is 1,004 in both cases. The percentage 409/589 is printed as 68.93%, but recomputes to 69.44%. The text lists the school sizes as 589, 235, and 180, while the ratio list runs 589, 180, and 235. None of these is counted.
- Model 2 term count. The F mismatch described above suggests an unprinted sixth term. This is not counted.
- Different models. The SEM direct path PRD to online aggression is printed as beta = 0.238 in Results 3.2. The PROCESS PRD coefficient in Table 2, Model 2, is 0.061. These come from different models and were not compared.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1 and chk-2, no counterfactual value is needed, because the printed t values lie inside the derived bounds. For the violent attitude row, a printed t above 15.17 or below 14.85 would fall outside the derived interval. For the interaction row, a printed t above 4.22 or below 4.05 would fall outside it. For chk-3, the printed p of 0.488 would move outside its rounding interval only if the recomputed two-tailed p were below 0.4875 or at or above 0.4885. The recomputed value of 0.48847 is inside the interval.

For the indirect-effect discrepancy, the printed CI and SE are consistent with an estimate near 0.031, not 0.130. This is an inference from the printed interval and SE. The paper's own statement that the CI excludes zero holds under either value.

The diagram shows the printed path values used in this audit. The mediator path is shown only as printed and was not counted.

## Falsification Checks & Alternative Explanations

Bootstrap versus symmetric intervals. The paper uses a bootstrap for the indirect effect. Table 2 does not say whether its CIs are bootstrap or model-based. A percentile bootstrap interval need not be symmetric, so a symmetric t-based check could diverge from it. Both counted checks passed, so no divergence appears in these rows.

Sample size and missing data. The analyses use N = 1,004, and the paper reports only the five removed incomplete cases. If Model 2 used listwise deletion that is not reported, the df would change. The implied t from the printed CI does not depend on df in the check, and the printed p values are far from the 0.05 threshold.

Gender coding. The counted checks use no gender coefficient. The gender t-test in chk-3 is two-tailed, so the coding direction does not change its p value. The coding conflict between Results 3.1 and the Table 2 note therefore does not affect the counted checks, but it does affect interpretation of gender coefficients, which were not audited.

Typo versus substantive error for the indirect effect. The printed estimate 0.130 and the printed interval are mutually inconsistent. The interval and SE agree with each other, so the single printed estimate is the outlier. This pattern fits a transcription error, but the paper does not say so. It is listed without a finding.

Unprinted term in Model 2. The F value matches six predictors, not the five printed. An unprinted revenge-motivation term is one possible explanation. The paper does not state the Model 2 specification, so the cause cannot be determined from the printed material.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers three checks: two regression coefficients (violent attitude and the PRD by violent attitude interaction) tested against their printed CIs and t values, and one gender t-test p value. It does not cover the SEM estimates, the bootstrap indirect effect, the simple slopes, the Mplus fit statistics, the figure values, or the gender-moderation models in Results 3.4. The Model 2 F mismatch and the other discrepancies listed above were not counted and do not change the verdict.

All derived values use only printed numbers and half-unit rounding. The checks cannot test the underlying data, which was not available. They test whether the printed statistics agree with one another under the stated model, and nothing more.
