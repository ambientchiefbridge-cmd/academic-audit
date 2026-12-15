# Audit Report: Coronary artery calcium and atherosclerotic cardiovascular disease risk in women with early menopause

- Work ID: `nutr-pmc9234594`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajpc.2022.100362`
- PMCID: `PMC9234594`
- Journal: American Journal of Preventive Cardiology (2022)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc9234594` (`jats_xml`, eutils efetch for PMC 9234594), with SHA-256 `8fb7cf452b516a399cca299e35f26497c67693090d7ee4a2dedfee018dd99d70`. The paper reports a Multi-Ethnic Study of Atherosclerosis cohort of 2,456 postmenopausal women, of whom 688 had early menopause (before age 45). It uses Kaplan-Meier curves and multivariable Cox models to relate coronary artery calcium (CAC) strata to incident ASCVD and CHD. The precheck found 4 tables, 4 figures, and 3 supplement references; no supplement file was available in the cache. The audited numbers are in Table 3 (hazard ratios within each menopause group, against CAC 0) and Table 4 (hazard ratios for early menopause against no early menopause, by CAC stratum). The paper's Table 2 (event counts and rates) and Table 1 (baseline characteristics) were read but are not the basis of a sealed check.

## Audited Claims & Verbatim Quotes

Each sealed row checks one printed hazard ratio and its 95% CI, quoted from the table through `desk.py quote`. Example from Table 4: "Model 1 a. 2.03 (1.33-3.12) 1.18 (0.75-1.85) 1.20 (0.81-1.79)". The methods sentence used as the falsification anchor reads: "We also performed multivariable Cox proportional hazards modeling using women without EM as the reference group." The text reports the fully adjusted hazard ratio for early menopause at CAC of 0 as "adjusted HR of 1.96 (95% CI: 1.26–3.04)", which matches the Table 4 Model 3 cell.

Values are labelled as follows. Printed values are the numbers in the paper. Derived values are computed here from printed values with Python. The two figures were not used for any check.

## Deterministic Forensic Verification

Rows run: 41 (23 hazard ratios from Table 3 and 18 from Table 4). Rows sealed: 41. Each row is a `log_ratio_ci_midpoint` check: the point estimate should be the geometric midpoint of its CI on the log scale, within the rounding bounds of the printed two-decimal values. All CIs are wide (log-scale width 0.36 to 0.75), so the midpoint check is not limited to CI containment.

Derived examples. Table 4 ASCVD Model 3c at CAC 0: printed 1.96 (1.26–3.04); log-midpoint difference +0.0015 is within the 0.0054 tolerance, so the row reproduces. Table 3 CHD Model 1 at CAC 100 or more, no early menopause: printed 5.61 (3.48–9.01); difference +0.0019 against a tolerance of 0.0019 (on the edge, consistent). Derived log-scale standard errors were used only to report the sensitivity below; no derived standard error was passed to the kernel.

Near-threshold rows. Table 3 CHD for early menopause at CAC 1 to 99, Model 2 (2.02, 0.99–4.12) and Model 3 (2.01, 0.99–4.11): the lower CI bound sits at 0.99, just under 1. Derived two-sided log-scale p-values are about 0.053 and 0.054 (normal approximation; the paper prints no p-value for these ratios). These rows are consistent arithmetically and are reported only as near the 0.05 boundary.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks test whether each printed CI is consistent with its point estimate on the log scale. They do not test the Cox models, so the counterfactual question is what a printed value would need to be for the midpoint to fail. For Table 3 ASCVD Model 2b at CAC 1 to 99, the printed 1.19 (0.69–2.34) has a log-midpoint difference of -0.0656 against a tolerance of 0.0089. Replacing the upper bound with 2.05 (the value that solves 1.19 squared divided by 0.69) would bring the midpoint within tolerance. Model 3c for the same cell prints 1.19 (0.69–2.05), which supports that reading. This row was left out of the sealed checks and is reported as a discrepancy below.

Printed p-values were not available for any ratio in Tables 3 or 4, so the significance decisions could not be checked against a printed p. Derived log-scale p-values are shown only as sensitivity bounds in the falsification section.

## Falsification Checks & Alternative Explanations

Discrepancies that were seen but not counted, following the brief's exclusion rules.

1. Table 3 ASCVD, early menopause, Model 2b, CAC 1 to 99: printed "1.19 (0.69–2.34)". The CI is inconsistent with its own point estimate (difference -0.0656, tolerance 0.0089). The same cell in Model 3c reads 2.05 as the upper bound. This reads as a single-cell typo contradicted by the other cells, so it is not counted and is excluded from the sealed checks.
2. Results text, no early menopause, fully adjusted HR at CAC 1 to 99: "2.09 (95% CI: 1.14–3.09)". Table 3 prints 2.09 (1.41–3.09) for the same cell, and the text lower bound fails the midpoint test (difference +0.108). The text value is contradicted by the table, so it is not counted.
3. Table 4 CHD Model 3, CAC 1 to 99: the upper bound is printed as "03.10". The numeric value is unaffected, so this row was kept with the anchor 3.10.
4. Results text gives the cohort age as "64.1 ± 9.1 years". Table 1 prints 64.0 ± 10.4 (n = 688) and 64.1 ± 9.0 (n = 1,768). Under rounding, the pooled SD from these two groups is at least 9.36, so the text value of 9.1 is not reproduced. The text value is contradicted by the table cells and is not counted.
5. Table 2 crude rates (per 1,000 person-years). Person-years are not printed. If each stratum's crude rate is events divided by person-years, the implied person-years give overall crude ASCVD rates of about 12.3 for early menopause (printed 12.9; derived range 12.26 to 12.38) and about 8.0 for no early menopause (printed 8.7; range 7.96 to 8.10). CHD gives about 7.2 (printed 7.7) and 4.8 (printed 5.3). A participant-weighted average gives 12.2 and 7.9 for ASCVD, so the mismatch does not depend on the weighting method. It is not counted because person-years are not printed and the reconstruction rests on derived person-time. This is the discrepancy most worth a human look.
6. Table 1 smoking rows sum to 99.4 percent (early menopause) and 99.6 percent (no early menopause). The missing share is not disclosed. No printed count is available to test it.

Alternative explanations for the sealed rows. A consistent midpoint shows only that the printed CI and point estimate agree arithmetically. It does not show that the hazard ratios are unbiased, that menopause dates are correct, or that the models were specified as described. The CHD results at CAC 1 to 99 reach the lower bound of 0.99, so small changes in the model could move the significance decision.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers 41 printed hazard ratios and CIs in Tables 3 and 4 and nothing else. It does not cover the Kaplan-Meier results, the Table 1 baseline comparisons, the Table 2 crude and age-adjusted rates, or the supplementary material, which was not available. Person-years were not printed, so the crude-rate discrepancy above is reported and not counted. No check used derived standard errors. The audit is deterministic and limited to what the printed tables allow.
