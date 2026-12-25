# Audit Report: The impact of high-risk zip code on receiving standard of care therapy and survival in esophageal adenocarcinoma

- Work ID: `nutr-pmc12557638`
- Track: `nutrition-epi`
- DOI: `10.21037/jtd-2025-637`
- PMCID: `PMC12557638`
- Journal: Journal of Thoracic Disease

## Target Work & Canonical Source Anchors

- Work ID: `nutr-pmc12557638`; DOI `10.21037/jtd-2025-637`; PMCID `PMC12557638`; Journal of Thoracic Disease, 2025.
- The paper is a retrospective cohort analysis of patients with esophageal adenocarcinoma. It compares patients living in high-risk and low-risk zip code groups, based on a socioeconomic measure, for receipt of trimodal therapy, its association with survival, and early postoperative outcomes.
- Table 1 reports characteristics of 9,398 patients who received trimodal therapy, split into 2,321 high-risk and 7,077 low-risk patients. Table 2 gives a logistic model for receipt of guideline-concordant therapy. Table 3 gives a Cox model for overall survival with hazard ratios.
- The cached source is the JATS XML body text. The abstract, supplementary tables and figure images were not used for any number in this report.

## Audited Claims & Verbatim Quotes

The audited claims are the printed Table 1 counts and percentages, the Table 3 hazard ratios with their confidence intervals and P values, the Results statements on length of stay and lymph node harvest, and the statistical methods named in the paper. Quotes below are the verified source locators for those statements.

Methods, statistical tests named for the group comparisons:

> Statistical analysis Comparisons between the high-risk and low-risk zip code groups were made using Chi-squared and equal-variance t -test where appropriate. Multivariable Cox proportional hazard models were employed to evaluate

Table 1 footnote on percentages with missing data:

> mean ± standard deviation [range] or n (%). Some variables in this dataset have missing data. Percentage values indicate ratio of those with available data for each respective variable. † , equal variance two sample t -test; ‡ , Chi-squared P value.

Table 3, high-risk zip code row (headline):

> code group Variable Hazard ratio (95% CI) P value Zip code group Low risk Reference High risk 1.189 (1.09-1.29) 0.001 Age group, years <65 Reference ≥65 1.190 (1.08-1.30) 0.003 Sex Male Reference Female 0.753

Table 3, Not insured row:

> 0.768 (0.43-1.10) 0.12 Insurance payor Private Reference Government 1.201 (1.09-1.32) 0.002 Not insured 1.531 (1.17-1.89) 0.37 Facility type Academic Reference Non-academic 1.128 (1.04-1.21) 0.01 Charlson-Deyo 0

Table 3, Race and Ethnicity rows (Black, Other, Hispanic):

> 1.190 (1.08-1.30) 0.003 Sex Male Reference Female 0.753 (0.61-0.90) 0.001 Race White Reference Black 0.970 (0.61-1.33) 0.87 Other 0.604 (0.00-1.41) 0.22 Ethnicity Non-Hispanic Reference Hispanic 0.768 (0.43-1.10)

> Reference Female 0.753 (0.61-0.90) 0.001 Race White Reference Black 0.970 (0.61-1.33) 0.87 Other 0.604 (0.00-1.41) 0.22 Ethnicity Non-Hispanic Reference Hispanic 0.768 (0.43-1.10) 0.12 Insurance payor Private Reference

> Black 0.970 (0.61-1.33) 0.87 Other 0.604 (0.00-1.41) 0.22 Ethnicity Non-Hispanic Reference Hispanic 0.768 (0.43-1.10) 0.12 Insurance payor Private Reference Government 1.201 (1.09-1.32) 0.002 Not insured 1.531

Table 1, Margins block (Negative row):

> 579 (50.13) 1,971 (53.69) 2,550 (52.47) Margins 0.01 ‡ Negative 2,109 (90.87) 6,569 (92.82) 8.678 (92.34) Positive 168 (7.24) 413 (5.84) 581 (6.18) Unknown 44 (1.90) 95 (1.34) 139 (1.48) LVI 0.27

Table 1, length-of-stay row:

> Positive 421 (18.14) 1,187 (16.77) 1,608 (17.11) Unknown 725 (31.24) 2,291 (32.37) 3,016 (32.09) Length of stay, days 12.97±12.3 11.65±9.5 11.97±10.3 <0.001 ‡ Data are presented as mean ± standard deviation, mean ± standard

Results, length-of-stay sentence:

> The high-risk group demonstrated a slightly prolonged postoperative length of stay (LOS) (12.97±9.5 versus 11.65±9.54 days, P<0.001). 30-day mortality rates were comparable between groups (high risk 2.67%, low-risk

Body text, length-of-stay sentence with 9.5 days for the low-risk group:

> for postoperative course. A difference was observed in LOS (13 days in the high-risk group, 9.5 days in the low-risk group, P<0.001), but 30- and 90-day mortality rates were comparable between groups (P=0.26, P=0.14).

Results, lymph node sentence:

> statistically higher mean number of lymph nodes harvested (17.65±9.24) than the high-risk group (16.82±9.30, P=0.001), though absolute difference was less than one node. In an effort to understand the observed

Discussion, lymph node sentence:

> increased mean number of lymph nodes harvested; however, this difference was less than one node (17.65 vs. 18.92 nodes, P=0.003) and likely has quite limited clinical significance. When evaluating margins, the high-risk

## Deterministic Forensic Verification

Sealed checks: 17 in total, of which 6 are FINDING_CONFIRMED and 11 are REPRODUCED_CLEAN. Ten Table 1 blocks (sex, race, ethnicity, insurance, residence, Charlson-Deyo, clinical stage, pathologic stage, LVI and the positive and unknown margin rows) were checked with the contingency kernel. Each printed count and percentage was checked against its printed column denominator, and each block's row sums were checked. All of them reproduced. The Table 1 Negative margin row is printed as 8.678 with 92.34 percent; its two printed counts sum to 8,678, so the kernel flags the printed total. The Grade 3 Allcomers percentage is printed as 52.47; the weighted average of the two printed group percentages is 52.84 (derived), and the kernel flags the gap of 0.37 points.

Table 3 rows were run through the log-scale ratio kernel. The high-risk zip code row (the headline survival result) passes and is sealed: the ratio sits at the centre of its interval, and the interval and P value agree on significance. The Not insured row fails and is sealed: its interval of 1.17 to 1.89 excludes 1.0, but its printed P value is 0.37. The kernel also flags the Black, Hispanic and Other race rows, because their ratios are not at the log-scale centre of their intervals. Those three flags come from the interval scale and are explained in the falsification section. The kernel tests only whether the interval and P value agree on significance, not the exact P value. Two rows that pass have printed P values far from those implied by their intervals: pathologic stage I (1.041, 0.87 to 1.21, printed 0.09, implied about 0.64) and grade 3 (1.205, 0.99 to 1.42, printed 0.93, implied 0.04 to 0.06). No standard error or statistic is printed for them, so no check can be bound. All 13 non-reference rows of Table 2 pass.

Text claims were run through the matched-claim kernel against the printed table or other Results sentences. Three matched pairs fail and are sealed as CLAIM_CONSISTENCY_MISMATCH: the high-risk length-of-stay standard deviation, the low-risk length-of-stay mean, and the lymph node comparator.

Derived values in this report are labelled as derived. They are exact arithmetic on printed values: logarithmic midpoints and standard errors of printed confidence intervals, combined standard deviations from printed group sizes, means and standard deviations, and differences between printed values.

Pooled standard deviation for length of stay (derived, from the printed group sizes 2,321 and 7,077 and the printed group means and standard deviations): 10.28 with the Table 1 high-risk SD of 12.3, and 9.52 with the text's high-risk SD of 9.5. The printed total SD is 10.3, which agrees with the Table 1 value.

Derived weighted total mean for length of stay: 11.98, against the printed 11.97. The gap of 0.0060 is larger than half a unit at two decimals, but subgroup means are rounded to two decimals and the length-of-stay sample sizes may differ from the Table 1 column sizes, so this gap is recorded and not sealed.

Rounding: each failing printed value was tested against half-even and half-up rounding by the kernel. For the Table 3 rows, the printed interval is compared on the log scale with the printed ratio, at two-decimal precision for the interval, with the printed P precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Not insured row, a symmetric log-scale interval from 1.17 to 1.89 has a standard error of 0.1223 (derived) and implies a z-value of 3.48 (derived), a two-sided P of about 0.0005 (derived). If the interval was built on the ratio scale instead, the standard error is 0.1837, z is 2.89 and P is about 0.004 (derived). The printed P of 0.37 does not follow from this interval on either scale. A P of 0.37 would need an interval that includes 1.0.

For the Grade 3 Allcomers cell, the printed counts give 2,550 of 4,826, or 52.84 percent (derived). The three printed Allcomers percentages (4.14, 43.02 and 52.47) sum to 99.63; replacing 52.47 with 52.84 brings the sum to 100.00. The printed count 2,550 equals 579 plus 1,971, so the count agrees with its row and the percentage does not.

For the length-of-stay pair, the Results sentence gives a high-risk standard deviation of 9.5 days, and Table 1 gives 12.3. The printed high-risk mean of 12.97 is the same in both places, so the two statements describe the same group. The combined standard deviation in the derived calculation above favours the Table 1 value.

In the low-risk comparison, the body sentence gives 9.5 days and the Results sentence gives a mean of 11.65 days; the gap is 2.15 days (derived). The high-risk value in the same body sentence, 13 days, agrees with the printed mean of 12.97 at whole-day precision, so the disagreement is confined to the low-risk figure.

For the lymph node comparison, the Results give 16.82 nodes for the high-risk group, a gap of 0.83 nodes from 17.65 (derived). The Discussion's pair 17.65 and 18.92 differs by 1.27 nodes (derived), which conflicts with its own statement that the difference was less than one node. The Discussion does not name the group for 18.92.

For the Table 1 Negative margin row, 2,109 plus 6,569 gives 8,678 (derived), and 8,678 over 9,398 gives 92.34 percent (derived), which matches the printed percentage. The printed total 8.678 reproduces only if it is read as 8,678, so the printed form is a typesetting difference in the total cell.

## Falsification Checks & Alternative Explanations

Benign alternatives were tested for each sealed finding. For the Table 1 margin cell, the printed percentage 92.34 matches 8,678 over 9,398, so the printed total and the printed percentage agree, and only the typeset total differs. For the Table 3 rows, the interval scale was tested. Every Table 3 interval is centred on its hazard ratio on the ratio scale, within rounding, rather than on the log scale that is usual for a Cox model. The paper does not state this. Under that construction the Black row (midpoint 0.970, printed 0.970; implied P 0.87, printed 0.87) and the Hispanic row (midpoint 0.765, printed 0.768) are internally consistent, and the Other race row's lower limit of 0.00 is consistent with a computed limit of -0.20 cut off at zero. The log-scale flags on those three rows therefore have a benign explanation and are not sealed as findings. The Not insured contradiction remains on either scale, so it is sealed.

For the length-of-stay checks, the alternative that the Results and Table 1 describe different populations was tested. The identical printed high-risk mean of 12.97 argues against it, and the printed total standard deviation of 10.3 agrees with the Table 1 value of 12.3 and not with 9.5. The low-risk mean in the body sentence is compared with the Results mean; a different summary statistic would have to be named for that reading, and none is named.

For the lymph node comparison, the Discussion's 18.92 may come from a different population or an adjusted model. Neither sentence states its population or model, so the pairing is an assumption and the headline impact is marked unclear.

For the text percentages in Results paragraph 9, the alternative that the figures describe the same cohort as Table 1 was rejected: the paragraph refers to 10,520 patients and the table to 9,398. These paragraph 9 figures are reported as explained and not sealed.

The Table 1 Facility and Grade percentages use denominators that are the sums of the printed counts within each block, which matches the footnote on available data. All Facility percentages and seven of the nine Grade percentages reproduce on those denominators. The Grade 3 Allcomers percentage does not and is sealed. The Grade 2 low-risk percentage is printed as 41.97, and 1,541 of 3,671 is 41.978 (derived), which rounds to 41.98. That miss is 0.003 points beyond the half-unit bound. Its denominator is a sum of three printed counts, which the publication gate cannot bind for a percentage check, so it is reported here as an open item.

One further conflict in the Results has no kernel mode. The text says 1.40 percent of low-risk patients in the full cohort of 10,520 were Hispanic, with 25.01 percent of the cohort in the high-risk group. That is about 110 patients (derived). Table 1 prints 134 Hispanic low-risk patients among the 9,398 who received trimodal therapy, a subset of the same cohort. The two statements cannot both hold as printed.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1, Table 2, Table 3, the Results and Discussion sentences quoted above, and the Methods statements quoted above. The supplementary Table S1 and the Results figures were not checked. The figure images were not read. The Cox and logistic models were not re-estimated, since the individual-level data are not available here; the printed intervals and P values were checked only for internal consistency.

The sealed findings are descriptive arithmetic and reporting-consistency problems in two Table 1 cells, one Table 3 row and three text figures. None of them changes the printed high-risk zip code hazard ratio or its interval. The Grade 2 low-risk percentage, the Hispanic share of the full cohort and the two Table 3 P values described above remain open items that could not be sealed.