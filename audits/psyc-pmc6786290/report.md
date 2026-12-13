# Audit Report: A national experiment reveals where a growth mindset improves achievement.

- Work ID: `psyc-pmc6786290`
- Track: `psych-behavior`
- DOI: `10.1038/s41586-019-1466-y`
- PMCID: `PMC6786290`
- Journal: Nature (published 2019-08-07)

## Target Work & Canonical Source Anchors

The canonical source is the cached JATS XML for PMC6786290, anchored in the bundle as `pmc_pmc6786290` (`jats_xml`). The paper reports a randomized national experiment in which ninth-grade students received a brief growth mindset intervention. The primary analysis restricts to lower-achieving students, with n = 6,320 students in k = 65 schools. The interaction analysis reports n = 12,490. The primary average-treatment-effect model is a cluster-robust fixed-effects linear regression with survey weights. The methods state that the t distribution has 46 degrees of freedom, equal to 51 primary sampling units minus 5 strata. The heterogeneity analysis uses multilevel mixed-effects models with school-level random slopes, and reports Cochran-type Q statistics on 64 degrees of freedom, which equals k minus 1.

The Extended Data tables appear in the cached XML only as captions. Their statistics are printed inside those captions, and the body of each table is not present in the cache. The main text also carries the statistics used in this audit.

## Audited Claims & Verbatim Quotes

Six printed significance statements were audited. Each quote is anchored in the bundle by a `source_locator` generated with `desk.py quote`, so the text is not retyped here.

The first three are Wald z-tests reported from the mixed-effects models. They concern the intervention-by-achievement-level interaction in core-course GPA (z = -2.76, P = 0.006), the supportive-norms effect on end-of-year GPA (z = 2.18, P = 0.029), and the intervention-by-achievement interaction on advanced mathematics enrolment (z = 2.26, P = 0.024).

The next two are heterogeneity statistics. The paper reports Q with 64 degrees of freedom for the lower-achieving GPA effect (Q = 57.2, P = 0.714) and for a second heterogeneity analysis (Q = 85.5, P = 0.038).

The final statement is the primary average effect on lower-achieving students (t = 3.51, P = 0.001, n = 6,320, k = 65). The methods anchor for this check is the sentence stating that the t distribution has 46 degrees of freedom.

## Deterministic Forensic Verification

Each z-statistic was converted to a two-sided p-value under the standard normal reference distribution. The chi-square statistics were converted to right-tail p-values on 64 degrees of freedom. The t-statistic was converted to a two-sided p-value on the 46 degrees of freedom stated in the methods. Rounding intervals come from the printed precision of each statistic.

Check chk-1 uses z = -2.76. The recomputed two-sided p-value is 0.00578. Rounding the statistic across its printed interval (2.755 to 2.765) gives 0.00569 to 0.00587, which rounds to 0.006 at three decimals in every case. The printed P = 0.006 is consistent.

Check chk-2 uses z = 2.18. The recomputed two-sided p-value is 0.02926. Across the printed interval (2.175 to 2.185) the value runs from 0.02889 to 0.02963. The central value rounds to the printed 0.029, so the printed P is consistent with the central recomputation. Only the upper end of the rounding interval would round to 0.030.

Check chk-3 uses z = 2.26. The recomputed two-sided p-value is 0.02382. Across the printed interval (2.255 to 2.265) the value runs from 0.02351 to 0.02413, which rounds to the printed 0.024 in every case.

Check chk-4 uses Q = 57.2 on 64 degrees of freedom. The recomputed right-tail p-value is 0.71371, with a rounding range of 0.71209 to 0.71532. The printed P = 0.714 is consistent.

Check chk-5 uses Q = 85.5 on 64 degrees of freedom. The recomputed right-tail p-value is 0.03762, with a rounding range of 0.03733 to 0.03792. The printed P = 0.038 is consistent.

Check chk-6 uses t = 3.51 on 46 degrees of freedom. The recomputed two-sided p-value is 0.00101, with a rounding range of 0.00100 to 0.00103. The printed P = 0.001 is consistent.

The degrees of freedom of 64 are derived from the printed subscript and from k = 65 minus one. The 46 degrees of freedom are printed in the methods. No value in this report was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

At a two-sided alpha of 0.05, the normal critical value is 1.960. The z-statistics in chk-1, chk-2 and chk-3 have absolute values of 2.76, 2.18 and 2.26. Their margins above the critical value are 0.80, 0.22 and 0.30. The chk-2 margin is the narrowest. Moving the statistic to 1.96 or below would be needed to change that decision, which is far outside its printed rounding interval.

For the chi-square checks on 64 degrees of freedom, the critical value at alpha 0.05 is 83.675. The Q = 85.5 statistic in chk-5 exceeds it by 1.8, so the significant heterogeneity decision is retained. The Q = 57.2 statistic in chk-4 lies well below the critical value, consistent with the non-significant decision printed for that test.

For the t-statistic on 46 degrees of freedom, the two-sided critical value at alpha 0.05 is 2.013. The statistic 3.51 in chk-6 exceeds it by 1.50. Each of these margins is computed from the printed statistic and the stated degrees of freedom, not from any figure.

## Falsification Checks & Alternative Explanations

The first alternative is that the three labelled z-statistics should be read against a t distribution with 46 degrees of freedom instead of the normal reference. Under that reading the p-value for z = 2.18 would be 0.03441, which rounds to 0.034 rather than the printed 0.029. The paper labels these statistics as z, and the normal reading reproduces all three printed p-values, so the normal reference is the reading that the paper's own labels support.

The second alternative concerns the exploratory analyses of advanced mathematics enrolment. These analyses are described in the text as not pre-registered, and their model and degrees of freedom are not stated. Several of their printed p-values match the normal reference and do not match the stated 46 degrees of freedom. The clearest case is t = 2.00 with P = 0.045. Under the normal reference the value is 0.0455. Under 46 degrees of freedom it is 0.0514, with a rounding range of 0.0509 to 0.0520, which would reverse the significance decision. Because the degrees of freedom for that analysis are not stated and the printed value matches a scheme the paper does not rule out, this discrepancy is reported and not counted.

The third alternative is that the Q-statistic degrees of freedom differ from k minus one. The printed subscript 64 matches k minus one for the 65 schools, so no alternative degrees of freedom were tested.

## Limitations & Scope of Verdict

The verdict covers six printed statistics: three z-tests, two heterogeneity chi-square tests and one t-test with stated degrees of freedom. It does not cover the advanced-mathematics subgroup tests, the Extended Data table bodies, or any statistic that was not printed in the cached text. The Supplementary Information and the raw data were not audited, so no check depends on them. The mixed-effects models were not re-estimated, and the verdict makes no claim about the model fit.

The verdict of REPRODUCED_CLEAN applies to the six checks listed, and it does not extend to the discrepancies described below.

## Discrepancies Not Counted

The following items were seen and were not counted, under the rules for p mismatches that do not change a decision, mismatches that match another scheme the paper does not rule out, and single-cell or sign typesetting issues.

The exploratory advanced-mathematics p-values, t = 2.37 with P = 0.018 and t = 3.18 with P = 0.001 on k = 41, also match the normal reference rather than the stated 46 degrees of freedom. Under 46 degrees of freedom the values would be 0.0220 and 0.0026. The first case does not change the significance decision.

The interaction confidence interval printed for unstandardized B = -0.07 reads (0.02, 0.13), which does not contain the point estimate. The interval appears to omit the minus signs, and the printed sign of B is negative. The interval printed for B = -0.38 reads (-0.31, -0.46) in reverse order. The interval printed for the 5.3 percent estimate reads (-1.7, -9.0), which is centred on the printed point estimate once order is ignored.

The relative reduction of 11 percent is stated as 0.05/0.46, which is 10.9 percent. Using the unrounded 5.3 percent estimate instead gives 11.5 percent, which rounds to 12 percent. The paper uses the rounded difference, so the figure is not counted as a mismatch.

The increase in advanced-mathematics enrolment reported as 3 percentage points from 33 to 36 percent corresponds to a relative increase of 9.1 percent, which matches the printed 9 percent.

The Extended Data t-statistics of 0.480 with P = 0.634 and 2.179 with P = 0.034 agree with the stated 46 degrees of freedom to within rounding, and no discrepancy is recorded for them.

The item most worth human review is the exploratory advanced-mathematics t = 2.00 with P = 0.045, which would not reach significance under the 46 degrees of freedom stated for the average-effect model. Whether that stated degrees of freedom applies to the exploratory analysis is a question the paper does not answer in the text.
