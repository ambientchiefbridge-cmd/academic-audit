# Audit Report: Racial disparities and temporal trends in dementia misdiagnosis risk in the United States.

- Work ID: `nutr-pmc6926355`
- Track: `nutrition-epi`
- DOI: `10.1016/j.trci.2019.11.008`
- PMCID: `PMC6926355`
- Journal: Alzheimer's & dementia (New York, N. Y.)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6926355 (source id `pmc_pmc6926355`). All numbers in this report were read from that XML. Figure images and the supplementary material were not retrieved, so the figures were not read and the Supplementary Tables 1 to 3 and Supplementary Figure 1 were not tested.

The study links fee-for-service Medicare claims to Health and Retirement Study participants aged 70 or older and compares algorithmic dementia status with claims-based dementia status across six waves (2000 to 2010). Participants are labelled underdiagnosed when the algorithm is positive and no claim is present, and overdiagnosed when a claim is present and the algorithm is negative. Table 1 reports wave-specific sample characteristics. Table 2 reports prevalence ratios (PR) with 95% confidence intervals and P values from unadjusted (Model 1) and adjusted (Model 2) multinomial logit models, stratified by wave, plus a race-by-time interaction term for each model.

## Audited Claims & Verbatim Quotes

The audited claims were taken from the Results, the Abstract and the Table 2 and Table 1 cells:

1. Non-Hispanic blacks had approximately double the risk of underdiagnosis at all waves, with a range of PRs of 1.58 to 2.4 (Results, Table 2 unadjusted underdiagnosis column).
2. A linear decline in the disparity over time was supported in the primary analysis at P = .03, and not after adjustment at P = .2 (Results).
3. Across the six waves, the mean age was 79 and 10% of participants required a proxy (Results, Table 1).
4. Approximately 5000 observations were analysed per wave (Results, Table 1 sample sizes 4,647 to 5,201).

Table 2 cells were quoted through the verified source locators in the check entries. The unadjusted underdiagnosis interaction cell reads "Year × race interaction ‡ 0.97 (0.94–0.997) .03", and the adjusted underdiagnosis interaction cell reads "0.98 (0.95–1.01) .24". The text sentence on the range reads "range of PRs: 1.58 to 2.4".

## Deterministic Forensic Verification

Kernel run: the `log_ratio_ci_midpoint` mode of `table_ratio_and_subgroup` was run on all 28 ratio cells of Table 2 (six waves by four columns, plus four interaction cells). Each call used the printed PR and CI, `decimals` 2 for every row (so the 0.997 upper bound also receives the wider 0.005 tolerance, which is conservative), `ratio_kind` "PR", and the printed P value with its operator. All 28 runs returned REPRODUCED_CLEAN with no anomaly, so 28 rows ran, 28 passed, and 10 were sealed. The sealing cap of 10 passing rows per table and check type was applied. The sealed rows are the unadjusted underdiagnosis rows for 2000, 2002, 2004, 2006, 2008 and 2010, the two underdiagnosis interaction cells, the adjusted underdiagnosis row for 2010, and the adjusted underdiagnosis row for 2006.

Each sealed check has a CI width above 0.05 on the log scale, so none is containment-only. Each check tests whether the PR is the geometric midpoint of its interval within rounding, and whether the printed P value contradicts the interval decision at alpha 0.05. The kernel flags only gross contradictions of that kind, so a pass is a weak test of the P value itself; the exact P-value ranges are given below as derived values.

Derived check, not sealed: for each of the 28 cells, the Wald P value on the log scale was computed from the printed PR and CI, with the printed values at their printed precision. Printed values are the PR, the bounds, and the P value. Derived values are the z statistics, the point-estimate P values and the rounding-bound ranges, which were computed by the auditor from the printed values. The rounding-bound range spans all combinations of PR and bounds within half a unit of their printed precision. All 28 printed P values fall inside their rounding-bound ranges, so no cell shows a P value that contradicts its interval. No exact ratio-P kernel exists that takes a CI as input, so these derived ranges were not sealed.

Table 1 arithmetic, derived and not sealed. The printed non-Hispanic white and non-Hispanic black percentages sum to 100 in all six waves. The unweighted mean of the six printed mean ages is 78.8, which rounds to the text's 79. The unweighted mean of the six printed proxy percentages is 10.67, and the sample-weighted mean using the printed wave sizes is 10.71. Both round to 11, not 10. The text's 10% is reachable only if the unrounded mean lies between 10.17 and 10.5 under rounding bounds, and the weighting used for this average is not stated. It is therefore listed as near a threshold, not as a finding. The wave sizes in Table 1 are 5,031, 5,059, 5,201, 5,048, 4,789 and 4,647, with a total of 29,775.

Rows that sit near a threshold, all derived from the printed values:
- Year × race interaction, unadjusted underdiagnosis (printed P .03): the point-estimate P from the printed PR 0.97 and CI 0.94–0.997 is 0.043, which would print as .04. The rounding-bound range is 0.008 to 0.125, so .03 is reachable only near the extreme of the rounding bounds. The decision at alpha 0.05 is the same under both values.
- Adjusted underdiagnosis, 2010 (printed P .09): the point-estimate P from 1.35 (0.96–1.90) is 0.085, on the rounding boundary between .08 and .09. The rounding-bound range is 0.078 to 0.092.
- Year × race interaction, adjusted underdiagnosis (printed P .24): the point-estimate P is 0.196 and the rounding-bound range is 0.052 to 0.407.
- Year × race interaction, unadjusted overdiagnosis (printed P .40): the point-estimate P is 0.362 and the range is 0.250 to 0.479.
- Year × race interaction, adjusted overdiagnosis (printed P .67): the point-estimate P is 0.761 and the range is 0.622 to 0.887.

None of these rows is sealed as a failure, because every printed P value lies inside its rounding-bound range and no kernel check tests the exact P value from a CI.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the classification logic that defines underdiagnosis and overdiagnosis and the two models that produce the ratios. The sealed checks show that the CI midpoints and the interval decisions agree with the printed ratios. They do not test whether the adjustment set or the weighting is correct. In five of the six waves the adjusted underdiagnosis ratio is lower than the unadjusted one, for example 2.28 to 1.70 in 2000 and 2.40 to 2.33 in 2006. In 2008 the adjusted ratio (1.77) is higher than the unadjusted ratio (1.67), so adjustment does not reduce every ratio. The 2010 adjusted ratio of 1.35 (0.96–1.90) is not significant at alpha 0.05, which the text acknowledges for the primary analysis.

No counterfactual value was needed, because no kernel failure was found. For the one row where the printed P value differs most from the point estimate, the year-by-race unadjusted underdiagnosis interaction, a P value of 0.043 would print as .04 rather than .03. The decision at alpha 0.05 would be the same under either value, so the text's trend statement does not change.

## Falsification Checks & Alternative Explanations

The log-midpoint check assumes that the intervals are on the log scale. The methods do not state the scale, so a passing midpoint result is consistent with log-scale Wald intervals but does not prove them. The methods quote used for the falsification field reads "ran unadjusted, multinomial logit models stratified by wave to estimate the relative prevalence of under- and overdiagnosis between non-Hispanic blacks".

The reported ratios are called prevalence ratios, but multinomial logit coefficients exponentiated give relative risk ratios. The check treats the printed values as ratios on the log scale without changing their labels, and the ratio_kind field is a label only. A different labelling would not change any result of the check.

The kernel tests unadjusted P values only. The paper does not state an adjusted P value method for Table 2, so the P values are treated as unadjusted. The text says that analyses were weighted with HRS person-level weights. The weights are not printed, so no weighted recomputation was possible.

Alternative explanations for the near-threshold rows listed above include a different variance estimator for the interaction terms, such as a design-based or robust estimator, or rounding of the underlying estimates to a different number of digits. Either would shift the P values within the rounding bounds already computed. The paper's sensitivity analyses, which are in the supplementary material, were not retrieved and cannot be tested here.

## Limitations & Scope of Verdict

The verdict covers the 28 ratio cells in Table 2 and the printed text values that are compared with them. It does not cover Table 1 beyond the arithmetic noted above, the figures, the supplementary tables (including the Hispanic analysis and the alternative observation windows), or the claims about overdiagnosis rising over time, because no time coefficient for overdiagnosis is printed in the main text or the tables. The claim that overdiagnosis increased over time in both groups was not tested.

Ten rows were sealed because of the cap on passing rows per table and check type. The other 18 rows ran and passed the kernel check and are listed in the run results, but they are not sealed. Derived P-value ranges were computed for all 28 rows and are reported above, but they are not kernel checks.

The verdict is REPRODUCED_CLEAN. It is limited to the reproducibility of the printed ratios, intervals and P values under the log-scale Wald assumption stated above. It is not a judgment on the algorithm, on the Medicare data linkage, or on the causes of the disparities the paper describes.
