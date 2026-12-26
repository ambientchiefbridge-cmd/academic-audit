# Audit Report: The association of social determinants of health with dental care use and expenditures among older adults in the United States.

- Work ID: `nutr-pmc13755213`
- Track: `nutrition-epi`
- DOI: `10.3389/froh.2026.1870576`
- PMCID: `PMC13755213`
- Journal: Frontiers in oral health

## Target Work & Canonical Source Anchors

The article reports a cross-sectional analysis of the 2022 Medical Expenditure Panel Survey (MEPS) for noninstitutionalized adults aged 65 years and older with health insurance. The analytic sample is 5,115 unweighted respondents, which the paper states represent 57,585,430 older adults. The paper prints four tables. Table 1 gives unweighted counts, weighted counts and weighted percentages for sociodemographic and clinical characteristics. Table 2 gives unweighted user and non-user counts with weighted row percentages and Rao-Scott chi-square statistics. Table 3 gives weighted mean total dental expenditures with 95% intervals, medians and p values. Table 4 gives adjusted odds ratios from a logistic model for any dental visit, and marginal effects in US dollars from a gamma GLM with log link, with delta-method intervals. The source used for every check is the PMC JATS full text of the article, pinned in the source snapshot. No figures carry numerical content. The supplementary appendix (Appendix S1, unadjusted two-part models) was not retrieved.

## Audited Claims & Verbatim Quotes

Each sealed check is anchored to a verbatim passage of the JATS text. The audited claims fall into five groups.

First, the Table 1 weighted percentages for 14 variable blocks, covering 41 category cells, each compared with its weighted count over the printed weighted total of 57,585,430.

Second, the 27 adjusted odds ratios and their printed 95% intervals in Table 4, covering the education, poverty, insurance, marital status, region, comorbidity, anxiety, depression, physical activity, tobacco and polypharmacy rows.

Third, six statements in the Results text that give a percentage or a marginal-effect interval: the share who are female, the share who are married, the share with less than a high school education, the share living in the South, the share with no dental insurance, and the interval for the middle-income marginal effect.

Fourth, three dollar figures in the abstract: the mean expenditure among users ($1,016) and the marginal effects for less than high school (-$161) and poverty (-$303).

Fifth, the sample-size bookkeeping for three variables with printed missing counts (education, tobacco use and physical activity).

## Deterministic Forensic Verification

The verification step sealed 52 checks. Of these, 43 reproduced cleanly: 14 Table 1 weighted-percentage blocks, 27 adjusted odds ratios, and two sample-size reconciliations (education and tobacco use). Nine checks did not reproduce. Six are Results-text statements that disagree with the printed baseline table or with the printed Table 4 interval. One is the abstract mean expenditure, which disagrees with Table 3. One is a Table 4 marginal effect whose printed estimate lies outside its own printed interval. One is a physical-activity block whose counts, plus the printed number of missing values, leave a residual of two against the printed sample size.

Every Table 1 weighted percentage reproduces at the printed one decimal place, using the printed weighted counts and the printed weighted total. All 27 adjusted odds ratios lie inside their printed intervals, and the log-scale midpoint of every interval reproduces the printed estimate to two decimals. The unweighted count reconciliations also hold: for each of the 14 variables, the user and non-user counts in Table 2 add exactly to the Table 1 unweighted N.

The Table 1 education and tobacco blocks sum to 5,069 and 5,071. The printed missing counts of 46 and 44 close each gap exactly. The physical-activity block sums to 5,061, a gap of 54 against N = 5,115, while the paper prints 52 missing. The residual of two is sealed as a discrepancy.

The Widowed, separated or divorced row in Table 4 prints an estimate of -88.21 with an interval of -47.32 to 223.74. The estimate lies outside its own interval. The interval midpoint is +88.21 (derived), which suggests a sign error or a reversed interval. The printed p of 0.2010 matches the magnitude 88.21 (derived).

The six Results-text statements are compared with the printed values of the same quantity. The married share in the text is 53.2%, against 54.4% in Table 1. The uninsured share is 41.8%, against 58.2%. The less-than-high-school share is 21.5%, against 11.9%. The South share is 38.7%, against 37.8%. The female share is 56.3%, against 54.6%. The middle-income marginal-effect interval is given as $116 less to $186 more, while Table 4 prints -186.40 to 116.44. The sealed comparison is the upper bound: the text gives 186 and Table 4 prints 116.44. The text's lower bound of -116 also differs from the printed -186.40, so the two bounds appear reversed.

The abstract gives an average expenditure of $1,016 among users. Table 3 and the Results print $1,218 (95% interval 1,068 to 1,368) for those with a dental visit, a gap of $202 (derived). The overall mean of $640 divided by the 52.5% share of users gives about $1,219 (derived), which agrees with Table 3. The abstract also gives marginal effects of -$161 for less than high school and -$303 for poverty. Table 4 prints -161.62 and -303.95, which round to -162 and -304 (derived). These two misses are listed and not sealed, because the abstract prints the minus sign before the dollar sign and the signed value cannot be bound to the source text.

Table 3 was tested for internal interval symmetry by hand. Across the 43 printed rows, the midpoint of each interval lies within 0.5 of the printed mean, which is the rounding tolerance for integer intervals (derived). These interval-containment checks are not substantive and are reported here only as hand computations.

## Counterfactual Mechanism & Sensitivity Analysis

For the six text statements, the comparison basis matters. The Table 1 percentages are weighted, and the text does not say which basis it uses. The unweighted shares are 48.8% married (2,497 of 5,115), 14.3% less than high school (730), 59.9% uninsured (3,064), 37.8% South (1,934, the same as the weighted value) and 56.6% female (2,894), all derived. The married, uninsured, less-than-high-school and female statements disagree with the table on both bases. The South statement disagrees by 0.9 points on the weighted basis and does not depend on weighting. The uninsured statement equals the sum of the two insured categories in Table 1 (24.2 + 17.6 = 41.8, derived), which suggests that the share with dental insurance was reported as the share without.

For the physical-activity residual, the paper states that missing values were kept as indicator categories so that the analytic denominator does not change across models. That rule would leave no residual, so the two-person gap is not explained by the stated approach. The residual is reported as printed.

For the Widowed row, a reversed interval would give the printed estimate as its midpoint. Neither reading changes the paper's conclusion, since the paper reports no significant marital-status difference, and the printed p is consistent with the magnitude.

Table 4 marginal effects use delta-method intervals, which are symmetric about the estimate. Under that approach, the midpoint of every printed interval equals the printed estimate to within 0.01, except for the Widowed row and for the some-days tobacco row. The some-days row prints an estimate of -326.04 and an interval of -517.30 to -34.78. Its midpoint is -276.04 (derived), 50.00 from the printed estimate. The p implied by its printed interval is about 0.008 at the printed estimate (derived), against 0.0010 printed. No kernel tests linear delta-method intervals, so this row is reported as an unsealed discrepancy.

## Falsification Checks & Alternative Explanations

The alternatives considered for the abstract figures come first, followed by statements that were compared with the tables and not sealed.

For the abstract mean of $1,016, the alternative considered was the definition of a user. The Methods and Discussion require a dental visit and non-zero expenditure. Removing people with a visit and zero expenditure can only raise the mean, so this definition cannot take $1,218 down to $1,016. No model-based estimator is described for the abstract figure. The check is sealed with an unclear headline impact because the figure is an abstract result, while the adjusted associations do not depend on it.

For the two abstract marginal effects, no rounding rule is stated. The Results print $304 for poverty, the rounded value, so the abstract figures appear truncated. Each miss is under one dollar.

The Results state that Medicare-only coverage spent $331 less annually than private coverage. Table 4 prints 74.65 and 157.26 for these two groups, both relative to no dental insurance, giving a derived difference of -82.61. No kernel tests a difference between two estimates, and no other contrast in the paper gives 331, so the statement is reported as unsupported by the printed values but not sealed.

The Results describe about 25% of participants as living below the federal poverty line. Table 1 prints 10.0% for the poor category and 29.2% for poor plus near-poor (derived). The wording is approximate, so the statement is not sealed.

For the some-days aOR, the printed p of 0.0010 lies above the normal-theory range implied by its printed interval (about 0.0003 to 0.0008, derived). It lies inside the range for a t reference with small design degrees of freedom. The paper uses survey design but does not state the degrees of freedom, so the difference is not deterministic.

Table 2 prints a placeholder in the polypharmacy chi-square cell, so that statistic is unavailable. The weighted row percentages and Rao-Scott statistics cannot be recomputed from the printed unweighted counts.

## Limitations & Scope of Verdict

The verdict covers the printed values in the article's JATS text. Weighted values cannot be recomputed from the printed unweighted counts, so Table 2 row percentages and the Rao-Scott statistics are untested. Table 3 means cannot be conservation-tested because no standard deviations are printed and the means are survey-weighted. The supplementary appendix and the external NHIS comparison were not retrieved. The starting population before exclusions is not printed, so the 33 and 49 exclusions cannot be reconciled to a total. The findings are descriptive and arithmetic. None of the failing checks involves the adjusted odds ratios that carry the paper's main association, and the verdict makes no claim about the direction or size of those associations beyond the printed values. The overall verdict is FINDING_CONFIRMED with a headline impact of unclear, because of the abstract mean expenditure, and severity tier2_table_arithmetic.

![Verification flow](diagrams/mechanism.svg)
