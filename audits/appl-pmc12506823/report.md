# Audit Report: Exploring barriers to healthcare among internal and international female migrants in The Gambia.

- Work ID: `appl-pmc12506823`
- Track: `applied-econ`
- DOI: `10.4102/phcfm.v17i1.4941`
- PMCID: `PMC12506823`
- Journal: African journal of primary health care & family medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text, `pmc_pmc12506823`, retrieved from the NCBI efetch endpoint with SHA-256 `ab9c4b9db28f897436845340884d304679a7f8ebab6f096371f1b07b4083eae9`. The article, published in 2025, analyses women in the 2019–2020 Gambia Demographic and Health Survey. Its survey-weighted and propensity-score overlap weighted (PSOW) logistic regressions compare non-migrant women with internal and international migrants on healthcare use and on five access barriers.

The printed group sizes in Table 1 are 3745 non-migrants, 6543 internal migrants and 1167 international migrants, and the header states N = 11455. The three counts sum to 11455, which I confirmed by addition (derived). The PSOW sample in Table 1-A1 is printed as N = 4514, which equals 2257 + 2257 (derived).

The precheck reported six tables, no figures, no clinical trial identifiers, no supplement files and one funding group. The scaffold assigns the track `applied-econ`. I did not change that field, although the paper is a public health survey study.

## Audited Claims & Verbatim Quotes

The audit covers four odds ratios with 95% confidence intervals that the abstract reports for migrant groups. Each appears as a printed cell in a results table, and the abstract values match those cells.

1. Geographic barrier, internal migrants, PSOW adjusted odds ratio 1.32 with interval 1.19 to 1.45 (Table 2). Locator text: "1.32 *** Ref 1.19, 1.45".
2. Permission barrier, internal migrants, PSOW adjusted odds ratio 1.43 with interval 1.16 to 1.76 (Table 2). Locator text: "1.43 *** Ref 1.16".
3. Financial barrier, internal migrants, PSOW adjusted odds ratio 1.21 with interval 1.10 to 1.33 (Table 2). Locator text: "1.21 *** Ref 1.10, 1.33".
4. Health service use within the past three years, recent international migrants, PSOW adjusted odds ratio 1.42 with interval 1.02 to 1.98 (Table 3). Locator text: "1.42 ** 1.02, 1.98".

The methods statement used as the falsification anchor is the results-section sentence "Results from logistic regressions comparing migrant groups with non-migrants in survey-weighted and PSOW-weighted data". The table footnotes define the stars as p below 0.10 for one star, below 0.05 for two and below 0.01 for three.

## Deterministic Forensic Verification

Each check used the `table_ratio_and_subgroup` kernel in its `log_ratio_ci_midpoint` mode with two-decimal precision. The test asks whether the printed estimate lies at the midpoint, on the log scale, of its printed interval, allowing each printed value a rounding half-width of 0.005. All four checks passed.

Printed values were the estimates and interval ends. Derived values were the midpoint ranges, the overlap of those ranges with the estimate's rounding range, and the implied p-values. The implied p-values use a Wald normal approximation on the log scale, with standard error equal to (ln upper minus ln lower) divided by 3.92. Results:

- chk-1, estimate 1.32 with interval 1.19 to 1.45: midpoint range [1.3086, 1.3186]; estimate range [1.315, 1.325]; overlap [1.3150, 1.3186]. Implied p is below 0.0001, consistent with three stars.
- chk-2, estimate 1.43 with interval 1.16 to 1.76: midpoint range [1.4237, 1.4340]; overlap [1.4250, 1.4340]. Implied p is between 0.00055 and 0.00106, consistent with three stars.
- chk-3, estimate 1.21 with interval 1.10 to 1.33: midpoint range [1.2045, 1.2146]; overlap [1.2050, 1.2146]. Implied p is between 0.00003 and 0.00023, consistent with three stars.
- chk-4, estimate 1.42 with interval 1.02 to 1.98: midpoint range [1.4158, 1.4264]; overlap [1.4158, 1.4250]. Implied p is between 0.0343 and 0.0425, consistent with two stars.

A wider sweep was run outside the bundle's check list. I parsed every estimate-and-interval pair in Tables 2, 3 and 4, giving 240 pairs (120, 80 and 40). No pair failed the log-scale midpoint test at rounding precision. No pair had a star level that the implied p-range contradicted. This sweep is reported as derived evidence and is not counted as a verified check.

One discrepancy was seen but not counted. The abstract reports the three-year internal migrant health-use odds ratio (1.14, interval 1.00 to 1.31) without a qualifier. Table 3 marks that cell with one star, which the footnote defines as p below 0.10. The implied p-range for that cell is 0.0422 to 0.0750, so it straddles the 0.05 threshold.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested here is the log-scale symmetry of a Wald interval, not the regression itself. If a printed interval were asymmetric on the log scale by more than rounding allows, the midpoint test would fail. For the four checked intervals, the printed estimates lie inside the rounding-adjusted midpoint ranges, so no asymmetry of that size is indicated.

Sensitivity is tighter than the printed precision suggests in one case. The exact midpoint computed from the printed interval ends for chk-1 is 1.3136, which would round to 1.31 rather than 1.32. The estimate 1.32 is reproduced only if the unrounded interval ends lie toward the upper end of their rounding ranges, and the overlap width for that check is 0.0036 (derived). For chk-2 and chk-3 the printed-end midpoints are 1.4288 and 1.2095, which round to the printed estimates directly. For chk-4 the printed-end midpoint is 1.4211, which also rounds to 1.42.

Holding each printed interval fixed, the printed estimates that would pass the same test are 1.31 and 1.32 for chk-1, 1.42 and 1.43 for chk-2, 1.20 and 1.21 for chk-3, and 1.42 and 1.43 for chk-4 (derived). An estimate of 1.33 for chk-1, or 1.30 for the same interval, would have failed. No printed value was altered in the analysis. No values were read from figure images, because the precheck found no figures for this paper.

## Falsification Checks & Alternative Explanations

Each check records the methods anchor as its `methods_quote`, which is the results-section sentence about logistic regressions. Three alternative explanations were considered.

First, the intervals could come from a non-Wald variance method, such as a design-based or bootstrap procedure that produces asymmetric intervals. In that case the midpoint test would fail for reasons unrelated to any error in the printed values. The extracted text does not state the variance method, so the check rests on the assumption that the intervals are Wald-type. This assumption is the main limit on the verdict.

Second, the flattened JATS table text does not label every token. A token "Ref" appears between the estimate and its interval in the printed rows, and a dash appears in some empty cells. I read "Ref" as a reference-group marker and the dash as an empty cell. Under the alternative reading, where the token belongs to a different column, the four checked pairs would be unchanged, because each estimate sits directly before its interval.

Third, the abstract's wording may differ from the table's significance coding. This is the discrepancy described in the deterministic section. It concerns how the abstract describes a single star, not whether the printed numbers reproduce.

## Limitations & Scope of Verdict

The verdict covers four printed odds ratios and their intervals, checked for internal consistency. It does not re-estimate the regressions, does not use the Gambia Demographic and Health Survey microdata, and does not test the survey weights, the propensity models or the covariate sets. The microdata were not in the cache.

Figures were not used because the precheck found none. The abstract's prevalence ranges, such as 26.46% to 28.09% for financial barriers, were not checked against the table cells, and the standardised mean differences in Table 1 were not recomputed. The sample-size additions are arithmetic checks only.

The verdict REPRODUCED_CLEAN in the proof means only that the four checked intervals are consistent with their printed estimates at two-decimal rounding. It does not evaluate causal interpretation, policy conclusions or the choice of comparison groups.
