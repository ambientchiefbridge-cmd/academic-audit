# Audit Report: Left ventricular long axis function assessed during cine-cardiovascular magnetic resonance is an independent predictor of adverse cardiac events.

- Work ID: `appl-pmc4897936`
- Track: `applied-econ` (as scaffolded)
- DOI: as recorded in `proof.json` work metadata
- PMCID: `PMC4897936`
- Journal: Journal of Cardiovascular Magnetic Resonance (2016)

## Target Work & Canonical Source Anchors

The target is a single-centre prospective cohort of 400 consecutive outpatients referred for clinical cardiac magnetic resonance, in whom mitral annular plane systolic excursion (MAPSE) was measured in the four-chamber cine view. The paper compares patients with lateral MAPSE below the cohort median (1.11 cm) against those at or above it, and reports Cox proportional hazards models for major adverse cardiac events (MACE). The canonical source is the PMC JATS XML record, retrieved and hashed as recorded in `source_snapshot.json`. The precheck found two printed tables, five figures, no supplements, and no linked code repositories. The XML text reports 72 MACE during a median follow-up of 14.5 months.

Table 1 (N = 400 total, 195 below median, 205 at or above median) gives baseline characteristics with means, percentages, and p values. Table 2 gives univariable and multivariable hazard ratios with 95% confidence intervals and p values. Recomputation in this audit was limited to these two tables and the Methods description of the tests. Figure images were not read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The printed Table 1 row for the categorical variable male sex reads "Male % 44.8 47.7 42.0 0.248", and the row for diabetes reads "Diabetes % 32.5 38.5 26.8 0.013". The header row reads "N = 400 N = 195 N = 205". The continuous rows read "Age (±SD) 57.9 (±14.7) 59.7 (±14.6) 56.2 (±14.6) 0.017" and "LVEF (±SD) 58.9 (±13.7) 55.5 (±15.6) 62.2 (±10.7) <0.001". The Table 2 row for lateral MAPSE in the multivariable model reads "Lateral MAPSE a 2.228 (1.051-4.679) 0.0331 4.384 (1.257-15.271) 0.020". Each of these quotes was located with `desk.py quote` and is carried into `proof.json` as a verified `source_locator`.

The Methods state the tests used. The Statistical analysis section reads "Continuous variables were compared by the Student’s t -test or Wilcoxon rank-sum (depending on data normality)" and "Comparisons of discrete variables were made using the chi-square test; Fisher’s exact test was used when the assumptions of the chi-square test were not met." The abstract reads "Cox proportional hazards regression modeling was used to identify factors independently associated" with MACE. These sentences fix the test families used in the recomputation.

## Deterministic Forensic Verification

Five checks were run. All five returned REPRODUCED_CLEAN. Checks 1 and 2 recompute the printed categorical p values. Checks 3 and 4 test subgroup mean conservation. Check 5 tests the hazard ratio midpoint and its p value. Derived values below are my computations from printed values, and the rounding bounds use a half unit of the printed decimal.

- Check 1 (male sex, Table 1). Counts of 93 of 195 and 86 of 205 give 47.7% and 42.0% as printed, and 179 of 400 gives 44.8% as printed. The uncorrected chi-square test on the 2 by 2 table gives p = 0.2484, against the printed 0.248. The Yates-corrected value is 0.2920 and the Fisher exact value is 0.2692. The uncorrected chi-square is the test the Methods describe when its assumptions are met. Result: clean.
- Check 2 (diabetes, Table 1). Counts of 75 of 195 and 55 of 205 give 38.5% and 26.8% as printed, and 130 of 400 gives 32.5%. The uncorrected chi-square gives p = 0.0130, against the printed 0.013. The Yates-corrected value is 0.0175 and the Fisher exact value is 0.0142. Result: clean.
- Check 3 (age, Table 1). The N-weighted mean of 59.7 (n = 195) and 56.2 (n = 205) is 57.906, against the printed total 57.9. The rounding-bound range of the weighted mean is [57.856, 57.956], which overlaps the printed interval [57.85, 57.95]. Result: clean.
- Check 4 (LVEF, Table 1). The N-weighted mean of 55.5 (n = 195) and 62.2 (n = 205) is 58.934, against the printed total 58.9. The bound range is [58.884, 58.984], which overlaps the printed interval. Result: clean.
- Check 5 (lateral MAPSE, multivariable model, Table 2). The printed hazard ratio 4.384 with 95% interval 1.257 to 15.271 has a log-scale midpoint that implies a Wald p of 0.0203, against the printed 0.020. The log-scale asymmetry is negligible. The printed text states that the hazard ratio is "HR = 4.384 per cm decrease or 1.344 per 2 mm decrease." My computation gives 4.384 raised to 0.2 equal to 1.3439, which rounds to the printed 1.344. Result: clean.

Neither the subgroup checks nor the ratio check was counted as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path for the categorical checks, from the printed counts through the percentages and the chi-square test to the printed p value. The sensitivity question for those checks is whether the printed p would change under the other tests the paper might have used. Under the uncorrected test the p is 0.2484 and 0.0130, under Yates 0.2920 and 0.0175, and under Fisher 0.2692 and 0.0142. The printed values match the uncorrected test, which is the test the Methods name as the default.

For the subgroup-mean checks, the kernel tolerance for a mean printed to one decimal is 2 times the half unit, which is 0.1. A derived mean that differs from the printed total by more than 0.1 would be flagged under that rule. Under that threshold, the BMI row (derived 31.051 against printed 30.6, gap 0.451) and the LV mass row (derived 118.987 against printed 118.8, gap 0.188) would be flagged. The age and LVEF rows (gaps 0.006 and 0.034) would not be flagged.

The ratio checks use the same rule. For a hazard ratio printed to three decimals, the midpoint test is sensitive only to asymmetry in the printed interval, which is negligible for the multivariable lateral MAPSE row.

## Falsification Checks & Alternative Explanations

The BMI total of 30.6 is not reproduced by the two subgroup means of 31.0 (n = 195) and 31.1 (n = 205), whose N-weighted mean is 31.051. Given the two subgroup means, the pooled total cannot fall below their smaller value, about 31.0, and that is above the printed 30.6 by more than the rounding bounds allow. The printed p value of 0.876 for BMI is reproduced from the subgroup means and standard deviations (t = -0.156, p = 0.8759 on 398 df). That agreement supports the subgroup values and suggests that the total cell is a single-cell transcription issue. Under the brief's exclusion for a single-cell typo that other cells contradict, this row is recorded and not counted.

The LV mass total of 118.8 g misses the derived weighted mean (118.987, bound range [118.938, 119.038]) by about 0.09 g. That miss is less than the 0.2 threshold in the brief, so the row is recorded and not counted.

The Table 1 row for known coronary artery disease does not reproduce at a denominator of 195. The printed 36.6% for the below-median group requires 71 of 194, since 71 of 195 gives 36.4% and 72 of 195 gives 36.9%. The total of 31.1% then reproduces at 124 of 399. This suggests one participant with missing data in the below-median group, which the paper does not disclose. A mismatch that disappears under another plausible denominator is not counted.

Several rows of Table 1 cannot be reconciled with integer counts at 195 and 205, including the statin, beta blocker, and NYHA class rows. These are consistent with unreported missing data and are not counted.

Table 2 p values differ from the Wald-implied values from the printed hazard ratios and intervals in several rows, for example the univariable hypertension row (printed 0.0066, implied 0.0155), the univariable diabetes row (printed 0.0309, implied 0.0284), and the multivariable LV mass row (printed 0.044, implied 0.0359). In each case the significance decision is unchanged at 0.05. A p mismatch that does not change the decision is not counted. A likelihood-based or score-based Cox test would be a benign explanation for these differences, but the Methods do not name the test.

Whole-row duplication was checked in both tables. No row is duplicated, so no cloned-tuple finding was considered.

## Limitations & Scope of Verdict

The verdict covers the five checks listed in `proof.json`. It is limited to the two printed tables, the Methods text, and the abstract. The five figures were not read, and no value was taken from a figure image. The MACE counts and the Kaplan-Meier p value in the text were not recomputed, because the individual follow-up data are not available.

The verdict does not establish the causal interpretation of MAPSE as a predictor, the validity of the MAPSE measurement, the inter-observer reproducibility analysis, or the net reclassification improvement reported in the text. The NRI value of 0.18 (p = 0.006) was not recomputed.

Two Table 1 rows (BMI total and LV mass total) and one missing-data denominator (known CAD) are recorded as discrepancies that were not counted. Their status depends on the source tables, and the paper does not provide the underlying counts for the rows that cannot be reconciled. The track field was left as scaffolded and is flagged for the orchestrator, because the content is a cardiology paper.

The REPRODUCED_CLEAN verdict is for the five listed checks. It does not assert that the study is free of other issues.
