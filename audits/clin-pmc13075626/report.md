# Audit Report: Early meal timing improves nocturnal glucose in pregnancies complicated by gestational diabetes.

- Work ID: `clin-pmc13075626`
- Track: `clinical-trials`
- DOI: `10.1007/s00125-026-06701-w`
- PMCID: `PMC13075626`
- Journal: Diabetologia

## Target Work & Canonical Source Anchors

The target is a 2026 Diabetologia report comparing early and late meal timing in pregnancies complicated by gestational diabetes. The column headers of Table 1 and Table 2 print the group sizes used in this audit: 71 combined, 36 in the early-eating group, and 35 in the late-eating group. These group sizes are printed values.

The canonical sources are the PMC JATS full-text XML and the ClinicalTrials.gov record NCT04605497, both listed in the anchor block above with their SHA-256 digests. The full text contains two data tables and three figures. The figures were not read as data in this audit. The supplement that the precheck located was not retrieved, so no value from it is used.

## Audited Claims & Verbatim Quotes

Four printed table rows were selected for recomputation. Each row was extracted with the quote tool and its source locator is recorded in the proof bundle.

1. Table 1, first-degree family history of diabetes: 31 (43.7) in the combined sample, 21 (58.3) in the early-eating group, 10 (28.6) in the late-eating group, and p = 0.022 printed with an asterisk. The results text states the same comparison with p = 0.022.
2. Table 1, age in years: 32.8 ± 5.2 combined, 33.9 ± 4.1 early, 31.7 ± 5.9 late, with p = 0.079 printed.
3. Table 1, primary study real-time group assignment: 48 (67.6) combined, 26 (72.2) early, 22 (62.9) late, with p = 0.556 printed.
4. Table 2, mean 24-hour glucose in mmol/l: 5.73 ± 0.5 combined, 5.64 ± 0.5 early, 5.83 ± 0.6 late, with p = 0.127 printed.

The table footnotes state that continuous variables are summarized as mean and SD with p values from Welch's t test, and that dichotomous variables use Pearson's chi-square test or Fisher's exact test when any cell count is below 5. The text does not name a continuity correction for the chi-square test. For that reason the contingency checks accept any of three variants as a match: the uncorrected chi-square, the Yates-corrected chi-square, and the two-sided Fisher exact test. This is the same acceptance rule the contingency verifier applies.

## Deterministic Forensic Verification

Four checks were run. Every count and mean in these checks is printed in the paper. Every test statistic, p value, and pooled SD range was derived by the audit from those printed values.

The family-history 2 by 2 table (21 of 36 and 10 of 35) gives a derived p of 0.0221 under Yates correction, 0.0115 under the uncorrected chi-square, and 0.0167 under Fisher's exact test. The printed 0.022 matches the Yates variant to three decimals. This check is recorded as reproduced within rounding.

The real-time assignment 2 by 2 table (26 of 36 and 22 of 35) gives a derived p of 0.5556 under Yates correction, 0.3992 uncorrected, and 0.4537 under Fisher's exact test. The printed 0.556 matches the Yates variant. This check is recorded as reproduced within rounding.

For the age row, the two group means weighted by the printed group sizes give a combined mean of 32.815. The printed combined mean is 32.8, and the difference is within the 0.05 rounding half-unit. The pooled SD implied by the within-group and between-group sums of squares lies between 5.093 and 5.210 over the rounding bounds of the printed means and SDs. The printed combined SD of 5.2 falls inside that range.

For the 24-hour glucose row, the weighted mean of the group means is 5.734, against a printed combined mean of 5.73. The implied pooled SD range is 0.506 to 0.606. The printed combined SD of 0.5 carries a rounding interval of 0.45 to 0.55, and the two intervals overlap over 0.506 to 0.55.

Three Welch p-value comparisons were derived but are not counted as checks in the proof bundle, because the proof uses the fixed group sizes 36 and 35 from the column headers and those sizes are not confirmed for every row. For age, the derived Welch p at the printed means is 0.0737. Over the rounding bounds of the printed means and SDs the derived p lies between 0.0595 and 0.0905, which contains the printed 0.079. For body mass index, the bound is 0.1217 to 0.1499, which contains the printed 0.140. For gestational age at diagnosis, the bound is 0.1346 to 0.1742, which contains the printed 0.147.

The precheck flagged seven GRIM and GRIMMER leads on the OGTT rows of Table 1. GRIM tests whether a mean is arithmetically possible for integer-valued data. Glucose in mmol/l is a continuous measurement, so the GRIM test does not apply to these rows. They are recorded below as not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the audit sequence: the canonical sources, the recomputed checks, and the comparison of each derived value with the printed value. It is a schematic of the procedure and contains no data.

For the family-history row, the choice of test variant changes the derived p from 0.0115 to 0.0221 to 0.0167, but the printed p of 0.022 is only reproduced by the Yates variant. The significance decision at alpha 0.05 is the same under all three variants, so the choice does not alter the conclusion drawn from the row. For the real-time assignment row, the derived p is 0.3992, 0.5556, or 0.4537 depending on the variant. All three are above 0.05, and the printed 0.556 matches the Yates variant.

The pooled mean and SD checks do not depend on a choice of variant. Their results are the same under the rounding bounds described above. Each pooled-summary check was evaluated over the half-unit rounding bounds of its printed means and SDs, as described above.

## Falsification Checks & Alternative Explanations

Each check carries the methods sentence that defines its test. For the two chi-square checks the methods sentence is the table footnote on Pearson's chi-square and Fisher's exact test. For the two pooled-summary checks the methods sentence is the description of Welch's two-sample t tests for continuous variables.

Several discrepancies were observed and are recorded here without being counted as findings. First, the Table 2 mean first-to-last meal interval is printed as 9 h 55 min for the early group, 8 h 18 min for the late group, and 9 h 07 min combined. The differences between the printed mean last-meal and first-meal clock times are 592 minutes (9 h 52 min) early, 469 minutes (7 h 49 min) late, and 532 minutes (8 h 52 min) combined. The printed interval differs from these by 3, 29, and 15 minutes. The paper does not state whether the interval is averaged over days, over participants, or over a day set that differs from the set used for the first and last meal times. A different day set or averaging unit would account for the difference, so the row is recorded as unresolved rather than as a defect.

Second, the Table 2 total glucose data points for the combined sample is printed as 15,027. The combined value derived from the group means and their rounding bounds lies between 15,027.15 and 15,028.15, and the unrounded point estimate is 15,027.65. The printed value is 0.15 below the lower bound. This is a count, not a rounded statistic, and the gap is below the 0.2 threshold for a rounding discrepancy, so it is not counted.

Third, the precheck GRIM leads are not counted, for the reason given above.

Fourth, the Table 2 Welch p-values could not be bounded because the per-row group sizes are not printed.

Fifth, the registration-timing lead from the precheck was read from the registry record only. The first submission date of 2020-10-22 precedes the study start date of 2021-02-11 by 112 days, so the registration was not retrospective on those dates. A full registry comparison was not run, since the checks in this bundle concern printed table values.

## Limitations & Scope of Verdict

The verdict covers four printed table rows and the arithmetic that links them to the printed group sizes. It does not evaluate the trial design, the randomization, the choice of outcomes, or the mixed-model results described in the methods section, which report t values and degrees of freedom that were not extracted for this audit.

Table 2 Welch p-values were not recomputed as checks, because the per-row sample sizes for continuous CGM variables are not printed and the table footnotes disclose missing data only for the HbA1c, OGTT, and weight-gain rows. Table 1 categorical rows for insurance status and self-identified race and ethnicity were not recomputed as multi-category tests. The first-meal and last-meal p values in Table 2 were not recomputed because only ranges, not SDs, are printed for those rows.

The figures were not read as data, and no value was taken from a figure image. The supplement was not retrieved. The verdict is limited to the four checks listed in the proof bundle and states no conclusion about the trial itself.
