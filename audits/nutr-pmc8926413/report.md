# Audit Report: Comparative analysis of the risks of hospitalisation and death associated with SARS-CoV-2 omicron (B.1.1.529) and delta (B.1.617.2) variants in England: a cohort study

- Work ID: `nutr-pmc8926413`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00462-7`
- PMCID: `PMC8926413`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the national cohort study by Nyberg and colleagues comparing hospitalisation and mortality risks for SARS-CoV-2 omicron versus delta cases in England between Nov 29, 2021, and Jan 9, 2022, published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)00462-7`, PMCID `PMC8926413`). The canonical source anchor is the JATS XML full text (`pmc_pmc8926413`), recorded with its SHA-256 hash in `source_snapshot.json`. No clinical trial registry identifier applies because this is a retrospective observational surveillance cohort study.

The JATS XML contains zero embedded tables and three figures; all numerical cohort totals, reinfection proportions, and primary and secondary adjusted hazard ratios (HRs) are reported directly in the Abstract and Results prose.

## Audited Claims & Verbatim Quotes

The audited claims are the included cohort counts and reinfection percentages in Results and four principal adjusted HRs with 95% confidence intervals (CIs). The Results report `4 135 347` detected COVID-19 cases in England during the inclusion window, of which `1 516 702 (37%)` had variant classification data and met inclusion criteria, comprising `448 843` delta cases (`5983 [1·3%]` reinfections) and `1 067 859` omicron cases (`102 957 [9·6%]` reinfections).

For primary severity endpoints comparing omicron with delta, the Results report an adjusted HR of `0·56 (0·54–0·58)` for hospital attendance including admissions, `0·41 (0·39–0·43)` for hospital admission within 14 days, and `0·31 (0·26–0·37)` for death within 28 days. In the secondary analysis of breakthrough hospitalisation, the Results report an adjusted HR of `0·22 (95% CI 0·20–0·24)` for hospital admission 8–11 weeks after an mRNA booster dose relative to unvaccinated cases. The Methods specify stratified Cox proportional hazards regression in R version 4.1.12.

## Deterministic Forensic Verification

Five deterministic checks were executed on the cohort counts and primary adjusted HRs:

1. `chk-cohort-reinfection-counts` (`contingency`). Delta cases (`448,843`) plus omicron cases (`1,067,859`) sum to `1,516,702`, matching the stated total cohort size exactly. Reinfection proportions `5,983 / 448,843 = 1.333%` and `102,957 / 1,067,859 = 9.641%` reproduce the printed `1.3%` and `9.6%` at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-hr-hospital-attendance` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Printed HR `0.56 (0.54-0.58)` yields geometric midpoint `0.5596`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-hr-hospital-admission` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Printed HR `0.41 (0.39-0.43)` yields geometric midpoint `0.4095`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-hr-death-28d` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Printed HR `0.31 (0.26-0.37)` yields geometric midpoint `0.3102`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-hr-booster-8-11w` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Printed HR `0.22 (0.20-0.24)` yields geometric midpoint `0.2191`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under standard asymptotic Wald confidence interval construction for Cox proportional hazards models, the point estimate on the log-HR scale lies at the arithmetic midpoint of the lower and upper log bounds, so the ratio must equal the geometric mean of the printed bounds within two-decimal rounding (`±0.005`). Across all four tested HRs, the absolute difference between the printed point estimate and the geometric midpoint of the printed 95% CI bounds ranges from `0.0002` (`0.31` vs `0.3102`) to `0.0009` (`0.22` vs `0.2191`), well within two-decimal rounding bounds. In addition, the cohort inclusion fraction `1,516,702 / 4,135,347 = 36.677%` rounds cleanly to the printed `37%`.

## Falsification Checks & Alternative Explanations

All remaining text-reported HRs in the Abstract and Results—including hospital attendances with in-stay diagnoses (`0.59 [0.57-0.61]`, midpoint `0.5897`), `<10` years admission (`1.10 [0.85-1.42]`, midpoint `1.0986`), `60–69` years (`0.25 [0.21-0.30]`, midpoint `0.2510`), `>=80` years (`0.47 [0.40-0.56]`, midpoint `0.4733`), unvaccinated admission (`0.30 [0.28-0.32]`, midpoint `0.2993`), and past-infection protection in vaccinated (`0.47 [0.32-0.68]` for death, `0.96 [0.88-1.04]` for admission) and unvaccinated (`0.55 [0.48-0.63]` for admission, `0.18 [0.06-0.57]` for death) cases—were also screened and all satisfy log-scale midpoint symmetry within rounding.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers cohort count conservation, reinfection percentages, and log-scale CI midpoint symmetry of the printed HRs in the main text. Because the JATS file contains no tables and the external appendix PDFs and linked UKHSA/NHS individual-level datasets were not examined, raw Cox regression fits, unprinted subgroup counts, and figure-only estimates were not recomputed. Precheck reference checks returned HTTP 429 and were skipped.
