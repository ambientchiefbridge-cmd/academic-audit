# Audit Report: Social support on social media may buffer associations of parental rejection with sexual minority young adults' tobacco use outcomes.

- Work ID: `nutr-pmc13187530`
- Track: `nutrition-epi`
- DOI: `10.1016/j.abrep.2026.100707`
- PMCID: `PMC13187530`
- Journal: Addictive behaviors reports

## Target Work & Canonical Source Anchors

The target is a 2026 article in Addictive Behaviors Reports. It reports survey data from 140 parent and sexual minority young adult dyads aged 18 to 22 in US Southern and Midwest regions, with tobacco outcomes measured six months after baseline. The canonical source is the PMC JATS XML, anchored as `pmc_pmc13187530` (`jats_xml`, SHA-256 `1003cbada6a8ec3d03c09bc6c5371e4ac87d8062bfb3d6f6099b62eedccf194c`). The parsed XML contains three tables: Table 1 gives bivariate associations, Table 2 gives regressions using the young adult report of parenting, and Table 3 gives regressions using the parent report. The parsed XML has no figures, so no value in this audit was read off a figure image. Editorial metadata record receipt on 2026-03-16, acceptance on 2026-05-04, and publication on 2026-05-05. No supplement file was found in the cache, and no newer version or retraction was linked.

Printed values are those in the tables and quoted verbatim. Derived values were computed in this audit from printed counts, means, standard deviations, odds ratios and confidence limits. Rounding bounds were computed as the printed value plus or minus half of its last printed unit, and no bound was asserted without computation.

## Audited Claims & Verbatim Quotes

The highlights state that "SMYA-reported parental rejection predicted higher odds of past-month cigarette use and greater nicotine dependence." The Table 1 sex row reads "Sex at birth, N (%) .071 .821 .017 .003 Female 74 (52.9) 46 (59.7) 28 (44.4)". The Table 1 parental rejection row reads "Parental rejection b 2.07 (0.97) 1.64 (0.70) 2.60 (0.98) <.001". In Table 2, the male row reads "Male 2.72 1.23, 6.02 0.99 0.48, 2.05 0.23 (0.21) .262 1.93 (0.43) <.001", and the parental rejection row reads "Parental rejection 3.85 1.63, 9.07 1.51 0.73, 3.14". The methods state that the bivariate analyses used "one-way ANOVAs, chi-square tests" and that "multivariable regressions were conducted separately for each outcome."

Four checks were run on these printed values. Two test Table 1 counts and subgroup means. Two test Table 2 adjusted odds ratios against their printed confidence intervals.

## Deterministic Forensic Verification

Check 1 is a contingency test on Table 1, sex at birth by past-month cigarette use. The table is [[46, 28], [31, 35]], with female and male rows and no-use and use columns. Row sums (74 and 66) and column sums (77 and 63) reproduce the printed Ns and the total of 140. The four printed column percentages reproduce at one decimal: 59.7, 44.4, 40.3 and 55.6 (all derived). The uncorrected Pearson chi-square is 3.253 with 1 degree of freedom, giving p = 0.0713 (derived), which matches the printed .071. The continuity-corrected test would give p = 0.102 (derived). The printed value matches the uncorrected test, so no mismatch is counted.

Check 2 is a subgroup weighted-mean and pooled-SD check on Table 1, parental rejection reported by the young adult. The subgroups are no cigarette use (n = 77, M = 1.64, SD = 0.70) and cigarette use (n = 63, M = 2.60, SD = 0.98). The derived weighted mean is 2.0720, inside the rounding window of the printed 2.07. The derived pooled SD is 0.9623. Applying half-unit bounds to the three printed values gives a derived pooled-SD range of about 0.958 to 0.967. The printed 0.97 has a window of 0.965 to 0.975, so the two overlap only between 0.965 and 0.967. The check is recorded as consistent, but it sits at the edge of its window.

Check 3 is a log-scale midpoint check on Table 2, male compared with female sex at birth, past-month cigarette use. The printed adjusted odds ratio is 2.72 with a 95% CI of 1.23 to 6.02. The derived midpoint, the geometric mean of the printed limits, is 2.7211. Its rounding range is 2.7167 to 2.7255, which contains the printed 2.72.

Check 4 is a log-scale midpoint check on Table 2, parental rejection (young adult report), past-month cigarette use. The printed adjusted odds ratio is 3.85 with a 95% CI of 1.63 to 9.07. The derived midpoint is 3.8450, with a rounding range of 3.8380 to 3.8520. That range overlaps the printed window of 3.845 to 3.855 at its lower edge, so the check is recorded as consistent.

Four substantive checks were verified and all four reproduce. Other discrepancies were seen but not counted, as described under Falsification Checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the four counted checks on the path the paper describes. For two-decimal printed values, half a unit is 0.005, and a row flags only when the derived and printed values differ by more than two half-units, which is 0.01. Under that rule none of the four counted checks flags. The derived midpoints for checks 3 and 4 sit inside the printed windows, so no counterfactual value is needed to reproduce them.

For check 2, the derived pooled-SD range of about 0.958 to 0.967 overlaps the printed window only at its upper end. A printed total SD of 0.96 would still overlap that range, while a printed value of 0.98 would not overlap it (window 0.975 to 0.985). For check 1, the printed p equals the uncorrected chi-square p (0.0713, printed .071), while the continuity-corrected p would be 0.102, which would not match the printed value. Those two numbers are the only sensitivity comparisons used for the contingency result.

## Falsification Checks & Alternative Explanations

Each counted check records the methods statement that describes its test as its required falsification field. The following alternative explanations were examined and the discrepancies below were recorded in this section without being counted as findings.

First, the GRIM test was applied to the parental discouragement row, which is described in the methods as a single question on a 0 to 4 scale. If the mean is taken over complete cases of that item, three printed means cannot be produced by any integer sum at the printed denominator: 2.24 for no cigarette use (n = 77), 2.53 for cigarette use (n = 63), and 2.51 for e-cigarette use (n = 58). Each becomes feasible at a different denominator: 2.24 at n = 74, 75, 76 or 78; 2.53 at n = 60, 62 or 64; and 2.51 at n = 57 or 59. The paper does not report item-level missingness. A mismatch that disappears under another plausible denominator is not counted, so these cells are recorded as discrepancies only.

Second, the GRIM and GRIMMER leads on the parental rejection, parental warmth, in-person support and social media support rows are not applicable. The methods describe those measures as means of 13, 7, 6, 8 and 12 item scales, so the means are not integer sums divided by the printed n.

Third, the text reports stratified estimates for e-cigarette use: aOR 2.40 with 95% CI 1.01 to 5.83. The derived midpoint is 2.4266, with a rounding range of 2.4195 to 2.4336. That range misses the printed rounding window of 2.395 to 2.405 by about 0.0145. This is under the 0.2-point threshold, so it is not counted. The interval method is not stated, so log-scale symmetry may not hold. The matching cigarette stratum (aOR 5.57, CI 2.23 to 13.93) is consistent, with a derived midpoint of 5.573.

Fourth, the text reports a number-of-products coefficient of B = 0.72, SE = 0.19, p = .001. The Wald two-sided p derived from those values is 0.00015. The printed value does not change the significance decision, so it is not counted.

Fifth, the covariate rows in Tables 2 and 3 are identical in their statistics. Both models share the same covariates and differ only in the parenting and support rows, so this match is expected and is not treated as a cloned tuple. One covariate SE differs by 0.01 between tables (high school or less, nicotine dependence: 0.60 in Table 2, 0.61 in Table 3). No whole-row duplication within a single table was found.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four printed-statistic checks: one contingency check and one subgroup mean-and-SD check from Table 1, and two log-scale midpoint checks from Table 2. Table 3 was not checked numerically. The raw survey data, the nicotine dependence subsample (N = 132, per the table footnote), and any supplementary material were not available. The verdict reports arithmetic consistency only. It does not assess model specification, causal language, the moderation interpretation, or the choice of covariates. The GRIM discrepancies are recorded but not counted, and their status depends on whether the parental discouragement item is a single item and on the denominators used, which the paper does not report.
