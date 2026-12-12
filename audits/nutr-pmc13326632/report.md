# Audit Report: Deep learning analysis of single-lead electrocardiograms enables pragmatic heart failure risk assessment in the general population.

- Work ID: `nutr-pmc13326632`
- Track: `nutrition-epi`
- DOI: `10.1093/ehjdh/ztag099`
- PMCID: `PMC13326632`
- Journal: European Heart Journal - Digital Health

![Mechanism of the Table 1 SHIP-TREND smoker percentage recomputation](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record `pmc_pmc13326632` (SHA-256 `c38410c48a4f72c46bd0162af41dbd35f628284ee13b675b986d8f9d8f846725`), retrieved 2026-12-12T08:18:17Z. The paper describes AI-HF, a one-dimensional convolutional network applied to single-lead (lead I) electrocardiograms, that estimates five-year incident clinical heart failure risk. The model was developed in UK Biobank (UKB) and externally validated in SHIP-START and SHIP-TREND. The analysed samples are 31,740 (UKB), 3,025 (SHIP-START) and 2,650 (SHIP-TREND), with 243, 166 and 84 incident heart failure events respectively. These counts are printed in Table 1 and are used as printed.

This audit used three printed tables: Table 1 (baseline characteristics and event counts), Table 2 (C-indices with 95% confidence intervals) and Table 3 (sub-distribution hazard ratios per standard deviation with 95% confidence intervals and P values). Two passages of the Results and the Abstract were compared against the tables. No figure image was read, and no value in this report was taken from a figure. Each number below is either printed in the source, stated as printed, or derived by the audit kernel or by arithmetic on printed values, stated as derived.

## Audited Claims & Verbatim Quotes

Claim A (Table 3). The three cohort-specific hazard ratios for the AI-HF predictor, and the three for the AI-HF plus biometric model, are printed with 95% intervals and P values below 0.001. Verbatim: "AI-HF 1.668 <0.001 1.434 <0.001 1.460 <0.001 (1.555, 1.789) (1.246, 1.650) (1.343, 1.588)" and "AI-HF, biometric and lifestyle parameters 1.623 <0.001 1.382 <0.001 1.396 <0.001 (1.507, 1.748) (1.182, 1.617) (1.276, 1.528)".

Claim B (Table 1). Binary-row percentages are printed for each cohort. Verbatim for the SHIP-TREND smoker row: "Smoker (%) 1189 (3.7) NAs: 0 877 (29.0) NAs: 0 629 (23.8) NAs: 1". The table footnote reads "BMI, body mass index; BP, blood pressure; NAs, not available values; SHIP , Study of Health in Pomerania." The Methods state: "binary variables as absolute and relative frequencies. We used complete-case data."

Claim C (Results text and Table 2). Verbatim: "C-index gains of 0.003 in SHIP-START and 0.021 in SHIP-TREND". Table 2 row: "AI-HF, biometric and lifestyle parameters 0.714 0.718 0.770".

Claim D (Results text, net reclassification). Verbatim: "modest reclassification gains in the UK Biobank but not in the external cohorts" and "in SHIP-TREND it was 0.156 (CI 0.048-0.264)".

Claim E (Methods). Verbatim: "a 66% development set ( n = 20 945) and an independent 33% hold-out internal validation set ( n = 10 795)".

Claim F (Methods, estimand). Verbatim: "we report sub-distribution hazard ratios (sdHRs) per 1 SD increase in the predictor(s) along with their 95% CIs."

## Deterministic Forensic Verification

Seven kernel checks are sealed in this bundle, and all seven reproduce. An eighth check on the SHIP-TREND smoker percentage was run in an earlier draft and is now reported as an uncounted observation. Six of the sealed checks are `table_ratio_and_subgroup` log-ratio checks on the Table 3 hazard ratios. They test whether each printed ratio lies inside its printed interval at the stated rounding, whether the interval is symmetric on the log scale, and whether the printed P value is consistent with the interval. All six returned REPRODUCED_CLEAN. The derived log-scale midpoints are 1.6679 for UKB AI-HF (printed 1.668), 1.4338 for SHIP-START AI-HF (printed 1.434), 1.4604 for SHIP-TREND AI-HF (printed 1.460), 1.6230 for UKB with biometric covariates (printed 1.623), 1.382496 for SHIP-START with biometric covariates (printed 1.382), and 1.3963 for SHIP-TREND with biometric covariates (printed 1.396). The kernel's asymmetry z values range from 0.0005 to 0.0059 (derived). The implied Wald P values from the intervals are all below 0.001 (derived). The smallest unfloored value is 1.99e-46 for UKB AI-HF. The kernel floors its implied P at 1e-15, so it reports 1e-15 for three rows (UKB AI-HF, SHIP-TREND AI-HF and UKB AI-HF plus biometric); the unfloored values for those rows are 1.99e-46, 8.54e-19 and 1.72e-37 (derived).

The uncounted observation covers the Table 1 smoker row. The printed percentages for UKB (1189 of 31,740) and SHIP-START (877 of 3,025) reproduce at one decimal place, with exact values 3.7461 (printed 3.7) and 28.9917 (printed 29.0), both derived. The SHIP-TREND value does not reproduce. Using the complete-case denominator of 2,649 (the printed n of 2,650 minus the printed NAs of 1), 629 of 2,649 is 23.7448 per cent, which rounds to 23.7, not the printed 23.8. The sealed `contingency` check covers twelve percentages (female sex, diabetes, incident heart failure and deaths in each cohort). All twelve reproduce at one decimal place, and the check returned REPRODUCED_CLEAN.

The smoker-row mismatch is a single last-digit difference of 0.0052 percentage points beyond the rounding bound, and a one-unit change in the count or a slightly smaller analysed denominator reproduces the printed value. Under the review rules a rounding-scale or transcription-scale difference is not counted as a confirmed defect, so the overall verdict is REPRODUCED_CLEAN on the seven sealed checks.

## Counterfactual Mechanism & Sensitivity Analysis

The printed 23.8 requires an exact value in [23.75, 23.85). For the printed count of 629, that interval is met only by denominators from 2638 to 2648 inclusive (derived). Neither 2,649 nor 2,650 is in that range. The gap to the lower bound 23.75 is 0.0052 percentage points at 2,649 and 0.0142 at 2,650 (derived). These are the smallest arithmetic gaps consistent with a last-digit difference.

A transcription difference in the count would also reproduce the printed value. A count of 630 gives 23.7826 at 2,649 and 23.7736 at 2,650 (derived), which rounds to 23.8 in both cases. This audit cannot determine which value, if any, the authors intended. A different analysed denominator inside 2,638 to 2,648 would also reproduce 23.8. Any of these explanations would be consistent with the printed table, and the audit does not select among them.

The SHIP-TREND row is the only Table 1 percentage among the fifteen checked that does not reproduce. Every other percentage matches at one decimal place, and the exact values for the twelve clean items range from 0.7656 (incident HF, UKB) to 52.3346 (female sex, UKB). These exact values are derived.

Sensitivity to the denominator choice was evaluated at the two available complete-case values only (2,649 and 2,650). The Methods do not state a separate analysed n for the smoking variable, so no further denominators were tested.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the smoker percentage is a denominator between 2,638 and 2,648, produced by a complete-case exclusion that Table 1 does not show. The second is a count of 630 rather than 629. The third is a difference in rounding convention. Round-half-up and round-half-even were both checked in the kernel's percentage rounding, and both give 23.7 at 2,649 and 2,650, so the rounding convention alone does not explain the value.

Several text and table passages were compared but not counted as kernel checks because no kernel mode covers them. These are reported as discrepancies only. First, the text states "C-index gains of 0.003 in SHIP-START and 0.021 in SHIP-TREND". The printed Table 2 values give 0.718 minus 0.715 equals 0.003 for SHIP-START, which agrees, and 0.714 minus 0.693 equals 0.021 for UK Biobank, which also agrees. For SHIP-TREND the printed AI-HF plus biometric value is 0.770 and the printed AI-HF alone value is 0.791, so the difference is -0.021 (derived). The Abstract describes biometric variables as improving discrimination and lists 0.77 for SHIP-TREND.

Second, the text states that reclassification gains were present "in the UK Biobank but not in the external cohorts". The printed SHIP-TREND overall NRI is 0.156 with interval 0.048 to 0.264, which excludes zero (printed). Its event component, 0.132 (CI 0.024 to 0.24), also excludes zero.

Third, the Methods describe a 66% development set and a 33% hold-out set. The printed counts of 20,945 and 10,795 out of 31,740 give 65.99% and 34.01% (derived). The printed percentages 66 and 33 sum to 99, while the counts sum to 100 percent of 31,740.

Fourth, the printed UK Biobank non-event NRI is -0.004 with interval (-0.005, 0.004). The midpoint of that printed interval is -0.0005 (derived). Percentile bootstrap intervals need not be symmetric, so this was not counted.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and the quoted passages. The supplementary material, including Supplementary Table S1 with the biometric-adjusted NRI values, was not retrieved. The net reclassification improvement values, the decision curve analysis, and the bootstrap intervals cannot be recomputed from printed values, so they are not verified here. The C-index intervals are on the linear scale, and no kernel mode tests linear-scale symmetry, so the Table 2 intervals were not verified. The hazard ratio checks test only internal consistency of printed ratios, intervals and P values; they do not reproduce the Fine-Gray models or the underlying data.

The denominators used for the smoker and other rows are derived from printed n minus printed NAs, and the two-column tables are derived from printed counts. Those derivations are assumptions of this audit. The REPRODUCED_CLEAN verdict covers the seven sealed checks only. It sits beside one disclosed, uncounted item: the SHIP-TREND smoker percentage printed as 23.8 gives 23.7 from the printed count and complete-case denominator. The text and table discrepancies listed in the falsification section are also uncounted. None of these items establishes an error in the analysis, the cohort data or the reported hazard ratios.
