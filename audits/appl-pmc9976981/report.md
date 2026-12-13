# Audit Report: Brain-derived tau: a novel blood-based biomarker for Alzheimer's disease-type neurodegeneration

- Work ID: `appl-pmc9976981`
- Track: `applied-biomarkers`
- DOI: `10.1093/brain/awac407`
- PMCID: `PMC9976981`
- Journal: Brain

## Target Work & Canonical Source Anchors

The target is an original article in Brain that reports a new immunoassay for brain-derived tau (BD-tau) in plasma and serum. The assay pairs a sheep monoclonal antibody (TauJ.5H3), which targets the exon 4 to exon 5 junction and avoids the exon 4a-containing peripheral isoform, with an N-terminal tau detection antibody. The paper reports analytical validation and five clinical cohorts. The cached canonical source is the JATS XML full text, anchored as `pmc_pmc9976981` with SHA-256 `7c24a229c96101a5e89b8fdef10f757b43c01d090a20ba59cb88017ee18912bf`. The cover date printed in the front matter is 2022. The article's Supplementary Figures, Supplementary Tables 3 to 5 and the Correction notice were not in the cached canonical source and were not audited.

The cohort sizes are printed in the Methods. The Discovery cohort has 20 participants (10 Alzheimer's disease and 10 controls). The Neurochemical cohort has 60 (24 Alzheimer's disease and 36 controls). The Neuropathology cohort has 52 (18 non-Alzheimer's disease and 34 Alzheimer's disease). Memory Clinic Cohort 1 has 375 (60 Alzheimer's disease, 256 frontotemporal lobar degeneration and 59 controls). Memory Clinic Cohort 2 has 102 (19, 70 and 13). The five cohort sizes sum to 609, which matches the printed total in the abstract. The Neuropathology group sizes in Table 1 (4, 14, 25 and 9) also sum to the printed 52, and the two Alzheimer's disease subgroups (25 and 9) sum to the printed 34.

## Audited Claims & Verbatim Quotes

The audited numeric claims are the Table 1 counts and percentages for the Neuropathology cohort, the APOE epsilon-4 allele comparison printed beside the APOE rows, and the cohort-size statements. The methods anchor for the chi-square checks is the Statistical analyses sentence stating that the chi square test was used for categorical variables. Each check's source locator is the printed Table 1 row or the APOE row, extracted with `desk.py quote` and stored in `proof.json`. The three checks are: the APOE e4 allele p-value (printed 0.007), a group of percentage checks for sex, APOE and Table 1 counts (APOE rows, sex row), and a group of percentage checks for the clinical diagnosis rows.

Other printed claims were read but not tested by a deterministic check because the required test scheme or underlying per-participant data are not fully stated. These are the Table 2 area-under-the-curve intervals, the Table 3 correlation P values, the Mann-Whitney statistics in the Results, and the Table 1 P values for biomarker concentrations.

## Deterministic Forensic Verification

Three `contingency` checks were run, and all three returned REPRODUCED_CLEAN. The first is the APOE check. The printed APOE e4 comparison between Alzheimer's disease and non-Alzheimer's disease (rows: 18 non-Alzheimer's disease with 0, 1 and 2 e4 alleles counted as 15, 3 and 0; 34 Alzheimer's disease with 13, 17 and 4) gives a chi-square statistic with 2 degrees of freedom and a p-value of 0.00686, which rounds to the printed 0.007. The derived p-value was computed by me from the printed counts with the uncorrected Pearson chi-square.

The second check covers the percentage entries for sex, APOE and the group counts. All 14 printed entries reproduce at integer precision from the printed group denominators (4, 14, 25 and 9). Examples are 1 of 14 printed as 7 percent, 12 of 14 printed as 86 percent, and 4 of 9 printed as 44 percent. The third check covers the clinical diagnosis rows: nine printed percentages reproduce at integer precision, including 23 of 25 printed as 92 percent and 9 of 9 printed as 100 percent. Every printed percentage in Table 1 for these rows matched when I recomputed it, so none falls outside the printed rounding bound.

Further arithmetic was checked and is consistent. The Table 1 APOE group columns sum to their group sizes (for example 3 + 1 + 0 = 4 and 4 + 5 + 0 = 9). The footnote states that the plasma BD-tau mean and SD of 72.1 plus or minus 240.8 in the High ADNC group becomes 24.1 plus or minus 15.1 when the 1225.8 pg/ml value is removed. I checked the mean only. With n = 25, a printed mean of 72.1 (one decimal) constrains the total to an interval, and removing 1225.8 leaves a mean of 24.1 for n = 24 that is feasible within that interval, so the mean pair is consistent. The SD was not checkable from summary statistics. Several interval midpoints for Table 2 and the text are consistent with their printed point estimates, for example 86.4 with CI 75.6 to 97.1 (midpoint 86.35) and 88.6 with CI 84.8 to 92.3 (midpoint 88.55).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentage checks are coarse. With denominators of 4 and 9, one count moves a percentage by 25 and about 11 points, so integer rounding alone has little resolution. The APOE chi-square p-value depends on counts in a sparse table: the expected count in the non-Alzheimer's disease row for the two-allele column is about 1.4 (18 times 4 divided by 52, derived), and the expected count in the Alzheimer's disease row is about 2.6. The chi-square approximation is therefore weak for this comparison, and an exact test would give a different p-value. I did not compute an exact p-value. The printed value reproduces under the uncorrected chi-square, which is the stated method. No counterfactual summary is reported.

## Falsification Checks & Alternative Explanations

The main alternative for the Table 1 P values is that the printed tests used a different scheme from the one that reproduces the APOE value. For the sex and Hispanic rows, the printed P values match only under a Yates continuity correction. For sex, the printed 0.04 matches the Yates-corrected p of 0.0434, while the uncorrected p is 0.0185, which would round to 0.02. For Hispanic ethnicity, the printed 0.22 matches the Yates-corrected p of 0.222, while the uncorrected p is 0.077. The Statistical analyses section names the chi square test and does not state a continuity correction, so I could not rule out the corrected scheme, and these rows were not counted as mismatches.

The diagnosis-specific P values in the Table 1 footnote (each diagnosis tested separately) also do not reproduce from the printed counts under a plain 2 by 2 Fisher exact or chi-square test. The printed value for normal cognition is 0.006 against a Fisher p of 0.0033 (derived). The printed value for Alzheimer's disease is 5.0 times 10 to the minus 7 against a Fisher p of 1.7 times 10 to the minus 7, and the printed value for dementia with Lewy bodies is 1.3 times 10 to the minus 4 against a Fisher p of 5.8 times 10 to the minus 5. The printed values for frontotemporal lobar degeneration and other diagnoses are 1.0, while the Fisher values are about 0.35. In every case the significance decision at 0.05 is unchanged, so these are not counted. The footnote does not state whether a multiplicity adjustment was applied.

The Table 3 regional correlations give a second, separate observation. Using the usual t approximation for Spearman rho, the printed P values for the regional measures (rho 0.52 to 0.68) imply a sample size of roughly 23 to 25. The global correlations (rho 0.56 to 0.58, P below 0.0001) are consistent with the full cohort of 52, because at n = 52 the same rho values give P values near 10 to the minus 5 or smaller (derived). The sample used for the regional analyses is not printed, so an undisclosed exclusion would explain the difference. Under the exclusion rule this is not counted. The abstract gives a rho range of 0.52 to 0.67, while Table 3 contains 0.68 for inferior parietal neuritic plaques. That gap of 0.01 is inside rounding and was not counted.

Two further items were not counted. The Table 2 serum BD-tau interval for Alzheimer's disease versus progressive supranuclear palsy, an AUC of 77.8 with CI 65.8 to 90.5, has a midpoint of 78.15, so the interval is asymmetric by 0.35 points. Asymmetric AUC intervals are common when a logit or bootstrap method is used, and the method is not printed, so this was not counted. The Results also report Mann-Whitney U = 280 with P = 0.6238 for plasma NfL. A normal approximation without tie correction, computed from the printed group sizes of 34 and 18, gives p of about 0.617, which is close but not exact, and the significance decision is unchanged.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN with three verified checks. It means that the APOE chi-square p-value reproduces from the printed counts under the uncorrected chi-square test, and that the printed percentages in the checked Table 1 rows match their counts and denominators at integer precision. It does not evaluate the assay validation, the antibody specificity, the cohort selection, the autopsy-based diagnostic accuracy, or the claim that BD-tau is specific to Alzheimer's disease type neurodegeneration.

The audit did not have access to the per-participant data, so the AUC intervals, the Spearman P values, the Mann-Whitney statistics and the concentration-based P values were not recomputed. The Supplementary Material and the Correction notice were not used. The Neuropathology cohort's group comparisons rest on small subgroups (for example 4 non-Alzheimer's disease participants in the Low Pathology group), so the percentage checks have limited resolution. No intent is inferred from any value, and each statement above is limited to what the printed numbers and the deterministic checks show.
