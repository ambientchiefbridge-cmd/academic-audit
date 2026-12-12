# Audit Report: Phenotypes of disease severity in a cohort of hospitalized COVID-19 patients: Results from the IMPACC study.

- Work ID: `nutr-pmc9359694`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ebiom.2022.104208`
- PMCID: `PMC9359694`
- Journal: EBioMedicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9359694` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9359694&retmode=xml` (SHA-256: `baa82328cf747d9c00fe583d4720473392f8b4f0b1e7207f5d47022f59b2dd53`)
- `ctgov_nct04378777` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04378777` (SHA-256: `e7779fe65fffa42d80019abb620cdb4b63880dce5ad5a35759bbc513e8477d5f`)

The target is the IMPACC prospective observational cohort of hospitalized COVID-19 patients, reported with 1,164 patients included in the final analysis cohort (Results, first paragraph of the cohort description). Table 1 reports baseline characteristics for the overall cohort and for five clinical trajectory groups, with trajectory sizes of 258, 310, 276, 212 and 108 patients. These five sizes sum to 1,164, which matches the printed overall N. The trajectory sizes and the percentages printed beside them were recomputed in this bundle. The registry record NCT04378777 is listed as a source anchor but was not used for any value in this report.

Only the precheck-cached JATS full text was used. The single supplement recorded by precheck was not read, and no figure image was used to read any value. Every number below is one of three kinds: printed in the paper (stated as printed), derived by arithmetic on printed values (stated as derived), or a deterministic output of the verifier code (stated as computed).

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited. The first group is the Table 1 overall column, checked against the sum of the same category across the five trajectory columns. The second is the sex p-value of 0.012, checked against the male and trajectory counts. The third is eleven odds ratios with 95% confidence intervals, printed in the Abstract and Results and tested for log-scale midpoint consistency.

The race rows of Table 1 read, verbatim from the cached JATS table: "Race, No. (%) a White 559 (48) 113 (44) 138 (45) 144 (52) 98 (46) 69 (64) <.001 Black 257 (22) 78 (30) 78 (25) 62 (22) 25 (12) 16 (15) Asian 51 (5) 10 (4) 14 (5) 14 (5) 9 (4) 4 (4)". The class 3 row reads: "Class 3 Obesity (40+) 165 (14) 36 (14) 38 (12) 45 (16) 31 (15) 17 (16)". The footnote that applies to the race row and the footnote that applies to the BMI row read: "a 29% other/declined/unknown/missing. b less than 10% missing data. c less than 5% missing data. d less than 20% missing data."

The sex row reads: "Sex, No. (%) Male 711 (61) 148 (57) 195 (63) 151 (55) 143 (67) 74 (69) 0.012". The Results describe the odds ratios as adjusted, and the methods state that "Ordinal and logistic regressions identified laboratory variables associated with the overall ordinal clinical trajectory trend". The Results text gives the 1,164 cohort size and the statement that trajectories 4 and 5 were compared in multivariable analyses, with trajectory 5 versus trajectory 4 restricted to N=320.

## Deterministic Forensic Verification

Twelve checks were counted. One check uses the contingency verifier to recompute a chi-square p-value for sex across trajectories. Eleven checks use the log-ratio CI midpoint verifier on printed odds ratios. Two Table 1 margin comparisons were also computed and are recorded below as uncounted discrepancies.

Race margins (recorded, not counted): the three printed race rows were entered as a 3x5 table of trajectory cells with the printed overall values as row totals. Computed row sums are 562 for White (printed 559) and 259 for Black (printed 257). The Asian row sums to 51, matching the printed value. The trajectory columns partition the 1,164 patients, so each overall category count should equal the sum of its trajectory cells. The Results text states Black 259 (22%), which matches the computed sum and not the printed overall cell.

BMI class 3 margin (recorded, not counted): the overweight, class 1-2 and class 3 rows were entered as a 3x5 table. The overweight row (300) and class 1-2 row (473) match their printed totals. The class 3 row sums to 167 against a printed total of 165. The Results text gives 940 patients with BMI above 25. The computed sum 300 + 473 + 167 = 940 matches that text figure, while the printed rows give 938.

Sex p-value (REPRODUCED_CLEAN): the female counts are not printed. They were derived as trajectory size minus male count, giving 110, 115, 125, 69 and 34 (total 453 = 1,164 - 711, derived). The uncorrected Pearson chi-square on the 2x5 table gives p = 0.01241 (computed), which rounds to the printed 0.012. The printed interval for 0.012 is [0.0115, 0.0125), and the computed value lies inside it.

Odds ratios (REPRODUCED_CLEAN, eleven checks): for each printed OR and CI, the geometric midpoint sqrt(lower x upper) was computed (derived), and the printed bounds were perturbed by plus or minus 0.005 to give a range for the midpoint. The printed ratio interval, also widened by 0.005, overlaps that range in all eleven cases. As one example, the platelet-count OR has a geometric midpoint range of [2.6738, 2.6878] and the printed-value interval is [2.675, 2.685). The verifier reported no asymmetry anomaly for any of the eleven.

Three further discrepancies were seen but not counted. The printed Asian overall percentage (5%) corresponds to 51/1,164 = 4.38% (derived), which would round to 4%. The chest-imaging sentence reports 800 patients (72%), while 800/1,164 = 68.7% and 800/1,096 = 73.0% (derived); the denominator behind 72% is not stated. The troponin sentence reports 95 of 445 available values and a figure of 8%; 95/445 = 21.3% and 95/1,164 = 8.2% (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the assumption that the trajectory columns are the correct per-patient assignment, the overall White count would be 562 rather than 559, the overall Black count would be 259 rather than 257, and the overall class 3 obesity count would be 167 rather than 165. These are the values that would make the printed overall column equal the sum of its trajectory cells. Under the alternative assumption that the overall column is correct, the trajectory cells for these categories would exceed the overall counts by 3, 2 and 2 patients in total. The data available in the paper do not identify which column was updated.

All counts are integers printed without rounding, so no rounding bound applies to these margin differences. The percentages printed beside the race and BMI counts were also checked: 559/1,164 = 48.0% and 257/1,164 = 22.1% (derived), both consistent with the printed integer percentages, which means the percentages do not by themselves identify the discrepant column.

For the sex p-value, the sensitivity to the derived female counts is the main limitation. If any sex value were missing from the cohort, the derived female counts and the chi-square p-value would change. The computed p of 0.01241 lies 0.00041 above the printed 0.012, inside the printed rounding interval, so the agreement is within rounding for the derived counts only.

For the odds ratios, the rounding sensitivity is stated above. Each printed CI is consistent with a log-scale symmetric interval within a plus or minus 0.005 rounding perturbation of its bounds. The paper does not state how the confidence intervals were computed, so the check tests only internal symmetry and cannot distinguish Wald from profile-likelihood intervals.

## Falsification Checks & Alternative Explanations

The two margin comparisons were first drafted as defect checks and were then removed from the counted checks on review, because benign explanations remain open. The table footnotes were checked. The footnotes do not account for the mismatches. Footnote a says 29% of the race data are other, declined, unknown or missing, and footnote c says less than 5% of the BMI data are missing. Missing values would reduce the number of patients counted in a category, but they cannot make the overall count of a category differ from the sum of that same category across the five trajectories, because the trajectories partition the cohort. Every trajectory cell is already a count of patients in that category.

Benign alternatives that remain open, and the reason the margin differences are not counted: (1) the overall column was produced from an earlier data cut, and the trajectory columns were later updated, or the reverse; (2) a category definition differs between the overall and trajectory tables, for example a recoding applied only to some columns; (3) a typesetting error in one printed cell. The Results text agrees with the trajectory sums for Black (259) and for BMI above 25 (940), which is consistent with the trajectory columns being the current values, but does not establish which column is correct. The BMI categories begin at 25.1, so patients with BMI exactly 25.0 would fall in no printed BMI row. That boundary can explain the 940 versus 938 difference in the text, but it cannot explain the class 3 row difference of 2, because the class 3 row is bounded at 40 and does not touch the 25.0 boundary.

The sex check and the odds-ratio checks are the counted checks and passed their falsification fields. For these, the methods sentence describing the trajectory comparison and regression models was quoted, and the adjusted odds ratios were not re-estimated.

## Limitations & Scope of Verdict

The verdict covers only the sex p-value and the eleven odds ratios quoted in the Abstract and Results. No individual-level data were available, so no model was refitted and no odds ratio was recomputed from raw data. The supplement recorded by precheck was not read, and the Results refer to supplementary tables (for example Table 1 Supplement); none of those were read, and no values from them are covered here. No figure image was used.

The overall verdict is REPRODUCED_CLEAN on twelve counted checks. The two Table 1 margin differences (White 559 vs 562, Black 257 vs 259, class 3 obesity 165 vs 167) are reported as observations only. A data update between table versions, the text value of 259 for Black against the table value of 257, the BMI 25.0 category boundary for the 940 versus 938 total, or a typesetting error in one cell could each account for some or all of them, and the printed values do not establish which column is correct or whether any downstream result is affected. The verdict describes the arithmetic of the printed values only. It makes no statement about the validity of the clinical analysis or the cohort design.
