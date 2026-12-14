# Audit Report: Social Determinants of Health and Incident Apparent Treatment-Resistant Hypertension Among White and Black US Adults: The REGARDS Study.

- Work ID: `nutr-pmc11179800`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.123.031695`
- PMCID: `PMC11179800`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

- `pmc_pmc11179800` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11179800&retmode=xml` (SHA-256: `a8edb74d0d7a890c47d752a54bd559fd18d5a90c819bd48bbbfd8c1955ccf0a2`)

The target is a prospective cohort analysis from the REGARDS study, a population-based study of White and Black US adults aged 45 or older. The analysis population is 5031 adults who were taking antihypertensive medication at baseline, were free of apparent treatment-resistant hypertension (aTRH) at baseline, and attended the follow-up visit. The paper reports incident aTRH against social determinants of health (SDOH) in Table 2 (individual SDOH) and Table 3 (count of adverse SDOH). Table 1 gives baseline characteristics overall and by race. The cached JATS full text is the only canonical source used. The audit used only printed values in that XML. Supplementary tables (S1 through S14), Figure 2, and Figure 3 were not read as numeric sources. No value was read off a figure image.

The sample is stated in the text as 5031 participants. The Results section gives the split as 55.1% White and 44.9% Black. Both percentages reproduce from the printed subgroup counts 2774 and 2257 divided by 5031 (derived values).

## Audited Claims & Verbatim Quotes

The audited claims are the printed arithmetic of Table 1 and Table 3 and the sample description in the Results text. The sample statement is quoted from the Results section: "Overall, 5031 participants (55.1% White and 44.9% Black participants) taking antihypertensive medication at baseline were included in the analysis (Table 1 )."

Table 1 reports, for each variable, a total-sample value and separate White and Black values. The total-sample n is printed as 5031, the White n as 2774, and the Black n as 2257. Table 1 header quote: "Characteristics Overall (n=5031) White adults (n=2774) Black adults (n=2257) Age, y, mean±SD 64.4±8.1 65.3±8.0 63.2±8.1 Men,".

Table 3 prints, for each count of adverse SDOH (0, 1, 2, 3, and 4 or more), the cases over the number at risk. The overall row quote is: "N cases/N at risk Overall 210/1408 306/1635 237/1141 152/600 77/247". The printed percent with aTRH values are 14.9, 18.7, 20.8, 25.3, and 31.2 for the overall row.

The methods sentence on missing data is quoted as the falsification anchor: "missing data were imputed with 30 data sets using chained equations. The number and percentage of participants with missing data for each variable are reported". The per-variable missingness counts sit in Table S4, which was not available to the audit.

## Deterministic Forensic Verification

Five checks were run and all reproduced. Values are labeled as printed (read from the table), derived (computed by the audit from printed values), or read from a figure (none here).

Check chk-1 (age, Table 1, subgroup weighted-mean conservation). Printed: White 65.3 with SD 8.0 (n 2774), Black 63.2 with SD 8.1 (n 2257), overall 64.4 with SD 8.1 (n 5031). Derived: subgroup n sum 5031 equals the printed total n. The n-weighted mean of the subgroup means is 64.358. Rounding to one decimal allows each printed mean to lie within 0.05 of its true value, so the weighted mean lies in 64.308 to 64.408. The printed overall mean lies in 64.35 to 64.45, and the two intervals overlap. The derived pooled SD range is 8.056 to 8.168, which contains the printed 8.1.

Check chk-2 (systolic blood pressure, Table 1). Printed: White 127.2 with SD 14.5, Black 129.3 with SD 15.8, overall 128.1 with SD 15.1. Derived weighted mean 128.142, weighted-mean interval 128.092 to 128.192, printed overall interval 128.05 to 128.15 (overlapping). Derived pooled SD range 15.078 to 15.185, which contains 15.1.

Check chk-3 (body mass index, Table 1). Printed: White 29.4 with SD 5.5, Black 31.6 with SD 6.5, overall 30.4 with SD 6.1. Derived weighted mean 30.387, interval 30.337 to 30.437, printed overall interval 30.35 to 30.45 (overlapping). Derived pooled SD range 6.010 to 6.126, which contains 6.1.

Check chk-4 (percent men, Table 1, weighted mean of printed percentages). Printed: 48.9% White, 31.3% Black, 41.0% overall. Derived weighted mean 41.004, interval 40.954 to 41.054, printed overall interval 40.95 to 41.05 (overlapping). This check uses percentages as the averaged quantity, so it is a derived identity on the printed percentages rather than on counts.

Check chk-5 (Table 3, overall row, contingency). Printed: cases 210, 306, 237, 152, 77 over denominators 1408, 1635, 1141, 600, 247. Derived: the non-case counts are at-risk minus cases (1198, 1329, 904, 448, 170). The column totals reproduce the printed denominators. The grand total is 5031, the derived sum of the printed denominators. The derived case total is 982. All five printed percentages reproduce at one decimal from their exact values (14.91, 18.72, 20.77, 25.33, 31.17).

Cross-table reconciliation (derived, not a separate check). The White at-risk values in Table 3 sum to 938 + 1019 + 559 + 206 + 52 = 2774, equal to the Table 1 White n. The Black at-risk values sum to 470 + 616 + 582 + 394 + 195 = 2257, equal to the Table 1 Black n. The White cases sum to 441 and the Black cases to 541, which total 982 and match the overall row sum.

Discrepancies seen and not counted. (1) The precheck flagged a baseline balance lead on Table 1 for age, BMI, SBP, and DBP. It is not counted. A baseline-balance test assumes randomized arms. The comparison in Table 1 is White versus Black adults in an observational cohort, so the randomization label does not apply. (2) The mediation text labels the total effect as a "hazard ratio (1.59 [95% CI, 1.39-1.82])" and the figure legend says it was estimated as a beta coefficient from an interval-censored regression. The printed estimate and interval are internally symmetric on the log scale, but the scale label is stated two ways. It is not counted because the model output is not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that would produce a flag is a printed total that departs from its derived weighted mean. The kernel flags a row only when the derived and printed values differ by more than two half-units of the printed decimal. For one-decimal printed means, that is a difference greater than 0.1. The thresholds below are derived from that tolerance. For age, a printed overall mean below 64.258 or above 64.458 would flag, against the printed 64.4. For systolic blood pressure, a printed overall mean below 128.042 or above 128.242 would flag, against 128.1. For body mass index, below 30.287 or above 30.487 would flag, against 30.4. For the percent men, below 40.904 or above 41.104 would flag, against 41.0. The printed values lie inside these thresholds, so no flag was produced.

For Table 3, a flagged percentage would need to differ from the exact quotient by enough to change the one-decimal rounding. The printed values all sit on their rounding variants. No value would have to change to reproduce a printed figure, because every printed figure reproduces.

## Falsification Checks & Alternative Explanations

The principal benign explanation for a weighted-mean mismatch is missing data. The paper states that missing data were imputed with 30 data sets. If the Table 1 summaries were pooled over imputations, the weighted-mean identity still holds when subgroup denominators are the same in each imputed data set. The analysis n values printed in Table 1 are used as those denominators, and they match the 5031 total stated in the text. The checks would not detect a case in which the subgroup denominators differ across imputations, because only printed n values are available. The audit set the missing-data flag to false so that the kernel tested the identities rather than skipping them.

A second explanation is rounding. The checks used the printed decimal precision of each value, so any mismatch smaller than the rounding allowance is not counted. Every check passed under that allowance.

A third explanation is the sample SD convention. The pooled SD ranges assume sample SDs with n minus 1 degrees of freedom. A population-SD convention would change the pooled ranges. That convention was not tested, and the ranges reported here use the sample convention only.

The Table 3 check uses derived non-case counts, which are at-risk minus cases. That is an arithmetic construction, not a printed value. The percentage reproductions do not depend on that construction.

The hazard ratio results in Table 2 and Table 3 cannot be recomputed from printed values. Their P values and CIs were not tested beyond the symmetry statement above. The regression models were not reconstructed.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic in Table 1 (four checks: the weighted-mean identities on age, systolic blood pressure, body mass index, and percent men) and Table 3 (one check: the overall row contingency). The paper does not state whether the Table 1 summaries come from observed or imputed data, so the Table 1 checks assume that every row uses the printed column n as its denominator; if some rows exclude participants with missing values, those identities hold only approximately. It does not cover the regression estimates, the mediation analysis, the proportional hazards assumptions, or the supplementary tables. The per-variable missingness counts in Table S4 were not available, and Table S1 (participants included versus excluded) was not available. No individual-level data were available. The audit makes no claim about the validity of the models or the choice of SDOH. The overall verdict is REPRODUCED_CLEAN for the five substantive checks listed above. It is not a statement about the paper's conclusions.
