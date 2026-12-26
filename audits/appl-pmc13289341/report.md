# Audit Report: Assessing the demand for cigarettes and e-cigarettes among US adult e-cigarette users: a cross-sectional study using a demand system approach.

- Work ID: `appl-pmc13289341`
- Track: `applied-econ`
- DOI: `10.1136/bmjph-2025-004801`
- PMCID: `PMC13289341`
- Journal: BMJ public health

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC13289341 (`pmc_pmc13289341`, SHA-256 `c5bde1191aa33b7b9d8b148e7c698091b10bab9de445401bef3f60beaaf678d6`). The paper estimates expenditure, own-price and cross-price elasticities for cigarettes and e-cigarettes with a Quadratic Almost Ideal Demand System (QUAIDS). The analytic sample is 771 US adults who use e-cigarettes, drawn from 808 respondents after 29 were dropped for missing e-cigarette price data and 8 for zero or missing expenditures. The printed tables are Table 1 (summary statistics, N=771), Table 2 (five elasticity models, with model 5 restricted to 263 dual users) and Table 3 (five coefficient models for the cigarette budget share). The Results state that the reported analyses are unweighted.

The supplementary appendix, including the weighted analyses in its Table A1, was not retrieved. Claims that depend on it are not audited here.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited.

First, the Table 1 percentages at N=771. The printed race shares are White 85.15% and Other 7.72%, with Black 7.13%. The printed household income shares are 45.14%, 30.60% and 24.26%. The printed marital shares are 40.34%, 35.80% and 23.86%. The inclusion quote is "The final analytical sample consists of 771 adults". The unweighted quote is "analyses reported in the study are unweighted". The race categories quote is "race (Black, Other races, White as reference)".

Second, the Table 2 elasticities and the Abstract and Results claims derived from them, for example the cigarette expenditure elasticity of 1.72 to 3.08 and a 10% expenditure rise associated with 17% to 30% higher cigarette use.

Third, the Table 3 coefficient, standard error and star triples. The footnote quote is "p<0.1, **p<0.05, ***p<0.01. QUAIDS". The printed married coefficient in model 2 is -0.050 with a double star and a standard error of 0.033. The printed constant in model 4 is -0.617 with a double star and a standard error of 0.338.

## Deterministic Forensic Verification

Rows run and sealed:

- GRIM at N=771 on the 30 printed Table 1 proportions and percentages (2 binary means and 28 percentages). 25 are feasible. Five are not: White 85.15%, Other race 7.72%, marital Other 23.86%, income 50k to under 100k 30.60%, and income 100k or more 24.26%. The two income values and the marital value are sealed (chk-3, chk-4 and chk-7). The race values are not sealed (see below).
- GRIMMER at N=771 for the age mean 45.23 and SD 14.60, with integer ages. Feasible (witness sum 34869).
- Count sums that reproduce printed percentages: the user-status counts 275, 422 and 74 sum to 771, the 30-day smoking counts 161, 114, 422 and 74 sum to 771, and the e-cigarette use counts 541 and 230 sum to 771. All reproduce their printed percentages. Region, education, house type and employment counts implied by the printed percentages also sum to 771.
- Subgroup mean conservation for the cigarette expenditure share: (275 x 0.5540) / 771 = 0.1976, which rounds to the printed 0.20. Consistent.
- Interval containment for the 30 Table 2 estimates: all 30 lie inside their printed 95% intervals.
- Star screen against the printed Table 3 standard errors: 75 coefficient, standard error and star cells. Two fail (chk-5 and chk-6). The remaining 73 agree with a two-sided normal p-range.
- Star screen of Table 2 against Wald p-values implied by the printed intervals: 30 cells. Two disagree (cigarette own-price models 4 and 5, not sealed). One cell (EC on cigarettes, model 1, unstarred, implied p 0.076 to 0.12) is within rounding of the threshold.

Sealed checks: 5 failing rows (chk-3 to chk-7). Each is a single printed value or star that fails its kernel check.

Derived values. The percentages at N=771 are derived from printed counts or from the stated N. The implied counts are not printed. For income, 236 and 187 of 771 are 30.61% and 24.25%, against the printed 30.60% and 24.26%. For marital status, 184 of 771 is 23.865%, which prints as 23.87%, against the printed 23.86%. For race, 656, 55 and 60 of 771 give 85.08, 7.13 and 7.78, but the three printed shares all fit a base of 505 (430, 36 and 39).

Printed, derived and figure values. Every printed value used here comes from the cached JATS table text. Derived values are the GRIM bounds, sums, implied counts and p-ranges listed above. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each Table 1 block, the rounding conventions were tested with the same count of respondents (348, 236 and 187 for income; 311, 276 and 184 for marital status). Half-up rounding, floor, ceiling and largest-remainder rounding were each applied. For income, floor reproduces 30.60% only, and ceiling reproduces 24.26% only. No convention reproduces the whole block (45.14, 30.60, 24.26), and no base below 771 fits all three shares, so both income values are sealed. For marital status, largest-remainder rounding, which adjusts shares to add to exactly 100, reproduces all three printed values. The paper does not state that method, and the other blocks do not follow it, so the 23.86% value is sealed as a minor rounding miss of 0.0051 points against a tolerance of 0.005. Smaller bases of 176, 352, 528 or 704 would also fit the marital block, but two of its three values already fit 771, and the table header states N=771.

For the Table 3 stars, the printed standard error gives p of 0.120 to 0.140 for the married coefficient (model 2) and 0.068 to 0.069 for the constant (model 4). Neither reaches the p below 0.05 indicated by the double star.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under the benign alternatives that the paper does not rule out.

1. Rounding convention. The GRIM checks were rerun under half-up, floor, ceiling and largest-remainder rounding. No single convention reproduces the printed income block. The one-cell match under floor (30.60%) or ceiling (24.26%) does not hold for the rest of the same block, so it does not clear the value.
2. Denominator. The paper states that the final analytical sample is 771 and that the reported analyses are unweighted, so the GRIM denominator is 771. No base from 5 to 770 fits the three income shares. A base of 505 fits the three race shares, so those are not sealed.
3. Degrees of freedom and standard error method. For the two Table 3 stars, the p-value was recomputed with t distributions at 38, 100 and 760 degrees of freedom. The married coefficient gives p of 0.138, 0.133 and 0.130. The constant gives p of 0.076, 0.071 and 0.068. None falls below 0.05. The paper does not state the standard-error estimator, but none of these choices reaches the double-star level.
4. Footnote convention. The footnote gives p below 0.05 for two stars. The bound 0.05 is used as the reported p.

Rows not sealed, with reasons:

- Table 1 race block: White 85.15% and Other 7.72% do not fit 771, but all three race shares fit a base of 505 (430, 36 and 39). The table notes do not say whether every respondent answered the race item, so an unstated smaller base is possible. Against that reading, the models in Table 2 report 771 observations and Table 3 includes race among the controls.
- Table 2 cigarette own-price stars, models 4 and 5: the printed intervals imply Wald p of about 0.010 (printed **) and 0.015 (printed *). Model 4 sits at the 0.01 limit within rounding. For model 5 the printed statement p<0.1 is still true, although ** would also apply.
- Table 1 continuous rows (prices, total expenditure and taxes): not testable from printed summaries.
- Abstract "30%" for the cigarette expenditure effect: derived 30.8, within tolerance for an integer percentage.

## Limitations & Scope of Verdict

The verdict covers the five sealed rows: three Table 1 percentages and two Table 3 stars. It does not establish that the QUAIDS elasticities in Table 2 are correct or incorrect, because the model estimates cannot be recomputed from printed summary statistics and no individual-level data were retrieved. The supplementary weighted analyses and tables were not downloaded. The verdict depends only on the printed values in the cached XML. No correction notice was retrieved. Headline impact is recorded as does_not_affect_headline, because the failing values are descriptive percentages and a control-variable star, not the elasticities on which the abstract rests.
