# Audit Report: Impact of a Chicago Public Schools Network Specialist Supporting Health and Wellness Policy Implementation on Student Grades

- Work ID: `appl-pmc12740592`
- Track: `applied-econ`
- DOI: `10.1111/josh.70106`
- PMCID: `PMC12740592`
- Journal: The Journal of School Health

## Target Work & Canonical Source Anchors

The target is a quasi-experimental study of a Network Specialist position that supported health and wellness policy implementation in one of 13 Chicago Public Schools networks. It compares the intervention network with one comparison network using two data sources: middle school Youth Risk Behavior Survey (YRBS) self-reported grades from Fall 2021 and Spring 2023, and district administrative grade point averages (GPAs) for school years 2018 to 2019 and 2022 to 2023. The Methods report analytic samples of N = 3651 for the YRBS and N = 12,409 for the GPA data. The analysis is a difference-in-differences design with logistic (YRBS) and linear (GPA) regression models.

Canonical source anchor: `pmc_pmc12740592` (`jats_xml`), the PMC JATS full text cached for this bundle. The editorial metadata list the article as a Research Article in The Journal of School Health. No other source was used. The figures were not read as image data, and the adjusted prevalence and adjusted mean values quoted below are the values printed in the Results text.

## Audited Claims & Verbatim Quotes

Three printed test results were audited: the adjusted odds ratio for self-reported grades (2.23, 95% CI 1.12 to 4.42, p = 0.02), the GPA difference-in-differences coefficient (0.15, 95% CI -0.01 to 0.31, p = 0.07), and the odds ratio's log-scale midpoint.

Verbatim anchors, shortened to the printed statements:

- Results, YRBS model: "adjusted odds ratio: 2.23; 95% confidence interval: 1.12-4.42, p = 0.02".
- Results, GPA model: "coefficient: 0.15; 95% confidence interval: -0.01, 0.31, p = 0.07".
- Methods, GPA model: "robust standard errors clustered on school".
- Methods, YRBS model: "accounting for the YRBS survey design and weights".

The Results text also gives adjusted GPA means of 2.70 and 2.86 for the intervention network and 2.86 for the comparison network, and adjusted prevalences of 75.08% and 78.22% (intervention) and 84.40% and 74.47% (comparison).

## Deterministic Forensic Verification

Printed values are the numbers in the JATS text and tables. Derived values are computed here from those printed numbers.

Check chk-1 (nhst, GPA coefficient). The printed interval is -0.01 to 0.31, so the standard error under a Wald approximation is (0.31 - (-0.01)) / 3.92 = 0.0816, and the z statistic is 0.15 / 0.0816 = 1.8375. The normal two-tailed p is 0.0661, which rounds to 0.07, and the difference from the printed value is 0.0039, inside the half-unit tolerance of 0.005. Result: reproduced under a normal approximation. The number of school clusters is not printed. Under a t distribution the printed p reproduces at 34 or more degrees of freedom (for example 0.0736 at 40 df) and gives 0.08 at 30 to 33 df, so the result depends on a degrees-of-freedom value the paper does not state.

Check chk-2 (nhst, YRBS odds ratio). On the log scale the interval half-width gives a standard error of (ln 4.42 - ln 1.12) / 3.92 = 0.3502. The z statistic is ln(2.23) / 0.3502 = 2.2906, and the two-tailed p is 0.0220, which rounds to 0.02. Result: reproduced under a normal approximation.

Check chk-3 (log_ratio_ci_midpoint, odds ratio). The geometric midpoint of the printed interval is the square root of 1.12 times 4.42, which is 2.2249. Under rounding of each printed bound to two decimals, the midpoint can range from 2.2187 to 2.2311, which overlaps the printed rounding window of 2.225 to 2.235. The interval is therefore consistent with a log-symmetric estimate centred on 2.23. Result: reproduced.

Derived reconciliations, not counted as checks:

- The adjusted GPA means give a difference of changes of (2.86 - 2.70) - (2.86 - 2.86) = 0.16, with a rounding range of 0.14 to 0.18. This contains the printed coefficient of 0.15.
- The adjusted prevalences give a difference of changes of (78.22 - 75.08) - (74.47 - 84.40) = 13.07 percentage points. The unadjusted prevalences give 13.09 points.
- Sample-size arithmetic: 4194 valid YRBS responses less 87, 23, 3 and 430 excluded responses equals 3651, and 13,117 GPA observations less 708 equals 12,409. Both reconcile exactly.
- The percentage blocks in Tables 2 and 3 sum to 100 within the rounding of their cells, with a largest deviation of 0.01 across the race, sex or gender, and grade blocks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the difference-in-differences arithmetic for the adjusted GPA means printed in the Results text. The intervention network rises by 0.16 and the comparison network is unchanged, so the difference of changes is 0.16. The printed coefficient of 0.15 lies inside the rounding range, so no counterfactual value was needed.

For sensitivity, the GPA result depends on the degrees of freedom used for the clustered standard errors. If the school count were small enough that the t distribution gave p of 0.08, the printed 0.07 would not reproduce, while the decision that the result is not significant at the 0.05 level would be unchanged under any of the values tested. The odds-ratio result is less sensitive: the printed p of 0.02 reproduces under the normal approximation, and the interval excludes 1.

## Falsification Checks & Alternative Explanations

Alternative one: the printed p values could come from a different test than the Wald-type statistic implied by the interval. The Methods name a logistic regression with survey weights and a linear regression with clustered standard errors. Neither the design-based degrees of freedom nor the cluster count is printed, so the recomputation uses a normal approximation, and the result is reported as dependent on that approximation.

Alternative two: the odds ratio could be the average of covariate-specific odds ratios or the ratio of the adjusted prevalences. Using the printed adjusted prevalences, the ratio of the two network odds ratios is 2.21, against the printed 2.23. The Methods say only that the adjusted prevalences were computed from the YRBS model, and they do not state an averaging scheme. A marginal (averaged) prediction is one scheme that would produce this difference, the paper does not rule it out, and so the difference is not counted.

Alternative three: the GPA coefficient could reflect the unadjusted difference of changes. The unadjusted means give 0.17, which differs from the printed adjusted coefficient of 0.15. The Methods state that the GPA model adjusts for student characteristics, so the unadjusted value was not used as the comparison.

Discrepancies seen but not counted:

- Odds-ratio versus marginal-prevalence ratio: 2.21 against 2.23 (see alternative two).
- Unadjusted GPA difference of changes 0.17 against the adjusted coefficient 0.15 (see alternative three).
- Each of the three checks depends on a normal approximation, because the degrees of freedom are not printed. The GPA p value sits near the rounding edge, so it is the most sensitive of the three results.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on three recomputations from printed statistics: two p values and one log-scale interval midpoint, along with the derived arithmetic listed above. The audit did not have the regression output, the covariate coefficients, the cluster or survey-weight design, or the cell sizes behind Tables 2 and 3. The adjusted prevalences and adjusted GPA means were taken from the Results text, not from the figures, and were not verified against the figure images.

Not assessed: the parallel-trends assumption, which the paper states is not testable; the Healthy CPS score data; and any effect of the COVID-19 school closures on the comparison network beyond the adjustment described in the Methods. The verdict covers only the arithmetic consistency of the printed statistics. It is not a judgement on the policy, on the study design, or on the interpretation of the findings.
