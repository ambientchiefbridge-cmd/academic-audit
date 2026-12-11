# Audit Report: Integrating ketone bodies in multi-marker risk prediction of incident heart failure in the multi-ethnic study of atherosclerosis.

- Work ID: `nutr-pmc12550829`
- Track: `nutrition-epi`
- DOI: `10.1093/eurjpc/zwaf168`
- PMCID: `PMC12550829`
- Journal: European journal of preventive cardiology

## Target Work & Canonical Source Anchors

- `pmc_pmc12550829` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12550829&retmode=xml` (SHA-256: `4ae263f9e32de576e5cad7c4f575dbf8301e5f1f10afa2fe8e4c46b89cda3a11`)

The target is a 2026 European Journal of Preventive Cardiology article (DOI 10.1093/eurjpc/zwaf168; PMCID PMC12550829) that develops a multi-marker risk score for incident heart failure from NT-proBNP (at least 125 pg/mL), high-sensitivity troponin T (at least 14 ng/L) and total ketone bodies (at least the 75th percentile, 316 μmol/L). The analysis uses Multi-Ethnic Study of Atherosclerosis participants, 6748 in total, with 383 incident heart failure events over a median follow-up of 15.7 years. The score groups are very low risk (score 0, n = 3995), low risk (score 1, n = 2041), intermediate risk (score 2, n = 620) and high risk (score 3, n = 92). These four group sizes sum to 6748.

The cached JATS XML contains four tables and three figures. The precheck recorded one supplementary file, which was not opened. The data deposit and the supplementary Tables S1 to S3 were not accessed. The track value `nutrition-epi` was kept as assigned.

## Audited Claims & Verbatim Quotes

The methods describe how the baseline table is presented: "For categorical variables, baseline characteristics were reported as a count (percentage), whereas continuous variables were reported as a mean (SD) or median (interquartile range)." The Cox model is described as "Multivariable Cox model was used to assess the association between multi-marker risk score and the risk of incident HF."

Table 1 contains the following rows, quoted from the table in the cached XML. Hypertension: "Hypertension, n (%) 3024 (44.8) 1216 (30.5) 902 (44.2) 328 (53.0) 57 (62.0)". Anti-hypertensive use: "Taking anti-hypertensive, n (%) 2503 (37.1) 504 (26.7) 593 (40.3) 470 (29.6) 665 (37.5)". Female sex: "Female, n (%) 3560 (52.8) 1937 (48.5) 1225 (60.0) 373 (60.2) 25 (27.2)". Heart failure events: "Heart failure events 383 (5.7) 126 (3.2) 139 (6.9) 91 (14.8) 27 (29.4)". The Table 1 footnote contains the sentence "Bold indicates P < 0.05."

The hazard ratio for the high-risk group is quoted from the results as "[HR, 5.28 (95% CI, 3.28-8.51)] ( Table 3 , Model 3 )." The abstract reports 383 incident HF events, and the results report the same count.

## Deterministic Forensic Verification

Five `contingency` and `table_ratio_and_subgroup` checks were run. Two returned CONTINGENCY_MARGIN_IMPOSSIBILITY and three returned REPRODUCED_CLEAN. The overall verdict is FINDING_CONFIRMED and is provisional, for the reasons given below.

- chk-1, hypertension row, `contingency`: the four group counts (1216, 902, 328, 57) were entered as one row with printed overall total 3024. The group counts sum to 2503. The difference is 521. The verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY, with a row total mismatch.
- chk-2, anti-hypertensive row, `contingency`: the four group counts (504, 593, 470, 665) were entered with printed overall total 2503. The group counts sum to 2232, a difference of 271. Four printed group percentages were also entered with their group sizes (3995, 2041, 620, 92). Exact values are 12.6, 29.1, 75.8 and 722.8 percent, against printed values of 26.7, 40.3, 29.6 and 37.5. The high-risk count of 665 is larger than the high-risk group size of 92. The verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY.
- chk-3, female row, `contingency`: the group counts (1937, 1225, 373, 25) sum to 3560, which matches the printed total. REPRODUCED_CLEAN.
- chk-4, heart failure events row, `contingency`: the group counts (126, 139, 91, 27) sum to 383, which matches the printed total and the abstract count. REPRODUCED_CLEAN.
- chk-5, high-risk hazard ratio, `table_ratio_and_subgroup` in log-ratio mode: HR 5.28 with 95% CI 3.28 to 8.51. The log-scale midpoint is 5.283, which rounds to 5.28. The point estimate lies inside the interval. REPRODUCED_CLEAN.

The verifier was run on the printed values only. The four group sizes sum to 6748, which is the full cohort, so every participant belongs to exactly one score group. The group counts for any binary characteristic must therefore sum to the overall count for that characteristic. Missing data would not produce a shortfall of this kind, because missing status would reduce the overall count and the group counts equally.

Discrepancies recorded but not counted: several group percentages in Table 1 differ from the counts over group sizes by 0.1 percentage points. These are hypertension in the very low risk group (1216 over 3995 gives 30.44, printed 30.5), hypertension in the intermediate group (328 over 620 gives 52.90, printed 53.0), lipid-lowering use in the intermediate and high groups (17.25 and 9.78, printed 17.3 and 9.9), heart failure events in the low, intermediate and high groups (6.81, 14.68 and 29.35, printed 6.9, 14.8 and 29.4), total ketone bodies in the low group (53.80, printed 53.9), and NT-proBNP overall (1399 over 6748 gives 20.73, printed 20.8, also stated in the results text). These differences may reflect a different denominator or rounding convention, and no denominator is printed, so they were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed table values to the margin and percentage checks, with the two findings on the anti-hypertensive and hypertension rows. The counterfactual question for each finding is what value would make the printed numbers reconcile. For the hypertension row, the overall total would need to be 2503 for the group counts to match, which is 521 fewer than printed; alternatively the four group counts would need to sum to 3024, which would require 521 more hypertensive participants across the groups. The value 2503 is printed in the same table, as the overall count of the next row (taking anti-hypertensive medication, 2503, 37.1 percent). The printed hypertension group percentages (30.5, 44.2, 53.0 and 62.0) applied to the group sizes imply about 2506 participants (derived), which is also close to 2503 and not to 3024. The hypertension group cells are therefore internally consistent with the anti-hypertensive overall count rather than with the hypertension overall count. This pattern is consistent with group cells placed in the wrong row, but the source does not show which row the cells belong to, so no corrected table can be confirmed from this source.

For the anti-hypertensive row, the group counts would need to sum to 2503, which is 271 more than the printed group counts add to. The high-risk cell would also need to be at most 92, the size of its group, which is 573 below the printed 665. No single alternative value reproduces both the total and the percentages, because the printed group percentages (26.7, 40.3, 29.6, 37.5) do not correspond to any count over the printed group sizes at the printed precision.

The hazard ratio check is not sensitive to these findings. The rounding window that reproduces the printed 5.28 at two decimals is 5.275 up to but not including 5.285, and the recomputed midpoint of 5.283 lies inside it.

## Falsification Checks & Alternative Explanations

The required falsification fields for CONTINGENCY_MARGIN_IMPOSSIBILITY are `table_footnotes_checked` and `missing_data_footnote_quote`. Both were completed for chk-1 and chk-2. The Table 1 footnote contains only "Bold indicates P < 0.05." followed by abbreviation definitions. The full text was searched for 'missing', 'not available', 'complete case' and 'excluded' and returned no matches, so no missing-data footnote was found that could explain a shortfall.

Alternative explanations considered for the two findings. (a) Missing data: ruled out for the group-sum shortfall by the cohort arithmetic given above, and no missing-data statement is printed. (b) A different definition for the overall row: possible in principle, but the text gives no second definition. The results text says the intermediate-score group had a higher prevalence of hypertension, which matches the printed group percentages and does not identify a second definition. (c) A transcription or typesetting error in the table: the printed values cannot be separated into transcription and computational error from this source alone. The anti-hypertensive row is the more specific finding, because a count of 665 in a group of 92 cannot be produced by any definition of a yes count. (d) Extraction error in the cached XML: each quoted row was confirmed verbatim against the cached source, so extraction does not explain the mismatch. A live publisher table was not fetched and was not compared.

Discrepancies not counted: the Table 2 Model 4 values (HR 1.19, 95% CI 1.04 to 1.36, p 0.01) are identical to Model 3 values in the same table, which the table footnote does not explain. Table 3 Model 1 prints "2.41 (1.89. 3.06)" with a period where a comma is expected. The abstract C-statistics and their P values were not recomputed, because the method for their comparison is not described in enough detail to reproduce.

## Limitations & Scope of Verdict

The verdict covers five printed checks: two margin checks on printed Table 1 counts that returned findings, two margin checks that reconciled, and one hazard ratio interval. It does not cover the Cox models, the proportional hazards assumptions, the calibration analysis, the C-statistic comparisons, the weighted score sensitivity analysis, or the 222 μmol/L threshold analysis, all of which are referred to in the results and in Supplementary Tables S1 to S3.

The supplementary material was not opened, the data deposit was not accessed, and Figure 1 was not read. No value in this report was taken from a figure. The cached full text has no missing-data statement, so the two findings rest on the printed table alone.

The verdict is provisional. A FINDING_CONFIRMED status here means only that the printed Table 1 counts do not reconcile with the printed totals and group sizes. It is not a determination about how the study was conducted, and it does not establish that the reported hazard ratios or the risk score are wrong. The scope is limited to the arithmetic of the printed table and the single hazard ratio interval. An authoritative check requires the published table as corrected by the journal, or the underlying Table 1 data, which were not available for this audit.
