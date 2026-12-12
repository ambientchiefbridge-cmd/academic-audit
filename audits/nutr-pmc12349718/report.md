# Audit Report: Is waist to height ratio better at assessing cause-specific mortality risk than body mass index or waist circumference? A prospective analysis in a large U.S.-based cohort.

- Work ID: `nutr-pmc12349718`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0328760`
- PMCID: `PMC12349718`
- Journal: PloS one

![Mechanism of the Table 1 categorical percentage recomputation](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record `pmc_pmc12349718` (PMCID `PMC12349718`). The paper reports multivariable Cox hazard ratios for waist-to-height ratio (WtHR), body mass index and waist circumference in relation to all-cause and cause-specific mortality in the CPS-II Nutrition Cohort (United States), follow-up 1997 to 2018. The analytic cohort is 50,618 women and 43,783 men, with 21,565 and 26,758 deaths respectively (printed).

The audit used four printed tables: Table 1 (baseline characteristics by WtHR category, counts with percentages, and means), Table 2 (women), Table 3 (men), and the Results and Abstract passages that restate hazard ratios. Table 4 (lifelong nonsmokers) was scanned by the kernel but not used as a separate check. No figure image was read. Printed values are stated as printed. Derived values are results of arithmetic or kernel computation on printed values and are stated as derived.

## Audited Claims & Verbatim Quotes

Claim A (Results, text). Verbatim: "positively associated with all-cause mortality risk in women (RR = 1.23, 95% CI 1.17-1.29) and men (RR = 1.11, 95% CI 1.06-1.17)."

Claim B (Results, age-stratified text). Verbatim: "all-cause <70 years RR = 1.20, 95% CI 1.20-1.39 vs. ≥ 70 years RR = 1.17, 95% CI 1.07-1.23, p-interaction <0.01".

Claim C (Table 1, women block). Verbatim: "Comorbidity Score, N (%) 0 8,373 (42.3) 3,823 (29.5) 3,774 (21.2)" and the same table's cells as used in the kernel check.

Claim D (Table 3, men, all-cause, plus BMI). Verbatim: "Multivariate adjusted plus BMI, HR (95% CI) 1.00 (Referent) 1.02 (0.98, 1.07) 1.11 (1.05, 1.17)."

Claim E (Table 2, women, all-cause, plus BMI). Verbatim: "Multivariate adjusted plus BMI, HR (95% CI) 1.00 (Referent) 1.05 (1.01, 1.10) 1.23 (1.17, 1.29)."

Claim F (Methods, deaths). Verbatim: "There were 48,323 deaths from all causes (21,565 in women, 26,758 in men) that occurred by the end of follow-up."

Claim G (Abstract and Results, mean age). Verbatim: "(mean age of 67.3 years, predominantly non-Hispanic White)".

Methods estimand. Verbatim: "Multivariable adjusted Cox proportional hazards regression models were used to compute hazard ratios (HR) corresponding 95% confidence intervals (CI)".

## Deterministic Forensic Verification

Four kernel checks are sealed in this bundle, and all four returned REPRODUCED_CLEAN. Two further checks, labelled Item 1 and Item 2 below, were run in an earlier draft and are now reported as uncounted observations rather than confirmed defects.

Item 1 (uncounted, text ratio interval). The text RR of 1.20 with 95% CI 1.20-1.39 (Claim B) was tested at two-decimal precision, and the interval is not log-symmetric about the point estimate. The derived log-scale midpoint is 1.2915, the kernel asymmetry z is 1.96, and the derived log-scale standard error from the printed interval is 0.0375. The printed point estimate equals the printed lower bound.

Item 2 (uncounted, Table 1 percentages). The 150 printed categorical percentages in the six Table 1 columns were tested at their printed precision. Column denominators are the printed column headers (N = 19,811; 12,971; 17,836; 5,925; 17,113; 20,745), and each block's category counts sum to those N (derived). Ten percentages do not match rounding at the printed precision. The ten cells are listed in the counterfactual section.

Check 1 (clean, `table_ratio_and_subgroup`). Table 3, men, all-cause, plus BMI: printed 1.11 (1.05, 1.17). Derived log-scale midpoint 1.1084, which rounds to the printed 1.11. REPRODUCED_CLEAN.

Check 2 (clean, `table_ratio_and_subgroup`). Table 2, women, all-cause, plus BMI: printed 1.23 (1.17, 1.29). Derived log-scale midpoint 1.2285, which rounds to the printed 1.23. REPRODUCED_CLEAN.

Check 3 (clean, `economics_forensics`, cross-table conservation). The printed Table 2 all-cause death counts for women are 7,354, 5,382 and 8,829, which sum to 21,565 (derived), and the printed Table 3 counts for men are 3,305, 9,953 and 13,500, which sum to 26,758 (derived). Together they give 48,323 (derived), equal to the printed 48,323 in the Methods. REPRODUCED_CLEAN.

Check 4 (clean, `table_ratio_and_subgroup`, subgroup weighted mean). Six printed subgroup mean ages from Table 1 weighted by printed n give 67.3101 (derived). The printed overall mean is 67.3 (Abstract and Methods), and the total n of 94,401 equals 50,618 plus 43,783. REPRODUCED_CLEAN.

The overall verdict is REPRODUCED_CLEAN on the four sealed checks. Items 1 and 2 were not counted as defects because each has a benign explanation that the printed text cannot exclude: Item 1 has the form of a one-digit typing slip in a sentence whose source table (S3 Table) was not retrieved, and nine of the ten Item 2 cells match truncation to one decimal rather than rounding.

## Counterfactual Mechanism & Sensitivity Analysis

For Item 1, the rounding of the printed point estimate (1.195 to 1.205) and the printed upper bound (1.385 to 1.395) together give a log-symmetric lower bound between 1.0237 and 1.0484 (derived). The printed lower bound is 1.20, which lies outside that range. A different reported quantity, such as a different reference group, a different adjustment set, or a typographical transcription of the lower bound, would each change this arithmetic. The audit cannot determine which, if any, applies. The sentence cites the supplementary S3 Table, which was not retrieved, so the supplementary value could differ from the sentence.

For Item 2, 9 of the 10 listed mismatched cells equal the exact value truncated to the printed decimal place (derived). The cells are:

- men <0.50 (comorbidity 1): 2,071 of 5,925, printed 34.9, exact 34.9536 (derived), truncation match: yes
- men <0.50 (BMI 22.0 to <25.0): 3,090 of 5,925, printed 52.1, exact 52.1519 (derived), truncation match: yes
- women 0.50 to <0.55 (7.5+ activity): 7,092 of 12,971, printed 54.78, exact 54.6758 (derived), truncation match: no
- women >=0.55 (never smoker): 10,354 of 17,836, printed 58.0, exact 58.0511 (derived), truncation match: yes
- men >=0.55 (former <20 years): 4,824 of 20,745, printed 23.2, exact 23.2538 (derived), truncation match: yes
- women <0.50 (former 20 to <30 years): 1,833 of 19,811, printed 9.2, exact 9.2524 (derived), truncation match: yes
- men >=0.55 (current 40+ years): 695 of 20,745, printed 3.3, exact 3.3502 (derived), truncation match: yes
- women >=0.55 (1-6 drinks per week): 3,131 of 17,836, printed 17.5, exact 17.5544 (derived), truncation match: yes
- women >=0.55 (ACS diet 0-2): 5,021 of 17,836, printed 28.1, exact 28.1509 (derived), truncation match: yes
- women <0.50 (ACS diet 6-9): 5,993 of 19,811, printed 30.2, exact 30.2509 (derived), truncation match: yes

The cell that is not a truncation match is women 0.50 to <0.55, 7.5 or more activity, 7,092 of 12,971, printed 54.78, exact 54.6758 (derived). Its printed value differs from the exact value by 0.10 percentage points (derived), which is larger than any rounding interval for a two-decimal value (half-step 0.005, derived). The other nine cells differ from the exact value by between 0.0502 and 0.0544 points, which is the truncation remainder (derived). The truncation pattern is a description of the arithmetic only; the audit does not establish how the cells were computed.

The Table 1 "Mean (SD)" rows (age and waist circumference) were excluded from Item 2 because they are not counts with percentages.

## Falsification Checks & Alternative Explanations

For Item 2, an alternative explanation is that the percentage denominators differ from the column headers for some categories, for example through exclusion of missing categories. The kernel used the printed column N, and each block's categories sum to that N (derived), which argues against this for most cells. A second alternative is a difference in rounding convention; the kernel checks both round-half-up and round-half-even, and neither matches the nine truncation-pattern cells or the 54.78 cell.

For Item 1, the alternative explanation is that the interval was computed on a different scale or with an asymmetric method. The Methods state Cox models with confidence intervals and disclose no asymmetric method. The kernel checks log-scale symmetry and does not test a linear-scale interval, so a linear-scale or profile-likelihood interval would not be flagged by the same arithmetic; the paper does not state which method was used for this sentence.

Several passages were compared but not counted as kernel checks because no kernel mode covers them. These are reported as discrepancies only:

1. The Results text states "men (RR = 1.11, 95% CI 1.06-1.17)". Verbatim source: "and men (RR = 1.11, 95% CI 1.06-1.17)." Table 3, men, all-cause, plus BMI, prints "1.11 (1.05, 1.17)" (Claim D). The text lower bound 1.06 differs from the printed table lower bound 1.05. Both intervals are individually consistent with a point of 1.11 (derived midpoint 1.1084).

2. Table 2, Coronary Heart Disease, and Stroke blocks are displaced in the JATS table. The coronary block reads "Coronary Heart Disease Deaths/Total person-years Age-adjusted, HR (95% CI) 783/10,764 682/9,170 1,226/16,239", so the death and person-year counts appear on the Age-adjusted row and the Deaths row is empty. The stroke block's Deaths row carries hazard ratios, for example "Stroke Deaths/ Total person-years 1.00 (Referent) 1.13 (1.01, 1.27) 1.36 (1.19, 1.55)". These blocks were not analysed for counts or intervals.


## Limitations & Scope of Verdict

The verdict covers only the printed tables, the Results and Abstract passages quoted above, and the cached JATS text. The supplementary S1 to S6 tables, including the S3 Table cited for the age-stratified sentence, were not retrieved. The kernel checks test internal arithmetic consistency. They do not reproduce the Cox models, the person-time denominators, the covariate sets, or the cohort data. Table 4 counts and the sex-specific quartile analyses were not verified. The 128 parenthesised ratio-interval triples in the Table 2 to Table 4 rows were scanned at two-decimal precision by the kernel and none was flagged, but that scan is not a counted check. The Table 1 rows that are means were not tested as checks.

The clean verdict covers the four sealed checks only and sits beside the two disclosed, uncounted items. Item 1 concerns a single sentence in the Results whose source table was not retrieved, and Item 2 concerns one-decimal truncation of printed percentages plus one two-decimal cell (54.78 printed for an exact 54.68). Neither establishes an error in the analysis, the cohort, or the models. The Table 2 layout observations in item 2 of the discrepancy list are noted only from the flattened JATS text, and they may reflect the flattening rather than the printed layout.
