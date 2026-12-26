# Audit Report: Relationship between pain and nonopioid substance use in two national samples of cancer survivors.

- Work ID: `nutr-pmc11808288`
- Track: `nutrition-epi`
- DOI: `10.1002/cncr.35701`
- PMCID: `PMC11808288`
- Journal: Cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc11808288` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11808288&retmode=xml` (SHA-256: `75b377c19b5eb36e0938e2951ae76a15b89c1fb72f8fb85c21276aff4e7b65e5`)

The canonical source is the full-text JATS XML. The paper reports two cross-sectional samples of adults with a lifetime cancer diagnosis: Study 1 uses Wave 6 (2021) of the Population Assessment of Tobacco and Health Study, with N = 1252 (Table 1), and Study 2 uses the 2020 National Health Interview Survey, with N = 4130 (Table 3). Both analyses use survey weights with variance estimation. Study 1 uses balanced repeated replication with a Fay adjustment of 0.3, and Study 2 uses the design-based variance estimation method. Four tables are printed in the XML: Table 1 and Table 3 give weighted percentages and means with 95% confidence intervals, and Table 2 and Table 4 give linear regression coefficients (b), 95% confidence intervals and p values. No supplementary file was retrieved, and no registry record applies because the study is observational. The source snapshot was taken on 2026-12-26.

## Audited Claims & Verbatim Quotes

Seven printed values were sealed as kernel-failing checks. Five are confidence intervals that do not contain the estimate printed beside them, and two are text figures that disagree with a table value for the same quantity.

1. Table 2, emotional problems block, past 30-day cannabis use: "Past 30‐day cannabis use −0.19 [–0.03 to 0.41] .093" (estimate −0.19, printed 95% CI −0.03 to 0.41).
2. Table 2, self-perception of mental health block, current e-cigarette use: "Current e‐cigarette use −0.11 [–0.40 to –0.18] .449".
3. Table 3, chronic pain column, sex: "57.66% [54.37–57.40]" (estimate 57.66%, printed 95% CI 54.37% to 57.40%).
4. Table 3, overall sample: "# of Reported Cancer Types 1.81 [1.16–1.20]". The results text repeats this as "Average number of reported cancer types was 1.81 (95% CI, 1.16–1.20)".
5. Table 3, chronic pain column: "1.21 [1.14–1.18]" in the same row.
6. Results text and Table 1: the text reads "Average past‐week pain intensity was 3.06/10 (95% CI, 2.89–3.24)"; Table 1 prints "3.06 [2.87–3.24]" for the same overall weighted mean.
7. Results text and Table 3: the text reads "breast (17.7%)"; Table 3 prints "Breast 17.77% [16.35–19.29]" for the same overall weighted share.

The text also states that the sample sizes, the percentages of White participants (88% and 83%), female participants (55% and 56%), adults aged 65 or older (60%) and mean age (66) agree with the printed table values after rounding. Those statements were checked and are consistent.

## Deterministic Forensic Verification

The check set was run as follows. Containment of the printed estimate within its printed 95% confidence interval was tested for 51 regression rows in Tables 2 and 4 and for 180 printed estimate and interval pairs in Tables 1 and 3. Five containment failures were found: three in Table 3 (the female percentage and the two cancer-type means) and two in Table 2. Table 4 had no containment failure. Text-to-table comparisons with the matched mode were run for the pain intensity mean and interval, the breast share, and the cancer-type mean. The sample sizes and rounded percentages were compared by hand.

Sealed checks, with the printed values and derived quantities computed for this report:

- chk_t2_emotional_cannabis_ci: estimate −0.19, printed bounds −0.03 and 0.41. The estimate lies 0.16 below the lower bound. Verdict REGRESSION_CI_STAT_IMPOSSIBILITY, tier 2.
- chk_t2_mental_ecig_ci: estimate −0.11, printed bounds −0.40 and −0.18. The estimate lies 0.07 above the upper bound. Verdict REGRESSION_CI_STAT_IMPOSSIBILITY, tier 2.
- chk_t3_female_chronic_ci: estimate 57.66, printed bounds 54.37 and 57.40. The estimate lies 0.26 above the upper bound, which is far larger than the 0.005 half-unit rounding tolerance at two decimals. Verdict REGRESSION_CI_STAT_IMPOSSIBILITY, tier 2.
- chk_t3_cancer_types_overall_ci: estimate 1.81, printed bounds 1.16 and 1.20. The estimate lies 0.61 above the upper bound. Verdict REGRESSION_CI_STAT_IMPOSSIBILITY, tier 2.
- chk_t3_cancer_types_chronic_ci: estimate 1.21, printed bounds 1.14 and 1.18. The estimate lies 0.03 above the upper bound, which is larger than the 0.005 half-unit tolerance. Verdict REGRESSION_CI_STAT_IMPOSSIBILITY, tier 2.
- chk_pain_ci_text_vs_table1: the text lower limit 2.89 and the Table 1 lower limit 2.87 differ by 0.02. The combined half-unit tolerance is 0.005 + 0.005 = 0.01. Verdict CLAIM_CONSISTENCY_MISMATCH, tier 3.
- chk_breast_share_text_vs_table3: the text value 17.7 (one decimal) and the Table 3 value 17.77 differ by 0.07. The combined half-unit tolerance is 0.05 + 0.005 = 0.055. Rounded to one decimal, 17.77 is 17.8, not 17.7. Verdict CLAIM_CONSISTENCY_MISMATCH, tier 3.

All seven sealed checks are FINDING_CONFIRMED with headline_finding_impact set to does_not_affect_headline. None of the failing rows is one of the paper's headline associations (cigarette smoking, e-cigarette use, cannabis use and alcohol use in relation to pain), and none changes a reported significance decision in the text.

Not sealed, with the reason for each:

- Table 3 subgroup totals: 1418 + 2657 = 4075 against an overall N of 4130 (difference 55). The table note states that percentages and totals may not add up to 100% due to missing data and nonresponse, so the gap is attributed to missing data by the paper. The missing count is not printed, so this is inconclusive and was not sealed.
- Table 3 weighted percentage columns do not sum to 100. Education sums to 99.64 (overall) and 100.17 (chronic pain). Race sums to 98.61 (chronic pain) and 101.43 (no chronic pain). The footnote covers totals below 100, but a column sum above 100 is not explained by missing data. No kernel check tests weighted partition sums without printed counts, so these were not sealed.
- Table 1 education sums to 99.96. This is within the footnote on missing data and was not sealed.
- Table 1, $50,000 to $99,999 row: 30.69 with printed interval 26.52 to 31.11. The containment holds, but the upper half-width (0.42) is much narrower than the lower half-width (4.17), while neighbouring rows of the same column have similar widths. No kernel check tests this without a standard error, so it was not sealed.
- Tables 2 and 4 CI midpoints: for linear regression the interval is symmetric about b. Nine further rows have midpoints that differ from b by more than the 0.01 combined rounding tolerance: Table 2 physical health, past 30-day alcohol (midpoint offset 0.18); mental health, alcohol (0.06); mental health, cannabis (−0.04); overall health, alcohol (0.18); quality of life, alcohol (0.065); Table 4 fatigue, alcohol (0.05); fatigue, chronic pain (0.015); worried or anxious, current cigarette smoking (0.225); worried or anxious, chronic pain (0.355). regression_consistency without a standard error tests only containment and ignores the printed p, so these rows were listed rather than sealed.
- The printed p value conflicts with the printed interval in seven rows, where p is at most .05 and the interval includes zero: Table 2 physical health, alcohol (p < .001); mental health, alcohol (p = .035); overall health, alcohol (p < .001); quality of life, alcohol (p = .004); Table 4 fatigue, alcohol (p = .001); worried or anxious, current cigarette smoking (p < .001); worried or anxious, chronic pain (p < .001). No kernel check can test this without a standard error or t statistic, which the tables do not print.
- Results text, fatigue and falling asleep: the text states p < .001 for cigarette smoking, while Table 4 prints .001 for both rows. A p value of .001 is consistent with a true value below .001, so this is inconclusive.
- Results text, alcohol: the text says "past 12 months", while Table 4 reports past 30-day alcohol use. The definitions differ, so the values are not the same quantity and were not compared.
- The adjusted odds ratios in the text (for example 1.34, 1.22, 1.17, 0.89 and 1.65) and the chronic pain prevalence of 35.81% (95% CI 34.01 to 37.64) are not printed in any table, so no table comparison was possible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the five containment failures, no confidence level changes the result, because the test uses only the printed bounds and the printed estimate. The paper states 95% intervals in every table header. For the cannabis row, a symmetric 95% interval around −0.19 with the printed upper bound 0.41 would have a lower bound of −0.79, not −0.03. For the e-cigarette row, a symmetric interval around −0.11 with the printed lower bound −0.40 would have an upper bound of 0.18, not −0.18. For the female percentage, the printed upper bound 57.40 would need to be at least 57.66, which differs by 0.26 points. For the cancer-type means, the printed upper bounds would need to be at least 1.81 and 1.21 respectively.

For the two text-to-table comparisons, the values are reproduced only if the printed value is changed. The pain lower limit would reproduce if the text read 2.87 or Table 1 read 2.89. The breast share would reproduce only at one decimal of 17.8, which is the rounding of 17.77. No value in the paper's own tables supports 17.7 at this precision.

The derived numbers in this section are computed from the printed values. No value was read from a figure image, and no rounding bound was asserted without computation.

## Falsification Checks & Alternative Explanations

The footnotes of all four tables were read. The Table 1 and Table 3 notes state that percentages and totals may not add up to 100% because of missing data and nonresponse. The Table 2 and Table 4 notes state the covariates and the significance legend, and they do not describe a different interval scale or level. The methods state 95% intervals for the weighted estimates.

Benign alternatives were considered for each sealed row. A different confidence level does not change containment, since the printed bounds are fixed. A different population or covariate set is excluded for the text comparisons, because the text and table describe the same weighted overall column and the same sample. Missing data changes denominators and totals, not whether a printed interval contains its own estimate. A different unit or scale is excluded, because each row reports one scale in the table header. Interval construction by replicate-weight variance estimation can produce asymmetric intervals in some software, but an interval that excludes its own point estimate cannot arise from a standard construction, so the containment failures are not explained by that method. For the text comparisons, the two printed values differ in the same quantity at the same precision, so no alternative explanation applies beyond the printed values.

The table-level observations listed above were not sealed because the kernel cannot test them, not because they are considered acceptable. They depend on symmetric interval construction, which the paper does not state for the replicate-weight models, and on partition sums that the paper attributes to missing data.

## Limitations & Scope of Verdict

This audit used the JATS XML text and tables only. No supplementary tables, analytic datasets, or code were retrieved, so the regression coefficients were not re-estimated. The public survey files were not used. The percentages are weighted, and unweighted counts are not printed, so the weighted percentages could not be recomputed from counts. The verdict is limited to the seven sealed checks: five confidence intervals that do not contain their printed estimates and two text-to-table mismatches. It does not assess the validity of the study design, the choice of covariates, the causal interpretation, or the multiple-testing correction described in the methods. Every number in this report was computed from the printed values or read from the cached source text. The number of checks run and sealed is stated in the verification summary above.
