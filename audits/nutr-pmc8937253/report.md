# Audit Report: Risks and burdens of incident diabetes in long COVID: a cohort study.

- Work ID: `nutr-pmc8937253`
- Track: `nutrition-epi`
- DOI: `10.1016/s2213-8587(22)00044-4`
- PMCID: `PMC8937253`
- Journal: The lancet. Diabetes & endocrinology

## Target Work & Canonical Source Anchors

- `pmc_pmc8937253` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8937253&retmode=xml` (SHA-256: `e29b8e1c41b0f1a5b495a2494a8e05b076f7617f63069e6c60ce059c11c483a3`)

The target is a retrospective cohort study that uses US Department of Veterans Affairs databases. It compares 181,280 veterans with a positive COVID-19 test who were alive 30 days after testing with a contemporary control group of 4,118,441 non-COVID users from 2019 and a historical control group of 4,286,911 users from 2017. The outcomes are incident diabetes, incident antihyperglycaemic use, and a composite of the two. Risks are reported as adjusted hazard ratios (HRs) from inverse-probability-weighted Cox models, and burdens as excess events per 1000 people at 12 months. The COVID-19 group is split by acute care setting into 162,096 non-hospitalised, 15,078 hospitalised, and 4,106 intensive-care cases. The paper reports 4,299,721 veterans in the overall cohort. The canonical source is the PMC JATS XML record above. The body text prints a demographic and health table (Table 1) after adjustment. The three figures were not read, and no value in this report comes from a figure image.

## Audited Claims & Verbatim Quotes

The abstract reports the diabetes risk as "HR 1·40, 95% CI 1·36-1·44" with an excess burden of "13·46, 95% CI 12·11-14·84, per 1000 people at 12 months". The antihyperglycaemic outcome is reported as "(1·85, 1·78-1·92)" with an excess burden of "12·35, 11·36-13·38". The composite outcome is reported as "HR of 1·46 (95% CI 1·43-1·50)" with an excess burden of "18·03 (95% CI 16·59-19·51)". The death positive control is reported as "HR 1·49, 95% CI 1·44-1·55" in the results. The methods sentence used for all four ratio checks reads: "Two measures of risks were estimated, including the adjusted hazard ratios (HRs) and excess burdens."

The sample-size sentences used for the count checks are: "not hospitalised (n=162 096), hospitalised for COVID-19 (n=15 078), or admitted to an intensive care unit", and "4 299 721 US veterans in the cohort overall". Table 1 values were read from the printed table in the body text, and each count was tested against its printed percentage.

## Deterministic Forensic Verification

Four checks used the table_ratio_and_subgroup kernel in the log-ratio CI midpoint mode with decimals = 2 and a 95 percent interval (ci_level 0.95). For each ratio, the geometric midpoint of the printed interval was computed and compared with the rounding interval of the printed ratio.

- Diabetes, HR 1.40 with CI 1.36 to 1.44: the geometric midpoint is 1.3994, inside the rounding interval [1.395, 1.405). The printed ratio sits at position 0.507 on the log-scale interval.
- Antihyperglycaemic use, HR 1.85 with CI 1.78 to 1.92: the geometric midpoint is 1.8487, inside [1.845, 1.855). Position 0.510.
- Composite, HR 1.46 with CI 1.43 to 1.50: the geometric midpoint is 1.4646, inside [1.455, 1.465). Position 0.434.
- Death positive control, HR 1.49 with CI 1.44 to 1.55: the geometric midpoint is 1.4940, inside [1.485, 1.495). Position 0.464.

The printed values are the ratios and CI endpoints. The rounding intervals, midpoints, log-scale positions, and the midpoint ranges that allow each endpoint to move by 0.005 are derived by the audit.

Table 1 was also recomputed as a count check. Of the 63 printed percentages, 61 fall within 0.005 of their count divided by the group size (138,949 of 181,280 gives 76.65 percent, for example). Two fall just outside, and these are listed under the falsification section. The sex rows sum exactly to the group sizes 181,280, 4,118,441, and 4,286,911. The COVID-19 care-setting counts sum to 181,280, exactly the COVID-19 group size, and the overall cohort count of 181,280 plus 4,118,441 equals the printed 4,299,721.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is the translation of a log-scale confidence interval into its printed ratio. A symmetric interval on the log scale has a geometric midpoint equal to the ratio. The offsets between each geometric midpoint and its printed ratio are 0.0006 for diabetes, 0.0013 for antihyperglycaemic use, 0.0046 for the composite, and 0.0040 for the death control. Each offset is below the 0.005 half-width of the printed ratio's rounding, so each midpoint lies inside the rounding interval of its ratio. Allowing each printed endpoint to move by up to 0.005 gives midpoint ranges of [1.3944, 1.4044], [1.8437, 1.8537], [1.4596, 1.4696], and [1.4890, 1.4990], and each range contains its printed ratio.

The excess burdens were not tested as symmetric intervals, because the paper states that they are transformed from survival-probability differences and does not state the interval method. The arithmetic midpoints of the printed burden intervals are 13.475, 12.370, and 18.050 per 1000, compared with printed point estimates of 13.46, 12.35, and 18.03. The offsets of 0.015, 0.020, and 0.020 per 1000 are recorded in the falsification section and are not used as a check.

## Falsification Checks & Alternative Explanations

Each ratio check carried the methods sentence that the risks are Cox-model hazard ratios from inverse probability weighting. A symmetric log-scale interval would reproduce the printed ratio at its midpoint, and each of the four checks is consistent with that expectation. Consistency at the midpoint does not establish that the model is correctly specified, and these checks do not test the weighting.

The following printed values were noted and are not counted as findings under the runbook rules.

First, the COVID-19 smoking-status counts (77,677, 61,748, and 41,858) sum to 181,283, which is 3 above the printed group size of 181,280. Each count agrees with its printed percentage at the group size 181,280 (42.85, 34.06, and 23.09 percent), and the printed percentages sum to 100.00. The discrepancy is three units in one row and cannot be attributed to a specific cell from the printed values, so it is recorded as a single-cell discrepancy and not counted.

Second, several printed category counts fall short of their group size with no missing row printed: the COVID-19 race categories sum to 181,278 (2 short), the contemporary-control outpatient categories sum to 4,118,400 (41 short), and the historical-control smoking categories sum to 4,286,868 (43 short). These small undisclosed missing counts are recorded and not counted.

Third, two printed percentages lie just outside their rounding interval. The COVID-19 outpatient category "Two" is printed as 26.75 percent, but 48,483/181,280 = 26.7448 percent, a miss of about 0.0002 point. The historical-control smoking category "Current" is printed as 22.15 percent, but 949,336/4,286,911 = 22.14499 percent, a miss of about 0.00001 point. Both are far below the 0.2-point tolerance and are not counted.

Fourth, the excess-burden midpoints differ from the printed point estimates by 0.015 to 0.020 per 1000 people at 12 months, which is below the 0.2 tolerance. The interval method is not stated, so asymmetry cannot be excluded, and the offset is not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four hazard-ratio confidence intervals from the abstract and results, together with the printed Table 1 counts and percentages described above. It does not cover the weighting, covariate balance, comparator choice, outcome definitions, or the sensitivity analyses in the appendix. The appendix and the three figures were not retrieved or analysed, and the precheck reports one supplement file that was not examined. The main text prints no p-values for the ratios, so the nhst kernel was not applied.

The VA data are restricted and were not available for independent recomputation, so the audit tests only the arithmetic consistency of the printed values. The discrepancies listed above are reported as observed printed values only. Nothing in this report bears on the causal interpretation of the cohort, which depends on design features outside the scope of these checks.
