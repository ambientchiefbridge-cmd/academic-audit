# Audit Report: Why Copy Others? Insights from the Social Learning Strategies Tournament

- Work ID: `huma-pmc2989663`
- Track: `humanities`
- DOI: `10.1126/science.1184719`
- PMCID: `PMC2989663`
- Journal: Science

## Target Work & Canonical Source Anchors

The source is the PMC JATS XML for PMC2989663, a 2010 Science research report (DOI 10.1126/science.1184719) titled "Why Copy Others? Insights from the Social Learning Strategies Tournament." The SHA-256 is recorded in `source_snapshot.json`. The article reports a computer tournament in which 104 entries, each a strategy for combining social learning (copying others) with asocial learning (trial and error), competed first in pairwise round-robin contests and then, for the ten best performers, in a melee second stage. The JATS metadata gives a published date of 2010-04-09. The article contains one table (Table 1) and five figures; the supplementary material includes Figure S9, which the text cites for correlation results.

The only statistical table is Table 1, the parameters of the Akaike-selected linear model predicting first-stage strategy scores. The printed model has five predictors and an intercept, and the caption gives an adjusted R-squared of 0.76. The column header reads "p (>|t|)", which indicates a two-sided test. All values in this report are printed values taken from the JATS text or Table 1, derived values computed by hand or by the audit kernel from printed values, or none. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The Results state that much of the variation in first-stage scores is explained by the extent to which strategies used social learning, and that the variance in rounds before the first exploit and the average rounds between learning moves also associate with scores. The abstract states that strategies relying heavily on social learning were remarkably successful. Table 1 is the printed evidence for these statements. The sealed source locators quote only the table row for each coefficient; the methods sentence used as the methods quote is the Results sentence beginning with the linear multiple regression and the Akaike criterion. No further passages are reproduced in this report, and the claims are paraphrased.

## Deterministic Forensic Verification

Rows run through the kernel: 5. Rows sealed as checks: 5. All five sealed checks use the `regression_consistency` signed-statistic comparison, which tests whether the printed coefficient divided by its printed standard error reproduces the printed t value within rounding. No degrees of freedom were bound, so the kernel did not run a p-value comparison on these rows.

Sealed checks, with the rounding ranges the kernel and I derived (rounding half-unit 0.005 for the two-decimal coefficient, S.E. and t values):

- Intercept: beta 0.32, S.E. 0.06, printed t 5.43. Ratio range from rounding 4.846 to 5.909; printed t interval 5.425 to 5.435; point ratio 5.333. Verdict REPRODUCED_CLEAN.
- Proportion of learning that is OBSERVE: beta 0.43, S.E. 0.06, printed t 7.15. Ratio range 6.538 to 7.909; t interval 7.145 to 7.155; point ratio 7.167. Verdict REPRODUCED_CLEAN.
- Variance in rounds to first EXPLOIT: beta -0.06, S.E. 0.01, printed t -6.62. Ratio range -13.000 to -3.667; t interval -6.625 to -6.615; point ratio -6.000. Verdict REPRODUCED_CLEAN, with low precision because the S.E. is printed to one significant figure.
- Proportion of learning moves: beta -0.34, S.E. 0.12, printed t -2.79. Ratio range -3.000 to -2.680; t interval -2.795 to -2.785; point ratio -2.833. Verdict REPRODUCED_CLEAN.
- Estimate pc (Y=1, N=0): beta -0.04, S.E. 0.03, printed t -1.47. Ratio range -1.800 to -1.000; t interval -1.475 to -1.465; point ratio -1.333. Verdict REPRODUCED_CLEAN. This row is the least precise: the coefficient is printed to two decimals and the S.E. to two decimals, so the ratio range is wide.

Derived by hand, not sealed: at 98 residual degrees of freedom (assumed, see below), the two-sided p for t = -2.79 is 0.00633 (printed 0.0063), for t = -1.47 it is 0.14477 (printed 0.1452; the printed value sits near the edge of the rounding interval for t, which runs from 1.465 to 1.475), for t = 3.09 (average rounds row) it is 0.00261 (printed 0.0026), and for the intercept, OBSERVE and variance rows the two-sided p values are 4.1e-7, 1.6e-10 and 1.9e-9, each below the printed bound of 0.0001. These p values were not sealed because the paper prints no residual degrees of freedom, and the kernel requires a df that can be bound to a printed token.

Not run: the average rounds row (S.E. printed as an upper bound, below 0.01), the adjusted R-squared of 0.76 (needs sums of squares), the correlation statements in the Results (r = 0.16, p = 0.02 and r = -0.71, p < 0.001, whose sample sizes are not printed), and the standardized effect-size column, which has no S.E. to pair with.

Rows run through the kernel: 5, all sealed. Values checked by hand and not sealed: the p values for the learning-moves, pc and average-rounds rows, and the three below-0.0001 bounds. Not run: the average-rounds row (S.E. printed as an inequality), R-squared, the correlation statements, and the figures.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for the five sealed checks: a printed coefficient and its S.E. are divided, the ratio is compared with the printed t within a half-unit rounding interval. The sensitivity analysis is about the degrees of freedom. The paper's model contains five predictors and an intercept. If the regression used all 104 entries, the residual degrees of freedom are 104 minus 6, or 98. This 98 is an assumption, not a printed value. The printed p values at 98 df reproduce, and changing the df within a plausible range does not change the conclusions: at 96 df the p for t = -2.79 is 0.00636, and at 103 df it is 0.00628, so the printed 0.0063 is consistent across that range; the p for t = -1.47 ranges from 0.14483 at 96 df to 0.14461 at 103 df, all of which lie within the rounding interval of the printed 0.1452. The conclusion that the p values reproduce does not depend on the exact df in this range.

Sensitivity to rounding: the S.E. for the variance row is printed as 0.01, so its ratio range is wide, and the check passes because the printed t of -6.62 falls inside a range from -13.0 to -3.67. That check is weak and is recorded as such. The pc row also has a wide ratio range. Neither check would be overturned by a plausible rounding change, but neither is a precise test of the coefficient.

A counterfactual for the average rounds row: its printed p of 0.0026 is consistent with t = 3.09 at 98 df. Its S.E. is printed only as below 0.01, so the coefficient and S.E. cannot be tied to the t value without the exact S.E., and no conclusion is drawn about that row beyond the p consistency noted above.

## Falsification Checks & Alternative Explanations

Alternative explanations for the five sealed checks: the printed t values could be computed on a different scale than the coefficients (for example, standardized coefficients), but the signed-statistic test shows the printed coefficient, S.E. and t are mutually consistent on one scale. Standardized effects are shown in the first column and are not paired with an S.E., so they were not tested. The model was selected by Akaike's Information Criterion; the selection procedure is stated in the methods quote, and no stepwise or post-selection inference correction is described in the text read. Post-selection inference can make printed p values too small; this audit does not test for that effect and does not claim the printed p values are free of it. The 98 df assumption affects only the by-hand p values, not the sealed signed-statistic checks.

Discrepancies not sealed: none of the five sealed checks produced a discrepancy. The by-hand p value for t = -1.47 (0.14477) differs from the printed 0.1452 by 0.00043; this is inside the t rounding interval and is not a finding. No whole-row duplication was observed in Table 1. The precheck found no retractions, no expressions of concern, and no linked code repositories.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for five printed regression rows of Table 1, using only the printed coefficients, standard errors and t values. It is not a verdict about the tournament design, the strategies' code, the simulation outputs, the payoff results, the figures, the supplementary material (including Figure S9), or the adjusted R-squared. The residual degrees of freedom are not printed, so the p-value comparisons were not sealed, and the by-hand p values depend on the 98 df assumption. The sample size is taken from the Results sentence reporting 104 entries; if any entries were excluded from the regression, the df and the by-hand p values change, although the sealed signed-statistic checks do not depend on df. The figures were not read as images. Nothing in this report asserts the intent of any author or the motives of any strategy submitter; the statements are limited to printed values and deterministic recomputations from them.
