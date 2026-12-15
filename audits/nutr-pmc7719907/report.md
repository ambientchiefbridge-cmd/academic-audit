# Audit Report: Joint associations of accelero-meter measured physical activity and sedentary time with all-cause mortality: a harmonised meta-analysis in more than 44 000 middle-aged and older individuals.

- Work ID: `nutr-pmc7719907`
- Track: `nutrition-epi`
- DOI: `10.1136/bjsports-2020-103270`
- PMCID: `PMC7719907`
- Journal: British journal of sports medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7719907 (source id `pmc_pmc7719907`, SHA-256 `40ac398ef6b067b72c2baed1e6060c6051094546e182d17db265eca79e440791`). The paper is a harmonised meta-analysis of nine prospective cohorts. Its Results section states a pooled sample of 44 370 participants with a mean age of 65.8 years and SD of 8.6 years. Tables 1 and 2 print, for each study and sex, a sample size and an age mean with SD. This audit tests whether the stated overall age summary follows from those printed subgroup values. The editorial metadata lists the published date as 2020-11-23. No figure image was read, and the pooled hazard ratios were not recomputed.

## Audited Claims & Verbatim Quotes

The Results sentence under audit, extracted with `desk.py quote`, reads: "Results In total, 44 370 participants (69.7% women; mean age 65.8 years, SD 8.6 years) were available for meta-analysis of the joint and stratified associations between physical". The subgroup values used as inputs come from the two descriptive tables. The Table 1 age row reads "Age (year) 64.4 (7.0) 62.3 (8.8) 69.9 (8.4) 68.2 (8.7) 53.1 (10.5) 52.6 (10.1) 78.4 (4.6)". The Table 2 age row reads "Age (year) 72.0 (5.7) 64.7 (9.6) 64.6 (9.1) 57.1 (12.5) 58.3 (12.2) 57.2 (10.8) 55.8 (11.0) 71.1 (7.6) 69.7 (7.5)". The Table 2 header counts, in the same column order, are the Table 1 counts Men (n=411), Women (n=243), Men (n=3580), Women (n=4282), Men (n=371), Women (n=463), Men (n=1412) and the Table 2 counts Women (n=16 738), Men (n=1225), Women (n=1396), Men (n=1977), Women (n=2001), Men (n=1243), Women (n=1371), Men (n=3432), Women (n=4225).

Each subgroup size, mean, and SD above is printed. The 16 subgroup sizes are exact integers. The stated total mean and SD are printed values. Every value in the derived statements below was computed from these printed values in code.

## Deterministic Forensic Verification

Check `chk-1` (table_ratio_and_subgroup, subgroup weighted-mean conservation) used all 16 study-by-sex subgroups. The printed subgroup sizes sum to 44 370, which matches the printed total (derived). The count-weighted mean of the printed subgroup means is 68.264 (derived). Under the half-unit rounding of the one-decimal means, the feasible weighted mean is 68.21 to 68.31 (derived). The printed total mean of 65.8 is at least 2.41 years below that range (derived). The ANOVA within-plus-between pooled SD from the printed subgroup SDs and means has a feasible range of 9.83 to 9.95 (derived), so the printed SD of 8.6 falls outside it. The kernel returned RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY with two anomalies: a weighted-mean conservation violation and a pooled-SD violation.

Check `chk-2` (supplement_conservation, denominator conservation) compared the printed total N of 44 370 with the sum of the 16 subgroup sizes and declared zero exclusions. The gap is zero, so the check reproduced cleanly.

Two alternative summaries were computed to test whether another plausible denominator explains the gap. An unweighted mean of the 16 printed subgroup means is 63.7 (derived). An unweighted mean of nine study-level means, each study's two sexes combined by count, is 65.0 (derived). Neither matches 65.8 within the 0.05 rounding bound. Excluding the largest subgroup, WHS women (n=16 738), gives 66.0 (derived), which is also outside the bound. A single-cell explanation would require the WHS women mean to be 65.5 (derived) rather than the printed 72.0. The printed WHS SD of 5.7 is not inconsistent with 72.0, so this is not treated as a typographical explanation.

Within the same tables, no two of the 16 subgroup tuples (size, mean, SD) are identical, so no cloned-row pattern is present.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic. Each printed subgroup mean carries the weight of its printed size. Because the sizes sum exactly to the stated N, the total mean is fixed by the subgroup means. For the printed total mean of 65.8 to be reproduced within the 0.05 rounding bound, the count-weighted mean would have to fall between 65.75 and 65.85. The printed subgroup values place it at 68.26, so the required shift is between 2.41 and 2.51 years (derived). The kernel flags a printed total mean only when it differs from the implied weighted mean by more than 2 times the half-unit, which is 0.10 for one-decimal means (derived from the kernel tolerance). The printed 65.8 exceeds that threshold by 2.46 years.

For the SD, the printed 8.6 would reproduce only if it lay within 0.05 of the feasible range of 9.83 to 9.95. The gap is at least 1.18 (derived). Values read off the figures were not used in this check. The hazard ratios and the Figure 1 to 3 values were not checked.

## Falsification Checks & Alternative Explanations

The first alternative is missingness. The descriptive subgroups conserve the stated N exactly, so missing participants cannot account for the gap within the descriptive table. The paper does not print any exclusion for these subgroups, and the kernel was run with missing_data_disclosed set to false.

The second alternative is a different denominator or weighting. The tested alternatives (unweighted subgroup means, unweighted study means, exclusion of WHS women) do not reproduce 65.8 within the rounding bound. A different denominator, such as the analysed sample in Table 2, cannot be tested because the subgroup-level analysed sizes for the descriptive table are not printed.

The third alternative is a different measurement time or sample definition for the Results summary. The paper does not state one, so this possibility is listed but not tested.

Discrepancies seen but not counted as findings are listed here. First, the Table 2 model 4 header gives n=42 303 with 2508 deaths, while the Figure 1 and Figure 2 captions give n=42 203 with 2508 deaths (printed). The total-PA model 4 cells sum to 42 303 and 2508 (derived). The MVPA model 4 cells sum to 42 176 and 2513 (derived), and one reference cell prints "n=146" where a death count is expected. This may come from the text extraction of a garbled table, so the cell that is off cannot be identified and it is not counted. Second, the Results give 69.7% women, while the printed counts give 30 719 women of 44 370, or 69.2% (derived). The denominator behind 69.7% is not stated, so the gap is not counted. Third, Table 2 printed BMI categories sum to 91.0% for NHANES women and 90.0% for NNPAS men (derived), and no underweight category is printed. The omitted category cannot be identified, so this is not counted. Fourth, the text gives the Figure 1 values as "20% (95% CI 0.94% to 1.53%)", which is a percentage format for hazard ratio intervals, and the same figures appear in Table 2 under different models. These were not recomputed. Fifth, the text describes the MVPA range as varying "fourfold" from 0.8% to 3.9%, which is a 4.9-fold ratio (derived). Sixth, the national-cohort subgroup sizes given in the text (5977 and 36 226) sum to 42 203, which matches the Table 2 model 3 header, while the printed descriptive counts for the national cohorts sum to 7 426 (derived). The deaths in the subgroup analysis (933 and 2141) sum to 3074, matching model 3.

## Limitations & Scope of Verdict

The verdict covers only the printed descriptive age summary in Tables 1 and 2 and the Results sentence that states the pooled age. The finding is provisional under the audit rules. No hazard ratio, meta-analytic pooling, or Figure 1 to 3 value was recomputed, and no figure image was read. The parsing of Table 2 is from the JATS text layer, and some cell alignments may be affected by text extraction. The supplementary materials and the study-level data were not available, so the paper's own analysed descriptive sizes could not be compared with the printed totals. The result shows that the printed subgroup values do not reproduce the printed overall age summary. It does not establish which value is in error, and it does not evaluate the paper's conclusions about physical activity and sedentary time.
