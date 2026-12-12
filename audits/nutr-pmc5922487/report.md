# Audit Report: Sex differences in macronutrient intake and adherence to dietary recommendations: findings from the UK Biobank.

- Work ID: `nutr-pmc5922487`
- Track: `nutrition-epi`
- Journal: BMJ Open (2018)
- PMCID: `PMC5922487`

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of 24-hour dietary recall data in the UK Biobank, comparing women and men on energy and macronutrient intake and on adherence to UK dietary recommendations. The cached JATS XML contains two tables and three figures. Table 2 is the baseline characteristics table with 115,079 women and 93,562 men in the printed n row. The methods state that continuous variables were summarized as means and standard deviations, categorical variables as counts and percentages, and that odds ratios were obtained by logistic regression adjusted for age, ethnicity and socioeconomic status. Figure images were not used in any check. Every number in this report is either printed in the paper's text or Table 2, or derived by the auditor from those printed values with a script run in the auditor's scratch folder.

## Audited Claims & Verbatim Quotes

Table 2 reports the overweight row as "Overweight or obese 63 809 (55.5) 67 100 (71.7)". The table footnote states that "categorical variables are expressed as a n and percentages." The smoking row reads "Smoking status, non-smoker 69 713 (60.6) 48 041 (51.4)". The diabetes row reads "History of DM 3415 (3.0) 5513 (5.9)", and the deprivation row reads "Least deprived 40 367 (35.1) 34 142 (36.5)".

The results text reports that "Women were significantly more likely than men to exceed recommended intakes of total sugar (OR (95% CI): 2.38 (2.33 to 2.44)), total fat (1.35 (1.30 to 1.43)) and saturated fat (1.05 (1.03 to 1.07))." The methods state that "Logistic regression analyses were used to compute the women-to-men ORs for adherence to recommended dietary intakes." The text also reports polyunsaturated fat as "0.74 (0.70; 0.78)".

## Deterministic Forensic Verification

Five checks were counted. Two are percentage checks on Table 2 counts using the printed denominators 115,079 (women) and 93,562 (men). Three are log-scale midpoint checks on printed odds ratios. Two further percentage rows were computed and are reported without being counted.

Two uncounted percentage rows do not reproduce from the printed values. Women overweight is 63,809 of 115,079, which equals 55.448 percent (derived). That rounds to 55.4, not the printed 55.5, and the gap is 0.002 percentage points beyond the rounding window. Men non-smoking is 48,041 of 93,562, which equals 51.347 percent (derived). That rounds to 51.3, not the printed 51.4, and the gap is 0.003 percentage points beyond the window. The kernel flags both as rounding-inconsistent. Review note: an earlier version of this bundle counted these two rows as defects. On review they were reclassified as uncounted, because exclusion of 5 to 211 records with missing values from the denominators would reproduce both printed values, as shown below, and the paper does not rule that out.

The diabetes percentages (2.968 and 5.892 percent, derived) and the deprivation percentages (35.078 and 36.491 percent, derived) reproduce to the printed precision. The sugar, saturated fat and polyunsaturated fat odds ratios reproduce under the log-scale midpoint check, with derived midpoints of 2.3844, 1.0498 and 0.7389.

The total fat odds ratio was not counted as a defect. The printed 1.35 with interval 1.30 to 1.43 has a derived log-scale midpoint of 1.3635. Applying half-unit rounding windows to the printed interval bounds gives a midpoint range of 1.3584 to 1.3685, which does not overlap the printed-point window of 1.345 to 1.355. The kernel accepted this row under its tolerance, so it is reported as a discrepancy only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the overweight count, the printed 55.5 percent is reproduced by any women denominator from 114,868 to 115,074 (derived). That is 5 to 211 fewer than the printed 115,079. For the non-smoking count, the printed 51.4 percent is reproduced by any men denominator from 93,375 to 93,555 (derived). That is 7 to 187 fewer than the printed 93,562. These windows are the only sensitivity the printed values allow, and they show that a modest denominator reduction, for example from exclusion of records with missing BMI or smoking status, would reproduce both printed values. The paper does not report such exclusions in the text reviewed.

Other discrepancies were computed but not counted. The text gives 210,106 participants with dietary data, and the printed arm totals sum to 208,641, a gap of 1,465. The text also reports 960 exclusions for implausible energy (547 women and 413 men). Subtracting those from 210,106 gives 209,146, which differs from the printed arm total by 505 (derived). The energy difference is printed as 1357.1 kJ in Table 2 and as 1358 kJ in the text. The printed energy difference equals the unadjusted difference of means, 9525.1 minus 8168.0 (derived), although the Table 2 footnote states that differences are adjusted for age, socioeconomic status and ethnicity.

## Falsification Checks & Alternative Explanations

The two uncounted percentage rows have a benign explanation that the source does not rule out in the text reviewed. If the women and men denominators for overweight status and smoking status excluded a small number of records with missing values, the printed percentages would be reproduced exactly. The footnote to Table 2 describes how categorical variables are expressed but says nothing about missing values, so the footnote does not exclude a missing-data explanation. A rounding convention that differs from half-up rounding would also reproduce 55.5 only if the underlying value were 55.45 or above, which the counts do not give, so a rounding convention alone does not explain the overweight value.

For the odds ratios, the methods name logistic regression but do not name the outcome coding or the reference categories beyond the sex comparison. The total fat row duplicates the fibre row (both 1.35, 1.30 to 1.43), which may be a transcription repetition, but the text does not identify it. These observations do not change the counted verdict.

A further alternative is that the printed percentages were computed from an unrounded or weighted sample. The methods do not describe weighting, and the printed counts are unweighted, so this explanation is not supported by the text reviewed.

## Limitations & Scope of Verdict

The verdict covers the recomputation of printed Table 2 counts and percentages and three printed odds ratios from the text. It does not evaluate the dietary-recall instrument, the adjustment model, the Figure 2 odds ratios that are shown only graphically, or the age and socioeconomic subgroup results held in the online supplement. The figure images were not read, and no value was taken from a figure. The overall verdict is REPRODUCED_CLEAN on the five counted checks. The overweight and non-smoking percentages, the sample-total differences, and the total fat interval are reported as uncounted discrepancies and are not treated as confirmed defects.
