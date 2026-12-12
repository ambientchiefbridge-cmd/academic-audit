# Audit Report: Dietary polyphenols and risk of breast cancer in a predominantly low-income population: a prospective analysis in the Southern Community Cohort Study (SCCS).

- Work ID: `nutr-pmc12226747`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajcnut.2025.03.017`
- PMCID: `PMC12226747`
- Journal: The American journal of clinical nutrition (2025), epidemiology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC12226747, cached locally with its full text, four tables, two figures, and one supplement reference. The study is a prospective analysis of 42,260 female participants in the Southern Community Cohort Study, with 1141 incident breast cancer cases over a median follow-up of 11.2 years. The exposure is energy-adjusted dietary polyphenol intake, grouped into quintiles. Hazard ratios and 95% confidence intervals come from Cox proportional hazards models.

The printed tables are Table 1 (baseline characteristics by total polyphenol quintile, with n = 8452 per quintile), Table 2 (hazard ratios for total polyphenols and each subclass, with case counts), Table 3 (stratified analyses by receptor status, menopausal status, race, and BMI), and Table 4 (phenolic acid and tyrosol interaction analyses). No clinicaltrials.gov or other registry record is linked to this work, and no linked code repository was found.

## Audited Claims & Verbatim Quotes

The Results state that "A total of 1141 incident BC cases were identified over a median follow-up of 11.2 y." The Results also give the overall mean age as "The mean (SD) age at baseline was 52.2 (8.8) y." Table 1 gives the race distribution by quintile, with a Non-Hispanic Black count of 6953 (82.3%) in quintile 1. Table 2 gives the total polyphenol hazard ratio for quintile 5 as 0.86 (0.69, 1.07), and the tyrosol hazard ratio for quintile 5 as "1.24 (1.00, 1.54)" with P-trend 0.01. The Results text repeats the tyrosol estimate as "HR 1.24; 95% CI: 1.00, 1.54; P-trend = 0.01".

The Methods state that baseline characteristics "were compared across the quintiles of total polyphenols using Chi-square and analysis of variance tests", and that hazard ratios were estimated with Cox proportional hazards models.

## Deterministic Forensic Verification

Four checks were run and all four reproduce. The first check (contingency) tests the Table 1 race-by-quintile counts. Each quintile column sums to 8452, which matches the printed quintile size. Five printed percentages were checked against their counts with a denominator of 8452 at one decimal: 82.3, 65.8, 27.1, 15.1, and 6.5. All five agree (derived). Summed over all rows and quintiles, the counts total 42,260 (derived), which matches the cohort size in the Results. Race totals derived from the table are 28082 (NHB), 12304 (NHW), 1715 (other), and 159 (unknown), summing to 42260. The Results text gives 28,082 NHB participants, which matches the derived NHB total.

The second check (contingency) tests the 16 exposure rows of Table 2. The five case counts in each row sum to 1141 for every row (derived), which matches the 1141 cases in the Results. No row deviates from the stated total.

The third check (subgroup weighted-mean conservation) tests the age summary in Table 1. The five quintile means (49.9, 50.9, 52.6, 54.0, 53.9) and SDs (7.9, 8.3, 8.9, 9.2, 9.0), each with n = 8452, give an implied overall weighted mean of 52.26 (derived). That value lies within the rounding tolerance of the printed 52.2 at one decimal. The pooled SD implied by the within and between components lies between 8.7669 and 8.8822 (derived), which contains the printed 8.8.

The fourth check (log-scale CI midpoint) tests the tyrosol hazard ratio for quintile 5. On the log scale, the interval midpoint of 1.00 and 1.54 is 0.2159, while log(1.24) is 0.2151 (derived). The difference of 0.0008 is within the rounding tolerance of two-decimal printing.

In addition, the log-scale midpoint check was run on all 400 printed hazard ratio and confidence interval cells in Tables 2 to 4 (derived). No cell was flagged as arithmetically impossible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The rounding tolerances used by the checks are as follows. Case totals are integers, so no rounding applies to the row sums. Percentages are printed at one decimal, so the tolerance on each is plus or minus 0.05 percentage points. The age means are printed at one decimal, so the weighted mean tolerance is plus or minus 0.05 years, and the tyrosol hazard ratio and interval are printed at two decimals, so each is subject to plus or minus 0.005 on the ratio scale.

For the age check, a printed overall mean of 52.2 corresponds to an exact mean in [52.15, 52.25). The implied weighted mean from the printed quintile means is 52.26 (derived), which lies just outside that interval. Because each quintile mean carries up to plus or minus 0.05 of rounding, the exact quintile means could place the overall mean anywhere in [52.21, 52.31] (derived), and the intersection with [52.15, 52.25) is non-empty. The printed 52.2 is therefore consistent with the table only under rounding, and this dependence is stated as such. The pooled SD range of 8.7669 to 8.8822 (derived) is wide enough to contain the printed 8.8 without sensitivity to rounding.

No alternative count, percentage, or mean is needed to match the printed figures in the four checks. The checks confirm arithmetic consistency of the printed summary values. They do not confirm the underlying person-level data or the regression estimates.

## Falsification Checks & Alternative Explanations

The four checks are arithmetic consistency tests on printed values. Each would fail if the printed numbers were internally inconsistent in the way the falsification test looked for, and none did. The checks would not detect a systematic error that is consistent across all printed numbers, such as a mis-specified covariate set or a shared denominator error.

The Results text states the sample flow as "we excluded 6686 with invalid information on demographic data or dietary intakes, 6223 with baseline cancer diagnoses, and 29,339 males, leaving 42,260 female individuals". The starting population is given only as "roughly 85,000 adults". Subtracting all three listed exclusions (6686, 6223, and 29,339) from 85,000 gives 42,752 (derived), which differs from the reported 42,260 by 492 (derived). The starting figure is given only as roughly 85,000, and the exclusion categories may overlap, so this difference is reported and not counted as a discrepancy.

The Table 2 P-trend values could not be recomputed, because the model uses per-quintile person-time and the medians of the quintiles, which are not printed. The Results text states the total polyphenol P-trend as "< 0.05", whereas Table 2 prints 0.05. Under rounding, a printed 0.05 can correspond to a value below 0.05, so the two are not in conflict, but the wording is noted.

Alternative explanations for the age and race summary values include different denominators for percentages in Table 1 and the use of unweighted quintile means. The printed percentages agree with a denominator of 8452, which argues against a different denominator for the reported columns.

## Limitations & Scope of Verdict

This audit covers the printed content of the four tables and the printed statistics in the Results and Methods text. It does not cover the figures, the supplementary table, the person-level cohort data, the Cox model estimates, the proportional hazards assumptions, or the restricted cubic spline curves in the figures. Figure values were not read off images, and no value in this report was taken from a figure.

The verdict REPRODUCED_CLEAN rests on four checks: two contingency checks and two summary-statistic checks. These confirm that the printed counts, percentages, and summary values are arithmetically consistent. The verdict does not confirm the hazard ratios, the P-trend values, or the stratified estimates, because these depend on person-level data that is not in the cached material.

The flow-diagram discrepancy and the P-trend wording are reported but not counted in the verdict. All numbers in this report are either printed in the source, derived by computation from printed values, or identified as not counted.
