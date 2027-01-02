# Audit Report: Virtual care expansion in the Veterans Health Administration during the COVID-19 pandemic: clinical services and patient characteristics associated with utilization.

- Work ID: `psyc-pmc7665538`
- Track: `psych-behavior`
- DOI: `10.1093/jamia/ocaa284`
- PMCID: `PMC7665538`
- Journal: Journal of the American Medical Informatics Association : JAMIA

## Target Work & Canonical Source Anchors

The paper reports a nationwide analysis of outpatient encounters and Veteran-level virtual (phone or video) care use in the Veterans Health Administration between March 11 and June 6, 2020. The analytic cohort is 5,400,878 Veterans (Table 1 and Table 2 N row). The source analysed is the cached JATS full text, `pmc_pmc7665538` (`jats_xml`), SHA-256 `e24d650f1a99036fc20ecd6ae4a2e2d61bec82fba3296707857407040a982fe1`. Figure 1 was not retrieved, so no value read from a figure is used. The supplementary tables cited in the Methods were not retrieved. Every number in this report is either printed in Tables 1 to 4 or in the text, or derived from those printed values by the arithmetic stated below.

## Audited Claims & Verbatim Quotes

Three families of printed numbers were audited. First, every percentage row of Tables 1 and 2 (43 printed rows) against the group sizes printed in the N row, under two groupings: the virtual-care groups (never, existing and new virtual-care users) and the video-care groups (never, existing and new video-care users). The Methods define each grouping as a partition of the cohort, and the printed group sizes sum exactly to 5,400,878 in both groupings. Second, the risk ratios and 95% confidence intervals in Tables 3 and 4. Third, the numbers quoted in the Results and Discussion text.

The definitions used for the partitions are quoted from the Table 1 note: "Never users had no history of virtual care use between March 11, 2019 and June 6, 2020. Existing users had virtual care use between March 11, 2019 and March 10, 2020 but may or may not have had virtual care use between March 11, 2020 and June 6, 2020. New users had no history of virtual care use between March 11, 2019 and March 10, 2020, but had recorded use in the pandemic period."

The four printed rows that fail are quoted in the source locators of the sealed checks: Table 1 row "Mental health condition (%)" (34 | 17 | 41 | 32 | 69 | 72 | 59); Table 2 row "Average (1-6 encounters)" under prior specialty or rehabilitation care (44.6 | 45.4 | 42.7 | 50.1 | 45.2 | 39.0 | 38.4); Table 2 rows "Low (1-2 encounters)" (41.3 | 66.3 | 18.4 | 46.2 | 34.8 | 17.3 | 18.5) and "Average (3-9 encounters)" (33.3 | 30.8 | 44.4 | 44.0 | 41.6 | 38.6 | 39.1) under prior diagnostic/ancillary care.

## Deterministic Forensic Verification

Method. For each printed row, the size-weighted mean of the printed group values was computed with the group sizes from the N row, and compared with the printed total using the kernel `subgroup_weighted_mean_conservation` (`tools/forensics/table_ratio_and_subgroup.py`). A gap above twice the half-unit of the printed total is a violation. Separately, the full rounding range of every printed value was carried through the same weighted mean, to test whether any value inside the printed precision can reproduce the total.

Counts. The conservation kernel was run on 86 row-partitions (43 printed rows x 2 groupings). 79 pass. One row, Table 1 "Female" under the virtual-care grouping (printed total 9.2, weighted mean 8.95, kernel gap 0.25), is flagged by the kernel only because the row mixes precisions: the existing-user value is printed as a whole number "10", so its rounding allowance is 0.5 rather than 0.05. Across the full rounding range the weighted mean lies within 8.62 to 9.28, which includes the printed total's range of 9.15 to 9.25. It is a rounding-tolerance non-finding. Six row-partitions fail, on four printed totals. Each failing printed total is sealed as one FINDING_CONFIRMED check: the virtual-care grouping for the three Table 2 rows, and the video-care grouping for the Table 1 row. The video-care grouping of the two diagnostic rows also fails and is reported in the counterfactual text. Passing checks sealed: 0.

Ratio intervals. The log-midpoint kernel (`log_ratio_ci_midpoint`) was run on 166 printed ratio cells from Tables 3 and 4, of which 47 have a CI wider than 0.05. None was flagged, and no printed estimate lies outside its printed interval. These checks are interval-only for narrow CIs and are reported as passing, not as substantive confirmations.

Tests not applicable. No p value, F, t, chi-square, likelihood-ratio statistic, rank sum or standard error is printed in the tables or the text, so `nhst` and `regression_consistency` were not run. The `nhst_scanned=0` result is consistent with this.

Findings sealed (FINDING_CONFIRMED, severity tier 2, table arithmetic, no effect on the headline):

1. Table 1, Mental health condition (%), video-care block. Printed total 34. Size-weighted mean of the printed video-care values 69, 72 and 59 is 68.39 (rounding range 67.89 to 68.89). Kernel gap 34.39 against a tolerance of 1.
2. Table 2, Prior specialty or rehabilitation care, Average (1-6 encounters), virtual-care grouping. Printed total 44.6. Size-weighted mean of the printed values 45.4, 42.7 and 50.1 is 44.42 (rounding range 44.37 to 44.47). Kernel gap 0.18 against a tolerance of 0.10. The smallest gap compatible with rounding is 0.08.
3. Table 2, Prior diagnostic/ancillary care, Low (1-2 encounters), virtual-care grouping. Printed total 41.3. Size-weighted mean of the printed values 66.3, 18.4 and 46.2 is 33.31. Kernel gap 7.99.
4. Table 2, Prior diagnostic/ancillary care, Average (3-9 encounters), virtual-care grouping. Printed total 33.3. Size-weighted mean of the printed values 30.8, 44.4 and 44.0 is 41.30. Kernel gap 8.00.

Rows 3 and 4 have printed totals that match each other's weighted means, so the two printed totals are the reverse of what their group values imply. The video-care grouping gives the same pattern (33.29 and 41.36).

Text and table checks. The Abstract and Results values below match Tables 3 and 4 exactly, with their printed intervals: aRR 0.80 (0.79, 0.82) and 0.50 (0.48, 0.52) for video use by age; 0.88 (0.86, 0.90) for rural and 0.89 (0.86, 0.92) for homeless Veterans; 0.83 (0.78, 0.87) for highly rural; 0.96 (0.94, 0.97) and 1.02 (1.01, 1.03) for Black Veterans; 2.52 (2.36, 2.68) for prior video use; 1.92 (1.84, 2.00) for high prior mental health care (text says 'nearly twice'); and the stratified 0.46 (0.44, 0.48), 0.52 (0.50, 0.54), 3.05 (2.87, 3.25) and 2.31 (2.17, 2.46).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarises the check. The sizes of the three groups in each grouping sum exactly to the printed cohort N, so there is no alternative denominator that could change the weighting. The printed totals for Table 1 mental health and for the three Table 2 rows are not reproduced by the printed group values, under either grouping for the diagnostic rows. Exchanging the two diagnostic totals would make each row reproduce its group values to within 0.01 (weighted means 33.31 and 41.30 against printed 33.3 and 41.3), but the paper does not state that, and this report does not assume it.

Sensitivity. For the Table 1 mental-health row, holding the existing-user (72) and new-user (59) values fixed, the never-user value that would reproduce the printed total of 34 is about 31.17, or 30.62 to 31.72 across the total's rounding range. The printed never-user value is 69. For the Table 2 specialty row the gap is small (0.18), and the video-care grouping reproduces the printed total (44.60). The headline quantities in the Abstract (58% of care delivered virtually; aRR 0.80 and 0.50 for video use by age; 0.88 and 0.89 for rural and homeless Veterans) come from Figure 1, Table 3 and Table 4. None of the four failing rows feeds those values, and the Table 3 and Table 4 ratio checks passed.

## Falsification Checks & Alternative Explanations

Alternative denominators. The three group sizes in each grouping sum exactly to the printed N (5,400,878). The Methods state that veterans with missing rurality or priority group (under 0.5%) were excluded before the cohort was formed, so no subset of the printed cohort is available for any printed row. No alternative denominator was found.

Alternative averaging. An unweighted mean of the three printed values does not reproduce any failing total: 66.67 (Table 1 mental health), 46.07 (specialty average), 43.63 (diagnostic low) and 39.73 (diagnostic average), against printed totals of 34, 44.6, 41.3 and 33.3.

Column sums. The three specialty rows (0, 1-6 and 7+ encounters) cover every encounter count. In the virtual-care grouping the new-user column adds to 99.2 (34.5, 50.1 and 14.6), 0.8 below 100, where rounding allows 0.15. The total, never-user and existing-user columns add to 100.0. A new-user value of 50.9 would bring the column to 100.0 and the weighted mean to 44.54 (rounding range 44.49 to 44.59), which overlaps the printed total's range of 44.55 to 44.65. The sealed check shows that the row's printed values conflict; this column sum points to the new-user value, not the total, as the likely source. The paper does not confirm it.

Alternative grouping. For the specialty average row, the video-care grouping reproduces the printed total (44.60 against 44.6), but the virtual-care grouping does not. Both groupings partition the same cohort, so the virtual-care discrepancy is a within-row inconsistency that the video grouping does not explain. For the two diagnostic rows both groupings fail.

Rounding. The full rounding range of each printed value was carried through the weighted mean. The specialty row (0.08 minimum gap) and the two diagnostic rows (gaps of about 8) cannot be reconciled by rounding. The Table 1 mental-health row (gap about 34) cannot either.

Near-threshold passes. Table 2, Prior supplementary remote care, virtual-care grouping: printed total 15, weighted mean 15.71, gap 0.71 against a tolerance of 1.00 (printed values are whole numbers). It passes under the kernel. Its rounding range (15.31 to 16.11) overlaps the printed total's range (14.5 to 15.5).

Not sealed (wording or unstated category relations):
- Results text: "2.65-fold increase in phone visits (from a weekly average of 327 275 to 869 251)". The two printed counts give 2.656, which rounds to 2.66. No kernel mode computes a ratio of two text counts, so this is listed here, not sealed.
- Results text: the new video users are described as "on average 10 years younger" (57 vs 67 years). Table 1 prints medians (Age (median) row), not means. The wording is reported as unsealed.
- Methods text: "Twenty-eight chronic conditions and diagnoses" is followed by a list of 24 conditions. The list is introduced by "include" and may be incomplete, so the count is not tested.
- Table 1 rural/urban block: rural 33, urban 65 and highly rural 1.3 sum to 99.3 at printed precision, which is within rounding of 100. Table 4 prints rural N 1,871,077 (34.64 percent of 5,400,878) and urban N 3,529,801 (65.36 percent). These reconcile only if the highly rural category is disjoint from rural, which the paper does not state. Unsealed.
- Results text: the prepandemic mental-health split of in-person 84%, phone 12% and video 2% sums to 98%. The Results describe a third category, supplementary remote care, that is less than 4% of encounters. The 2-point remainder is consistent with it, so this is not a finding.

## Limitations & Scope of Verdict

The verdict covers only what is printed in the cached full text: Tables 1 to 4, the Abstract and the Results and Discussion text. No microdata, supplementary table, or figure image was used, and the supplementary tables cited in the Methods were not retrieved. Tables 3 and 4 print confidence intervals but no standard errors or p values, so they support only containment and log-midpoint checks, not a test of their significance. The four sealed findings are deterministic arithmetic on printed values. They show that the printed totals do not reproduce from the printed group values. They do not establish why, and the explanations in this report are descriptive. The headline claims in the Abstract are not shown to be affected by these rows. The report uses neutral factual language.
