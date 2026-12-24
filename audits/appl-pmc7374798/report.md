# Audit Report: State handgun purchase age minimums in the US and adolescent suicide rates

- Work ID: `appl-pmc7374798`
- Track: `applied-econ`
- DOI: `10.1136/bmj.m2436`
- PMCID: `PMC7374798`
- Journal: BMJ 2020 (regression discontinuity and difference-in-differences analyses)

## Target Work & Canonical Source Anchors

The target is a study of state policies that set the minimum age for handgun purchase at 18 or 21 years and the suicide rate among adolescents. It uses a regression discontinuity analysis of ages 13 to 20 in 46 states (554 461 961 adolescents, 2001 to 2017) and a difference-in-differences analysis of 18 to 20 year olds in four policy-change states and 46 comparison states (168 934 041 person-years, 2002 to 2014). The canonical source is the PMC JATS XML, `pmc_pmc7374798`, as recorded in the source snapshot. Precheck found four tables, two figures and one supplement. Precheck reported no prior scrutiny. Its reference-integrity lookup returned HTTP 429 (too many requests) and screened zero references, so the reference list was not screened by the tool.

## Audited Claims & Verbatim Quotes

The audited claims are the race and population counts in Tables 1 and 3, the incidence rate ratios in Table 2, the linear estimates in Table 4, and the sample sizes and rate arithmetic stated in the Abstract, Results and Discussion. Quotes were obtained with `desk.py quote`. For example, the Table 1 minimum-age-18 block is anchored by "n=363 946 635" and the white adolescent count "175 117 772", and the Table 2 treated-indicator estimate by "1.26 (1.10 to 1.45)".

The methods sentences used as the methods quotes are: "we described population characteristics in states with age 18 relative to age 21 handgun sales policies" (regression discontinuity population), "As a first step, we compared population characteristics in intervention and comparison states." (difference-in-differences population), and "we estimated negative binomial regression models, with total suicides as the outcome and log population as an offset" (incidence rate ratios).

Text sentences that restate printed numbers were matched directly. The Abstract's 554 461 961 adolescents equals 363 946 635 plus 190 515 326 from the two minimum-age groups in Table 1. The Abstract's 168 934 041 equals 7 197 257 plus 161 736 784 from Table 3. The Abstract's 1.91 and 1.83 fewer suicides per 100 000 match Table 4.

## Deterministic Forensic Verification

Ten checks were sealed. Four are `supplement_conservation` count-sum checks: the eight race counts in each Table 1 block (minimum age 18 and minimum age 21), each summed across both age columns, reconcile exactly to the printed n (363 946 635 and 190 515 326). The same mode reconciles the Table 3 race counts to the printed person-year totals for intervention states (7 197 257) and comparison states (161 736 784). Two further `supplement_conservation` checks reconcile the Abstract sample sizes to their subgroups. Four are `table_ratio_and_subgroup` checks on the Table 2 incidence rate ratios, which reproduce within the kernel's half-unit rounding at two decimals. All ten return REPRODUCED_CLEAN.

The eight Table 1 and Table 3 race blocks also carry 24 printed percentages. These were recomputed by hand against the block totals and reproduce at one decimal (for example 75.0 for white adolescents aged 13 to 17 in the minimum-age-21 block, where the computed value is 75.0494). They are not sealed, because the contingency kernel's percentage test needs cell bindings and the space-separated counts cannot bind. Counting rule: the count-sum checks are treated as substantive only because their printed percentages reproduce; the percentages were checked by hand.

Rows run through the kernel: 10 checks (4 supplement blocks for Table 1 and Table 3, 2 abstract sample reconciliations, 4 Table 2 ratios). Rows sealed: 10. The Table 4 linear estimates (21 printed confidence intervals) were recomputed by hand and reproduce within rounding, but no kernel mode covers linear-scale intervals, so none are sealed.

Two printed interval values do not reproduce a symmetric midpoint by hand, and they are not sealed. The first is the parallel-trends estimate for West Virginia and Wyoming, non-firearm suicides: -0.45 (-0.88 to 0.03). The midpoint of that interval is -0.425, and the feasible range within rounding is -0.430 to -0.420. The second is the six-year window sensitivity estimate of -1.24 (-2.33 to -0.70), whose midpoint is -1.515. The six-year value comes from appendix table 7, which is not in the cache, so the source table could not be checked.

Other values were recomputed. The 18.1% relative reduction equals 1.91 divided by the mean of 10.54, and 221 fewer suicides per year equals 0.181 times 1220, with the CI bounds giving 81 and 362. The Introduction gives 17 states with age 21 limits by June 2020 and 33 without, while the Methods give 12 age 21 states over the study period and 33 age 18 states in March 2020. These refer to different dates and definitions and are not treated as errors. The Table 1 population-density and firearm-ownership rows (34 states, 12 states) match the 34 and 12 state split in the Methods.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counterfactual value is needed for the sealed checks, since every printed count reconciles and every printed ratio interval reproduces within rounding. For the two unsealed text values, a symmetric midpoint would require -0.45 to lie between -0.430 and -0.420, and -1.24 to lie between -1.52 and -1.51. Each printed point differs from its own midpoint by more than the half-unit rounding of 0.005. A reader who knows whether those intervals were produced by a different method, such as permutation intervals, could recheck them. The paper states that its DiD estimates use permutation-adjusted P values but does not state the interval method.

The model-based averted-death figures (344 in the regression discontinuity analysis, 406 in the sensitivity analysis) depend on predicted probabilities that are not printed, so no counterfactual value is computed for them here. The 35.5% firearm-suicide reduction depends on a mean firearm suicide rate that is not printed.

## Falsification Checks & Alternative Explanations

For the Table 1 and Table 3 count reconciliations, the first alternative considered was that the percentages use a denominator other than the sum of the printed race categories, such as a total including unclassified records. Under that alternative the printed percentages would not reproduce, and they do reproduce against the category sums, so that alternative is ruled out for the 24 percentages checked by hand. The printed n values are also exactly the sum of both age columns, which rules out a separate unprinted total.

For the Table 2 ratios, a non-Wald interval method would produce asymmetric intervals on the log scale. All four printed intervals are symmetric within rounding, so no alternative is needed to explain them.

For the two text values that do not reproduce, the benign alternatives are a permutation-based interval or a different window definition. Neither is stated in the text, so the values are reported rather than sealed. The Introduction's 17 states with age 21 limits by June 2020 and the Methods' 12 states with an age 21 minimum over the study period differ by reference date and definition, and this is a labelling difference only.

## Limitations & Scope of Verdict

The verdict covers the ten sealed checks: four count-sum reconciliations of Table 1 and Table 3, two Abstract sample reconciliations, and four Table 2 ratio intervals. The Table 4 linear estimates were checked by hand but not sealed, because no kernel mode covers linear intervals with permutation-adjusted P values. The appendix tables and figures 1 and 2 were not in the cache, so their values were not tested. The model-based counts of averted deaths are not reproducible from the printed material.

The REPRODUCED_CLEAN verdict is limited to the sealed checks. The two unsealed text interval values and the derived averted-death figures are described above with their reasons. The verdict does not evaluate the study's identification strategy, the parallel-trends assumption, or the policy conclusions.
