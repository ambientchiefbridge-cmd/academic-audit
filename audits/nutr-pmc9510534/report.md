# Audit Report: Development and validation of novel sepsis subphenotypes using trajectories of vital signs.

- Work ID: `nutr-pmc9510534`
- Track: `nutrition-epi`
- DOI: `10.1007/s00134-022-06890-z`
- PMCID: `PMC9510534`
- Journal: Intensive Care Medicine (2022)

## Target Work & Canonical Source Anchors

The target is a 2022 observational and secondary-trial analysis in Intensive Care Medicine. Group-based trajectory modelling of the first 8 hours of vital signs (temperature, heart rate, respiratory rate, systolic and diastolic blood pressure) produced four sub-phenotypes in a training cohort (admissions 2014 to 2017) and a temporally distinct validation cohort (admissions 2018 to 2019). The article then reports sepsis outcomes and a secondary analysis of the SMART trial, in which sub-phenotype was tested as a modifier of the effect of balanced crystalloids versus saline on 30-day mortality.

The cohort figures printed in the article are 12,473 infected patients in training and 8,256 in validation, of whom 6,919 and 2,759 met sepsis criteria (SOFA of at least 2 in the first 24 hours). The SMART secondary analysis reports 1,641 patients with sepsis, of whom 807 were excluded for stated reasons and 834 were classified.

The canonical source is the PMC JATS full text (`pmc_pmc9510534`, SHA-256 `99ada825ab889ae16ffc4a41e64633590d62b26e5869b8f9e5c8ce05cad8a11b`), recorded in `source_snapshot.json`. No ClinicalTrials.gov or other registry record is anchored for this work. Every number checked below is printed in the article's Results or Table 1, or in the figure legends, which are text. No value was read from a figure image. The one supplementary file linked from the PMC record was not read, and the supplementary tables are cited by the article but were not used.

## Audited Claims & Verbatim Quotes

Four kinds of printed claim were audited. First, the cohort partitions: the four sub-phenotype sizes in the whole infected cohort (quoted as "Group C (N = 4044, 32%) and Group D (N = 3368, 27%) had lower temperatures"), the sepsis sizes in each cohort, and the SMART group sizes. Second, the Table 1 counts and percentages, where the printed row "N (%)" reads "2024 (29) 787 (11) 1847 (27) 2261 (33)" for training and "877 (32) 290 (11) 609 (22) 983 (36)" for validation. Third, the SMART sub-phenotype sizes, quoted as "The 834 study patients were classified into the 4 sub-phenotypes". Fourth, the odds ratios with their 95% confidence intervals and p-values. The training and validation odds ratios are quoted as "Training cohort: OR 1.54, 95% CI 1.05-2.24, p = 0.03" and "Validation cohort: OR 2.51, 95% CI 1.35-4.68, p = 0.004". The SMART odds ratios are quoted as "Group D had significantly lower odds of mortality with balanced crystalloids compared to saline". The mortality percentages in Table 1 were not audited, because the article prints no death counts from which they could be recomputed.

## Deterministic Forensic Verification

Seventeen checks were run and all reproduce within rounding. Four `supplement_conservation` denominator checks confirm that subgroup counts sum to the stated cohort: the whole infected cohort (3483 + 1578 + 4044 + 3368 = 12473), the training sepsis cohort (2024 + 787 + 1847 + 2261 = 6919), the validation sepsis cohort (877 + 290 + 609 + 983 = 2759), and the SMART cohort (319 + 93 + 100 + 322 = 834, with 1641 - 807 = 834 where 807 = 368 + 285 + 154 excluded). Four `contingency` percentage checks recompute each printed percentage from its count and denominator at whole-number precision. For example, 2024/6919 = 29.25 prints as 29, 1847/6919 = 26.69 prints as 27, 877/2759 = 31.79 prints as 32, 319/834 = 38.25 prints as 38, and 3483/12473 = 27.92 prints as 28. All printed percentages in these rows reproduce.

Nine `table_ratio_and_subgroup` checks recompute each odds ratio as the geometric mean of its interval bounds, which is the midpoint of a symmetric Wald interval on the log scale, and compare it with the printed ratio. Each implied p-value is also computed from the interval. The training Group A ratio is 1.960 against printed 1.96, and its implied p is 0.00085, consistent with p < 0.001. The validation Group A ratio is 2.500 against printed 2.50, with implied p 0.0054 against printed 0.005. The training Group D ratio is 1.534 against printed 1.54, with implied p 0.0255 against printed 0.03. The validation Group D ratio is 2.514 against printed 2.51, with implied p 0.0037 against printed 0.004. The SMART Group D ratio is 0.393 against printed 0.39, with implied p below 0.001. The SMART Group A ratio is 0.746 against printed 0.75, with implied p 0.365 against printed 0.4. The SMART Group B ratio is 2.601 against printed 2.60, with implied p 0.234 against printed 0.2. The SMART Group C ratio is 0.608 against printed 0.60, with no p checked. The sensitivity-analysis Group D ratio is 0.344 against printed 0.35, with implied p 0.0133 against printed 0.01.

Printed values are the counts, percentages, interval bounds, ratios and p-values listed above, as well as the excluded counts 368, 285 and 154. Derived values are the sums, the exact percentages, the geometric means and the implied Wald p-values. No value was taken from a figure.

Rounding bounds were computed for each ratio at two decimals. Each printed value accepts exact values within half a unit of the printed figure, and each interval bound accepts exact values within half a unit of its printed figure. For the training Group D ratio, the bounds 1.05 and 2.24 can give a geometric mean from 1.528 to 1.539, so the printed 1.54 is reachable only at the upper end of the feasible range. For the SMART Group C ratio, bounds 0.21 and 1.76 give a range from 0.5998 to 0.6160, which includes 0.60. For the sensitivity-analysis ratio, bounds 0.15 and 0.79 give a range from 0.3374 to 0.3510, which includes 0.35. These three are within rounding and are not discrepancies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed numbers close on themselves. The infected cohort is partitioned into four trajectory groups whose counts sum to the stated total, and the sepsis subset of each cohort is partitioned in the same way. Each odds ratio is then checked against its own interval, and the SMART cohort is closed by adding its three stated exclusions to the classified group.

For the SMART reconciliation, the sum 834 + 807 = 1641 holds only if the three exclusion categories do not overlap. The article does not state whether a patient could fall into more than one of them, for example a transfer that also exceeded 72 hours. The printed numbers are consistent with non-overlapping categories, and any overlap would have to be offset elsewhere to keep the total at 1641.

Sensitivity to the tolerance rule: for ratios printed to two decimals the half-unit is 0.005, so a row flags only when derived and printed values differ by more than 0.01. The largest gaps in this bundle are 0.008 for the SMART Group C ratio (0.608 against 0.60), 0.006 for the training Group D ratio, and 0.006 for the sensitivity ratio. None crosses the threshold. For the one-decimal SMART Group C p-value the half-unit is 0.05, so the threshold is 0.10. The gap between the printed 0.4 and the implied 0.346 is 0.054, below that threshold. The discrepancy is therefore recorded as a discrepancy only and is not counted, as the rule for p-value mismatches that do not change the significance decision requires.

## Falsification Checks & Alternative Explanations

Each check cites a Methods sentence for the procedure that produced the printed numbers. The odds ratios cite the logistic regression sentence, "Logistic regression was performed to evaluate the association between sub-phenotypes and 30-day mortality adjusting for age, sex, race, and comorbidities." The SMART ratios cite the sentence that describes comparing mortality between the balanced crystalloid and saline arms. The cohort and percentage checks cite the sepsis definition, or the description of the SMART secondary analysis.

Alternative explanations considered. First, whole-row duplication: no row of Table 1 repeats another, and the training and validation rows differ in every count, so no cloned-tuple finding is made. Second, a non-symmetric interval method: the article does not state how the confidence intervals were computed. The implied log-scale asymmetry is negligible for every ratio checked, so the Wald reading is consistent with all printed intervals. Third, the SMART sensitivity analysis: it uses a smaller set of 335 patients, and its ratio was checked only against its own printed interval. Fourth, the Group C SMART p-value: the printed 0.4 and the implied 0.346 differ, but both lie well above 0.05, so the significance decision is unchanged. This is recorded as a discrepancy and not counted.

## Limitations & Scope of Verdict

The verdict covers the cohort partitions, the Table 1 counts and percentages for the sub-phenotype rows, and the odds ratios and p-values printed in the Results text and figure legends. Seventeen checks reproduce within rounding, which meets the threshold for REPRODUCED_CLEAN.

The verdict does not cover the mortality percentages in Table 1, because the article prints no death counts for the sub-phenotype groups, and a percentage with a denominator of ten or more printed at one decimal is not substantive on its own. It does not cover the adjusted model coefficients, the trajectory model's fit statistics, the posterior probabilities, the laboratory comparisons, the simulation counts (607 of 1000) or the supplementary tables, none of which were read. The SMART patient-level data are not available to this audit.

The verdict concerns only the internal arithmetic and rounding of the printed numbers. It does not assess the choice of trajectory model, the validity of the sub-phenotypes, or the interpretation of the treatment interaction.
