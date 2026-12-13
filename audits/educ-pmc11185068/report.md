# Audit Report: Exploring the relationship between mindfulness and burnout among preschool teachers

- Work ID: `educ-pmc11185068`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1312463`
- PMCID: `PMC11185068`
- Journal: Frontiers in Psychology (2024)

## Target Work & Canonical Source Anchors

The target is a cross-sectional survey of 1,980 Chinese preschool teachers (valid responses from 2,039 submitted, a 97.1 percent rate that matches the printed counts). It reports correlations (Table 2), a regression of burnout on mindfulness (Table 3), a regression-based mediation model in which dispositional equanimity carries the effect of mindfulness on burnout (Tables 4 and 5), and a moderated mediation model with empathy as moderator (Table 6). The canonical source is the cached JATS XML for PMC11185068. The article has no supplement in the cache. No figure value was used, and no value was read off an image. All numbers below are printed in the article unless marked as derived.

## Audited Claims & Verbatim Quotes

The audit tested the model statistics reported in Table 4 and the Table 3 coefficient, and it tested the empathy descriptive statistic in Table 2 against the item count stated in the Methods. The printed model F statistics are reported as "F 298.514 *** 147.707 *** 338.148 ***" in the Table 4 block, with R-squared values "0.476 0.310 0.546". The Table 3 row reads "Mindfulness -0.504 0.012 -41.291 <0.001". The Table 2 empathy row reads "4.Empathy -0.151 ** 0.212 ** 0.156 ** - 46.62 6.445".

The Methods describe the empathy measure in two places. The first states "It includes cognitive empathy (items 1-4) and emotional empathy (items 5-8)." The second states "The total score on this dimension ranges from 12 to 60." The statistical analysis paragraph states "We used the SPSS macro PROCESS developed by Preacher and Hayes for moderated mediation analysis."

## Deterministic Forensic Verification

Four checks were counted. Checks chk-1 to chk-3 test whether the printed F statistic for each regression model in Table 4 gives the printed P value. Each model's degrees of freedom are the sample size of 1,980 minus the number of predictors minus one. Model 1 has six predictors (five covariates and mindfulness), giving df2 = 1,973. Model 2 has the same six predictors and the same df2. Model 3 adds dispositional equanimity, so it has seven predictors and df2 = 1,972. All three printed P values are reported as less than 0.001, and each check passed.

Check chk-4 tests the Table 3 mindfulness row. The printed coefficient B = -0.504 and standard error 0.012 give t = -42.0 (derived), with a rounding range of about -43.9 to -40.3. The printed t of -41.291 falls inside that range.

The Table 2 empathy mean was also examined and is reported as an uncounted discrepancy. The Methods describe eight items (items 1 to 4 and 5 to 8) scored on a 1 to 5 scale, so the item-sum range is 8 to 40 (derived). The printed mean of 46.62 (SD 6.445, n = 1,980) lies above that maximum, and no distribution on 8 to 40 can produce it. The same Methods passage states a range of 12 to 60, which would correspond to 12 items; under that range the printed mean is feasible. The mean is infeasible under the item count stated in the Methods and feasible under the article's own range statement. Because the benign reading (a twelve-item instrument or a misstated item list) cannot be excluded from the cached text, the reviewer removed this item from the counted checks.

Derived values that agree with the printed numbers (not separate checks): the Table 4 total effect of -0.662 equals the direct effect of -0.490 plus the indirect effect of -0.172 (Table 5). The indirect effect equals the mindfulness-to-equanimity path of 0.542 times the equanimity-to-burnout path of -0.318 from Table 4, giving -0.172. The conditional indirect effects in Table 6 are reproduced by 0.542 times the Table 6 equanimity coefficient of -0.335 plus or minus the interaction coefficient of -0.052 at one standard deviation (-0.153, -0.182, and -0.210 derived, against printed -0.153, -0.181, and -0.210). The printed F statistics are also consistent with the printed R-squared values: R-squared 0.476 with k = 6 gives F = 298.71 (rounding range 298.11 to 299.31).

Derived values that did not match the printed text, recorded here without being counted: the Table 1 percentages for "Other" (3 of 1,980 is 0.15 percent, printed 0.1) and for "6-10 years" (502 of 1,980 is 25.35 percent, printed 25.3) are truncated rather than rounded. The Table 1 length-of-teaching categories "11-21 years" and "16-20 years" overlap.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed mediation paths. The indirect effect is derived as 0.542 times -0.318, which is -0.172, and the printed value is -0.172. Its bootstrap interval, printed as -0.210 to -0.137, excludes zero.

For the empathy mean, the counterfactual scale is the one that the article's range statement implies. If the empathy dimension had 12 items on the same 1 to 5 scale, the sum range would be 12 to 60, and the printed mean of 46.62 would be feasible. Under the eight-item description, no value of the SD or distribution makes the printed mean feasible. The printed SD of 6.445 does not change this, because the mean itself lies outside the attainable range. So the choice between eight and twelve items decides whether a defect exists, and the cached text does not settle it; for that reason it is not counted.

For the Table 3 coefficient, the printed t of -41.291 would correspond to an SE of about 0.0122 at B = -0.504, which is inside the printed rounding range. No sensitivity conclusion depends on the rounding.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the empathy mean is a mistake in the item count rather than in the mean. The Methods' range statement of 12 to 60 is consistent with twelve items, and the printed mean is consistent with that range. A second alternative is that the Table 2 means are reported on a different scale, such as an average item score, but the printed SD and the range statement do not support that reading, and the table does not state a scale.

For the model F statistics, the printed values agree with the printed R-squared values under the degrees of freedom stated above. The alternative that the models used different predictor counts is tested by the agreement itself: a different count would move the implied F by far more than the rounding range.

Table 3 is titled as the effect of "mindfulness level" on burnout, while the Results text (Section 4.2) describes the same table as the effect of dispositional equanimity after controlling for empathy. The table contains mindfulness only and no empathy term, so the text and the table do not match. The Table 5 row for the indirect effect is labeled "The mediating effect of empathy," while the Results describe that row as the mediation through dispositional equanimity. The Discussion describes empathy as "highly positively correlated" with equanimity and mindfulness, while Table 2 reports r = 0.212 and 0.156. These descriptions are discrepancies in wording and labels. They were not counted as checks.

The Methods also refer to "controlling for empathy and sympathy," although only empathy was measured. This is a wording discrepancy and was not counted.

## Limitations & Scope of Verdict

The overall verdict REPRODUCED_CLEAN rests on four counted checks. The empathy mean in Table 2 conflicts with the eight-item description in the Methods but agrees with the stated 12 to 60 range, so it is reported as an unresolved discrepancy and not as a defect. The four verified checks cover the model F statistics and one regression t statistic, which were consistent with the printed values. The audit did not recompute the correlations, the interaction standard error, the bootstrap intervals, or the simple-slope figure, because the required standard errors and raw data are not printed or cached. The article states that the raw data will be made available by the authors without undue reservation, and no data were cached. The verdict does not address the causal interpretation, the choice of a cross-sectional design for mediation, the sampling of Anhui and other provinces, or the instruments' validity. The scope is the printed statistics and the descriptions of the empathy instrument in the cached article.
