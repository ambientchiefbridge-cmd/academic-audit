# Audit Report: Desmopressin and the risk of hyponatremia: A population-based cohort study.

- Work ID: `nutr-pmc6802819`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002930`
- PMCID: `PMC6802819`
- Journal: PLoS Medicine (2019)

## Target Work & Canonical Source Anchors

The target is a 2019 population-based cohort study comparing hyponatremia in adults newly prescribed desmopressin with adults newly prescribed oxybutynin. The canonical source is the PMC JATS XML record (`pmc_pmc6802819`, `jats_xml`), retrieved 2026-12-18 and bound by SHA-256 `1454c1870b7fc136d62e64f19258a2790fb257c867b8d2586736895ca06e6a14`. The paper prints three tables. Table 1 gives baseline characteristics before and after propensity-score matching. Table 2 gives the rate of hyponatremia with hazard ratios. Table 3 gives the rate of hyponatremia within 30 days with hazard ratios. The unmatched oxybutynin group has 229,612 patients and the unmatched desmopressin group has 3,137. The matched groups each have 3,137 patients in Table 1 and Table 2, and Table 3 prints 3,136 for the matched oxybutynin group.

## Audited Claims & Verbatim Quotes

The audited claims are the four printed hazard ratios with 95% confidence intervals and their p-value statements, together with the cohort counts and rates that the tables report. Table 2 prints "11.42 (9.39, 13.88), p < 0.01" for the unmatched comparison and "13.19 (6.69, 26.01), p < 0.01" for the matched comparison. Table 3 prints "20.71 (16.09, 26.65), p < 0.01" for the unmatched comparison and "19.41 (7.11, 52.99), p < 0.01" for the matched comparison. The methods text states that "Cox proportional hazards models were used to estimate the hazard ratios (HRs) and 95% CIs of the" primary outcome. The Table 1 cohort-entry row is quoted by locator, beginning with "60,369 (26.3%)" for the first quarter of the unmatched oxybutynin group.

## Deterministic Forensic Verification

Rows run and rows sealed are reported separately.

Table 1 cohort-entry quarters. Four columns and 16 count and percentage cells were run. Each column of quarterly counts sums to its printed total: 229,612 for unmatched oxybutynin and 3,137 for each of the other three columns. All 16 printed percentages reproduce to one decimal from count over column total.

Table 1 binary rows. 56 count-over-denominator cells for sex, comorbidities, medications and healthcare utilization were recomputed and compared with the printed percentage to one decimal. None missed. These were run as the sibling pass for the quarter split. No conservation check was counted from them.

Table 2 and Table 3 rates. Eight printed rates per 1,000 person-years were recomputed as events divided by person-years times 1,000. Six reproduce to printed precision. The two desmopressin rates of 313.99 and 314.10 use a printed person-years value of 245. The rate implied by 77 events over 245 is 314.29, which lies in the range 313.65 to 314.93 that the rounding of 245 allows. The matched oxybutynin rate of 16.21 with 4 events over 247 person-years lies in the range 16.16 to 16.23 implied by that rounding.

Hazard ratio intervals. Four printed hazard ratios were checked for midpoint symmetry on the log scale. Each interval bound was allowed to move by 0.005. The resulting geometric midpoint ranges are 11.4113 to 11.4215 for 11.42, 13.185 to 13.1974 for 13.19, 20.7023 to 20.7126 for 20.71, and 19.4025 to 19.418 for 19.41. Each printed ratio lies inside its range.

Sealed substantive checks: six. Two are claim_consistency flow checks on the unmatched quarterly cohort-entry counts, one for each unmatched group. Four are log_ratio_ci_midpoint checks on the four printed hazard ratios, each with its printed p < 0.01 decision.

Rows that miss or sit near a threshold are listed under the next heading as discrepancies. Discrepancies seen and not counted:

- Table 3 prints 2.50% as the 30-day risk for desmopressin in both columns. 77 events over 3,137 patients gives 2.455%, a difference of 0.045 percentage points from the rounding bound of 2.495%. This is under the 0.2-point rule, so it is not counted. Denominators from 3,074 to 3,086 reproduce 2.50% with 77 events. No integer event count over 3,137 reproduces 2.50%.
- Table 3 prints 3,136 patients for the matched oxybutynin group. Table 1 and Table 2 print 3,137. The one-patient difference is treated as a single-count typo and is not counted.
- Crude rate ratios from Table 2 are 145.78 / 12.58 = 11.59 and 145.78 / 10.59 = 13.77. These differ from the printed hazard ratios of 11.42 and 13.19. The hazard ratios come from Cox models whose covariates are not printed, so the difference is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the relation used in the four interval checks. A Wald interval for a ratio is symmetric on the log scale, so the geometric mean of its two bounds equals the point estimate. The printed bounds are rounded to two decimals. Allowing each bound to move by up to 0.005 produces the midpoint ranges listed above, and every printed ratio falls inside its range.

Values in this report are classed as printed, derived, or read from a figure. The hazard ratios and their bounds are printed. Their geometric midpoints, the 30-day risks, the crude rate ratios and the rates per 1,000 person-years are derived by arithmetic on printed counts or printed bounds. No value was read off a figure image.

For the 30-day risk, the counterfactual denominators that reproduce 2.50% with 77 events are 3,074 to 3,086. The paper does not describe a denominator in that range, so this is reported as a sensitivity note and is not used to clear the discrepancy.

## Falsification Checks & Alternative Explanations

All four interval checks passed under the rounding allowance above, so no alternative scheme was needed to clear them. For the two raw quarterly flows, the printed quarter counts sum exactly to the printed totals, so no alternative denominator was needed.

For the 30-day risk, a denominator in the 3,074 to 3,086 range would reproduce the printed 2.50%. The paper does not disclose any exclusion that would produce that denominator, so the mismatch is not counted. It is not explained away.

For the one-patient difference in the matched oxybutynin column, the benign explanation would be an undisclosed single exclusion. The paper does not disclose one, and the difference is not counted.

For the difference between crude rate ratios and printed hazard ratios, the Cox estimates are adjusted and use time-to-event data. A difference from crude rates is expected under that method. The Cox covariates are not printed, so the difference cannot be tested further.

The desmopressin rate of 314 per 1,000 person-years in the 30-day window depends on a printed person-years value of 245, which is rounded. The rounding range above accounts for the two printed values of 313.99 and 314.10.

## Limitations & Scope of Verdict

The verdict covers only the printed tables, the abstract and the methods sentences in the JATS XML. The propensity-score model, the Cox covariates and the matching specification are not printed. The hazard ratios were therefore tested only for interval symmetry and not recomputed from counts. The supplementary material flagged by precheck was not examined. The figure images were not read. No individual-level data were available for re-analysis.

The REPRODUCED_CLEAN verdict rests on six substantive checks: two count reconciliations of the raw quarterly cohort-entry counts, and four interval checks on printed hazard ratios. The discrepancies listed above are reported and were not counted under the desk rules. The verdict describes only the arithmetic consistency of the printed values. It makes no claim about the clinical question or about causation.
