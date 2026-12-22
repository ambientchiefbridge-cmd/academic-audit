# Audit Report: Thyroid hormone treatment among pregnant women with subclinical hypothyroidism: US national assessment.

- Work ID: `psyc-pmc5266622`
- Track: `psych-behavior`
- DOI: `10.1136/bmj.i6865`
- PMCID: `PMC5266622`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

This audit covers Maraka and colleagues, published in the BMJ in 2017. The canonical source is the PMC JATS XML record listed in `source_snapshot.json` (source id `pmc_pmc5266622`, SHA-256 `5e1e8a47a231d1b063728cf6e82ce6335fb306ffba3044c6061ccc70cf2e76fe`). The audit used only the printed text and tables in that XML. No figure image was read, so no value in this report was taken from a figure.

Table 1 reports a total of 5405 women: 843 with thyroid hormone treatment and 4562 without. Its footnote states that values are numbers with percentages unless stated otherwise, that P values come from a chi-square test for categorical variables, and that a t test was used for the continuous variables (age and TSH concentration). Table 2 reports unadjusted and adjusted odds ratios for ten adverse pregnancy outcomes. Tables 3 and 4 report interaction P values and stratified odds ratios.

Precheck found no retraction, expression of concern, or PubPeer entry for this paper. The citation-integrity lookup returned an HTTP 400 response and did not complete, so reference retraction status was not checked beyond what precheck reports. Precheck extracted 25 reference DOIs and 4 table skeletons and found no trial or registry identifier in the text.

## Audited Claims & Verbatim Quotes

The audit targeted the P values printed for five baseline variables in Table 1. Each of these P values depends only on printed counts, so each can be recomputed. The source locators are the table cells quoted below, taken from the JATS XML with `desk.py quote`.

- Age group: "Age group, years: 0.01 18-24 49 (5.8) 432 (9.5) 481 (8.9)"
- Region: "Region: <0.01 Midwest 64 (7.6) 416 (9.1) 480 (8.9)"
- Ethnicity: "Ethnicity: <0.01 White 465 (55.2) 2686 (58.9) 3151 (58.3)"
- Household income: "Household income: 0.02 <$40 000 90 (10.7) 506 (11.1) 596 (11.0)"
- Charlson index: "Charlson index: 0.77 0 744 (88.3) 4001 (87.7) 4745 (87.8)"

## Deterministic Forensic Verification

Rows run: 5 (one `contingency` check per variable). Rows sealed: 5. Each check takes the printed counts for one variable, with the treated column first and the untreated column second, together with the printed row totals, column totals (843 and 4562), and the printed column percentages for selected cells. The kernel recomputes the Pearson chi-square P value without continuity correction and compares it with the printed P value at the printed number of decimals.

Printed values are the counts, totals, percentages and P values listed above. Derived values are the chi-square statistics and recomputed P values below, which were computed from the printed counts.

- Age group (4 by 2, df 3): chi-square 12.24, derived P 0.0066, printed 0.01. The difference is 0.0034, inside the half-unit tolerance of 0.005 at two decimals. This row sits near the decimal boundary and is reported for that reason.
- Region (4 by 2, df 3): chi-square 33.27, derived P below 0.001, printed below 0.01.
- Ethnicity (5 by 2, df 4): chi-square 53.60, derived P below 0.001, printed below 0.01.
- Household income (7 by 2, df 6): chi-square 14.90, derived P 0.0210, printed 0.02.
- Charlson index (3 by 2, df 2): chi-square 0.51, derived P 0.7738, printed 0.77.

The printed column percentages that were tested reproduce at the printed precision. Examples are 49 of 843 giving 5.8 percent, 2686 of 4562 giving 58.9 percent, and 309 of 843 giving 36.7 percent.

Rows examined by hand and not sealed: the TSH concentration group counts (330 plus 513 equals 843; 3865 plus 697 equals 4562), the obesity, diabetes, hypertension, recurrent pregnancy loss and thyroid disease rows, and the Table 1 total column. Their counts add to the printed totals by inspection. Their P values were not sealed because the kernel run was limited to the five variables above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

This section recomputes odds-ratio confidence intervals from the printed numbers. These are derived values. No counterfactual value is asserted, and no adjusted model was re-estimated, because the adjusted models cannot be reproduced from the printed tables.

From the printed counts in Table 2 (89 of 843 treated and 614 of 4562 untreated women with pregnancy loss), the unadjusted odds ratio is 0.759 with a Woolf 95 percent interval of 0.600 to 0.961. This agrees with the printed 0.76 (0.60 to 0.96).

For the adjusted pregnancy-loss odds ratio, printed as 0.62 (0.48 to 0.82), the geometric midpoint of the interval is 0.627. Giving each printed interval endpoint its half-unit rounding range produces a midpoint range of 0.622 to 0.633. The printed 0.62 rounds from a value of 0.615 up to but not including 0.625. The two ranges overlap between 0.622 and 0.625, so the printed value is consistent with its interval.

For the adjusted tachycardia odds ratio, printed as 1.77 (1.00 to 3.11), the geometric midpoint is 1.764 and the midpoint range from endpoint rounding is 1.758 to 1.770. The printed 1.77 rounds from a value of 1.765 up to but not including 1.775. The ranges overlap between 1.765 and 1.770, so this row is consistent within rounding but sits close to the boundary.

Sensitivity thresholds: under the kernel tolerance, a derived P value flags only when it differs from the printed value by more than twice the half-unit at the printed number of decimals. At two decimals that is 0.01. None of the five sealed rows differs by more than that amount.

## Falsification Checks & Alternative Explanations

The following rows were examined and are not counted as checks. Each is reported here and left out of the checks list.

1. Age, t-test P of 0.08 in Table 1. No t statistic is printed, so the kernel cannot bind this value. Using the printed rounded means (31.7 and 31.3), the printed standard deviations (4.7 and 5.2) and the printed sizes (843 and 4562), the Welch two-sided P ranges from 0.005 to 0.094 across the rounding range of the means (a difference between 0.30 and 0.50 years). The printed 0.08 lies inside that range, so it is consistent within rounding.
2. Interaction P values in Table 3 and Table 4. Gestational hypertension is 0.07 in Table 3 and 0.04 in Table 4. Pregnancy loss is printed as 0.01 in Table 3 and as below 0.01 in Table 4. The paper does not name the interaction test, so these differences are not counted as P mismatches. They are reported so that a reader can compare them.
3. Household income label. The last income category in Table 1 is printed as "$75 000-$69 999". The counts are consistent with a $75,000 to $99,999 category. This is a label typo and carries no numeric content.
4. Tachycardia adjusted P of 0.05 with interval 1.00 to 3.11 in Table 2. A z-based P derived from the printed interval is 0.049, which rounds to 0.05. Consistent.

Alternative explanations were considered. The chi-square P values assume no continuity correction; the paper does not say which variant was used. The sealed checks use only tables with more than two rows or columns, for which continuity correction does not apply, so the choice does not change the sealed results. The "Unknown" category in income, ethnicity and region is included in both the printed totals and the recomputed tables, so no exclusion was assumed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is scoped to the five Table 1 chi-square recomputations and their printed percentages. It does not verify the adjusted odds ratios in Tables 2 to 4, which depend on model estimates that cannot be reproduced from the printed summaries. Supplementary material was not analysed; precheck lists one supplement file and no deposited data. No figure image was read. The t-test P values for age and TSH concentration were not sealed because their t statistics are not printed. The verdict makes no statement about study design, measurement, or whether the analysis was appropriate for the question asked. It describes only whether the printed table values reproduce from the printed counts under the stated tests.
