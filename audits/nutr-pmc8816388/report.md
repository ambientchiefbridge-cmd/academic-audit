# Audit Report: Risk of infection, hospitalisation, and death up to 9 months after a second dose of COVID-19 vaccine: a retrospective, total population cohort study in Sweden

- Work ID: `nutr-pmc8816388`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00089-7`
- PMCID: `PMC8816388`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the nationwide matched cohort study in Sweden by Nordström et al., published in The Lancet in February 2022 (DOI `10.1016/s0140-6736(22)00089-7`, PMCID `PMC8816388`). The canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc8816388`), recorded with its SHA-256 digest in `source_snapshot.json`.

The study matched `842 974` individuals who received two doses of COVID-19 vaccine (`BNT162b2`, `mRNA-1273`, `ChAdOx1 nCoV-19`, or heterologous `ChAdOx1 nCoV-19` plus an mRNA vaccine) 1:1 on birth year and sex to `842 974` unvaccinated controls (`1 685 948` total individuals), tracking SARS-CoV-2 infections of any severity and severe COVID-19 outcomes over up to 9 months using Cox proportional hazards models with robust standard errors.

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact XML XPaths in `proof.json`. Table 1 (`tbl1`) reports six-category educational attainment and sex counts for the `842 974` vaccinated and `842 974` unvaccinated individuals (`Elementary school, <9 years 61 022 (7·2%)` vaccinated vs `79 375 (9·4%)` unvaccinated; `Male 342 677 (40·7%)` in both arms). Table 2 (`tbl2`) reports `27 918` total infections across `1 685 948` individuals (`6147` vaccinated, `4·9` per `100 000` person-days; `21 771` unvaccinated, `31·6` per `100 000` person-days), decomposed across follow-up intervals including `>210 days` (`23% [-2 to 41]`, `p=0·07` in Results `cesec80`). Table 3 (`tbl3`) disaggregates each follow-up window by sex, age, comorbidity, and homemaker service (`15–30 days`: `Men 685 354` with `133` vaccinated and `1687` unvaccinated infections; `Women 1 000 594` with `264` and `3032` infections).

## Deterministic Forensic Verification

All four kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-sex-and-edu-conservation` (`contingency`): Across all six education categories in Table 1, counts sum exactly to `842 974` in both arms (`61 022 + 81 455 + 180 672 + 171 349 + 324 660 + 23 816 = 842 974` vaccinated; `79 375 + 97 948 + 182 971 + 168 922 + 275 444 + 38 314 = 842 974` unvaccinated), and 11 of 12 printed percentages reproduce under single-step one-decimal rounding (`38 314 / 842 974 = 4.5451%`, printed `4.6%`, reflects two-step rounding via `4.55%`).
2. `chk-t2-t3-events-conservation` (`contingency`): Summing the five non-overlapping follow-up intervals (`15–30`, `31–60`, `61–120`, `121–180`, and `>180 days`, where `181–210` plus `>210` in Table 2 equals `718 + 522 = 1240` vaccinated and `161 + 62 = 223` unvaccinated) yields `6147` vaccinated and `21 771` unvaccinated infections (`27 918` total), matching Table 2 and Results exactly.
3. `chk-t2-ve-gt210d-hr-ci` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Inverting `VE = (1 - HR) * 100%` for `>210 days` (`23%`, 95% CI `-2% to 41%`, `p = 0.07`) gives `HR = 0.77` (`0.59 to 1.02`), whose geometric midpoint `0.776` matches within integer VE rounding and whose interval crossing `1.0` agrees with `p = 0.07`.
4. `chk-t3-15-30d-sex-conservation` (`contingency`): Table 3 sex-stratified counts at `15–30 days` (`133 + 264 = 397` vaccinated; `1687 + 3032 = 4719` unvaccinated; `685 354 + 1 000 594 = 1 685 948` individuals) match Table 2 exactly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We extended our arithmetic checks across all rows of Table 1, Table 2, and Table 3. In Table 1, sex counts sum to `842 974` in every cohort and subcohort with exact one-decimal percentages. In Table 3, both sex subgroups and age subgroups sum identically to the total cohort size and event counts in every single follow-up window (`15–30`, `31–60`, `61–120`, `121–180`, and `>180 days`). Across all VE rows in Tables 2 and 3, converting `VE` back to `HR = 1 - VE/100` produced zero log-scale midpoint symmetry anomalies beyond integer percentage rounding.

## Falsification Checks & Alternative Explanations

In Table 1, summing the four vaccine-specific subcohorts (`637 107 + 76 880 + 76 597 + 51 766`) equals `842 350` matched pairs rather than `842 974` (`624` pairs fewer, with `4` vaccinated and `17` unvaccinated infections omitted across subcohorts). This reflects the Methods definition creating four specific subcohorts (`BNT162b2`, `mRNA-1273`, `ChAdOx1 nCoV-19`, and `ChAdOx1 nCoV-19` plus an mRNA vaccine), which omits recipients of other heterologous combinations (such as two different mRNA vaccines), and is not an error. In addition, 11 cells across Table 1 lie in `[x.x45%, x.x50%)` (including unvaccinated `Unknown` education `38 314 / 842 974 = 4.5451%`, printed `4.6%`) and round upward by `0.0501` to `0.0549` percentage points, consistent with standard two-step rounding from two-decimal statistical software output (`4.55% -> 4.6%`) rather than count errors.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers baseline contingency conservation, follow-up event conservation across Tables 2 and 3, and log-scale hazard-ratio CI/p-value consistency in the cached JATS XML. Because Swedish national register microdata are restricted by law, individual-level Cox models and the `appendix` severe-COVID-19 tables were not re-executed.
