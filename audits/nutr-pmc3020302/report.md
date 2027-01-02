# Audit Report: Dramatic Increases in Obesity and Overweight Prevalence and Body Mass Index Among Ethnic-Immigrant and Social Class Groups in the United States, 1976–2008

- Work ID: `nutr-pmc3020302`
- Track: `nutrition-epi`
- DOI: `10.1007/s10900-010-9287-9`
- PMCID: `PMC3020302`
- Journal: Journal of Community Health

## Target Work & Canonical Source Anchors

The target is a 2010 cross-sectional analysis in the Journal of Community Health of US adults aged 18 and older, using National Health Interview Survey (NHIS) pooled samples of 323,627 adults for 1992–1995 and 154,649 adults for 2003–2008. Table 5 uses the 2001–2006 National Health and Nutrition Examination Survey (NHANES). The canonical source is the JATS full-text XML listed above (`pmc_pmc3020302`). The cached copy includes Tables 1 to 5 and two figures (Fig. 1 and Fig. 2). No value in this report was read from a figure image, and the cached body text refers to no supplementary material.

Prevalences in Tables 1 and 2 are survey-weighted observed values. Odds ratios are logistic-regression estimates whose covariate sets are listed in the table footnotes. The paper does not state how its 95% confidence intervals were computed. Table 3 reports observed and adjusted mean BMI. The printed values in this report are taken directly from the cached XML tables. Derived values are labelled as derived.

## Audited Claims & Verbatim Quotes

Two text statements and six odds-ratio rows were sealed as checks. The two text statements are:

- chk-7, Results: "Compared with Chinese immigrants, all other ethnic-immigrant groups had 3-10 times higher odds of overweight", tested against Table 4.
- chk-8, Results: "70% or higher for American Indians, US-born blacks and Mexicans", tested against Table 2.

For the six odds-ratio rows, each quote below is the printed row, and each check tests the printed estimate against its printed 95% confidence limits:

- chk-1, Table 4, non-Hispanic White recent immigrants, age-sex-year model, obesity: "Recent immigrants 4.50 2.83 7.18" (OR 4.50, CI 2.83 to 7.18).
- chk-2, Table 4, American Indian/Alaska Native, covariate-adjusted model, obesity: "American Indian/Alaska Native 24.11 15.11 38.48 18.93 11.82 30.31" (OR 18.93, CI 11.82 to 30.31).
- chk-3, Table 4, Mexican long-term immigrants, covariate-adjusted model, obesity: "Long-term immigrants 15.15 9.84 23.31 10.82 7.01 16.71" (OR 10.82, CI 7.01 to 16.71).
- chk-4, Table 1, non-Hispanic Black US-born adults, 2003–2008 adjusted odds ratio, obesity: "US-born 23.9 0.3 1.71 1.65 1.77 36.1 0.4 1.60 1.53 1.67" (OR 1.60, CI 1.53 to 1.67).
- chk-5, Table 2, non-Hispanic Black US-born adults, 2003–2008 adjusted odds ratio, overweight: "69.7 0.4 1.72 1.65 1.79" (OR 1.72, CI 1.65 to 1.79).
- chk-6, Table 5, Mexican American immigrants, adjusted odds ratio for calorie intake of 3,500 kcal or more: "10.7 1.0 0.51 0.38 0.69" (OR 0.51, CI 0.38 to 0.69).

Narrative statements that were compared with the tables but not sealed are quoted or paraphrased in the Falsification section.

## Deterministic Forensic Verification

Two checks fail and are sealed as findings. In chk-7, the text puts every other ethnic-immigrant group at 3 to 10 times the odds of overweight of Chinese immigrants. Table 4 prints 1.22 (0.89 to 1.68) for recent Other Asian and Pacific Islander immigrants in the covariate-adjusted model and 1.27 (0.93 to 1.74) in the age-sex-year model. Long-term immigrants in the same group are at 1.74 and 1.87. In chk-8, the text gives an overweight prevalence of 70% or higher for US-born Mexican adults, and Table 2 prints 69.3, which rounds to 69.

The odds-ratio kernel (`log_ratio_ci_midpoint`, decimals 2, OR) was run on every odds ratio with a printed 95% confidence interval. Rows were taken from Table 1 (105), Table 2 (105), Table 4 (112) and Table 5 (40), for a total of 362 rows run. The kernel returned no anomaly for any of the 362 rows. A stricter test was also run: for each row, the printed estimate and both limits were widened by the half-unit of their printed decimal (0.005), and the check asked whether exact log-scale symmetry is possible inside those windows. 362 of 362 rows passed that test, and 0 failed.

Of the 362 rows, 357 have a confidence-interval width above 0.05 and are treated as substantive. The other 5 rows have a width of 0.05 or less and can only be tested for containment. Sealed odds-ratio checks: 6, all passing, which is within the limit of 10 passing rows per table and check type.

The percentage-increase column of Tables 1 and 2 was checked by rounding bounds. For each row, the increase was computed as (2003–2008 prevalence minus 1992–1995 prevalence) divided by the 1992–1995 prevalence, using the printed prevalences widened by ±0.05 each. All 104 rows with a printed increase have a feasible value inside the printed increase ±0.05. Example: US-born obesity in Table 1 prints 15.6 and 26.5 and an increase of 70.6; the feasible range from the rounding windows is 69.01% to 70.74%, which contains the printed value.

Table 3 increases were checked the same way for both the absolute and percentage columns. Using observed means (1992–1995 and 2003–2008), 56 of 56 rows are feasible. The same test on the adjusted-mean columns fails for 30 of 56 rows, so the printed increases were computed from observed means. No nhst, contingency or grim check was run, because the tables print no counts, test statistics or p values that would allow one.

Printed values used: every odds ratio, confidence limit, prevalence and BMI value in the tables. Derived values: the rounding windows, percentage increases, absolute BMI changes and the log-scale midpoints. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a Wald-type interval on the log scale, the odds ratio equals the square root of the product of its lower and upper limits. The kernel uses this identity and accepts a printed estimate when it lies inside the window that the rounding of the three printed values allows. For chk-1, the exact geometric midpoint of the printed limits is sqrt(2.83 × 7.18) = 4.508 (derived), which rounds to 4.51, while the printed estimate is 4.50. The printed 4.50 is therefore reached only when the unrounded limits fall inside their ±0.005 windows, and the strict test above confirms that such values exist. The check would fail if the printed limits were both moved by more than the rounding windows in the same direction.

For the two findings, chk-7 would pass if the sentence gave the lower end as about 1, or named the Other Asian and Pacific Islander immigrants as an exception. Chk-8 would pass if the sentence read 69% or higher.

For the percentage-increase check, the sensitivity is set by the rounding of the two prevalences. A one-decimal prevalence on a base of 15.6 carries a window of about 0.3 percentage points in the increase, so a printed increase is only testable to that width. This is why the feasibility test uses both windows rather than the printed point values.

## Falsification Checks & Alternative Explanations

Methods quote used for Tables 1, 2 and 4: "Multivariate logistic regression was used to examine the association between the binary outcomes of obesity and overweight and selected socioeconomic and demographic factors." Table 5 uses the footnote "Adjusted by weighted least squares or logistic regression."

Alternative explanation tested: the paper's 95% intervals may not be symmetric on the log scale. All 362 rows pass the symmetry test under the stricter window, so the printed intervals are consistent with Wald-type symmetry. Alternative explanation tested: the increase columns use adjusted rather than observed values. The adjusted variant fails on 30 of 56 Table 3 rows, so the observed variant is the one that reproduces.

For chk-7 and chk-8, rounding and model choice were tested. The lowest overweight odds ratio is below 3 in both models of Table 4, and 1.22 cannot round to 3. Filipino and Asian Indian recent immigrants (both 2.69) do round to 3. For chk-8, American Indians (69.6) and US-born Black adults (69.7) round to 70, while 69.3 does not.

Narrative statements checked against the tables and left unsealed, each with its reason:

1. Conclusion: "10–14 times higher obesity prevalence than Chinese immigrants". The Results give "14–19 times higher odds", which Table 4 supports (13.52 to 18.93). Odds and prevalence are different measures, so the two sentences do not contradict each other. The prevalence for all Chinese immigrants combined is not printed; the subgroup values 2.3% and 3.2% give ratios of roughly 10 to 17 (derived), so the statement cannot be tested exactly.
2. Results: "4–13 times higher odds of obesity" for white, Black, Mexican, Cuban and Central and South American immigrants. The covariate-adjusted values run from 4.33 to 10.82. Every listed group is inside the stated range, so the statement is loose at its upper end but not contradicted.
3. Abstract and Results: socioeconomic gradients "decreased over time". In Table 1 the occupation disparity index rises from 21.14 to 21.85, while the occupation gamma falls from -0.11 to -0.09 and the education and income measures fall. The result depends on the measure used.
4. Income periods. The Methods state that detailed income categories were not available for 2007–2008, while Tables 1 and 2 print one income set under the 2003–2008 heading. The period behind the income rows cannot be settled from the printed material.
5. Results, annual rates of increase of "4.5% and 4.6%". Compounding the printed endpoints over 17 years gives 4.36% and 4.69% (derived). The averaging method is not stated.

Not testable from the printed material: the relative index of disparity and gamma values (no group counts are printed); the 1976 values and the 1991 values that appear only in the text or in Figure 1; the physical-activity odds ratio of 1.54, whose model is described as not shown; and the significance markers on the increases, whose test is not stated. These are outside the kernel's inputs.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two text statements (chk-7 and chk-8) that their own tables contradict. The tables themselves showed no failing row: all 362 odds ratios and all percentage increases are internally consistent. The five narrative items above remain open because the quantity needed is not printed or the statement depends on the measure chosen. They are listed so that a reader can check them against the printed tables.

The analysis covers the printed tables only. Survey weights, design effects and the NHIS sampling frame were not re-analysed. The NHANES table was checked only for odds-ratio internal consistency, not for its dietary means. No supplement, registry record or external data source was used.
