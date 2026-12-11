# Audit Report: Perceptions and predictors of intention to receive the COVID-19 vaccine.

- Work ID: `psyc-pmc8087864`
- Track: `psych-behavior`
- DOI: `10.1016/j.sapharm.2021.04.023`
- PMCID: `PMC8087864`
- Journal: Research in social & administrative pharmacy : RSAP

## Target Work & Canonical Source Anchors

- `pmc_pmc8087864` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8087864&retmode=xml` (SHA-256: `935d04795aac85d1d46fb04eb95b41a144df1aa17361568b0f27949815b9d1ff`)

The target is a 2022 Research in Social & Administrative Pharmacy article (DOI 10.1016/j.sapharm.2021.04.023; PMCID PMC8087864) reporting a cross-sectional, web-based survey of US adults administered through a Qualtrics panel, with data collected August 17 to 20, 2020. The survey was guided by the Health Belief Model. The main outcome is intention to receive a COVID-19 vaccine if offered. The analysed sample is 1047 complete responses from 1050 respondents, with three excluded for incomplete responses. The cached JATS XML contains four tables and one figure. The precheck recorded two supplementary files, neither of which was opened in this audit.

The precheck editorial metadata records a received date of 2020-12-28, an accepted date of 2021-04-27 and a published date of 2021-05-01. The bundle metadata records a publication year of 2022, which matches the issue year in the cached front matter. The track was kept as assigned.

## Audited Claims & Verbatim Quotes

The methods define the outcome dichotomy: "The main outcome was the intention to receive a COVID-19 vaccine, analyzed as Yes (very likely and likely to receive the vaccine) vs. No (very unlikely and unlikely to receive the vaccine)." They also state that results are given as "odds ratios (OR) and adjusted odds ratios (AOR) with 95% confidence intervals."

Table 3 reports the item "If offered a COVID-19 vaccine": "Very likely 345 (33.0) Likely 318 (30.4) Unlikely 207 (19.8) Very unlikely 177 (16.9)." The results text gives the same split as "(663, 63.3%)" for likely or very likely.

The abstract reports three adjusted odds ratios: "Females had lower odds of intending to receive the COVID-19 vaccine than males (AOR = 0.54, 95% CI: 0.36-0.80)", "compared to those with a high school degree/GED (AOR = 0.59, 95% CI: 0.36-0.97)", and "(AOR = 1.44, 95% CI: 1.09-1.91; AOR = 2.82, 95% CI: 2.24-3.56; AOR = 1.77, 95% CI 1.41-2.21, respectively)".

The discussion states: "it is still a significant public health concern that 40% did not intend to get the vaccine." This sentence is treated under the falsification section below.

## Deterministic Forensic Verification

Four checks were run and all four returned REPRODUCED_CLEAN.

- chk-1, `contingency`: the Table 3 counts (345, 318, 207, 177) were entered as a single column with stated subject N = 1047. The row sums total 1047, which matches the stated N. The printed percentages were compared with each count over 1047 at one decimal. Exact values are 32.951, 30.372, 19.771 and 16.905 percent, which round to the printed 33.0, 30.4, 19.8 and 16.9. No p-value was checked, because the table has one column.
- chk-2, `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode: AOR 0.54 with 95% CI 0.36 to 0.80. The log-scale midpoint is 0.537, which rounds to 0.54. The point estimate lies inside the interval, and the asymmetry z is 0.03.
- chk-3, same mode: AOR 0.59 with 95% CI 0.36 to 0.97. The log-scale midpoint is 0.591, which rounds to 0.59. The asymmetry z is 0.006.
- chk-4, same mode: AOR 1.44 with 95% CI 1.09 to 1.91. The log-scale midpoint is 1.443, which rounds to 1.44. The asymmetry z is 0.014.

The three ratio checks confirm only that each printed point estimate is the geometric midpoint of its printed interval at the printed precision. They do not recompute the underlying logistic regression, and the printed p-values for these terms are not in the text, so no p-value comparison was made.

Derived values, which are not checks: 384 respondents answered unlikely or very unlikely (207 plus 177), which is 36.7 percent of 1047. The printed figure "663, 63.3%" for likely or very likely is consistent with Table 3. These derived figures are used in the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for each check: printed value, recomputation from counts or interval, and comparison at printed precision. For each ratio check, the printed two-decimal point estimate stands for any value from 0.535 up to but not including 0.545 for the female term. The recomputed log-scale midpoint, 0.537, falls inside that window. The check would have failed to reproduce the printed value only if the midpoint had fallen outside the window. The same logic applies to 0.59 and 1.44, where the midpoints 0.591 and 1.443 also lie inside their rounding windows.

For the Table 3 shares over the denominator 1047, one count is worth about 0.096 percentage points. The window of integer counts that reproduces each printed one-decimal share is narrow. For 33.0 it is 345 or 346, and for 30.4, 19.8 and 16.9 it is only the printed count itself. The Table 3 counts therefore reproduce the printed shares with little slack, and a one-count change in the 30.4, 19.8 or 16.9 rows would have changed the printed share.

The printed adjusted sample size is 887 in the Table 4 header, against 1047 in the descriptive tables. The 160-respondent difference (derived as 1047 minus 887) is not explained in the text, and no ratio check depends on it.

## Falsification Checks & Alternative Explanations

The required falsification field for a clean verdict is the methods quote, and each check cites a methods sentence. The contingency check cites the outcome dichotomy definition. The three ratio checks cite the sentence stating that results are odds ratios with 95% confidence intervals.

Discrepancy recorded but not counted: the discussion states "40% did not intend to get the vaccine." The Table 3 counts for unlikely and very unlikely total 384, which is 36.7 percent of 1047. The 40 percent figure is therefore about three percentage points above the table value. No neutral category is in the intention item, so this does not come from a missing response category. It is recorded as a numerical statement that does not match the table, and no defect verdict was assigned to it.

Further unexplained sample sizes: Table 4 reports N = 887 for the adjusted model, and the Gender row reports N = 1045. The Health Belief Model domain rows report n = 941 for perceived severity and n = 948 for perceived susceptibility. The text does not state which covariates or missing-data rules produce these subsets. These values were not checked against a printed table of missingness.

Alternative explanation for the 40 percent figure: it could be a rounded or approximate figure for the 36.7 percent share, or it could refer to a different denominator. The text does not say which, so the verdict does not depend on it.

## Limitations & Scope of Verdict

The verdict covers four printed statistics: one contingency check on the Table 3 counts and three log-scale midpoint checks on adjusted odds ratios printed in the abstract. It does not cover the logistic regression models, the coefficients for the other predictors in Table 4, the Health Belief Model scale reliability (Cronbach's alpha and Pearson correlations, which the methods describe but the text does not print numerically), the survey instrument, or the post-hoc chi-square tests on comfort by location.

The two supplementary files were not opened, and the online survey instrument was not retrieved. The Supplemental Table 1 through Table 3 summaries were therefore not read. The figure in the cached record was not read, so no value in this report was taken from it.

The analysis sample of 1047 and the adjusted-model sample of 887 are both printed, but the cause of the difference is not stated. The 40 percent discussion figure does not match the table and is recorded above without a defect verdict. The track value `psych-behavior` was kept as assigned. Within these bounds, the verdict REPRODUCED_CLEAN means that the four checked values are internally consistent at the printed precision. It does not assess study design, sampling quality, or the causal interpretation of the predictors.
