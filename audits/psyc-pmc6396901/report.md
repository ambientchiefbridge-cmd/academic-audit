# Audit Report: Health system performance for people with diabetes in 28 low- and middle-income countries: A cross-sectional study of nationally representative surveys.

- Work ID: `psyc-pmc6396901`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmed.1002751`
- PMCID: `PMC6396901`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of population-based surveys from 28 low- and middle-income countries, conducted between 2008 and 2016. The canonical source is the PMC JATS XML record, retrieved as `pmc_pmc6396901` (`jats_xml`, SHA-256 `89b3eb5116243caea9f9de1d9aec08ab5af39dba618e3c7e207fdfaff2a89be9`). The paper reports three tables and three figures. Table 1 lists survey year, response rate, sample size, mean age, female percentage, World Bank income group, and health expenditure for each country. Table 2 gives baseline characteristics of 40,701 participants with diabetes. Table 3 gives multivariable logistic regression odds ratios with 95 percent confidence intervals for testing, treatment, and control. The precheck recorded 13 supplement files, which were not opened.

The article record lists received, accepted, and published dates of 2018-09-05, 2019-01-23, and 2019-03-01. These dates were not used in any check.

## Audited Claims & Verbatim Quotes

The audit targeted the sample-size statement and the Table 3 odds ratios. The sample statement reads: "The final sample included 847,413 adults in 28 LMICs (8 low income, 9 lower-middle income, 11 upper-middle income)." The income-group split was compared with the World Bank group column of Table 1. Counting the Table 1 rows gives 8 low, 9 lower-middle, and 11 upper-middle entries, which matches the statement.

The methods statement reads: "We then used logistic regression models with country-level fixed effects to evaluate predictors of (1) testing, (2) treatment, and (3) control." Each Table 3 cell was quoted through the `desk.py quote` lookup, and the nine selected cells appear in the `source_locator` of their checks. The cells audited were female testing 1.19 (0.91-1.56), age 15-34 treatment 0.32 (0.23-0.44), age 45-54 control 2.52 (1.63-3.90), age 55 or older testing 2.06 (1.83-2.33), age 55 or older treatment 4.43 (3.20-6.14), age 55 or older control 4.77 (2.82-8.06), wealth quintile 5 treatment 1.18 (0.76-1.81), underweight control 0.41 (0.25-0.66), and obese control 3.23 (2.40-4.33).

## Deterministic Forensic Verification

Nine `table_ratio_and_subgroup` checks were run in `log_ratio_ci_midpoint` mode. Each check takes a printed odds ratio and its printed lower and upper bounds, with two-decimal precision, and tests whether the geometric mean of the bounds is consistent with the printed ratio. Each check's `claimed_verdict` is `REPRODUCED_CLEAN`. The methods falsification field quotes the logistic regression sentence above.

Arithmetic checks were also computed outside the check kernel, because the kernel does not take count tables of this shape. Table 1 sample sizes for the 28 countries sum to 847,413, which equals the printed total and the sample statement. Table 2 unweighted counts sum to 40,701 for each variable: sex (9,708 plus 30,993), age (13,340 plus 11,702 plus 10,824 plus 4,835), education including the missing row (9,826 plus 7,575 plus 22,773 plus 527), wealth quintile including the missing row (4,675 plus 5,503 plus 6,676 plus 8,772 plus 10,961 plus 4,114), and body mass index including the missing row (3,111 plus 14,007 plus 9,824 plus 6,483 plus 7,276). These sums are derived values. The printed weighted percentages sum to 100.0 for sex and to 99.9 for age, education, wealth, and body mass index. Allowing 0.05 rounding for each printed value, the possible sums are 99.9 to 100.1 for sex, 99.75 to 100.05 for education, 99.7 to 100.1 for age and body mass index, and 99.65 to 100.15 for wealth. Each range contains 100.0. The weights are not published, so the weighted percentages themselves were not recomputed.

Across all 33 odds ratio rows in Table 3, the largest absolute deviation of the geometric mean from the printed ratio was 1.12 percent (derived). Every row's rounding-feasible range contains its printed ratio. This is a computed result for all rows. Only the nine rows listed above were submitted as kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each audited cell, the counterfactual question is whether a different printed ratio or bound would have been required for the arithmetic to hold. The sensitivity bound is the rounding-feasible range computed from the printed two-decimal values. For the age 55 or older testing cell, the printed ratio is 2.06 and the geometric mean of the printed bounds is 2.0649 (derived). The rounding-feasible range is 2.0599 to 2.0700 (derived), so a printed value in that range would be consistent. The printed value 2.06 lies inside it. The same comparison was made for each of the nine cells, and the ranges are listed in each check's `counterfactual_summary`. Every printed ratio lies inside its range. No counterfactual value was required for any check to pass.

The printed values are the odds ratios and confidence bounds in Table 3 and the sample counts in Tables 1 and 2. The geometric means, deviations, and rounding ranges are derived. No value was read off a figure image, and the three figures were not used in any computation.

## Falsification Checks & Alternative Explanations

The falsification field for each check quotes the logistic regression sentence. This sentence establishes that the odds ratios come from a regression with country fixed effects. It does not establish that the confidence intervals were computed on the log scale, although the consistency of all 33 rows with log-scale symmetry is consistent with a Wald interval on the log scale. An alternative explanation is that the intervals were computed by a different method that also gives approximately symmetric log bounds. The symmetry check cannot distinguish those methods, and a consistent interval does not show that the model was specified or fitted correctly.

Table 3 excludes six countries from the multivariable models, and a footnote excludes five further countries from the testing model. The table caption states 22 countries. The footnote counts are consistent with 28 countries minus six for the main models and minus five more for testing. These exclusions can change the estimates, and the audit did not recompute any model from microdata.

## Limitations & Scope of Verdict

The verdict covers only the nine kernel-checked odds ratio intervals, the three count reconciliations described above, and the consistency of all 33 Table 3 rows with log-scale symmetry. It does not cover the point estimates, which would require the individual-level survey data. The weighted percentages in Table 2 could not be recomputed because survey weights are not published in the article. The 13 supplement files, including the country-level appendices referenced in the text, were not opened. The three figures were not examined, and no value was read off them. The precheck found no retracted references and no registry or code links, but the citation lookup returned an HTTP 400 error, so the reference check is incomplete. The verdict is limited to arithmetic consistency of the printed values and makes no claim about the validity of the study design or conclusions.
