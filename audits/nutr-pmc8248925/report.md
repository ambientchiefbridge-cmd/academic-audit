# Audit Report: nutr-pmc8248925

## Plain-language summary

This audit reviewed numerical reporting in the interrupted time-series evaluation of telehealth integration for antenatal care during the COVID-19 pandemic at Monash Health (DOI 10.1016/S0140-6736(21)00668-1, PMC8248925). Deterministic checks confirmed four regression confidence interval inconsistencies in Table 3 where published weekly percentage slopes fall outside their printed 95% confidence bounds, alongside a Table 1 antenatal visit count and percentage discrepancy in the conventional care column. The highlighted primary finding of reduced weekly preterm birth incidence in high-risk care models reproduced cleanly.

## Target Work & Canonical Source Anchors

The study compares 2292 births during integrated telehealth care (April 20 to July 26, 2020) and 675 births during telehealth implementation (March 23 to April 19, 2020) against 20 031 conventional-care births (Jan 1, 2018, to March 22, 2020) using Prais-Winsten generalised least-squares interrupted time-series regression stratified by low-risk and high-risk care models. We audited the cached Europe PMC JATS XML full text, examining Table 1 visit counts and proportions, Table 2 complication rates, and Table 3 weekly regression slopes and 95% confidence intervals.

## Audited Claims & Verbatim Quotes

In Table 1, antenatal visits during the conventional care period list 165 256 in-person visits out of 165 263 (99.9%) and 107 telehealth visits out of 165 263 (0.06%), followed by 3667/5443 (68%) vs 1776/5443 (33%) during implementation and 9423/20 154 (47%) vs 10 731/20 154 (53%) during integrated care. In Table 3, four secondary regression cells print point estimates outside their stated 95% confidence bounds: low-risk singletons with birthweight below the 10th percentile post-trend slope -0.083% (-0.38 to -0.35, p=0.96); low-risk singletons induced at under 39 weeks for suspected fetal growth restriction with birthweight above the 10th percentile pre-trend slope -0.02% (-0.36 to -0.04, p=0.013); low-risk macrosomia pre-trend slope -0.05% (-0.09 to -0.21, p=0.001); and high-risk gestational diabetes requiring insulin intervention step change -0.51% (3.49 to 2.46, p=0.73). By contrast, the primary Abstract result for high-risk preterm birth (<37 weeks) intervention change is -0.68% per week (-1.37 to -0.002, p=0.049).

## Deterministic Forensic Verification

1. Table 3 post-trend slope for low-risk singletons <10th percentile (-0.083%, 95% CI -0.38 to -0.35, p=0.96): the point estimate -0.083 lies outside [-0.38, -0.35], and the printed bounds exclude zero despite p=0.96.
2. Table 3 pre-trend slope for low-risk <39-week inductions with >10th percentile birthweight (-0.02%, 95% CI -0.36 to -0.04, p=0.013): the point estimate -0.02 lies above the upper bound -0.04.
3. Table 3 pre-trend slope for low-risk macrosomia (-0.05%, 95% CI -0.09 to -0.21, p=0.001): the printed bounds are inverted (-0.21 < -0.09) and exclude -0.05.
4. Table 3 intervention change for high-risk gestational diabetes requiring insulin (-0.51%, 95% CI 3.49 to 2.46, p=0.73): the printed bounds are positive and inverted (3.49 to 2.46) and omit the negative sign required to contain -0.51.
5. Table 1 antenatal visit contingency check: conventional-period counts sum to 165 256 + 107 = 165 363 rather than 165 263 (excess of 100 visits); 165 256/165 263 equals 99.996% (rounds to 100.0%, printed 99.9%), and implementation-period 3667/5443 equals 67.37% (rounds to 67%, printed 68%).
6. Table 3 primary high-risk preterm birth intervention check (-0.68%, 95% CI -1.37 to -0.002, p=0.049): point estimate lies cleanly at the interval midpoint (-0.686) with CI excluding zero matching p=0.049.

## Counterfactual Mechanism & Sensitivity Analysis

In Table 3, all four impossible intervals fail basic containment (`beta` inside `[ci_low, ci_high]`), reflecting either sign omissions or bound reversals during table assembly (for example `-0.51% (3.49 to 2.46)` missing a minus on `-3.49` and reversed relative to `-0.38% (-3.35 to 2.59)` in the adjacent column, or `-0.083% (-0.38 to -0.35)` misaligned with `p=0.96`). In Table 1, reducing in-person visits from 165 256 to 165 156 would give 165 156 + 107 = 165 263 and 99.935% (99.9%), indicating a 100-visit digit transposition rather than unrecorded appointments.

## Falsification Checks & Alternative Explanations

Table 3 footnotes specify Prais-Winsten generalised least-squares regression slopes and symmetric Wald 95% confidence bounds, and Table 1 footnotes confirm denominators represent total appointments offered, ruling out non-parametric asymmetric intervals or missing-data exclusions. Crucially, the highlighted high-risk preterm birth intervention slope (`-0.68%`, `-1.37 to -0.002`, `p=0.049`) satisfies exact midpoint symmetry and preserves the primary clinical conclusion.

## Limitations & Scope of Verdict

The principal conclusions highlighted in the Abstract—telehealth expansion to 53% of visits in integrated care, a significant -0.68% weekly reduction in high-risk preterm birth (95% CI -1.37 to -0.002, p=0.049), and unchanged overall complication rates in Table 2—still stand arithmetically. All four Table 3 interval errors affect secondary pre-trend or post-trend cells or non-significant subgroup changes, and the Table 1 visit-sum offset is 100 visits out of 165 263 (0.06%).

## Mechanism diagram

![Mechanism diagram](diagrams/mechanism.svg)
