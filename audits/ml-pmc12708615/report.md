# Audit Report: Integrating a host biomarker with a large language model for diagnosis of lower respiratory tract infection

- Work ID: `ml-pmc12708615`
- Track: `ml` (clinical diagnostic classifier)
- DOI: `10.1038/s41467-025-66218-5`
- PMCID: `PMC12708615`
- Journal: Nature Communications (2025)

## Target Work & Canonical Source Anchors

The audited article is a diagnostic study in critically ill adults with acute respiratory failure. It combines pulmonary expression of the gene FABP4, measured in tracheal aspirates, with a GPT-4 reading of one clinical note and one chest X-ray report, and compares the result with the admitting team's diagnosis. The derivation cohort has 37 LRTI and 49 No LRTI patients after exclusions; the validation cohort has 25 LRTI and 22 No LRTI patients.

The source used is the PMC JATS full text (`pmc_pmc12708615`, `jats_xml`, SHA-256 recorded in `source_snapshot.json`). The supplement (Supplementary Table 1 and Appendices 1 to 4, which hold the prompts, example responses and CXR reports) was not retrieved. The figure images were not read. Fold-level cross-validation output, confusion-matrix counts and the paired t statistics are not printed in the cached text.

## Audited Claims & Verbatim Quotes

The audited claims are the percentage cells of Table 1, and the printed counts used for the accuracy statements in the Results. Each Table 1 row was bound to its printed count and percentage, and each percentage denominator was bound to the printed N row ("N 37 49 25 22"). The quoted rows are:

- White race row: "White 18 (49) 24 (49) - 5 (20) 10 (46)".
- Female sex row: "Female Sex (No., %) 11 (30) 30 (61) 0.0074 12 (48) 8 (36)".
- Team note row: "Internal Medicine 15 (41) 9 (18) - 1 (4) 5 (23)".
- Results: "The medical team correctly identified 37/37 (100%) of true LRTI cases but incorrectly called LRTI in 24/49 (49%) of patients in the No LRTI group, equating to an accuracy of 72%".

## Deterministic Forensic Verification

Eleven contingency checks were sealed, covering 104 printed percentage cells. Every cell was recomputed as count divided by the printed N-row denominator and rounded half-up to whole percentages.

Result: 102 of 104 cells reproduce at the printed precision. Two cells fail. The first is the White race row in the validation No LRTI column, printed as 10 (46). Its denominator is 22, the printed N and the sum of the race block (10 + 1 + 4 + 2 + 5 = 22). The exact value is 10/22 = 45.45 %, which rounds to 45. The printed 46 is 0.55 points above the exact value, which is beyond the half-unit (0.5) tolerance of whole-number rounding. No integer denominator from 20 to 25 gives 46 % from a count of 10 (10/21 = 47.6 %, 10/22 = 45.5 %, 10/23 = 43.5 %). The simplest explanation is a one-digit change in the printed percentage, 45 to 46. This is sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY (check chk-3), tier 3 (minor rounding), and it does not affect the headline finding.

The second failing cell is the Neurologic row of the block "No LRTI group cause of respiratory failure", derivation column, printed as 12 (25). Its denominator is the printed N of 49. The exact value is 12/49 = 24.49 %, which rounds to 24. The printed 25 is 0.51 points above the exact value, just beyond the half-unit tolerance. The other nine cells of that block reproduce on 49 and 22. This is sealed as check chk-10, tier 3 (minor rounding), and it does not affect the headline finding.

Rows run: 11 contingency checks (cells as above), 9 sealed as passing and 2 sealed as failing (the White row and the Neurologic row). The five cause-of-failure counts sum to 50 in the derivation column and 25 in the validation column, against group sizes of 49 and 22. The paper does not say that each patient has only one cause, so these sums are reported and not sealed. The count sums of the other blocks reproduce the printed N: derivation LRTI 37, derivation No LRTI 49, validation LRTI 25, validation No LRTI 22 for race, team note, time-to-note, time-to-X-ray and ICU admission blocks. The microbiologic block sums to 25 in the validation LRTI column and to 37 in the derivation LRTI column, with SARS-CoV-2 treated as a subset of viral.

Recomputed values that are consistent with the printed text, not sealed as kernel checks:

- Medical team accuracy: (37 + 25) / 86 = 72.1 % in derivation and (25 + 15) / 47 = 85.1 % in validation, both matching the printed 72 % and 85 %. These use the printed ICU admission counts from Table 1.
- Integrated classifier accuracy 84 % (derivation) and 96 % (validation) and the sensitivity and specificity values are consistent with counts of 29/37, 43/49, 24/25 and 21/22. These counts are derived, not printed.
- Youden-averaged values: accuracy 93 % and F1 0.91 are consistent with the printed sensitivity 86 %, specificity 98 % and PPV 97 %. Negative predictive value 91 % does not reproduce from those averages with pooled prevalence 37/86 (I obtain 90 %). Fold averaging makes this identity inexact, so it is listed as unsealed.

Not sealed, with reasons:

- Female-sex p values (0.0074 derivation, 0.61 validation). The printed p values reproduce only with a Yates continuity correction (derived values 0.0074 and 0.6104). Without the correction the derived values are 0.0038 and 0.42. The paper states only "chi-squared test", so the test variant is not stated and the result is not deterministic. The male counts are also not printed.
- Other Table 1 p values (age, hours from intubation, time-to-note, team note, race overall, Hispanic, comorbidities, immunosuppression, microbiology, ICU admission). No test statistics are printed; the Wilcoxon and chi-squared statistics cannot be recomputed from the printed cells.
- AUC means and standard deviations (0.93 plus or minus 0.08, 0.98 plus or minus 0.04, and the component values) and one-sided and two-sided paired t-test P values (0.002, 0.008, 0.004, 0.016, 0.08, 0.02). Per-fold AUCs are not printed, so these cannot be recomputed.
- Median times (intubation to sampling, intubation to diagnosis). No kernel mode applies.
- Cohort totals. The printed derivation totals of 42 LRTI and 56 No LRTI, and validation totals of 33 and 26, minus the Table 1 counts give 12 removed patients per cohort (5 and 7 in derivation; 8 and 4 in validation). This matches the stated exclusions. The group split of the 5 patients used for prompt engineering is not stated, so the group-level denominators are explained only at the cohort level.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the White race cell, the printed value is 46 % and the exact value is 10/22 = 45.45 %. The gap of 0.55 points exceeds the half-unit tolerance of 0.5 points that applies to whole-number rounding, so the cell is outside rounding. A count of 11 would give 50 %, so no count change closes the gap. A denominator change to 21 gives 47.6 %, which also does not close it. A printed 45 would reproduce exactly. The derivation is recomputed by hand from the printed count and the printed N row. The printed value 46 and the printed N 22 are printed values; 45.45 % is derived.

For the Neurologic cell, a printed 24 would reproduce exactly. A count of 13 gives 13/49 = 26.5 %, so no count change gives 25. A denominator of 48 gives exactly 25.0 % and 47 gives 25.5 %, but the paper prints neither as a group size, and the other four rows of the block reproduce on 49.

The headline accuracy comparison uses the printed team-note counts (37/37 and 25/49 in derivation), which are unaffected by the failing cells. Its accuracy of 72 % is therefore unchanged.

## Falsification Checks & Alternative Explanations

Benign alternatives for the White race cell were rerun. (a) A different denominator: the printed N row (22), the race-block sum (22) and the validation No LRTI total all agree, and no integer denominator in 20 to 25 reproduces 46 % from a count of 10. (b) A count change: the race-block sum closes at 22 only with the printed counts, and a count of 11 gives 50 %, so neither count reproduces 46 %. (c) A rounding convention: half-even rounding also gives 45 for 45.45. The residual explanation is a printed-value slip. This is recorded as a finding.

The same alternatives were rerun for the Neurologic cell. The block sum of 50 gives 12/50 = 24.0 %, which also prints as 24. Half-even rounding also gives 24 for 24.49. The table note mentions excluded patients without clinical notes, and the printed N row already reflects the analysed groups. No printed denominator gives 25 %.

For the sibling rows of the same race block, the same check was run. Black/African American, Asian, Native Hawaiian/Pacific Islander and Other/Unknown all reproduce in all four columns. Denominators that are not from the N row (for example race-block sums) were not used.

The Youden-averaged NPV is an alternative-denominator case: pooled prevalence gives 90 %, the printed value is 91 %, and fold averaging could explain the gap. This is listed as unsealed, because fold averaging makes the identity inexact.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 percentages in the cached full text and the printed N row. It does not cover the supplement, the figures, the confusion matrices, the fold-level AUC values, or the prompts. A linked code repository was flagged by precheck and was not examined in this pass. The two sealed discrepancies are one-unit percentage differences in single cells that do not bear on the headline accuracy comparison. The verdict does not assess the design, the choice of reference standard or the clinical value of the classifier.
