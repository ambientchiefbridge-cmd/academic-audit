# Audit Report: Associations of dairy intake with risk of mortality in women and men: three prospective cohort studies

- Work ID: `nutr-pmc6880246`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.l6204`
- Journal: BMJ (2019)

## Target Work & Canonical Source Anchors

The audited article pools three US prospective cohorts (Nurses' Health Study, Nurses' Health Study II, and the Health Professionals Follow-up Study) to estimate associations between dairy intake and total, cardiovascular and cancer mortality. The abstract reports 168,153 women and 49,602 men without cardiovascular disease or cancer at baseline, and 51,438 documented deaths over up to 32 years of follow-up. The Introduction gives a total sample size of 217,755.

Canonical source anchor: `pmc_pmc6880246` (`jats_xml`), as recorded in the bundle `source_snapshot.json`. Precheck recorded 3 tables, 2 figures (not used for numeric checks), one supplement file (not parsed), and no GitHub repositories. The Methods state that Cox proportional hazards models with follow-up time as the time scale and age strata were used for the mortality associations.

## Audited Claims & Verbatim Quotes

- Claim 1 (abstract): "1.07 (1.04 to 1.10) for highest category (average 4.2 servings/day; P for trend <0.001)", the multivariate pooled hazard ratio for total mortality, Table 2.
- Claim 2 (abstract): "1.02 (0.95 to 1.08) for cardiovascular mortality", the highest compared with the lowest category, Table 2 pooled multivariate row.
- Claim 3 (abstract): "1.05 (0.99 to 1.11) for cancer mortality", Table 2 pooled multivariate row.
- Claim 4 (abstract and Results): "hazard ratio per 0.5 additional serving/day 1.11, 1.09 to 1.14" for whole milk and total mortality. The matching printed row is "Pooled analysis 1.00 1.00 (0.97 to 1.04) 1.03 (0.99 to 1.06) 1.13 (1.10 to 1.17) 1.11 (1.09 to 1.14)" in Table 3. The Table 3 column headers are "Category 1" to "Category 4", and footnote ‡ says "Per increment of 0.5 servings/day".
- Claim 5 (Table 1): "White ethnicity (No (%)) 19 677 (96)", Nurses' Health Study (1984) Q1 column, and "Current smokers (No (%)) ... 1195 (11)" in the Health Professionals Follow-up Study Q1 column.

## Deterministic Forensic Verification

Claims 1 to 4 used the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode with ratio kind HR. The kernel compares the printed ratio with the geometric mean of the printed bounds and flags an anomaly only above its tolerance. Claims 5 and 6 used the `contingency` kernel's percentage rule, with the count, the cohort-column denominator, and the printed percentage taken from Table 1.

- Check 1: printed 1.07 (1.04, 1.10). Log-scale midpoint 1.0696 (computed). Midpoints over the rounding bounds of the printed limits range from 1.0646 to 1.0746 (computed). Verdict: REPRODUCED_CLEAN.
- Check 2: printed 1.02 (0.95, 1.08). Midpoint 1.0129 (computed); range 1.0079 to 1.0179 (computed). Verdict: REPRODUCED_CLEAN.
- Check 3: printed 1.05 (0.99, 1.11). Midpoint 1.0483 (computed); range 1.0433 to 1.0533 (computed). Verdict: REPRODUCED_CLEAN.
- Check 4: printed 1.11 (1.09, 1.14). Midpoint 1.1147 (computed); range 1.1097 to 1.1197 (computed). Verdict: REPRODUCED_CLEAN. The row is a category column in Table 3, so this check verifies only the printed interval arithmetic, not the per-increment description.
- Check 5: 19,677 of 20,497 is 95.999 percent (computed), which rounds to the printed 96. Verdict: REPRODUCED_CLEAN.
- Check 6: 1,195 of 10,868 is 10.99 percent (computed), which rounds to the printed 11. Verdict: REPRODUCED_CLEAN.

Broader scans that were run but are not counted as checks: all 264 printed hazard-ratio intervals in Tables 2 and 3 passed the same log-scale kernel with no anomaly, and all 48 printed count-and-percent cells in Table 1 reproduced at their printed rounding.

Derived sums from printed values, not counted as checks: the per-cohort death counts in Table 2 sum to 25,182 (NHS), 2,696 (NHSII) and 23,560 (HPFS), a total of 51,438, which matches the abstract. The CVD deaths sum to 4,418, 258 and 7,467, a total of 12,143, which matches the abstract. The cancer deaths sum to 7,641, 1,157 and 6,322, a total of 15,120, which matches the abstract. The abstract participant counts 168,153 and 49,602 sum to 217,755, matching the Introduction.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual tested is whether the printed Table 2 pooled intervals could have produced the abstract values. For the total-mortality highest category, the printed 1.07 would be reproduced by any log-scale midpoint between 1.0646 and 1.0746. The printed interval gives 1.0696, so the printed point estimate is inside the range permitted by rounding. The sensitivity to a single rounding unit in the interval limits is therefore about plus or minus 0.005 on the ratio.

The Table 1 cohort-weighted fifth means were also compared with the Table 2 footnote, which gives pooled fifth means of 0.8, 1.5, 2.0, 2.8 and 4.2 servings per day. Weighting the cohort-specific means by their fifth sizes gives 0.735 for Q1, 2.112 for Q3 and 5.299 for Q5 (computed). The Q1 and Q3 values differ from the footnote by 0.065 and 0.112, and the Q5 value differs by 1.099 servings per day. The footnote may describe pooled fifths, which the cohort-weighted average cannot reproduce, so the gap is reported and not counted. Resolving it would require the pooled cut points, which are not printed.

## Falsification Checks & Alternative Explanations

The falsification field for checks 1 to 4 is the Methods sentence "We used Cox proportional hazards regression models to examine the associations between total dairy consumption and risk of mortality." The falsification field for checks 5 and 6 is the Table 1 footnote "Data are mean values and standard deviations".

Alternative explanations considered for the Table 3 label. The category headers could be a formatting error with the footnote describing the intended per-increment estimate, or the estimates could be categorical comparisons with the abstract wording wrong. The printed values cannot determine which applies, so the audit records the discrepancy without choosing between them.

Alternative explanations considered for the Table 1 fifth means: cohort-specific fifths may not be pooled with equal weights, or the footnote may describe pooled cut points. Both explain the gap without an arithmetic error, and the printed values do not decide between them.

No kernel falsification test flagged an anomaly. The log-scale symmetry test was run on every printed interval, and the percentage rule was run on every Table 1 cell with a printed percentage.

## Limitations & Scope of Verdict

The verdict covers six checks: four printed hazard ratios with intervals and two Table 1 percentages. It does not re-estimate the Cox models, the pooling method, or the adjustment sets, because individual-level cohort data were not available to the audit. The dairy-subtype food-substitution estimates and the P-for-trend values were not recomputed. The supplement file was not parsed, and the figures were not read for numbers. Two discrepancies are reported and not counted toward the verdict: the Table 3 column labels versus the per-increment description, and the Table 1 fifth means versus the Table 2 footnote. The Table 1 column headers label the cohorts "Nurses' Health Study (1984)" and "Nurses' Health Study (1986)", while the Methods describe the NHS as beginning in 1976 and the NHSII in 1989; the headers were not interpreted as errors. The verdict is limited to internal arithmetic consistency of the printed numbers.
