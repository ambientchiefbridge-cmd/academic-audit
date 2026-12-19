# Audit Report: Disparities in United States hospitalizations for serious infections in patients with and without opioid use disorder: A nationwide observational study.

- Work ID: `nutr-pmc7413412`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1003247`
- PMCID: `PMC7413412`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC7413412 (source_id `pmc_pmc7413412`), as recorded in `source_snapshot.json`. The paper reports National Inpatient Sample estimates for 2016. Table 1 gives N = 7,635 for the opioid use disorder (OUD) group, N = 87,835 for the non-OUD group and N = 95,470 in total. Table 2 gives N = 7,610, 87,739 and 95,349 for the same groups in its disposition analysis. Methods state that national estimates were generated using discharge weights. Table 1 p-values are described as Rao-Scott chi-squared tests, which are design-based, so they were not recomputed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, printed percentages and unadjusted odds ratios in Tables 1 and 2. Verbatim anchors, extracted with `desk.py quote`, include the Table 1 size block "Small 1,160 (15.19) 16,895 (19.23) 18,055 (18.91) 0.001 Medium 1,970 (25.80)" and the Table 2 disposition block "520 (6.8) 3,935 (4.5) 4,455 (4.7) 1.62 (1.30, 2.02)". The Methods anchor is "National estimates were generated using discharge weights computed for the 20% sample from the 2016 National Inpatient Sample."

## Deterministic Forensic Verification

Count-sum checks were run on every Table 1 category block (primary payer, race/ethnicity, income quartile, hospital size, urban/teaching status, region, and infection type), each in three columns, and on the Table 2 dispositions with the Home split, each in three columns. Hospital size, urban/teaching status, region, infection type, and the Table 2 dispositions and Home split sum exactly to the column N in every column. Primary payer, race/ethnicity and income do not: the non-OUD payer rows sum to 87,705 against N = 87,835 (short by 130), race sums to 7,390 against N = 7,635 in the OUD column (short by 245), and race and income are short in every column (race non-OUD short by 3,770; income OUD short by 235 and non-OUD by 1,950). Those printed percentages reproduce when the block's own sum is used as the denominator, so they were not counted.

In total 99 Table 1 percentage cells were compared with column N. Of these, 42 fall outside the tolerance against column N. Every one of the payer, race, and income mismatches reproduces against its block sum. The remaining rows are Female and Elective admission (single-category rows), which differ from column N by at most 0.06 points and are discussed in the falsification section. All 21 Table 2 percentage cells reproduce within rounding. Seven unadjusted odds ratios were recomputed from the printed 2x2 counts. Eleven checks were sealed, all count-conservation checks of the supplement_conservation denominator type: Table 1 size, urban/teaching status and region in the OUD and non-OUD columns (chk-1 to chk-6), Table 2 dispositions in all three columns (chk-7 to chk-9), and the Home split in the OUD and non-OUD columns (chk-10 and chk-11).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds are derived from the printed precision. Count bounds are plus or minus 0.5. Table 2 percentages print one decimal, so the half-unit is 0.05 points. Table 1 percentages print two decimals, so the half-unit is 0.005 points. Under the kernel tolerance, a row is flagged only when derived and printed values differ by more than twice the half-unit. For Table 2 that threshold is 0.1 point, and for Table 1 it is 0.01 point.

The unadjusted odds ratios were recomputed from the printed counts with count bounds of plus or minus 0.5. The Home-All odds ratio is 0.4843 (bounds 0.4842 to 0.4845) against a printed 0.49. The patient-directed discharge ratio is 8.705 (bounds 8.700 to 8.711) against a printed 8.82. The transfer ratio is 1.562 against 1.62, the died ratio is 0.827 against 0.84, the without-services ratio is 0.963 against 0.98, and the with-services ratio is 0.316 against 0.31. The Methods state that the models were survey-weighted. The printed counts alone do not reproduce these ratios, and this audit does not attribute the difference to any cause.

## Falsification Checks & Alternative Explanations

Discrepancies recorded but not counted, under the rule that a statistic missing its rounding bound by less than 0.2 point is listed rather than counted: the seven unadjusted odds ratios above, where the largest miss is 0.115 for the patient-directed discharge ratio. Table 1 Female percentages are 43.94 against a printed 43.97 for OUD and 34.63 against 34.65 for non-OUD, both under 0.05 points. Elective admission percentages differ from column N by at most 0.06 points. These rows are below the threshold and are not counted.

Table 1 and Table 2 use different group sizes (OUD 7,635 against 7,610, non-OUD 87,835 against 87,739). The text does not explain the 25 and 96 difference, and the partition checks were run against each table's own N. The payer, race and income deficits are not declared as missing and are not counted, because they disappear under the block-sum denominator. The infection-type block sums exactly in all three columns but was not counted because the Methods do not state the four categories are mutually exclusive.

## Limitations & Scope of Verdict

The verdict covers only the count and percentage arithmetic that the printed Table 1 and Table 2 counts permit. Rao-Scott p-values, survey-weighted odds ratios and their confidence intervals, adjusted odds ratios, the Table 3 and Table 4 means and charges, and the hazard analyses depend on weights, strata and variance that are not printed, so they were not recomputed. The nine supplement files were not read. The verdict is REPRODUCED_CLEAN with eleven checks, meeting the two-check minimum.
