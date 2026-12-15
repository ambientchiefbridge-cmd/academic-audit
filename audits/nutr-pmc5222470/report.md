# Audit Report: The Association of Hot Red Chili Pepper Consumption and Mortality: A Large Population-Based Cohort Study.

- Work ID: `nutr-pmc5222470`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0169876`
- PMCID: `PMC5222470`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5222470` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5222470&retmode=xml` (SHA-256: `75ca3f878c6db8faad5bb67945cf4b7aca67edad6fb7fdf57eeb9885eac6c4f6`)

The target study is a prospective cohort analysis of 16,179 adults aged 18 or older from NHANES III (1988 to 1994), linked to National Death Index mortality through December 31, 2011. The paper reports 4,946 deaths over 273,877 person-years (median follow-up 18.9 years). The exposure is self-reported monthly consumption of hot red chili peppers, with consumers defined as any value above zero. The analysis uses Cox proportional hazards models in three nested sets of covariates, plus cause-specific models. The source is the JATS XML cached from PMC; no supplement was listed in the record, and the Figure 1 inclusion diagram was not used for any value.

## Audited Claims & Verbatim Quotes

The unadjusted mortality statement in the Results is the main anchor for the deterministic checks. The printed text reads: "Unadjusted mortality for participants who consumed hot red chili peppers was 21.6% (887/4,107) compared to 33.6% (4.059/12,071) for those who did not, resulting in an absolute risk reduction of 12% ( P <0.001; 95% CI -13.5, -10.5) and a relative risk of 0.64. The number-needed-to-prevent one death was 8.3."

The Table 2 row for the exposure is the anchor for the hazard-ratio checks. The printed row for "Eats hot peppers" reads HR 0.59 (0.52, 0.68; P <0.001) in Model 1, 0.87 (0.77, 0.98; P 0.020) in Model 2, and 0.87 (0.77, 0.97; P 0.014) in Model 3. The Methods state the test used for the cohort comparison and the Cox models; those sentences are the methods quotes attached to each check.

## Deterministic Forensic Verification

Three substantive checks were run and each returned REPRODUCED_CLEAN.

Check chk-1 (contingency) used the deaths and non-deaths for each exposure group. The deaths are printed (887 and 4,059). The group sizes are printed (4,107 and 12,071). The non-death counts (3,220 and 8,012) are derived as group size minus deaths and are not printed in the paper. The kernel reproduced the printed row and column totals (4,107, 12,071, and 4,946 deaths) and returned a chi-squared and Fisher p-value of effectively zero, which is consistent with the printed P less than 0.001.

Check chk-2 (table_ratio_and_subgroup, log-ratio CI midpoint and CI/p decision) used the Model 3 hazard ratio 0.87 with printed interval 0.77 to 0.97 and printed P 0.014. The kernel found the interval symmetric on the log scale and the CI consistent with the printed P.

Check chk-3 used the Model 2 hazard ratio 0.87 with printed interval 0.77 to 0.98 and printed P 0.020. The same kernel returned REPRODUCED_CLEAN.

Values computed outside the kernel, all from the printed counts. Printed: 887, 4,107, 4,059, 12,071, 4,946. Derived: unadjusted mortality 21.597% and 33.626%; absolute risk reduction 12.03 percentage points; relative risk 0.642; number needed to prevent 8.31; Wald 95% interval for the absolute risk reduction 10.51 to 13.54 percentage points, which matches the printed 10.5 to 13.5 once the sign convention of the paper is applied. Rounding bounds: 21.6% corresponds to an interval of 21.547% to 21.647%, and 33.6% to 33.576% to 33.676%; the printed 12% therefore lies between 11.9 and 12.1 points under the rounding of the two printed percentages. None of these values is asserted beyond the computed ranges.

Additional rows were recomputed to check rounding. For each Table 3 row, the printed P was compared against the range implied by rounding the printed HR and interval bounds. All Table 3 rows, including the vascular row (printed P 0.052, derived range 0.037 to 0.066), fall inside their implied ranges. These rows were not sealed as separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reported chain from exposure to the Model 1 and Model 3 hazard ratios and the unadjusted risk comparison. It is a description of the reported analysis and does not assert a causal mechanism.

Sensitivity to rounding in the unadjusted comparison is small. Using the exact counts, the absolute risk reduction is 12.03 points and the number needed to prevent is 8.31. Using only the printed 12% gives a number needed to prevent of 8.33, which also rounds to the printed 8.3. Across the rounding bounds of the two printed percentages, the absolute risk reduction ranges from 11.9 to 12.1 points, so the printed 12% sits inside that range.

For the adjusted hazard ratios, the Wald p-value implied by the printed hazard ratio and interval, across all rounding combinations, lies between 0.0095 and 0.031 for Model 3 (printed 0.014) and between 0.013 and 0.038 for Model 2 (printed 0.020). The printed p-values lie inside those ranges. No counterfactual value was needed to reproduce any printed number that was checked.

## Falsification Checks & Alternative Explanations

The adjusted hazard ratios reproduce from their printed intervals, but reproduction of internal arithmetic does not test confounding. The authors state that residual confounding by other foods, spices, or social factors remains possible, and that Model 2 covariates partly confound the unadjusted association. The Model 2 to Model 3 change is small (0.87 in both), which the paper reports.

Several printed cells do not reconcile with one another. These are recorded here and were not counted as findings.

1. Table 1 group sizes sum to 16,178 (12,071 plus 4,107). The Results text and the Table 2 and Table 3 captions print 16,179. The difference is one person.
2. The Table 3 cause-specific death counts sum to 4,892 (derived), against a printed total of 4,946. The gap is 54 deaths. The "Other" row is described as all remaining causes. The gap would disappear if the cause-specific analysis used 4,892 deaths, a denominator the paper does not state, so it is not treated as a finding.
3. The Results text gives the Model 2 interval for the exposure as 0.78 to 0.98. Table 2 prints 0.77 to 0.98. The text and table disagree in one bound.
4. Table 2, Model 3, "Current Drinker": printed HR 0.89, interval 0.80 to 0.98, and P 0.26. The printed hazard ratio and interval imply a Wald p between 0.012 and 0.042. The P cell alone contradicts the other two cells in that row. This is a single printed cell and was not counted.
5. Table 2, Model 3, "Fruits per month": printed HR 0.999, interval 0.999 to 1.0001, and P 0.98. The implied range is 0.0002 to 0.235. Because the interval includes 1 under either value, the significance decision is unchanged. Not counted.
6. The Results text writes 4.059 for the non-consumer death count, with a period as the thousands separator. The count is read as 4,059, which with 887 gives the printed 4,946.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of the printed values: the unadjusted counts, the risk difference and its interval, the number needed to prevent, the hazard ratios and intervals in Table 2, and the printed p-values for the three checked rows. No microdata were available, so the Cox hazard ratios were not recomputed. The NHANES analyses were adjusted for the survey design; the unadjusted 2x2 counts were treated as unweighted, and the risk-difference interval assumes simple binomial sampling. That assumption reproduces the printed interval but is not confirmed by the paper. No supplement was available. Figure 1 was not read.

The verdict is REPRODUCED_CLEAN on the three checked rows. The discrepancies listed above are reported for the record and do not change the verdict, since they were not counted. The verdict makes no statement about the causal relationship between chili pepper consumption and mortality.
