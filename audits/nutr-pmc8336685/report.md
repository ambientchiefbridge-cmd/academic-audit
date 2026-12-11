# Audit Report: Fine Particulate Matter and Dementia Incidence in the Adult Changes in Thought Study.

- Work ID: `nutr-pmc8336685`
- Track: `nutrition-epi`
- DOI: `10.1289/ehp9018`
- PMCID: `PMC8336685`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

![Mechanism diagram](diagrams/mechanism.svg)

The target is a 2021 cohort study by Shaffer and colleagues in Environmental health perspectives. It uses the Adult Changes in Thought (ACT) population-based prospective cohort in the Seattle area. The primary analysis is a Cox proportional hazards model of time-varying, 10-year average fine particulate matter (PM 2.5) and time to all-cause dementia, with age as the time axis and stratification by APOE genotype. The Results report 1,136 incident dementia cases among 4,166 people with nonmissing APOE status (printed).

The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and identified in `source_snapshot.json` by source id `pmc_pmc8336685` and SHA-256 `92a1cdd1d66dc4b87821f2067892a57e7c6c6fff8f5b72c850c4b10b7ef4cc09`. The cached XML contains one table (Table 1, descriptive statistics by mean-centered exposure stratum) and three figures. The figures were not used as numeric inputs in this audit. The supplementary material (including Tables S5 to S8) is cited by the paper but was not retrieved, so no supplementary value is audited here.

## Audited Claims & Verbatim Quotes

The audit covers four printed claims that can be recomputed from text or from Table 1.

1. The primary hazard ratio. The Results state: "a higher 10-y average PM 2.5 was associated with a 16% greater [1.16 (1.03, 1.31)] hazard of all-cause dementia onset." The point estimate and 95% CI are printed values.
2. Table 1 intake age: "Intake age (y) 75 ( ± 6.3 ) 73 ( ± 6.0 ) 76 ( ± 6.2 )", with the column headers giving n = 4,166 total, n = 1,413 at or below the mean-centered exposure, and n = 2,753 above it.
3. Table 1 sex: "Male 1,748 (42 %) 627 (44 %) 1,121 (41 %)" and "Female 2,418 (58 %) 786 (56 %) 1,632 (59 %)".
4. Table 1 dementia diagnosis: "Dementia diagnosis d Yes 1,138 (27 %) 175 (12 %) 963 (35 %)". The table footnote states that "the primary analysis based on 10-y average exposure has two fewer dementia cases due to missing 10-y average exposure data."

The abstract gives the count as "We report 1,136 cases of incident dementia among 4,166 individuals with nonmissing APOE status." The 1,138 in Table 1 and the 1,136 in the text therefore differ by two cases, which the footnote attributes to missing 10-year exposure data. The Results also give a sex-stratified estimate, "male: 1.23 (1.08, 1.39); female: 1.13 (1.00, 1.28); p -value = 0.007", which was not recomputed because the interaction model is not printed.

## Deterministic Forensic Verification

Four checks were run and all four returned REPRODUCED_CLEAN. Each check is in `proof.json`.

- chk-hr-primary-ci-midpoint (table_ratio_and_subgroup, log_ratio_ci_midpoint): printed HR 1.16 with CI 1.03 to 1.31. The geometric midpoint of the CI is 1.1616, which rounds to the printed value. The log-scale offset is -0.0014. The derived log-scale standard error is 0.0613 and the derived Wald p-value is 0.0155. No primary p-value is printed, so the derived p-value was not compared with any printed value.
- chk-table1-intake-age-subgroup-conservation (table_ratio_and_subgroup, subgroup_weighted_mean_conservation): subgroup n values 1,413 and 2,753 sum to the printed total of 4,166. The derived weighted mean is 74.98 against the printed 75. The derived pooled SD from the within-plus-between identity is 6.2945 against the printed 6.3.
- chk-table1-sex-by-exposure-stratum-margins (contingency): the 2 by 2 counts (627, 1,121, 786, 1,632) reproduce the printed row totals (1,748 and 2,418) and column totals (1,413 and 2,753). All six printed whole-number percentages match the derived values after rounding.
- chk-table1-dementia-by-exposure-stratum-margins (contingency): the counts (175, 963, 1,238, 1,790) reproduce row totals of 1,138 and 3,028 and column totals of 1,413 and 2,753. The three printed percentages (27, 12, 35) match the derived values after rounding.

Values are labelled as follows. Printed values are copied from the source text or Table 1. Derived values were computed in this audit from printed values, including the midpoint, Wald standard error and p-value, weighted mean, pooled SD and percentages. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram above shows the three steps. The Table 1 cell counts feed the margin and percentage checks. The subgroup means and SDs feed the pooled-mean and pooled-SD check. The printed HR and CI feed the log-scale midpoint check.

For the hazard ratio, any true ratio in the interval [1.155, 1.165) would print as 1.16 at two decimals. The derived midpoint of 1.1616 is inside that interval. Under the printed rounding of the bounds, the log-midpoint ratio can range from 1.1566 to 1.1666, which still contains 1.16. A printed point estimate outside that range would have contradicted the CI under this method. The check therefore has some discriminating power at the second decimal.

For Table 1 intake age, the printed means are whole years, so each subgroup mean carries a plus or minus 0.5 rounding interval. Under that interval the derived weighted mean can range from 74.48 to 75.48. This check is weak: it rules out large inconsistencies but cannot detect differences of one or two tenths of a year. The pooled SD is more constraining. Across the rounding corners of the three printed SDs and subgroup means, the pooled SD spans 6.155 to 6.466, which includes the printed 6.3.

For the contingency checks, the counts are integers, so a percentage that disagrees with the counts would be a discrete mismatch. None was found. The sensitivity of these checks to a single transcribed count is limited: a change of one count would alter some printed percentages only when the shift crossed a rounding boundary.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for the 1,138 versus 1,136 difference is a transcription error in one of the two places. The Table 1 footnote explains the difference as two cases lost to missing 10-year exposure data, and the Results use the same primary-analysis count, so the printed explanation accounts for the difference without requiring a transcription error.

The primary CI was tested for log-scale symmetry, which a Wald-type interval would produce. The derived offset is small (-0.0014). This is consistent with a Wald interval but does not identify the estimation method, which the methods text describes only as a Cox model.

The Results print two further ratios that were not counted as checks: the AD-dementia estimate 1.11 (0.97, 1.27) has a derived log-scale midpoint of 1.1099, which rounds to 1.11. The sex-stratified estimates have derived midpoints of 1.2252 for males (printed 1.23) and 1.1314 for females (printed 1.13). These agree with the printed values, but they were not counted because they are not in the checked set.

The printed sex-interaction p-value of 0.007 was not recomputed. The interaction model and its test statistic are not printed, so the p-value cannot be reproduced from the text. A different analysis choice (for example, a different covariate set in the interaction model) could also account for the difference in subgroup estimates, and this audit does not evaluate that choice.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed primary hazard ratio, the printed intake-age row and the printed sex and dementia counts in Table 1. It does not cover the Cox model itself, the person-time (41,329 person-years is printed but not recomputed), the inverse-probability weights, the spatiotemporal exposure model, the calendar-time and birth-cohort sensitivity models, or any supplementary table. The Table 1 arithmetic checks would not detect an error that preserves the totals. No code repository is linked to this paper in the cache, so no code-to-paper comparison was made. The verdict is a statement about the checked arithmetic only and does not assess the validity of the study design or the causal interpretation.
