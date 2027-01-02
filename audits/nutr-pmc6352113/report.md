# Audit Report: Family Income at Birth and Risk of Attention Deficit Hyperactivity Disorder at Age 15: Racial Differences.

- Work ID: `nutr-pmc6352113`
- Track: `nutrition-epi`
- DOI: `10.3390/children6010010`
- PMCID: `PMC6352113`
- Journal: Children (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6352113 (`pmc_pmc6352113`, SHA-256 `5070eb48665a223a96e62d68a63280f36f64a6f7705342e91a129c6a73b1295b`). The article prints three tables and no figures. No supplementary files are printed in the cached source, so none were checked.

The study is a secondary analysis of the Fragile Families and Child Wellbeing Study (1998 to 2016). The analytic sample is 2006 youth, of whom 360 are White and 1646 are Black. The outcome is parent-reported ADHD at age 15. The main predictor is family income at baseline. Race is the moderator. Child gender, maternal age and family type are covariates. Methods 2.6 states that design-based standard errors were obtained by Taylor series linearization with sampling weights, using Stata sub-population commands. Four logistic regressions are reported: Model 1 and Model 2 in the pooled sample (Table 2), and Model 3 and Model 4 by race (Table 3). Table 1 gives survey-weighted percentages and means by race.

The design degrees of freedom used for the t-based intervals and p values are not printed anywhere in the article.

## Audited Claims & Verbatim Quotes

The audited claims are the odds ratios, standard errors, 95% confidence intervals, t statistics and p values in Tables 2 and 3, the survey-weighted percentages, means and confidence intervals in Table 1, the sample sizes in the abstract and Results, and the descriptive sentences in Results and Discussion that refer to those numbers.

The methods sentence used as the falsification anchor reads: "From our logistic regressions, we reported adjusted odds ratios (ORs), standard errors (SE), 95% confidence intervals (CIs), and p levels."

Representative table rows, quoted as printed in Table 2: "Race (Black) 0.22 (0.14) 0.06–0.79 -2.41 0.022" and "Family Income at Baseline × Race 1.03 (0.01) 1.01–1.06 2.99 0.005". Table 3, Model 4: "Family Income at Baseline 1.02 (0.01) 1.00–1.03 2.38 0.024".

Sample sizes: the abstract states "2006 youth who were either White (n = 360) or Black (n = 1646)". Table 1 prints "All (n = 2006)", "Whites (n = 360)" and "Blacks (n = 1646)". The three totals agree with each other.

## Deterministic Forensic Verification

Log-ratio midpoint check (kernel `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, ratio kind OR, 2 printed decimals): 23 odds ratios with 95% confidence intervals were run. All 23 passed containment, the log-scale midpoint test and the asymmetry test. Of these, 18 have a confidence interval wider than 0.05 and are substantive. They are sealed as checks chk-1 to chk-18: 10 rows from Table 2 and 8 rows from Table 3. The 5 rows with a confidence interval of width 0.05 or less (family income in Table 2 Models 1 and 2, the income-by-race term in Model 2, family income in Table 3 Models 3 and 4) passed but are containment-only by the kernel's own rule, so they are listed as untested and are not used as verification.

Counts from a kernel script run over all 23 odds-ratio rows: 23 run, 23 passed, 18 sealed as substantive (the checks listed in proof.json), 5 not substantive because the interval is narrow.

Hand recomputation of the t statistics and p values (not a kernel check, because the kernel needs a degrees-of-freedom value the paper does not print). For each odds ratio the log-scale estimate is ln(OR), its standard error is SE divided by OR, and the printed t should equal ln(OR) divided by that standard error. Rounding bounds were taken at half a unit of the last printed digit for OR, SE, interval limits and t, and the two-sided p was then computed from a t distribution for every degrees of freedom from 1 to 1999, with the normal limit used above that.

- For all 23 rows, the printed t statistic lies within half a unit of the range produced by rounding bounds on the printed OR and SE. Example: the Model 2 income-by-race term gives a t range of about 1.7 to 7.1 from its rounding bounds, which contains the printed 2.99.
- For every row, the printed interval is consistent with the printed standard error at some critical value of at least 1.96, the expected form of a t-based interval. The eight Male and Married rows with the tightest rounding bounds give an implied critical value between 2.00 and 2.07, which corresponds to about 30 degrees of freedom (t at 30 df is 2.04).
- For every one of the 23 rows, the printed p value lies inside the range produced by the rounding bounds over all degrees of freedom from 1 to the normal limit. No printed p is below that range, so no printed p falls outside every admissible degrees-of-freedom value.
- Common degrees-of-freedom range across the rows of each model, from the rounding-bound grid: Model 1 about 30 to 37, Model 2 about 31 to 34, Model 3 about 30 to 38, Model 4 about 30 to 33. The paper does not print these values, so they are derived, not stated.
- Sensitivity of one p value to that unstated value: the income-by-race term in Model 2 (OR 1.03, t 2.99, printed p 0.005) fits degrees of freedom from about 30 to 46. If the reference were the normal limit, with N minus parameter count (about 2000), the two-sided p would be about 0.0028, below the printed 0.005. The printed value is therefore reproduced by a design-based degrees-of-freedom value, and not by the sample-size-based one. Because the paper does not state which reference it used, this row is not sealed as a finding.

Table 1 (survey-weighted, not a kernel check). Each printed interval midpoint equals the printed estimate within rounding, for all percentages and means. For the means, the half-width divided by the printed standard error is 2.04 in all six cases. For the percentages, the half-widths imply standard errors that round to the printed values. The pooled percentages equal a weighted mixture of the two race groups with a Black weight of about 0.40 in every row (values from 0.403 to 0.406 across eight variables). The asterisks on the Table 1 row labels agree with the differences derived from the printed standard errors: maternal age difference 4.87 with standard error about 1.00, income difference 37.61 with standard error about 4.83, family type difference about 51 points with standard error about 5.8, and the sex and ADHD differences about 6 and 1 points with standard errors about 7.8, which are not significant. These are approximate derived values, not exact tests.

Rows that sit near a threshold: the income-by-race term has a log-scale midpoint of 1.035 against a printed 1.03, which is at the edge of the rounding bound and passes. The Table 2 Model 1 income row has an asymmetry z of 0.64, but its printed and midpoint values differ by 0.005, inside 2.5 half-units (0.0125), so it passes. It is a narrow-interval row and is not sealed.

Unsealed rows with printed p values (23 rows, all of Tables 2 and 3): the p values depend on an unstated degrees-of-freedom value, so each is listed as untested with the reason above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No kernel failure was found, so no counterfactual value is proposed. The mechanism diagram shows the route used for each odds ratio: the printed ratio and interval are converted to the log scale, the midpoint is compared with the printed estimate within half a unit of its last printed digit, and the asymmetry and interval containment are tested.

Rounding sensitivity: for an odds ratio printed to two decimals, the half-unit is 0.005 on the ratio scale, which is a larger relative tolerance for ratios near 0.2 than for ratios near 3. The log-scale midpoint tolerance used by the kernel was applied at the printed precision. The Model 1 intercept has a log-scale midpoint of 0.392 against a printed 0.37. That difference of 0.022 lies inside the rounding range of its lower interval limit, which is printed as 0.03 and could be anywhere from 0.025 to 0.035, so the kernel's midpoint test passes it.

Degrees-of-freedom sensitivity: the one quantity that changes the p values is the unstated degrees of freedom. Within the range derived above, all 23 printed p values are reproduced. Outside it, at the normal limit, the income-by-race p of 0.005 would not be reproduced, so that row is the most sensitive to the reference distribution.

## Falsification Checks & Alternative Explanations

Alternative explanations considered for the absence of a finding:

- Rounding. Every odds ratio, interval limit and t statistic passes within the half-unit of its printed precision. No difference was larger than rounding allows.
- Unstated design degrees of freedom. The Methods state design-based Taylor linearization, which uses a t reference with design degrees of freedom. These are not printed, so p values are consistent with the range above and are not treated as a discrepancy.
- Asymmetric interval construction. The paper does not say whether intervals were computed on the log scale. The kernel's asymmetry test was run with the default setting, and all 23 rows passed it. No row needed the asymmetric-method exemption.
- Missing-data or subgroup denominators. Table 2 and Table 3 state their n values (2006, 360 and 1646), and these sum correctly. No count table is printed, so no count sum was tested.

Wording observations. These are descriptions rather than numbers, so they are not sealed:

1. The Methods (2.6) refer to "a race by poverty status interaction term", while Table 2 labels the term "Family Income at Baseline × Race". Poverty status is not a separately printed variable.
2. Results 3.3 describes the Black-youth income estimate in Table 3 Model 4 (OR 1.02, 95% CI 1.00–1.03, p = 0.024) as a "marginally significant risk effect". The printed p is below 0.05, and the interval excludes 1.
3. The Discussion states that high income "reduced ADHD risk for White but not Black youth". The Table 3 income estimate for Black youth is above 1, with a printed p of 0.024. The statement is a reading of the direction and significance of that term, not a numeric mismatch.

No claim in the text was found to contradict a printed number in a table.

## Limitations & Scope of Verdict

This verdict covers only the arithmetic consistency of the printed values in the article text, Table 1, Table 2 and Table 3. It does not test whether the analysis is correct, whether the model is appropriate, or whether the conclusions follow. The underlying Fragile Families data were not downloaded, so the regressions were not refit.

The degrees of freedom of the design-based t intervals are not printed, so p values and their intervals were checked as a range, not as a single value. The 5 narrow-interval rows and the 23 p values are therefore listed as untested, with their reasons, and support the verdict only through the 18 sealed checks. The 18 sealed checks are odds-ratio midpoint checks; the kernel cannot test the logistic coefficients directly because it requires printed coefficients on the log scale, and none are printed.

The article prints no supplementary tables, and none were examined. The count of sealed checks in this report matches the 18 checks listed by the verification run.
