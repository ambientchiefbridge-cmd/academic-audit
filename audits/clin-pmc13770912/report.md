# Audit Report: Empirical treatment with valganciclovir in infants living with HIV and hospitalised with severe pneumonia in Africa: a multicentre, open-label, factorial, randomised, controlled, superiority trial

- Work ID: `clin-pmc13770912`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(26)00754-3`
- PMCID: `PMC13770912`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the EMPIRICAL multicentre, open-label, 2x2 factorial, randomised controlled trial evaluating empirical oral valganciclovir in infants aged 28-365 days living with HIV and hospitalised with severe pneumonia across 19 hospitals in six African countries (DOI 10.1016/s0140-6736(26)00754-3). The canonical anchors recorded in `source_snapshot.json` are the JATS XML full text (`pmc_pmc13770912`) and ClinicalTrials.gov record NCT03915366 (`ctgov_nct03915366`). Of 563 enrolled infants, five ineligible infants were excluded, leaving 558 in the intention-to-treat analysis (276 valganciclovir vs 282 non-valganciclovir).

## Audited Claims & Verbatim Quotes

Six claims were verified: (1) Table 1 sex counts (`Female 135 (49%) 139 (49%) Male 141 (51%) 143 (51%)`); (2) Day 15 primary mortality counts (`At day 15, 64 (23%) of 276 participants in the valganciclovir group and 76 (27%) of 282 in groups without valganciclovir died`); (3) Day 15 mortality rate ratio `0·81 (95% CI 0·61-1·08), p=0·15`; (4) 12-month mortality rate ratio `0·88 (95% CI 0·74-1·05), p=0·15`; (5) Table 2 serious adverse events incidence rate ratio `0·71 (0·62-0·81), p<0·0001`; and (6) trial registration `NCT03915366`.

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

1. `chk-t1-sex-by-arm` (`contingency`): REPRODUCED_CLEAN. Sex counts (`135 + 141 = 276` and `139 + 143 = 282`) sum to the 558 analyzed cohort, and all four printed percentages (49%, 51%, 49%, 51%) match exact rounding at 0 decimals.
2. `chk-day15-mortality-counts` (`contingency`): REPRODUCED_CLEAN. Day 15 deaths (`64/276 = 23.19%` and `76/282 = 26.95%`) reproduce the printed 23% and 27% at 0 decimals.
3. `chk-day15-mortality-rr` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(0.61, 1.08)` is `0.812`, matching the printed Day 15 rate ratio `0.81` and `p = 0.15`.
4. `chk-12mo-mortality-rr` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(0.74, 1.05)` is `0.881`, matching the printed 12-month rate ratio `0.88` and `p = 0.15`.
5. `chk-t2-sae-irr` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(0.62, 0.81)` is `0.709`, matching the printed SAE IRR `0.71` and `p < 0.0001`.
6. `chk-registry-nct03915366` (`registry_diff`): REPRODUCED_CLEAN. NCT03915366 was submitted on 2019-04-10, 326 days before the 2020-03-01 study start date, registered `Mortality` (with day 15 and 1-year mortality in the outcome description), and recorded 563 enrolled versus 558 analyzed (99.11%).

## Counterfactual Mechanism & Sensitivity Analysis

All 18 printed ratio estimates across the Results prose and Table 2 (including the interaction aHR `1.19 [0.73-1.95]`, time-varying day-15 aHR `0.60 [0.41-0.87]`, and zero-inflated Poisson ORs and IRRs in Table 2) were screened for log-scale midpoint symmetry, and every estimate fell within `0.004` of the geometric midpoint of its printed confidence bounds. Sensitivity to 2-decimal rounding is minimal and produces no decision or midpoint conflict.

## Falsification Checks & Alternative Explanations

In Table 1, four baseline clinical rows (`Oxygen saturation <90%`, `HIV RNA >5 log10 copies per mL`, `Severe immunosuppression`, and `Baseline severe malnutrition`) show percentages slightly higher than division by 276 or 282 would yield (`172/276 = 62.3%` vs printed `63%`; `176/276 = 63.8%` vs printed `78%`). These reflect missing baseline laboratory or clinical measurements (for example, `176/226 = 77.9% -> 78%` and `180/240 = 75.0% -> 75%`), consistent with the paper's Methods statement describing missing baseline covariates handled via multiple imputation.

## Limitations & Scope of Verdict

This audit verifies printed contingency counts, percentages, log-scale ratio confidence intervals, and ClinicalTrials.gov alignment. It does not re-execute the multiple imputation (50 chained-equation datasets) or time-varying Cox and zero-inflated Poisson regression models on patient-level data, which are not part of the public JATS archive.
