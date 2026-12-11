# Audit Report: Trends in heart failure-related cardiovascular mortality in rural versus urban United States counties, 2011-2018: A cross-sectional study.

- Work ID: `nutr-pmc7928489`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0246813`
- PMCID: `PMC7928489`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a serial cross-sectional study of heart failure (HF) related deaths among US adults aged 35 to 84 years, using CDC WONDER multiple-cause-of-death data for 2011 to 2018. Deaths were included when an underlying cardiovascular cause (I00-I78) was listed with HF (I50) as a contributing cause. The paper reports age-adjusted mortality rates (AAMRs), average annual percent changes (AAPCs) in its Table 1, and county-level negative binomial incidence rate ratios (IRRs) comparing rural with urban counties.

The canonical source is the PMC JATS XML `pmc_pmc7928489` (`jats_xml`, URL `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7928489&retmode=xml`, SHA-256 `0ccbcd1498224b378091132d43289ec7eddaafe1296ce968a5d3073193b3eaef`), recorded in `source_snapshot.json`. The cached source contains Table 1 and the Results text. The supplementary tables (S1 to S5) and the regression tables behind Figures 3 and 4 were not in the cached source and were not examined.

## Audited Claims & Verbatim Quotes

Six printed IRRs from the Results section are audited. Each quote was extracted with `desk.py quote`.

1. Unadjusted and age-stratified rural versus urban IRRs: "IRR = 1.67 [95% CI: 1.57-1.78] and 1.16 [95% CI: 1.13-1.18] for younger and older adults, respectively; Fig 3 "
2. Fully adjusted IRRs: "IRR = 1.10 [95% CI: 1.04-1.16] and 1.04 [95% CI: 1.02-1.07] for younger and older adults, respectively"
3. Risk-factor adjusted IRRs: "IRR = 1.25 [95% CI: 1.18-1.31] and 1.08 [95% CI: 1.06-1.10] among younger and older adults, respectively"

The following printed values were compared against other printed values. The death counts are from the Results text. The AAPC values are from the Table 1 cell text and the Results text.

- Deaths: "Between 2011 and 2018, 742,619 HF-related deaths occurred among adults age 35 to 84 years in the US, including 162,314 rural and 580,305 urban deaths."
- Table 1, overall rural AAPC: "+1.9 (1.4-2.4)"; Table 1, overall urban AAPC: "+1.7 (1.2-2.1)".
- Results text: "AAPC = +1.3% [0.9-1.8%]. and +1.2% [0.7-1.7%] for rural and urban, respectively".

## Deterministic Forensic Verification

Six checks were run with the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode, with `ratio_kind` set to IRR and `decimals` set to 2. Each check tests whether the printed ratio agrees with the geometric mean of its printed bounds once rounding is allowed for. All six returned REPRODUCED_CLEAN with no anomalies. The kernel assumes a symmetric Wald-type interval on the log scale. The paper does not name its interval method, so that assumption is recorded as a limitation.

| Row | Printed IRR (CI) | Log-scale midpoint | Midpoint range under rounding | Ratio range under rounding | Asymmetry z |
|---|---|---|---|---|---|
| Younger adults, unadjusted | 1.67 (1.57-1.78) | 1.672 | 1.667-1.677 | 1.665-1.675 | 0.0319 |
| Older adults, unadjusted | 1.16 (1.13-1.18) | 1.155 | 1.150-1.160 | 1.155-1.165 | 0.4123 |
| Younger adults, fully adjusted | 1.10 (1.04-1.16) | 1.098 | 1.093-1.103 | 1.095-1.105 | 0.0535 |
| Older adults, fully adjusted | 1.04 (1.02-1.07) | 1.045 | 1.040-1.050 | 1.035-1.045 | 0.3694 |
| Younger adults, risk-factor adjusted | 1.25 (1.18-1.31) | 1.243 | 1.238-1.248 | 1.245-1.255 | 0.2015 |
| Older adults, risk-factor adjusted | 1.08 (1.06-1.10) | 1.080 | 1.075-1.085 | 1.075-1.085 | 0.0181 |

Printed values are the ratios and bounds. Derived values are the midpoints, the rounding ranges and the asymmetry z values, all computed from the printed bounds. No value was read off a figure image. Figures 3 and 4 were not used for any number.

Three further derived checks were recomputed as arithmetic consistency tests but were not counted as kernel checks. The two county-level death counts sum to 742,619 (162,314 + 580,305 = 742,619), which matches the printed total. The text's "3.0-fold" comparison (32.7 / 11.0 = 2.97) and "2.5-fold" comparison (52.3 / 20.8 = 2.51) agree with the printed AAMRs, and the "over 45%" increase for young rural Black men (52.3 / 35.9 = 1.457, or 45.7%) agrees with the text.

A mismatch was found between the text and Table 1 and is reported here without being counted. The Results text attaches AAPC values of +1.3% (rural) and +1.2% (urban) to the overall trend. Table 1 prints overall AAPCs of +1.9 and +1.7 for those groups. The text values equal the Table 1 age 65 to 84 AAPCs (+1.3 and +1.2). Neither set of AAPCs was recomputed, because a joinpoint regression AAPC depends on all annual rates, which are not printed in the cached source.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is the arithmetic that links each printed IRR to its printed interval. For a symmetric log-scale interval, the printed ratio sits at the centre of the log bounds, so its geometric mean equals the ratio. The printed values are rounded to two decimals, so each printed bound can move by up to 0.005. The midpoint range column gives the lowest and highest geometric mean over all combinations of rounded bounds. The ratio range column gives the values the printed ratio could take before rounding. Where the two ranges overlap, a rounding-consistent value exists.

All six rows overlap. The younger risk-factor row overlaps only from 1.245 to 1.248, so its printed value is consistent with its interval only near the upper end of the rounding range; its unrounded midpoint is 1.243. The older unadjusted row overlaps from 1.155 to 1.160. No row required a counterfactual value to reproduce its printed IRR. The sensitivity statement is limited to rounding of the printed values; it does not include changes in model specification, covariate choice or the pooling of the 2011 to 2018 deaths.

## Falsification Checks & Alternative Explanations

The taxonomy requires a methods quote for REPRODUCED_CLEAN. The quote used is: "county-level factors were associated with overall HF-related mortality rates in 2011-2018. We used multivariable negative binomial regression models to estimate incidence rate ratios (IRRs) for HF-related mortality in rural compared with urban counties stratified by age of"

Alternative explanations were considered. First, the intervals may come from a non-Wald method such as a profile-likelihood or bootstrap interval, which need not be symmetric on the log scale. The paper does not name its interval method, so an asymmetry would not by itself indicate an error. All six asymmetry z values are below 0.42, so no row showed a large asymmetry. Second, the printed values may have been rounded from different underlying precision; this is tested by the rounding ranges above. Third, the symmetry test does not test the regression specification. It cannot distinguish a correctly specified model from a misspecified one that still produces symmetric intervals. Fourth, the AAPC mismatch may reflect a labelling difference in the text, such as the text quoting the age 65 to 84 values in a sentence about overall trends. The text is ambiguous on this point, so the mismatch is reported rather than resolved.

## Limitations & Scope of Verdict

The verdict covers six printed IRRs and their printed 95% intervals only. It is an internal arithmetic consistency test of those rows. It does not reproduce the negative binomial models, which need the county-level microdata that is not in the cache. The AAMRs in Table 1, the AAPCs, and the quintile IRRs in Figures 3 and 4 were not recomputed. The supplementary files and the sensitivity analysis in S4 Table were not examined. The Table 1 AAPC mismatch was not counted toward the verdict and is left for reviewer assessment. The verdict REPRODUCED_CLEAN applies only to the six audited ratios. No finding is asserted.
