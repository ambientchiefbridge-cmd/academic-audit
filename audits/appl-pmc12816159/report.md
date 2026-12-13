# Audit Report: Deer space use and movement during temporary baiting (white-tailed deer, Joint Base San Antonio-Camp Bullis, Texas)

- Work ID: `appl-pmc12816159`
- Track: `applied-ecology`
- PMCID: `PMC12816159`
- Data deposit recorded in the source: Dryad, doi 10.5061/dryad.wm37pvn2f

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record, anchored as `pmc_pmc12816159`. The study is a before-after-control-impact (BACI) experiment. Sixty-four GPS-collared adult white-tailed deer (41 impact and 23 control collars, 61 unique individuals after three recaptures) were tracked at 15-minute intervals during a 42-day window in 2012 and 2013 at Joint Base San Antonio-Camp Bullis. Corn was placed at 25 camera sites for 11 days in 2012 and 14 days in 2013, with pre-bait and post-bait periods of 14 days each. The analysis uses generalized linear mixed-effects models with glmmTMB, with Type III Wald chi-square tests and model-predicted marginal means. The article has thirteen tables (A1 to A13) and seven figures. The editorial metadata record no handling editor, a received date of 2025-07-31, an accepted date of 2025-12-31, and a published date of 2026-01-19. The record lists a turnaround of 153 days, which equals the interval from received to accepted and was recomputed as a check.

Several design counts were recomputed from the printed values. The 64 collars times 96 fixes per day times 42 days gives 258,048 possible locations, and the printed 256,460 locations correspond to 99.38 percent, which agrees with the printed mean fix success of 99.4 percent. The 41 and 23 collar counts, the 20 female and 21 male impact collars, the 15 female and 8 male control collars, and the 3 recaptured females sum to the printed 61 unique individuals (32 female, 29 male) and to the abstract. The pre-bait and post-bait windows (22 July to 5 August and 19 August to 2 September) are each 14 days by date difference, and the bait windows of 11 days in 2012 and 14 days in 2013 agree with the printed bait dates.

## Audited Claims & Verbatim Quotes

Six printed statistics were selected for recomputation from the Results text and the tables. Each is a numerical value printed in the paper, and each is located in the JATS XML by `desk.py quote`, with the source locators stored in `proof.json`. The selected items are: the Wald chi-square for bait period by treatment in daily range size during the active period (28.86, 2 degrees of freedom, p below 0.001); the Wald chi-square for bait period by treatment in distance traveled (22.40, 2 degrees of freedom, p below 0.001); the Wald chi-square for sex by treatment in range overlap (8.92, printed in Table A4 with 1 degree of freedom and p below 0.01); the z statistic for woody cover in the distance-traveled model (2.62, p 0.01); the coefficient, standard error, and 95 percent limits for bait-by-impact in the log distance-traveled model (0.21, 0.04, 0.12 to 0.29); and the predicted mean distance traveled for impact deer in the active period during bait (62.49 m per 15 minutes, limits 58.62 to 66.62, Table A12).

Only short numerical fragments are reproduced in this report. The verbatim passages are held in the source locators.

## Deterministic Forensic Verification

Each of the six items was run through the kernel. Four were tested with the `nhst` check in chi-square or z mode, one with `regression_consistency`, and one with `table_ratio_and_subgroup` in log-ratio midpoint mode. The kernel result for every check is REPRODUCED_CLEAN.

1. Bait by treatment, active period, chi-square 28.86 with 2 degrees of freedom. The printed p below 0.001 agrees with the derived probability 5.41e-7.
2. Bait by treatment, distance traveled, chi-square 22.40 with 2 degrees of freedom. The derived probability is 1.37e-5, consistent with the printed p below 0.001.
3. Sex by treatment, range overlap, chi-square 8.92. The table gives 1 degree of freedom, and the derived probability is 0.0028, consistent with the printed p below 0.01. The Results text gives 2 degrees of freedom for this test. With 2 degrees of freedom the derived probability would be 0.0116, which would not satisfy the printed p below 0.01. The 1-degree-of-freedom value is the one consistent with a two-level by two-level interaction, so the table value was checked and the text value is reported below.
4. Woody cover, log distance traveled, z 2.62. The derived two-sided p is 0.0088, which rounds to the printed 0.01.
5. Bait (vs pre-bait) by impact, log distance traveled, coefficient 0.21 with SE 0.04 and printed limits 0.12 to 0.29. The normal-approximation limits from the printed estimate and SE are 0.1316 and 0.2884, and the printed lower limit differs from that value by 0.0116. Across the 27 rounding corners, the lower-limit range is 0.1168 to 0.1464 and the upper-limit range is 0.2736 to 0.3032, so both printed limits are compatible with the printed estimate and SE. No degrees of freedom are printed, and the kernel default was used for the t critical value.
6. Predicted mean distance traveled, impact, active, bait period, 62.49 with limits 58.62 and 66.62. The geometric midpoint of the printed limits is 62.4921, the log-scale difference from the printed mean is -0.00003, and the rounding-corner range is -0.00019 to +0.00013, which contains zero. The log-scale symmetry expected from a log-link model with delta-method limits holds for this value. The same symmetry was computed for 22 further back-transformed means in Tables A3, A12 and A13, and each contains zero within its corners.

Items checked but not counted. The Results text states the sex-by-treatment overlap test with 2 degrees of freedom, while Table A4 prints 1 degree of freedom. This is the discrepancy described under check 3. The coefficient tables A2, A5, A9 and A11 were also screened row by row with a script that compares each printed z, lower limit, and upper limit with the printed coefficient and standard error over the rounding corners, using a tolerance slightly wider than the corners. No row was flagged. These screening results were not counted as kernel checks. The female rows of Tables A7 and A13 are identical to the pre-bait rows of Tables A6 and A12 for the same treatment and activity period. This is expected when the reference level of bait period is held constant by the prediction function, and it is noted here as an explanation rather than a discrepancy.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism being tested is the internal consistency of a printed statistic with its printed degrees of freedom, p-value, or interval. For a chi-square statistic, the p-value depends on the degrees of freedom; for a Wald z statistic, on the two-sided normal tail; for a coefficient, on the midpoint of its interval and the standard error implied by the interval width; and for a back-transformed predicted mean with log-link limits, on the geometric midpoint of the interval. The sensitivity analysis varies each printed value by plus or minus half a unit in its last printed place, recomputes the derived quantity for every combination, and reports the range.

For the chi-square checks, the statistics are printed to two decimal places, and the p-value conclusion does not change across that rounding range. For the sex-by-treatment overlap test, the only counterfactual that changes the printed conclusion is the degrees-of-freedom value: 2 degrees of freedom yields p of about 0.012, while 1 degree of freedom yields about 0.003. The table's 1 degree of freedom is the value expected for a single two-level by two-level interaction.

For the coefficient check, the counterfactual question is what printed lower limit would sit exactly at the normal-approximation value. That value is 0.1316, compared with the printed 0.12. The printed value lies inside the corner range of the normal-approximation lower limit, so no counterfactual is required to explain it. For the predicted mean, the counterfactual question is which upper limit would make the printed mean the geometric midpoint given the printed lower limit. The value is 62.49 squared divided by 58.62, which equals 66.6155, compared with the printed 66.62. The difference of 0.0045 lies within the rounding of the printed limits.

Values printed in the text were not re-derived from the figures. The seven figures were not read, so no value in this report was taken from a figure image.

## Falsification Checks & Alternative Explanations

The methods quotes required by the checks state that the Wald chi-square tests were computed with the car package Anova function as Type III tests, that the model-parameters function was used to generate 95 percent confidence limits for coefficients, and that the predicted means were computed from models with log or logit links and back-transformed, with delta-method limits. These statements match the table headers and the structure of the printed intervals.

Alternative explanations for a printed statistic that fails a recomputation include a degrees-of-freedom value taken from a different parameterization, limits computed from a different distribution such as a profile interval, and rounding at a boundary. The sex-by-treatment case is the only one in which a degrees-of-freedom difference between text and table changes a printed p-value bound, and the table value is the one consistent with the model structure. The coefficient and predicted-mean checks do not rely on a distributional assumption beyond the one printed in the Methods.

The paper's own interpretation is not tested here. The authors describe the effects as small and time-dependent, and they discuss forage availability and bait duration as possible reasons for the limited search response. Those explanations are not recomputed. The reported effect sizes in the text (for example, the 30 percent increase in active range size, the 14 percent increase in active distance traveled, and the 9 percent decrease in inactive distance traveled) were recomputed from the printed rounded means and agree with the printed percentages to the printed precision. Those percentages were not counted as checks, because the rounding of the printed means limits their precision.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It means that six printed statistics were recomputed from their printed inputs and the kernel found no contradiction within its tolerance. It does not evaluate the GLMM specification, the choice of activity-period cutoffs, the BBMM utilization-distribution estimation, the GPS censoring rules, the causal interpretation of the BACI contrasts, or the management recommendations in the Discussion.

The audit used printed values from the JATS XML, including the table cells. The raw GPS data are deposited in Dryad, but they were not downloaded for this audit, so no value was recomputed from location data. The figures were not read. Degrees of freedom for the coefficient tables are not printed, so the t-based limits were approximated with the kernel default. The discrepancy in the sex-by-treatment degrees of freedom is described and was not counted toward the verdict. The rounding bounds reported here are derived from the printed precision and are stated as ranges.
