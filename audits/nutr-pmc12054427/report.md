# Audit Report: Person-Centered Approach to Understanding Psychosocial Stressor Subgroups and Cardiovascular Disease

- Work ID: `nutr-pmc12054427`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.124.038844`
- PMCID: `PMC12054427`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

The target is a cohort analysis from the Multi-Ethnic Study of Atherosclerosis (MESA). The source anchor is the PMC JATS XML record `pmc_pmc12054427`, retrieved from the NCBI efetch endpoint and cached locally with SHA-256 `37606fbb77a6ffb659b3155d7fd9b4bf6aaeb09c06a99740cec0f9dc1f4ca9eb`. The abstract reports 6349 adults free of cardiovascular disease at the 2000 to 2002 baseline, with a mean age of 62.2 plus or minus 10.2 years and 52.9 percent women. Latent class analysis produced five psychosocial stressor subgroups, and Cox proportional hazards models related subgroup membership to 1121 adjudicated cardiovascular events through 2019. The precheck found three tables and two figures. Table 1 gives baseline characteristics by subgroup, Table 2 gives latent class fit indices for two to seven classes, and Table 3 gives hazard ratios for cardiovascular events in three models. The manuscript also contains a figure-based interaction analysis (Figure 2) that was not used in this audit because its values were not read from the image.

The subgroup prevalences stated in the abstract are 12.1 percent (moderate neighborhood noise), 6.4 percent (excessive neighborhood noise), 6.3 percent (multiple high stressors), 21.4 percent (high discrimination), and 53.8 percent (optimal). These were derived here by dividing each subgroup count (770, 406, 401, 1357, and 3415) by 6349. All five values match the printed text at one decimal place. The event counts in Table 3 (606, 134, 73, 67, and 241) sum to 1121, which matches the abstract. The class sizes in Table 3 also sum to 6349.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in the Table 1 sex, race or ethnicity, and cholesterol medication rows, the printed mean age in the Table 1 total column and its subgroup means, and the hazard ratios with 95 percent confidence intervals for the multiple high stressors and high discrimination subgroups in Model 1 as stated in the Results text.

The Table 1 sex row is quoted as follows: "Male 2991 (47.1) 323 (42.0) 166 (40.9) 172 (42.9) 710 (52.3) 1620 (47.4) Female 3358 (52.9) 447 (58.0) 240". The Table 1 race row is quoted from the same table: "2470 (38.9) 335 (43.5) 154 (37.9) 139 (34.7) 445 (32.8) 1397 (40.9)". The cholesterol medication row is quoted as "Cholesterol medication, n (%) 1038 (16.4) 122 (15.8) 69 (17.0) 51 (12.7) 197 (14.5) 599 (17.5) 0.03". The age row is quoted as "Age, y 62.2 ± 10.2 62.3 ± 10.3 61.5 ± 10.0 58.6 ± 9.4 59.3 ± 9.8 63.8 ± 10.1 <0.001".

The Results text states the Model 1 hazard ratios as "hazard ratio [HR], 1.37 [95% CI, 1.06-1.78]" for multiple high stressors and "hazard ratio [HR], 1.29 [95% CI, 1.10-1.51]" for high discrimination. The abstract gives the same high discrimination estimate. Each quoted value was located with the desk quote tool, and the source locators are recorded in the proof file.

Values in the table cells are printed values. Subgroup counts, column and row totals, recomputed percentages, chi-square p values, the ANOVA p values, weighted means, and log-scale midpoints are derived values computed in this audit. No value in this report was read off a figure image.

## Deterministic Forensic Verification

Six checks were run and each returned a match at the printed precision.

Check chk-1 (table_ratio_and_subgroup, subgroup_weighted_mean_conservation) combined the five subgroup means and sizes for age. The derived weighted mean is 62.18, which rounds to the printed 62.2. The check did not find a mismatch in the mean. The subgroup size total is 6349, which equals the printed total.

Check chk-2 (contingency) tested the sex table across the five subgroups. The male row total is 2991 and the female row total is 3358, both matching the printed totals. The derived Pearson chi-square statistic is 32.35 with 4 degrees of freedom, giving p of about 1.6 times 10 to the minus 6, which is consistent with the printed p below 0.001. The paper does not state the test used for Table 1, so this match is a consistency result and not a confirmed method.

Check chk-3 (contingency) tested the four-category race table across the same five subgroups. The row totals are 2470, 790, 1701, and 1388, which sum to 6349. The derived Pearson chi-square statistic for the full four-by-five race table is 416.23 with 12 degrees of freedom. The check on the four-by-five race table is consistent with the printed p below 0.001. As for chk-2, the test used for Table 1 is not disclosed in the paper.

Check chk-4 (contingency) tested the cholesterol medication row with the printed p of 0.03. The derived Pearson chi-square statistic is 11.01 with 4 degrees of freedom, giving p of 0.0265, which rounds to 0.03 at two decimals.

Check chk-5 and chk-6 (table_ratio_and_subgroup, log_ratio_ci_midpoint) tested whether the printed hazard ratios sit at the geometric midpoint of their confidence intervals. For 1.37 with interval 1.06 to 1.78, the derived midpoint is 1.3736, which rounds to 1.37. For 1.29 with interval 1.10 to 1.51, the derived midpoint is 1.2888, which rounds to 1.29. Both are consistent with the printed values.

Table 2 was also checked by arithmetic, although it is not a recorded check. Twice the drop in log-likelihood between adjacent class counts equals the drop in G2 to within 0.01 at every step, for example 500.92 against 500.90 between the two- and three-class models. The information criteria are consistent with a parameter count that increases by one per class step and with the sample size of 6349. The entropy values cannot be recomputed from the printed output.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how the printed subgroup sizes feed the Table 1 totals, the chi-square comparisons, and the hazard ratio midpoints. The counterfactual of interest is whether a different reading of the printed values would change any verdict. For the Table 1 percentages, the printed value determines a rounding interval, and the recomputed percentage was tested against that interval. Thirteen cells fall outside their printed rounding interval, with the largest miss being 0.0049 percentage points (Balt, subgroup 5, computed 12.445 against printed 12.5). Every one of these misses is smaller than 0.2 percentage points and was therefore not counted.

For the Model 2 and Model 3 estimates of multiple high stressors (HR 1.30, interval 1.00 to 1.68 and 1.00 to 1.69), the lower confidence limit of 1.00 sits on the significance boundary. The Wald p derived from the printed values is about 0.047 for Model 2 and 0.050 for Model 3. Allowing each printed value to vary within its rounding interval gives a p range of 0.041 to 0.054 for Model 2 and 0.044 to 0.057 for Model 3. Both ranges straddle 0.05, so rounding does not fix the decision. The Results text describes the Model 2 estimate as marginally significant and the Model 3 estimate as significant, which matches the printed asterisks. These borderline values are recorded as discrepancies that were not counted.

For the ANOVA-based comparisons of continuous rows, the one-way F statistics were derived from subgroup means, standard deviations, and sizes. The derived p for HDL cholesterol is 0.036 against a printed 0.048, the derived p for diastolic blood pressure is 0.051 against a printed 0.06, the derived p for LDL cholesterol is 0.214 against a printed 0.22, and the derived p for total cholesterol is 0.439 against a printed 0.43. None of these differences changes the significance decision at 0.05, so all four were recorded and not counted.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a p mismatch is a different test, denominator, or df. The paper does not state the test used for the Table 1 p values, so chi-square and one-way ANOVA were both tried as reference methods. The categorical p values matched the Pearson chi-square statistic without correction, and the age, body mass index, systolic blood pressure, and fasting glucose p values matched the ANOVA. Four continuous rows (HDL cholesterol, diastolic blood pressure, LDL cholesterol, and total cholesterol) diverged slightly from the ANOVA. A Welch or Kruskal-Wallis test could account for these small differences, and the paper does not rule them out.

A second explanation for the percentage misses is that the printed percentages were computed from a denominator other than the subgroup total, such as the number with non-missing data. The paper does not disclose missing-data handling for Table 1. The misses are all below 0.005 percentage points, which is far below the 0.2 point counting threshold, so no alternative denominator is needed to explain them.

A third explanation for the asterisks in Table 3 is that the significance flags were assigned from unrounded estimates. This is consistent with the rounding intervals computed above and is not a defect. The Results text describes the other subgroups as having all p above 0.05, which matches the printed Table 3 entries.

No retraction, registry, preprint, or code-repository check returned a result for this paper. The citation integrity lookup returned an HTTP 429 error and was not used.

## Limitations & Scope of Verdict

The verdict covers only what could be recomputed from the printed tables and the Results text. The individual participant data, the MESA data access request, and the latent class model output are not available, so the latent class assignments, the Cox model estimates, and the interaction tests in Figure 2 were not recomputed. The Table 1 medians, interquartile ranges, and means for the remaining continuous rows were not recomputed except for the ANOVA p values derived from summary statistics. The verdict of REPRODUCED_CLEAN rests on six checks, of which three contingency checks (sex, race, and cholesterol medication) depend on a chi-square test that the paper does not name. The result is therefore a consistency result for the printed values and does not assert that the Table 1 test was any particular method.

Several small discrepancies were recorded in this report and not counted, as the rules require. These are the thirteen percentage cells outside their rounding interval by less than 0.005 point, the four continuous-row p differences that do not change significance, and the Model 2 and Model 3 borderline estimates. None of these changes the verdict. The Figure 2 interaction values were not read from the image and are not part of the verdict.
