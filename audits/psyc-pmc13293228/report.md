# Audit Report: Shifting perceptions of e-cigarette risk: A secondary analysis from a nationwide, randomized controlled clinical trial of e-cigarettes among smokers.

- Work ID: `psyc-pmc13293228`
- Track: `psych-behavior`
- DOI: 10.1016/j.addbeh.2026.108672
- Journal: Addictive behaviors (2026)

## Target Work & Canonical Source Anchors

The source is the full-text JATS XML for PMC13293228. The paper is a secondary analysis of baseline surveys from a randomized trial of e-cigarettes among adult smokers recruited in 11 US cities between May 2018 and March 2022. Participants rated the harm of smoking cigarettes and of using e-cigarettes on a 0 to 10 scale, and a relative risk score was formed by subtracting the cigarette rating from the e-cigarette rating. Enrollment was split into three periods: before EVALI (5/31/2018 to 8/30/2019, n = 331), during EVALI (9/1/2019 to 2/29/2020, n = 100) and after EVALI (3/1/2020 to 3/21/2022, n = 206). The analysed sample is 637, after one participant was excluded (Table 1 footnote a). The only table is Table 1, which prints counts and percentages for age, race and education by period, with an overall column. The paper's statistical results are reported in the text, with confidence intervals and p values but no printed standard errors or test statistics.

- `pmc_pmc13293228` (`jats_xml`): JATS XML full text from the cached source; the snapshot hash is recorded in `source_snapshot.json`.

The trial's primary paper and the supplement were not retrieved. No supplement is listed in the source record.

## Audited Claims & Verbatim Quotes

Three blocks of Table 1 were checked against their printed column sizes: the age block, the race block and the education block. Each printed percentage is checked against its count and its column size, and each column's counts are checked against its printed total. Table 1 prints "Before (n = 331)", "During (n = 100)", "After (n = 206)" and "Overall(N = 637)" as column headers, and its age rows read "175 (52.9%) 45 (45.0%) 107 (51.9%) 327 (51.3%)" and "156 (47.1%) 55 (55.0%) 99 (48.1%) 310 (48.7%)".

The Results state the central estimates with their intervals. The text reads "1.11 (0.47, 1.75, p=0.001 and 1.05 (0.55, 1.55), p<0.001, respectively)" for the during and after periods compared with before, and "2.32 (1.15, 3.49), p<0.001 and 1.89 (1.02, 2.76), p<0.001" for non-white participants. The abstract reports the race interaction as "p = 0.014".

## Deterministic Forensic Verification

Three checks were run, all contingency checks over printed counts and percentages with the printed column sizes as denominators. All three are REPRODUCED_CLEAN. The age block reproduces at 331, 100, 206 and 637 for all four percentages in each row. The race block reproduces for all eight percentages, and the education block reproduces for all twelve. Across the three blocks, 28 printed percentage cells were checked against their counts and denominators, and every one reproduces at the printed precision of one decimal. The column sums also reconcile: the age, race and education rows each add to 331, 100, 206 and 637 in their respective columns.

The Results and abstract p values and mean differences were not sealed. No standard error, test statistic or degrees of freedom is printed for any of them, so a kernel check cannot be run. Each reported interval has its midpoint equal to the printed estimate, which fits a symmetric interval. A standard error back-calculated from each interval, z = estimate divided by that standard error, and a two-sided normal p give the following values: during EVALI 1.11, standard error 0.3265, p about 0.0007 (printed 0.001); after EVALI 1.05, standard error 0.2551, p about 0.00004 (printed p<0.001); non-white during 2.32, standard error 0.5969, p about 0.0001 (printed p<0.001); non-white after 1.89, standard error 0.4439, p about 0.00002 (printed p<0.001). These back-calculated values are consistent with the printed p values but are derived, not printed, so they are recorded in the inventory and not counted as checks.

The interaction p of 0.014, the piecewise model AIC values (3153 and 3157) and the statement of no significant demographic differences have no printed statistic to test. They are recorded in the inventory as untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The period columns sum to the overall column for each block: 331 + 100 + 206 = 637. The reported mean differences are relative to the before period. The text states that each difference is made relative to the before period. Table 1 footnote a states that the one excluded participant is excluded from the analysed sample of 637.

For the non-white subgroup, the text's N=201 equals the Table 1 total for the Other race category, which is 201 across the three periods (100 + 30 + 71 = 201 for the period columns, and 201 in the overall column). The text uses the label non-white, which is the complement of White (436 in Table 1, and 436 + 201 = 637).

Sensitivity of the reconciliation: the rounding tolerance for one-decimal percentages is 0.05 percentage points. Every printed percentage lies within that tolerance of its count over its denominator, so no alternative denominator is needed to explain a printed value.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a count mismatch is a different denominator. The paper's footnote a explains the 638 to 637 difference as one participant who did not complete the risk perception survey, and the Table 1 column sizes sum to 637, so that explanation is consistent with the printed numbers. No Table 1 percentage matches a denominator other than its printed column size.

The alternative explanation for the subgroup N of 201 is a difference between the non-white label and the Other race category. The two totals agree in number, and the complement with White totals 637, so no mismatch exists in the printed counts.

For the interval-based p values, the alternative explanation is a different standard error method, such as a clustered or model-based standard error. The paper states piecewise constant models with linear contrasts, and neither the standard error nor the method for it is printed, so the back-calculated values are presented only as consistency checks.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 counts and percentages and does not extend to the regression results. The regression statistics, the interaction test, the AIC comparison and the demographic comparison cannot be recomputed from printed values, so they are recorded as untested in the inventory and do not affect the REPRODUCED_CLEAN verdict. The trial's primary paper, the survey instrument and any supplement were not retrieved. This audit does not assess the survey's validity, the causal interpretation of the EVALI period, or the choice of covariates.
