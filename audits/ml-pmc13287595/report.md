# Audit Report: Cohort vs case-control design for transformer-based prediction of asthma exacerbations in mild asthma.

- Work ID: `ml-pmc13287595`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-026-02624-3`
- PMCID: `PMC13287595`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

The target is a 2026 study in npj Digital Medicine that trains transformer-based (BERT-style) models to predict acute asthma exacerbation (AAE) within 365 days in adults with mild asthma. It builds two datasets from the same source population, a cohort dataset and a case-control dataset, and reports internal validation at Kaiser Permanente Southern California (KPSC) and external validation at Kaiser Permanente Northwest (KPNW). The canonical source is the PMC JATS XML full text, fetched from the NCBI E-utilities efetch endpoint and recorded in the snapshot with SHA-256 `16df14b6f34e7174d52524bd100295877487fa7ad6f9e77f349240786410c528`. The cached copy used for this audit is the same full-text XML.

The audit used the three printed tables in that XML: Table 1 (patient characteristics by AAE status at each site), Table 2 (AUC and Brier score by model and design), and Table 3 (sensitivity, specificity, PPV, NPV, accuracy, and F1 at the top 20, 15, 10, 5, and 1 percent of ranked risk). Printed study sizes in Table 1 are 199,010 patients at KPSC (12,913 AAE, 186,097 non-AAE) and 33,411 at KPNW (2,235 AAE, 31,176 non-AAE). The Results text gives 33,441 for KPNW; that value is recorded as a discrepancy below and is not used in any calculation.

The precheck output lists one supplementary file and four figure images. The supplementary file was not parsed, and no figure value was read from an image. Every number in this report is therefore either printed in the XML tables or text, or derived by the arithmetic described below.

## Audited Claims & Verbatim Quotes

Four Table 1 claims were checked as substantive recomputations. Each is a printed mean and standard deviation, or a printed percentage, for the AAE and non-AAE subgroups together with the printed overall value. Table 1 reads, in the XML: "Age, in years, mean (SD) 46.1 (17.3) 43.5 (17.8) 43.6 (17.8) 49.3 (16.0) 46.3 (17.2) 46.5 (17.1)" and "Sex Female 69.8 63.6 64.0 72.8 64.4 65.0". The subgroup n values printed in the column headers are 12,913 and 186,097 for KPSC, and 2,235 and 31,176 for KPNW.

Table 2 and Table 3 claims were recomputed for internal consistency but not counted as checks. Table 2 reports, for KPSC cohort models, "Overall (mean, SD)" AUC 0.701 (0.009) and Brier 0.057 (0.006). The Results text states the same overall values in words as "mean ± SD 0.701 ± 0.009". Table 3 reports at the top 20 percent threshold, for KPSC cohort models, sensitivity 44.5, specificity 81.7, PPV 14.15, NPV 96.6, accuracy 79.3, and F1 0.21. The Results text states "sensitivity of 44.5% (KPSC) and 46.1% (KPNW) and positive predictive values (PPV) of 14.2% and 15.4%, respectively."

The Results text also states that "6.5% of KPSC and 6.7% of KPNW patients experienced AAE" within one year. Derived from Table 1, 12,913 divided by 199,010 is 6.49 percent, and 2,235 divided by 33,411 is 6.69 percent. Both round to the printed values.

## Deterministic Forensic Verification

Four checks were run with the `subgroup_weighted_mean_conservation` mode of the `table_ratio_and_subgroup` kernel. The kernel verifies that subgroup n values sum to the printed total, that the n-weighted mean of the subgroup means matches the printed overall mean within rounding, and that the pooled sample standard deviation, computed from within-group and between-group sums of squares with rounding carried through, matches the printed overall SD. All four returned REPRODUCED_CLEAN with no anomalies.

Derived values for the four checks: KPSC age, weighted mean 43.669 against printed 43.6, pooled SD range 17.729 to 17.830 against printed 17.8. KPNW age, weighted mean 46.501 against printed 46.5, pooled SD range 17.087 to 17.190 against printed 17.1. KPSC female percentage, weighted value 64.002 against printed 64.0. KPNW female percentage, weighted value 64.962 against printed 65.0. In each case the rounding interval on the derived value overlaps the interval implied by the printed value.

Discrepancies seen but not counted as findings:

1. The Results text gives 33,441 KPNW patients. Table 1 gives 33,411 in its column header, and the two subgroup counts sum to 33,411 (2,235 plus 31,176). The single-value text difference is treated as a typo and is not counted.

2. Table 3, KPSC rows do not satisfy the pooled-count identities at the full-dataset prevalence. Taking the printed sensitivity and specificity and the derived AAE prevalence of 12,913 over 199,010 (6.49 percent), the implied PPV at the top 20 percent threshold is 14.44 percent (range 14.39 to 14.48 with sensitivity and specificity carried at their rounding half-widths) against the printed 14.15, and the implied NPV is 95.50 percent (range 95.49 to 95.51) against the printed 96.6. The derived flagged fraction at that threshold is 0.2000, so the threshold is applied as stated. The printed cohort PPVs at the top 15, 10 and 5 percent thresholds fall 0.17 to 0.21 point below their rounding-bounded implied ranges, and the other cohort NPVs lie 0.08 to 0.15 point above theirs. The top 1 percent PPV (printed 29.5, implied range 27.08 to 30.08) is within range. The printed NPV of 96.6 at the top 20 percent threshold is about 1.1 points off its range and breaks the monotone pattern of the row (95.3 at the next threshold), which is consistent with a single-cell error. For the KPSC case-control rows, the dataset prevalence of 86,424 cases among 395,941 visits (21.83 percent, derived from counts in the Results text) gives an implied top 20 percent PPV of 64.48 against the printed 63.8. The prevalence implied by the printed thresholds, sensitivity, and specificity is about 21.3 percent (derived), and at that prevalence the case-control PPV and NPV values at the top 20 to 5 percent thresholds reproduce within 0.3 point, which is consistent with an evaluation set whose case share differs slightly from the full dataset. The KPNW rows reproduce the NPV identity to within 0.05 point at all ten thresholds and the PPV identity to within 0.12 point at eight of the ten. The two exceptions are the KPNW cohort top 1 percent PPV (27.82 implied against 28.4 printed) and the KPNW case-control top 1 percent PPV, whose implied value of 100.0 depends on the rounded specificity of 100.0 and is not a separate mismatch. The Methods state that "internal performance was summarized across folds," and they do not say whether Table 3 values are pooled counts or fold averages. Fold-level counts are not in the paper, so the mismatch cannot be assigned to a cause. It is not counted.

3. Table 2 "Overall (mean, SD)" rows were recomputed from the six printed fold values in each block. The means match within rounding (for example KPSC cohort AUC 0.70017 against printed 0.701), and the sample SDs match within rounding (for example KPNW case-control Brier SD 0.00133, with a rounding-bounded range of 0.00084 to 0.00183 that contains the printed 0.002). No check type in the kernel set applies to a mean and SD of six fold values, so these are reported as consistent and are not counted.

4. The precheck citation pass returned an HTTP 429 rate-limit error, so no reference was checked for retraction or DOI resolution.

Each count of substantive verified checks is four, all Table 1 arithmetic, which meets the two-check minimum for REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the identity that each Table 1 check tests. The AAE and non-AAE subgroups, with their printed n, means, and SDs, pool into the printed overall row. The n-weighted mean and the pooled SD are fixed by those inputs, so any printed overall value that lies outside the rounding-bounded range would be a counted arithmetic impossibility. None of the four overall values lies outside its range.

Sensitivity to rounding was computed directly. Each subgroup mean carries a half-width of 0.05, and the derived weighted mean therefore moves by at most 0.05 in either direction. For KPSC age the interval is 43.619 to 43.719, which overlaps the printed-value interval 43.55 to 43.65. For KPNW age the interval is 46.451 to 46.551, and for the KPNW female percentage it is 64.912 to 65.012, which overlaps 64.95 to 65.05. The pooled SD ranges above were computed with the same propagation, and they bracket the printed overall SDs.

For the unresolved Table 3 KPSC difference, the counterfactual that matters is the single AAE prevalence that would reproduce the printed values. Holding the printed KPSC cohort sensitivity (44.5) and specificity (81.7) at the top 20 percent threshold fixed, a prevalence of 4.93 percent reproduces the printed NPV of 96.6 but implies a PPV of 11.19 percent. A prevalence of 6.35 percent reproduces the printed PPV of 14.15 but implies an NPV of 95.60 percent. No single prevalence reproduces both printed predictive values, so a change of prevalence alone does not account for the difference. The implied values in this paragraph are derived, not printed.

## Falsification Checks & Alternative Explanations

Alternative explanations for the four Table 1 checks were tested. The subgroup n values sum exactly to the printed overall n at both sites, so no missingness is implied for age or sex. The Methods state that "Missing data were handled implicitly within the modeling pipeline," and that concern applies to continuous features such as BMI and eosinophil counts, which were not checked for that reason. Whole-row duplication was checked across all three tables: no two numeric rows in any table share the same tuple of values, so no copy-paste pattern of whole rows was found. The male and female percentages sum to 100.0 in each column, which also rules out a missing category for sex.

Alternative explanations for the Table 3 KPSC difference were considered, and none is confirmed. Fold averaging of metrics computed on six service-area folds with different case mix would produce differences of this kind, and the paper describes its internal summaries as averaged across folds; this explanation cannot be tested without fold-level counts. A different threshold denominator or an undisclosed exclusion from the KPSC threshold analysis was considered; no single prevalence reproduces both predictive values, which argues against a single denominator change. A single transcription error was considered; it can account for the top 20 percent cohort NPV of 96.6, but not for the cohort PPV shortfalls of 0.17 to 0.3 point at the top 20, 15, 10 and 5 percent thresholds. The KPNW rows reproduce the same identities closely, which argues against a general error in the table formulas.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the four Table 1 checks described above. It does not cover Table 3, where the KPSC rows do not satisfy the pooled-count identities and the aggregation method is not stated. The Table 2 summary statistics were recomputed and found consistent, but they are not counted as checks. The Table 3 discrepancy is reported here so that a reader can weigh it against the verdict; it is not a finding under the audit rules.

Not audited: the supplementary file listed in the cached metadata, which was not parsed; the four figure images, from which no values were read; the two linked code repositories (KPSC PEARL-BERT and google-research/bert), which were not executed and were not compared against the published method; and the references, whose lookup was rate-limited. The external KPNW validation rests on the paper's reported data and was not re-run.

The scope statement is therefore narrow. The four Table 1 values reproduce within rounding, the Table 3 KPSC rows do not reproduce under pooled-count identities and the paper does not state the aggregation method, and the remaining items listed above were not examined.
