# Audit Report: "Help! I Need Somebody": Music as a Global Resource for Obtaining Wellbeing Goals in Times of Crisis.

- Work ID: `psyc-pmc8079817`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2021.648013`
- PMCID: `PMC8079817`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8079817` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8079817&retmode=xml` (SHA-256: `08daef128a1eb4dcb3367866e1e1c97173f65d40535218d1dc4e31426869f3bb`)

The target is a 2021 cross-national survey of 11 countries on the perceived efficiency of music for wellbeing goals during the 2020 lockdown. The main text reports 6,451 total participants and 5,619 retained for analysis. The printed respondent counts in the model tables are 5,605 (Table 1), 5,470 (Table 2), 4,907 (Table 3) and 4,049 (Table 4), and the printed observation counts are 4,854 (Table 5), 3,922 (Table 6) and 4,012 (Table 7). Seven tables and five figures are in the main text. Four supplementary files are referenced, and this audit did not read them. The canonical source is the PMC JATS full text cached at the anchor above. Only that text was used for every value in this report.

## Audited Claims & Verbatim Quotes

Five statistics from the results text were selected. Each is a chi-square likelihood-ratio statistic from a comparison of nested multilevel models, reported with its degrees of freedom and a p value. The statistic strings are quoted as printed in the source:

- Goal main effect, results text on Table 1: `X(4)2 = 2233.62, p < 0.001`
- Culture by Goal interaction, results text on music efficiency (Table 2): `X(4)2 = 53.41, p < 0.001`
- Age effect on Togetherness, results text on Table 7: `X(3)2 = 27.87, p < 0.001`
- Culture effect on Togetherness, results text on Table 7: `X(1)2 = 6.61, p = 0.010`
- Age effect on Enjoyment, results text citing Supplementary Table 9: `X(3)2 = 15.40, p = 0.002`

The verbatim source locators for each statistic were generated with `desk.py quote` and are stored in `proof.json`. The methods sentences cited as falsification anchors are "we applied a multilevel regression model with respondents and countries as random factors" (Table 1 and Table 2 analyses) and "We applied multilevel regression with respondents nested within countries for each goal" (Table 3 to Table 7 analyses).

## Deterministic Forensic Verification

Each statistic was recomputed as the upper-tail probability of a chi-square distribution at the printed degrees of freedom. Every number below was computed with the scipy chi-square survival function; none is read from the figure images. The printed statistics and degrees of freedom are printed values. The recomputed p values are derived values.

| Check | Printed statistic (df) | Printed p | Recomputed p | Rounding bound on recomputed p (statistic plus or minus 0.005) | Match at printed precision |
|---|---|---|---|---|---|
| chk-1 Goal main effect | 2233.62 (4) | < 0.001 | below 1e-300 (evaluates to 0 in double precision) | not applicable, p far below threshold | yes |
| chk-2 Culture by Goal | 53.41 (4) | < 0.001 | 6.99e-11 | 6.98e-11 to 7.01e-11 | yes |
| chk-3 Age, Togetherness | 27.87 (3) | < 0.001 | 3.87e-06 | 3.86e-06 to 3.88e-06 | yes |
| chk-4 Culture, Togetherness | 6.61 (1) | 0.010 | 0.01014 | 0.01011 to 0.01017 | yes, prints 0.010 |
| chk-5 Age, Enjoyment | 15.40 (3) | 0.002 | 0.001505 | 0.001501 to 0.001508 | yes, prints 0.002 |

For the two threshold claims, the statistic needed to reach p below 0.001 is 18.47 at 4 degrees of freedom and 16.27 at 3 degrees of freedom, and the printed statistics exceed both. The p values for chk-4 and chk-5 agree with the printed values after rounding to three decimals. The printed statistic in chk-5 lies close to the boundary: the recomputed p is 0.001505, and a p at or above 0.0015 is needed to print as 0.002, so the printed statistic sits about 0.007 below the value at which p would round to 0.001. This is inside the rounding of the printed statistic and is recorded as consistent.

Five checks were counted as substantive. Each re-expresses a different printed statistic. The regression coefficient rows and confidence intervals in Tables 1 to 4 and the standard errors and p values in Tables 5 to 7 were not counted, because they print no test statistic or degrees of freedom that can be recomputed beyond confidence-interval containment or beta and standard error alone.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under audit is the reported chi-square likelihood-ratio test between nested models. Each printed degrees-of-freedom value matches the number of parameters added in the printed model comparison. The Goal comparison adds four Goal dummies to the five-level Goal factor. The Activity comparison adds nine dummies to the ten-level Activity factor. The Age comparison adds three dummies to the four-level Age factor. The Culture comparison adds one parameter. These counts follow from the reference categories listed in the table footnotes.

Counterfactual values. For chk-4, any chi-square statistic with one degree of freedom between 6.548 and 6.726 would print as p = 0.010. The printed 6.61 lies inside that range. For chk-5, any statistic with three degrees of freedom between 14.320 and 15.407 would print as p = 0.002. The printed 15.40 lies inside that range, near its upper end. For chk-1 to chk-3 the printed p values are threshold statements, so any statistic above the threshold values given above reproduces them.

The derived value for the Goal contrast was also computed. The text reports a contrast of 0.84 and a Cohen's d of 0.72. The Westfall-style denominator from the Model-1 variance components in Table 1 is the square root of 0.96 + 0.36 + 0.04, which gives 0.720. This reproduces the printed 0.72. It is recorded as a derived observation and was not counted, because no kernel check type covers it.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the chi-square tests may come from a different likelihood or restricted likelihood estimation than the one the models were fit with. The printed statistics were recomputed against the reference distribution and not against a simulated one, so an estimation difference would change the statistic rather than the p value. The printed statistics are not recomputed from the data, because the respondent-level data are not available, and this check therefore cannot rule out a different estimation method. The reproduction at printed precision is consistent with the stated test, not proof of it.

Alternative explanation two: the printed degrees of freedom could be mis-stated while the statistic is correct. The Goal, Activity, Age and Culture counts above agree with the reference categories, which narrows this alternative for the statistics checked.

Alternative explanation three: the p values for the two large statistics are below the reporting floor. For chk-1 to chk-3 the recomputed p values are far below 0.001, so any reporting convention that prints these as below 0.001 is reproduced. This does not test the model specification.

Falsification attempts that did not reproduce: none of the five chi-square statistics failed at printed precision. No statistic was adjusted, excluded or re-weighted to obtain agreement.

Discrepancies seen but not counted. The analysed sample is printed as 5,619 in the text but as 5,605 respondents in the Table 1 random-effects block; the difference of 14 is not explained in the main text. The footnote of Table 7 prints the three-star level as "p < 0.00", a truncated print. The Model-2 and Model-3 columns of the random-effects rows in Table 2 contain stray words ("num" and "country"). The results text on distress and nostalgia prints "r = 25 p < 0.001", which appears to be missing a decimal point. Two star levels sit at the confidence-interval rounding boundary: the Food by Culture coefficient in Table 3 (starred p < 0.05 with a printed interval from -0.18 to -0.00) and the Reading by Culture coefficient in Table 4 (starred p < 0.01 with a printed interval from -0.25 to -0.06). Both are consistent with the printed interval under rounding and were not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to five chi-square statistics printed in the results text. It does not extend to the regression coefficients, confidence intervals or standard errors in Tables 1 to 7, which were read but not counted. It does not extend to the four supplementary files referenced in the text, which were not read. The respondent-level survey data, the analysis code and the exact model specifications for the multilevel models are not part of the cached source, so the chi-square statistics could not be traced to their inputs. The verdict makes no claim about the sampling method, the convenience-sample design, the translation procedures, or the choice of countries and cultural grouping. Those are described in the paper and are outside a deterministic recomputation. The recomputation used the printed degrees of freedom and printed statistics only.
