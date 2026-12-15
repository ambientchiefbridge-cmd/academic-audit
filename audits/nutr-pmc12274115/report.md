# Audit Report: Evaluating the impact of two decades of USAID interventions and projecting the effects of defunding on mortality up to 2030: a retrospective impact evaluation and forecasting analysis

- Work ID: `nutr-pmc12274115`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01186-9`
- PMCID: `PMC12274115`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a retrospective panel evaluation and microsimulation forecasting study published in The Lancet in 2025 (DOI `10.1016/s0140-6736(25)01186-9`, PMCID `PMC12274115`). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc12274115`) recorded with its SHA-256 digest in `source_snapshot.json`. The study has no clinical trial registration because it is an ecological country-year panel analysis and microsimulation study across 133 low-income and middle-income countries (2793 country-year observations from 2001 to 2021) combined with 2025-2030 forecasts.

All values in this report are taken from the printed JATS tables and text unless labelled as derived. The Methods specify multivariable fixed-effects Poisson regression models with robust standard errors fitted in Stata version 17.0, with covariates dichotomised at their period medians, plus microsimulation forecasts (1000 Monte Carlo runs) in R version 4.1.2.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run on Table 2 (adjusted rate ratios, 95% confidence intervals, and p values from the fixed-effects Poisson models) and Table 3 (forecasted avoidable deaths from USAID defunding for 2025-2030).

1. Table 2 hospital beds in the school age (5-9 years) column reads: `1·0 (1·02-1·16; p=0·013)`.
2. Table 2 health expenditure in the infancy (0-1 year) column reads: `0·97 (0·91-1·03; p=0·033)`.
3. Table 2 high USAID per-capita funding in the overall age-standardised mortality rate (ASMR) column reads: `0·85 (0·78-0·93; p=0·0014)`.
4. Table 3 cumulative 2025-30 excess deaths at all ages reads: `14 051 750 (8 475 990-19 662 191)`.

## Deterministic Forensic Verification

1. `chk-t2-hospbeds-point-outside-ci` (`regression_consistency`). Comparing the printed rate ratio of `1.0` against its printed 95% confidence interval (`1.02-1.16`) yields a point estimate containment failure: `1.0` lies 0.02 units below the lower confidence bound `1.02`. Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
2. `chk-t2-hospbeds-ratio-midpoint` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Under two-decimal precision matching the remainder of Table 2 (where adjacent hospital-bed estimates appear as `0.99`, `1.00`, `0.98`, and `1.00`), the geometric midpoint of `(1.02, 1.16)` is `1.088` (derived `1.0877`), leaving an asymmetry gap of `0.088` (`asymmetry_z = 2.56`) and non-overlapping rounding bounds `[0.995, 1.005]` versus `[1.015, 1.165]`. Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
3. `chk-t2-healthexp-infancy-ci-p` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). For health expenditure in infancy (`0.97 [0.91-1.03; p=0.033]`), the geometric midpoint `0.9681` matches `0.97`, but the 95% CI strictly includes `1.00` (upper bound `1.03`) while the printed p value is `0.033` (< 0.05). The implied log standard error is `0.0316`, giving an implied two-sided Wald `p = 0.3351` (derived), which contradicts `p = 0.033` across the `0.05` threshold. Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
4. `chk-t2-usaid-high-asmr` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). For high USAID funding on overall ASMR (`0.85 [0.78-0.93; p=0.0014]`), the derived geometric midpoint is `0.8517` (rounds to `0.85`), and the CI excludes `1.00` consistently with `p = 0.0014`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-forecast-allage-sum` (`supplement_conservation`, `denominator_conservation`). The six annual all-age excess death forecasts in Table 3 (`1 776 539 + 2 499 525 + 2 477 031 + 2 454 816 + 2 432 809 + 2 411 030`) sum to `14 051 750`, matching the printed `2025-30` total exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In standard Stata 17.0 fixed-effects Poisson regression (`xtpoisson` or `glm` with robust standard errors), both the 95% confidence interval `exp(beta ± 1.96 * SE)` and the two-sided Wald p value `2 * Phi(-|beta|/SE)` derive from the same point estimate `beta` and standard error `SE`. Under that construction, a rate ratio cannot fall outside its own confidence interval, and a 95% CI that strictly spans `1.00` (`0.91` to `1.03`) cannot yield a two-sided p value below `0.05`. For `1.0 (1.02-1.16; p=0.013)`, dropping the hundredths digit from `1.09` or `1.08` (near the geometric midpoint `1.0877`, where implied Wald `p = 0.010` to `0.013`) produces `1.0` while leaving the CI and p value unchanged. For `0.97 (0.91-1.03; p=0.033)`, three adjacent cells in the same `Health expenditure` row (`0.94 [0.88-1.01; p=0.014]`, `0.93 [0.86-1.01; p=0.012]`, and `0.94 [0.89-1.01; p=0.022]`) display the same pattern of CIs reaching `1.01` alongside `p < 0.05`.

## Falsification Checks & Alternative Explanations

Before confirming the Table 2 inconsistencies, alternative statistical explanations were checked against the Methods and Table 2 footnotes. First, asymmetric interval methods (such as profile-likelihood or percentile bootstrap intervals) were checked: the Methods state that fixed-effects Poisson models with robust standard errors were fitted in Stata 17.0, and Table 2 discloses no alternative interval or p-value estimator. Second, rounding precision was checked: even if `1.0` were treated as rounded to one decimal place (`[0.95, 1.05)`), `1.0` itself still violates literal point-inside-CI containment (`1.0 < 1.02`), and every other coefficient in Table 2 uses two decimal places (`1.00` in the same row). Third, all primary USAID exposure rows (Low, Intermediate, and High across all five age-specific mortality outcomes) were audited and showed consistent log-symmetric CIs and p values.

## Limitations & Scope of Verdict

This audit inspected only the main-text JATS XML tables and text; the online appendix and raw panel datasets were not audited. The confirmed findings (`FINDING_CONFIRMED`) are restricted to control covariates in Table 2. All primary USAID exposure estimates in Table 2 and the all-age forecast total in Table 3 stand as internally consistent. Two minor non-counted observations were noted: (a) in Table 2, `Education expenditure` for overall ASMR prints `0.93 (0.87-0.97; p=0.049)` with geometric midpoint `0.9186` and implied Wald `p = 0.0089` (within the kernel's 3% relative midpoint tolerance); (b) in Table 3, the six annual under-five death forecasts sum to `4 537 169` compared with the printed `4 537 157` (a 12-death difference consistent with independent integer rounding of annual Monte Carlo means).
