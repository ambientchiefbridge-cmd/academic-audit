# Audit Report: Social determinants of health and premature death among adults in the USA from 1999 to 2018: a national cohort study.

- Work ID: `nutr-pmc10349537`
- Track: `nutrition-epi`
- DOI: `10.1016/s2468-2667(23)00081-6`
- PMCID: `PMC10349537`
- Journal: The Lancet. Public health

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC10349537 (`pmc_pmc10349537`, SHA-256 `0d559dadef86fab95778d579630d331742191bd584480c420100e2f5ab7af208`). The article prints three tables and two figures. The cached source contains the main text and tables; the appendix (pages 2 to 17, referred to throughout the text) is not in the cached source and was not checked.

The study is a cohort of 48170 adults aged 20 to 74 years from ten NHANES cycles between 1999 and 2018, linked to the National Death Index with follow-up to 2019. The outcome is death before age 75. Eight social determinants of health are analysed: employment, family income-to-poverty ratio, food security, education, health-care access, health insurance, home ownership and marital status. Table 1 gives unweighted counts with population-weighted percentages. Table 2 gives deaths, person-years, weighted incidence rates and hazard ratios from Cox models. Table 3 gives hazard ratios and relative contributions from a multiple mediation analysis of the Black-White difference.

## Audited Claims & Verbatim Quotes

The audited claims are the counts and percentages in Table 1, the deaths, person-years, rates and hazard ratios in Table 2, the hazard ratios and relative contributions in Table 3, the cumulative-SDoH hazard ratios stated in the Results, and the sentences of the Abstract, Results, Discussion and Conclusions that refer to those numbers.

The methods sentence used as the falsification anchor reads: "We estimated the associations of SDoH with all-cause mortality using Cox proportional hazards regression, with age as the timescale."

Representative table rows as printed in Table 2: "Unemployed 1380/11941 114 592 10·90 (10·05–11·74) 6·84 (6·01–7·68) 3·06 (2·79–3·36) 2·11 (1·91–2·33)". Table 3: "Black vs White race 1·59 (1·44 to 1·76)" and "Black vs White race 1·00 (0·91 to 1·10)".

The text states "3194 deaths before age 75 years were recorded (930 Black participants, 662 Hispanic participants, 1453 White participants, and 149 other participants)".

## Deterministic Forensic Verification

Hazard-ratio midpoint check (kernel `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, 2 printed decimals, middle-dot decimals written with a normal decimal point). Counts from a kernel script run over every hazard ratio with a printed interval:

- Table 2: 16 hazard ratios (8 categories, two models each). All 16 passed.
- Table 3: 10 hazard ratios. All 10 passed.
- Text only: 9 hazard ratios stated in the Results and Abstract (the Hispanic comparisons 0.84 and 0.50, the cumulative-SDoH values 1.93, 2.24, 3.98, 4.78, 6.08 and 7.82, and the crowded-housing value 1.23). All 9 passed.

In total 35 rows were run and 35 passed. The kernel's sealed checks are the 20 table rows listed in the proof (10 from Table 2, which is the per-table limit, and all 10 from Table 3). Six Table 2 Model A rows also passed and are listed as untested with the reason that they exceed the per-table limit. The nine text-only values were run and passed but were not sealed because they restate figure-based or appendix values and repeat no table row.

Arithmetic checks by hand, not kernel checks. These were done on the printed numbers:

- Table 1 counts. Each category's counts sum to its column total within the missing-data gap. The employment block is short by 40 (8, 9, 12 and 11 by race), which is 0.08 percent of 48170. The family income block is short by 4390, which is 9.1 percent of 48170 (as a share of each group's total: 9.9 percent Black, 12.4 percent Hispanic, 6.1 percent White, 10.8 percent other). The cumulative SDoH block is short by 5604, which is 11.6 percent. Each shortfall is consistent with the stated statement that less than 3 percent of values were missing for all variables except family income. The cumulative count needs all eight variables, so its shortfall must be at least the income shortfall, and it is (5604 against 4390).
- Table 1 and Table 2 agree. Every category count in Table 2 (for example 36189 employed and 11941 unemployed) matches Table 1.
- Deaths. The Table 2 deaths blocks sum to 3194 for health-care access and for employment, and to 3100 for food security, 2893 for income and 3142 for home ownership. The shortfalls in the smaller blocks (94, 301 and 52 deaths) are consistent with the counts of missing values above.
- Race-specific deaths in the Results sum to 3194 (930 + 662 + 1453 + 149). The secondary analysis deaths sum to 9175 (1798 + 1556 + 5493 + 328).
- Percentages of race in the Abstract. The unweighted shares (21.9, 27.4, 40.7 and 9.9 percent) reproduce from the counts 10543, 13211, 19629 and 4787 out of 48170.
- Midpoints of the printed intervals for rates, rate differences and Table 1 percentages lie within rounding of the printed estimate (for example 4.23 with interval 4.00 to 4.46; 6.84 with 6.01 to 7.68; 79.8 percent with 79.1 to 80.5).

Table 1 percentages, Table 2 incidence rates and person-year comparisons cannot be recomputed from the counts. The footnotes state that the percentages and rates are population-weighted, and, for example, the crude rate from 1814 deaths and 366477 person-years is about 4.95 per 1000 against a weighted 4.23. Those rows are therefore listed as untested.

Rows nearest a kernel threshold: Table 2 Model B rent (asymmetry z 0.09) and Table 3 regular health-care access (asymmetry z 0.07) are the largest asymmetry values among the sealed rows, against a threshold of 0.35, and both pass. Table 3 regular health-care access has a log midpoint of 0.994 against a printed 1.00, a difference of 0.006 inside 2.5 half-units (0.0125), so it passes. No row failed any kernel test.

Untested statements with printed numbers. These are listed with the reason:

1. The text says the income-to-poverty ratio is "9.6% missing". The unweighted counts in Table 1 imply 4390 of 48170, or 9.1 percent. The basis of the 9.6 percent is not stated (weighted or unweighted, and on which sample), so the two values cannot be reconciled from the article.
2. Methods say all-cause mortality "was not significantly different between Hispanic, White, and other populations". The Results give an age-gender-adjusted hazard ratio of 0.84 (0.72 to 0.98) for Hispanic vs White participants, whose interval excludes 1. The intervals of the age- and gender-standardised rates (445, 349 to 574, against 546, 474 to 630) overlap. Which comparison the sentence refers to is not stated.
3. The Conclusions say the SDoH "completely explain" the Black-White difference. The direct-effect hazard ratio is 1.00 with interval 0.91 to 1.10. That interval allows residual differences of up to about 10 percent in either direction, so the wording is stronger than the printed interval.
4. The Discussion says Black adults were "around twice as likely" to have food insecurity. The population-weighted percentages in Table 1 are 34.9 (Black) and 15.4 (White), a ratio of 2.27. The wording is approximate and no kernel check applies to a worded ratio.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No kernel failure was found, so no counterfactual value is proposed. The diagram shows the route used for each hazard ratio: the printed ratio and interval are put on the log scale, the log midpoint is compared with the printed estimate within half a unit of its last printed digit, and the asymmetry and containment tests are applied.

Sensitivity to rounding: the midpoint tolerance for a ratio printed to two decimals is half a unit on the ratio scale, which is a larger relative tolerance for the small ratios in Table 2 (for example 0.98) than for the larger ones. The kernel applied the tolerance at the printed precision. The largest asymmetry value among the sealed rows is 0.09 (Table 2 Model B rent row), well below the kernel threshold of 0.35.

Sensitivity of the text-level interpretations: the "completely explain" conclusion depends on the direct-effect interval. On the log scale, the total effect is ln(1.59) = 0.464. A direct-effect hazard ratio of 1.10 (the upper printed limit) leaves ln(1.10) = 0.095, so about 79 percent of the total would be mediated; a direct-effect ratio of 0.91 (the lower limit) would correspond to more than 100 percent. The printed interval therefore permits a mediated share from about 79 percent upward, and a residual effect of about 21 percent of the total. The relative contributions sum to 98.8 percent, or 98.4 to 99.2 percent once the rounding of the eight printed values is allowed for. A direct effect that rounds to 1.00 and a total effect that rounds to 1.59 allow a mediated share of 98.9 to 101.1 percent, so the two ranges overlap. That identity depends on a log-scale decomposition that the paper does not state, so the sum is not sealed.

## Falsification Checks & Alternative Explanations

Alternative explanations considered for the absence of a kernel failure:

- Rounding. Every sealed hazard ratio's midpoint and containment pass within the printed precision.
- Missing data. The unweighted count gaps in Table 1 and the death-count gaps in Table 2 are of a size that the stated missingness (less than 3 percent per variable, 9.6 percent for income) can produce. The income gap of 9.1 percent differs from the stated 9.6 percent, and that difference is listed as an untested statement above.
- Different models. Table 3 is a mediation model, and its hazard ratios for unemployment (2.15, 1.91 to 2.43), income (1.45) and the others differ from the Table 2 Model B values (2.11, 1.48 and so on). These are different estimators, so the difference is not a discrepancy.
- Weighting. Table 1 and Table 2 rates use survey weights, so comparisons with the unweighted counts are not tests of the printed values.

Wording observations, listed above: the Hispanic-White significance sentence, the "completely explain" wording, and "around twice as likely". These are claims about numbers, not kernel failures, and each is listed with its printed values. The Results describe the Table 3 row as "age-gender-adjusted", while the table heading says stratified by birth cohort and adjusted for gender; this is a label difference only.

## Limitations & Scope of Verdict

This verdict covers only the arithmetic consistency of the printed values in the article text, Tables 1 to 3 and the figures' printed numbers. It does not test whether the analysis is correct, whether the mediation method or the choice of SDoH is appropriate, or whether the conclusions follow. The NHANES and National Death Index data were not downloaded, so no model was refit.

The appendix is not in the cached source, and values that the text attributes to it (for example the age-gender-adjusted and fully adjusted Hispanic-White estimates) were not checked. The figures were not read from images, so the cumulative-SDoH values are checked only as printed in the text. Percentages and rates in Tables 1 and 2 are population-weighted and were checked only for internal arithmetic.

The 20 sealed checks are hazard-ratio midpoint checks. The kernel does not test weighted rates or Poisson intervals. The interpretation statements listed above are outside what any kernel check tests and are listed as untested with their printed values.
