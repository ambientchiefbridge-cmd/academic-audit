# Audit Report: Comparison of plasma p-tau217/Aβ42, p-tau217, and Aβ42/Aβ40 biomarkers by race to detect Alzheimer's disease.

- Work ID: `appl-pmc12344574`
- Track: `applied-econ` (as scaffolded; the paper is a clinical biomarker study)
- DOI: `10.1002/alz.70469`
- PMCID: `PMC12344574`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

The target is a 2025 article that compares three plasma biomarkers (p-tau217/Aβ42, p-tau217, and Aβ42/Aβ40) for amyloid PET status, and asks whether classification accuracy differs by self-reported race. The training set is from the University of Pennsylvania (UPenn; n = 289, of whom 209 are White and 80 Black). Propensity-matched subsets are described in the text and in Table 1B (80 per group). The external test set is the Alzheimer's Disease Neuroimaging Initiative (ADNI; n = 846, of whom 741 are White and 105 Black). The canonical source is the PMC JATS XML full text, recorded in the snapshot as source `pmc_pmc12344574`. The cached XML was the only source read.

The audit used the printed counts and percentages in Table 1 (UPenn training and matched samples), Table 2 (ROC sensitivity, specificity, and accuracy at the two thresholds), and Table 3 (ADNI characteristics), together with the printed statistics in the Results text about ADNI error analysis. Table 4 was not used as a check, because its classification counts include an intermediate category that cannot be reconstructed from the printed values. The precheck lists two supplementary files and four figure images. The supplementary files were not parsed, the figures were not read for values, and no figure value appears in this report. The precheck also reports a Crossref update record (a correction, DOI 10.1002/alz.70913) that was not examined.

Every number in this report is either printed in the XML tables or text, or derived from those printed values by the arithmetic stated in each check.

## Audited Claims & Verbatim Quotes

Eleven claims were checked. Nine are p-values. Each is a printed p for a comparison of two groups on a 2x2 (or 2x3) count, taken from Table 1 (UPenn training and matched samples), Table 3 (ADNI), or the Results text. Table 1 reads, for example, "PET status = amyloid+ (%) 99 (47.4%) 21 (26.2%) 0.002", and Table 3 reads "Pet Status = amyloid+ (%) 347 (46.8%) 36 (34.3%) 0.021". The Results text reads "false negatives ( n = 27) were more likely to be cognitively normal ( n = 24 [89%]; OR = 7.79, 95% CI = 2.33-40.81, p = 5.1e-05)".

Two claims are accuracy values in Table 2 for the UPenn training set (n = 289) at the two thresholds for p-tau217/Aβ42. The table reads "≥0.95 sens 0.0055 0.95 0.87 0.90" and "≥0.95 spec 0.0086 0.84 0.95 0.91".

Derived class sizes were used for the accuracy checks. The 120 amyloid-positive UPenn participants are the sum of the printed 99 (White) and 21 (Black) in Table 1. The remaining 169 are the training size minus 120.

## Deterministic Forensic Verification

All eleven checks returned REPRODUCED_CLEAN. Nine used the contingency kernel, which recomputes the uncorrected chi-square, Yates-corrected chi-square, and two-sided Fisher exact p-values from the printed cells, and tests whether any variant matches the printed p at its printed precision. Two used the classification-metric identity, accuracy equals prevalence times sensitivity plus (1 minus prevalence) times specificity, with the tolerance set by the kernel.

Results by check. Table 1 UPenn training: PET status, printed p 0.002; Yates 0.00177 matches, uncorrected 0.00111 and Fisher 0.00130 do not. Sex, printed p below 0.001, all variants below it. History of diabetes, printed p below 0.001, all variants below it. Cognitive status across three categories, printed p below 0.001, uncorrected 0.000083. Table 1 matched sample, history of diabetes, printed p 0.041; Yates 0.04100 matches, Fisher 0.04015 and uncorrected 0.02579 do not. Table 3 ADNI: PET status, printed p 0.021, Yates 0.02079 matches, Fisher 0.01611 and uncorrected 0.01567 do not; MCI, printed p 0.012, Yates 0.01169 matches, Fisher 0.00884 and uncorrected 0.00864 do not.

Results text, ADNI error analysis, false negatives against correctly classified participants. Normal cognition: derived cells 24 and 3 against 327 and 319, Fisher p 0.0000514 (printed 5.1e-05 matches). Female: derived cells 21 and 6 against 330 and 316, Fisher p 0.00934 (printed 0.0093 matches).

Table 2 accuracy, UPenn training, p-tau217/Aβ42. At the 0.95-sensitivity threshold (sensitivity 0.95, specificity 0.87, printed accuracy 0.90), the identity gives 0.9032. At the 0.95-specificity threshold (sensitivity 0.84, specificity 0.95, printed accuracy 0.91), the identity gives 0.9043. Both are consistent with the printed values once the rounding of the printed inputs is carried through.

Discrepancies seen but not counted as findings:

1. The printed upper 95% limit of the normal-cognition odds ratio is 40.81. My exact conditional interval, computed from the same derived cells, has an upper limit of 40.79. The lower limit (2.33), the odds ratio (7.79, conditional maximum-likelihood 7.786), and the p-value all agree with the printed values. The 0.02 difference on a value near 41 is not counted. I did not determine the source of this difference, and it does not affect the verdict.

2. The printed percentage 11.2 for 9 of 80 in Table 1 (sex, Black participants) is 11.25 exactly, which sits on a rounding midpoint. Under round-half-up it would print as 11.3. This is a convention question and is not counted.

3. The Table 1 caption names Kruskal-Wallis tests for continuous variables, while the Statistical analyses section names Mann-Whitney-Wilcoxon tests. No continuous-variable p-value was recomputed, because the patient-level data are not printed.

4. Table 1B lists two different variables, history of heart attack and history of stroke, that share the printed tuple "1 (1.2%) 1 (1.2%) 1.000". The rows have different labels and the other printed cells differ, so this is not a whole-row copy error. Counts of one are common in a group of 80, so a repeated tuple of this kind is not unusual, and it is not counted.

5. The Results text reports p = 0.33 for total errors by race in ADNI and an odds ratio of 1.86 (p = 0.089) for p-tau217 errors by race. The error counts by race are not printed, only accuracies rounded to two decimals, so these p-values could not be recomputed and are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two paths the checks follow. Printed cells go through the test variants to a recomputed p, which is compared with the printed p at its printed precision. Printed sensitivity, specificity, and class sizes go through the accuracy identity, which is compared with the printed accuracy.

Sensitivity of the p-value decisions was computed. Across the nine p-values, the decision at the 0.05 level is the same under every test variant I computed. The closest case is the matched-sample diabetes comparison, where the printed p of 0.041 is reproduced only by the Yates-corrected chi-square. The uncorrected value (0.026) and the Fisher value (0.040) would also fall below 0.05, so the decision does not change across variants, although the printed value does.

For the accuracy checks, the counterfactual is the positive fraction that would reproduce each printed accuracy with the printed sensitivity and specificity held fixed. Accuracy equals specificity plus the positive fraction times the difference between sensitivity and specificity. For the 0.95-sensitivity threshold, the printed 0.90 corresponds to a positive fraction between 0.3125 and 0.4375, and the training fraction of 0.4152 lies inside that band. For the 0.95-specificity threshold, the printed 0.91 corresponds to a fraction between 0.3182 and 0.4091, and the training fraction of 0.4152 lies just outside it. The point accuracy there is 0.9043, which is 0.0007 below the printed band, and the band is reached only after the rounding of the printed sensitivity and specificity is carried through (accuracy range 0.8993 to 0.9093). The check therefore depends on rounding allowances for that one value.

## Falsification Checks & Alternative Explanations

Alternative explanations for the Table 1 and Table 3 p-values were tested by recomputing every variant. The printed p-values in the tables are consistent with a Yates-corrected chi-square (four of four two-by-two comparisons in which the Yates variant was the only one to match). The printed p-values in the ADNI error analysis, which the Methods attribute to Fisher's exact tests, are consistent with the Fisher variant. This pattern is consistent with the paper's description of its tests, but the paper does not state which variant was used for each table row, so the attribution is an inference from the matches.

Missing data were tested as an alternative explanation for the percentage denominators. The Missing column in each table is a total across both groups, not a per-group count. For the ADNI Black area deprivation row, the printed counts of 24, 18 and 20 sum to 62, and 105 minus 62 is 43, which matches the Methods' statement that ADI was missing for 43 Black participants. The Table 1 Black deprivation row (20, 29, 28, sum 77) gives percentages of 26.0, 37.7 and 36.4 that match the printed values with 77 as the denominator. Percentages therefore use non-missing denominators, and this is consistent with the printed values.

Repeated printed values were searched across all four tables. Apart from the Table 1B tuple described above, no two numeric rows in any table share the same tuple of values, so no whole-row copy-paste pattern was found.

The effect of rounding was tested for all eleven claims. Each counted printed value is consistent with its recomputed value once its printed precision is taken into account. Among the values examined, the 40.81 upper limit described in the discrepancy list is the one value that does not reproduce, and it is not counted. The only counted value that required the rounding allowance of its inputs was the 0.91 accuracy at the 0.95-specificity threshold, described above.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers eleven checks: nine p-values from printed counts and two accuracy values from printed sensitivity, specificity, and class sizes. It does not cover the following. Table 4 classification counts, which include an intermediate category, were not reconstructed. The within-cognitive-status ROC results in Table 2 (normal cognition, n = 178; MCI and dementia, n = 111) were not checked, because the positive counts for those subgroups are not printed as a single figure. The linear-model results, including the race-by-amyloid interaction tests and the p-values for p-tau217 and p-tau217/Aβ42 differences by race, cannot be recomputed without patient-level data. The propensity matching procedure was not reproduced. The supplementary tables (including those cited as S9 to S12) and the four figure images were not parsed or read. The reference list was not checked, because the citation lookup returned a rate-limit error. The Crossref correction notice was not examined.

The verdict therefore says that the checked printed statistics reproduce within rounding. It says nothing about the validity of the propensity matching, the linear models, the race-difference conclusions, or the external test-set performance beyond the printed values.
