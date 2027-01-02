# Audit Report: Baseline FDG-PET Brain hypometabolism as a predictive biomarker of cognitive decline and Alzheimer's disease risk.

- Work ID: `nutr-pmc12994019`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jnha.2026.100823`
- PMCID: `PMC12994019`
- Journal: The journal of nutrition, health & aging

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12994019 (`pmc_pmc12994019`, SHA-256 `3af88dbf4894649db606cb9e4db4897cdbcf7b02c7cdd62e0baafb44ee401446`). The study is a longitudinal observational analysis of 4,732 participants from the Alzheimer's Disease Neuroimaging Initiative with baseline FDG-PET: 3,312 cognitively normal, 958 with mild cognitive impairment and 462 with Alzheimer's disease (Table 1). Cognitive analyses used 1,685 participants with MMSE data (9,385 visits) and 1,678 with ADAS data (9,250 visits). Table 1 prints 17,560 initial panel visits, 3,047 excluded participants and the missing-data counts for MMSE (3,205), ADAS (5,138) and FDG (6,350). The abstract, the Methods, the Results and Table 1 of the cached XML were read in full. The supplementary tables (S1 to S7) and the figure images were not retrieved, so every statement that depends on them is listed as unsealed below.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 demographic and study-flow counts and percentages, the overall means of age, education and BMI, the six mixed-effects coefficients (time, FDG MetaROI and their interaction, for MMSE and ADAS) with their printed confidence intervals, the incidence rate ratios and hazard ratios in the Results, and the log-rank statistic. Quotes used for the checks:

- Table 1, age row: "Age, years, mean ± SD 73.8 ± 7.2 73.2 ± 6.9 74.1 ± 7.4 75.8 ± 7.8".
- Table 1, education row: "Education, years, mean ± SD 16.1 ± 2.7 16.3 ± 2.6 15.9 ± 2.8 15.4 ± 2.9".
- Table 1, participants row: "Participants, N 4,732 3,312 (70.0%) 958 (20.2%) 462 (9.8%)".
- Results: "The incidence rate ratio comparing low versus high FDG metabolism was 3.79 (95% CI: 2.94-4.88, P-value <0.001)".
- Results: "Hazard ratios versus the high FDG reference group were 1.22 (95% CI: 0.98-1.52) for mid FDG and 2.17 (95% CI: 1.75-2.69) for low FDG."

## Deterministic Forensic Verification

The script sealed 19 checks. 18 reproduce and 1 fails. The rows run were:

- Contingency checks (5 checks, 27 printed percentage cells): race and ethnicity by group (a partition of 5 categories across 3 groups, with the Overall row sums), female, APOE e4 carriers, the group composition 70.0 / 20.2 / 9.8 percent, and the three missing-data percentages over 17,560 visits. All 27 percentage cells reproduce at the printed decimals, and every count sum matches its printed total.
- Weighted-mean conservation (3 checks, raw means only): age, education and BMI. Age fails. Education and BMI pass.
- Mixed-effects coefficients (6 rows): MMSE and ADAS time, FDG main effect, and the time-by-FDG interaction. Each beta, standard error and printed 95% interval is consistent, with recomputed limits at the printed rounding.
- Ratio midpoints (4 ratios): hazard ratios 1.22 and 2.17, incidence rate ratios 3.79 and 1.43. Each geometric midpoint of the printed interval matches the printed ratio. The MCI ratio midpoint is 1.4258 against the printed 1.43, a difference of 0.004 that sits inside the 0.005 half-unit, so it is near the threshold.
- Chi-square (1 check): the log-rank chi-square of 47.3 on 2 degrees of freedom gives p = 5.4e-11, consistent with the printed P < 0.001.

The one failing check is the overall mean age. The three group means weighted by group size give (3,312 x 73.2 + 958 x 74.1 + 462 x 75.8) / 4,732 = 73.636. The printed overall mean is 73.8. The gap of 0.164 years is larger than the kernel tolerance for a weighted mean at one decimal (2 x 0.05 = 0.10). Recomputing the weighted mean from group means rounded to one decimal gives a range of 73.586 to 73.686, which does not reach 73.75. The overall SD of 7.2 was also tested as a pooled SD from the group means and SDs. Pooling the printed values gives 7.14, and the kernel's feasible pooled-SD range at the rounding bounds is 7.08 to 7.19. That range overlaps the rounding interval of the printed 7.2, so the SD is consistent and is not a separate finding.

The education mean (weighted 16.131, printed 16.1) and the BMI mean (weighted 27.091, printed 27.1) are consistent. The overall means for education and BMI were therefore tested as sibling variables of the same table, and age is the only failure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed overall age mean of 73.8 lies between 73.75 and 73.85 after rounding. The group means and sizes give 73.636 with bounds of 73.586 to 73.686, so no rounding of the printed group means reconciles them. To reproduce 73.8 with the group means fixed and the MCI and AD counts fixed at 958 and 462, the cognitively normal count would have to be about 2,019 rather than 3,312, a calculation that assumes age is missing for about 1,293 cognitively normal participants. The paper does not report any missing age data. The only missingness it discloses concerns MMSE, ADAS and FDG visits (Table 1, Missing Data Patterns). The check therefore treats the printed Overall N of 4,732 as the denominator. Rerunning the kernel at two decimals (tolerance 0.01) gives the same failure, with a discrepancy of 0.164. The finding is tier 2 table arithmetic and does not affect the headline claims, which rest on the mixed-model coefficients and the survival and incidence results.

## Falsification Checks & Alternative Explanations

The benign alternatives considered for the age failure were rounding precision, the denominator, and missing age data. Rounding does not close the gap at one or two decimals. The printed N of 4,732 equals the sum of the group Ns, so no alternative denominator within the paper's own counts reproduces 73.8. Missing age data would require a disclosure the paper does not give.

The precheck count-percentage lead for "MMSE missing, 3,205 (18.3%)" was checked against 4,732 and does not fit that base (67.7%). The printed 18.3% is 3,205 of 17,560 initial panel visits, and the ADAS (29.3%) and FDG (36.2%) rows use the same base. The lead is a false positive for the printed denominator, and the three rows are sealed as a contingency check.

The following items were not sealed. Each is listed with the reason.

- Incidence rate ratio against crude rates. The crude ratios from the printed rates are 17.12/2.31 = 7.41 for AD (printed IRR 3.79, CI 2.94 to 4.88) and 27.39/12.48 = 2.20 for MCI (printed 1.43, CI 1.21 to 1.68). The text does not say whether the ratios are adjusted, so the comparison depends on an unstated model and is unsealed.
- "Four-fold" and "4.1-fold higher relative risk" for AD conversion (Results and Discussion). The source is Supplementary Table S2, which was not retrieved; the figure also differs from the printed 3.79.
- "1.5-fold higher risk for any cognitive decline" (Results). The hazard ratio printed for cognitive decline is 2.17; the outcome and measure for the 1.5 figure are not stated.
- 32.7% of cognitively normal participants remaining stable (Discussion). The pathway percentages 16.0, 30.2 and 42.9 weighted by tertile sizes 225, 421 and 490 give 373 of 1,136 = 32.8%. The pathway denominators are not printed in the main text, so the comparison is unsealed.
- Participants excluded (3,047). This equals 4,732 - 1,685 (MMSE sample). The ADAS sample implies 3,054. The paper does not say which analysis the count refers to.
- Tertile groups. Sizes 490, 421 and 225 are 43%, 37% and 20% of 1,136. Tertile cut points are not stated.
- FDG z-score standardization. Group means 0.31, -0.41 and -1.18 weighted by group size give +0.02 rather than 0. FDG is missing for 36.2% of visits, and FDG-available denominators are not printed.
- "Seven per 100 person-years" for the number needed to treat (Discussion). The Results print 6.8 and 6.7. This is a rounding statement and is not a finding.
- Predicted annual slopes (-1.600, -0.108, +3.589, +0.399) and the high-versus-low differences (1.492 and 3.190) were recomputed by hand from the printed coefficients and match. No separate CI is printed for the differences.

## Limitations & Scope of Verdict

The verdict covers the main text, the abstract, Table 1 and the reported values in the Results. The supplementary tables (S1 to S7) were not retrieved, and the figures were not read as images. The AUC, Brier, sensitivity and specificity values depend on the supplement and on the figures, so they are not verified beyond their consistency with the printed Results text. The ADNI data were not accessed. The one kernel failure concerns the overall mean age in Table 1 and does not alter the mixed-model, survival or incidence findings.

Counts in this section were taken from the sealed checks: 19 checks sealed, 18 reproduce, 1 fails.
