# Audit Report: Extracorporeal membrane oxygenation support in COVID-19: an international cohort study of the Extracorporeal Life Support Organization registry.

- Work ID: `nutr-pmc7518880`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)32008-0`
- PMCID: `PMC7518880`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target work is the international cohort study of 1,035 patients with COVID-19 supported with extracorporeal membrane oxygenation (ECMO) in the Extracorporeal Life Support Organization (ELSO) Registry across 213 centres in 36 countries, published in The Lancet in 2020 (DOI `10.1016/s0140-6736(20)32008-0`, cited 678 times). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7518880`), hashed with SHA-256 in `source_snapshot.json`. No ClinicalTrials.gov identifier is present because the study is an observational registry cohort analysis. Crossref metadata records a linked Department of Error (`10.1016/S0140-6736(20)32082-1`). The JATS XML contains three main tables (Table 1 baseline characteristics, Table 2 pre-ECMO supportive care, and Table 3 patient status and complications) and three figure captions.

## Audited Claims & Verbatim Quotes

Six quantitative claims were anchored to verbatim strings in the Results section (`.//sec[@id='cesec70']`), Table 1 (`.//table-wrap[@id='tbl1']`), and Table 3 (`.//table-wrap[@id='tbl3']`), paired with the Cox model anchor in Methods (`.//sec[@id='cesec20']`): "we fit a Cox proportional hazards model for the primary outcome of death".

1. Cohort screening flow: "In the ELSO Registry, 1093 patients aged 16 years or older with confirmed COVID-19 received ECMO support from Jan 16 to May 1, 2020. 57 patients were excluded because there was not a completed COVID-19 addendum (appendix pp 20, 32). One patient had a previous ECMO run before diagnosis of COVID-19, leaving 1035 patients for analysis."
2. Table 1 sex distribution: "Sex ‡ Male 764 (74%) 572 (74%) Female 269 (26%) 206 (26%)".
3. Table 3 patient disposition: "Patient status at study completion Discharged alive to home or acute rehabilitation centre 311 (30%) 262 (34%) Discharged alive to long-term acute care centre or unspecified location 101 (10%) 79 (10%) Discharged to another hospital 176 (17%) 97 (12%) Remain in the hospital (discharged from ICU) 11 (1%) 10 (1%) Remain in the ICU 56 (5%) 40 (5%) In-hospital death 380 (37%) 291 (37%)".
4. Cox hazard ratio for venoarterial ECMO: "associated with in-hospital mortality (HR 1·89, 95% CI 1·20–2·97; figure 3 )."
5. Cox hazard ratio for age 70 years or older: "relative to patients aged 16–39 years (HR 3·07, 95% CI 1·58–5·95);"
6. Cox hazard ratio for PaO2:FiO2 per doubling: "associated with lower mortality (HR 0·68 per doubling, 95% CI 0·57–0·81)."

## Deterministic Forensic Verification

Six kernel checks were executed against the SHA-256-verified XML:

1. `chk-cohort-eligibility` (`supplement_conservation`, mode `denominator_conservation`). Screened patients (`1093`) partition cleanly into `1035` analyzed, `57` excluded for missing addendum, and `1` excluded for prior ECMO (`1035 + 57 + 1 = 1093`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-sex-by-ards` (`contingency`). Using footnote `‡` denominators (`1033` full cohort, `778` ARDS venovenous subset), male (`764` and `572`) and female (`269` and `206`) counts sum to `1033` and `778` and reproduce `74%` and `26%` at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-status-by-ards` (`contingency`). All six disposition rows sum to `1035` in the full cohort and `779` in the ARDS cohort, and all twelve printed percentages reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-hr-va-ecmo` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `1.20` and `2.97` is `1.8879`, matching printed `1.89`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-hr-age-70` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `1.58` and `5.95` is `3.0661`, matching printed `3.07`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-hr-pao2-fio2` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `0.57` and `0.81` is `0.6795`, matching printed `0.68`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining count-percentage cells across Tables 1, 2, and 3 were inspected against their footnote-specified denominators (`n = 1033` and `777` for co-infection, `n = 1003` and `756` for tracheostomy, `n = 983` and `738` for complications, and column-specific `N` values in Table 2). Every printed percentage reproduces at its reported decimal precision once the declared missing-data denominators are used. The fourth Cox model ratio printed in Results, hospital ECMO volume (`HR 0.96 per doubling, 95% CI 0.90–1.03`), yields a geometric midpoint of `0.9628`, likewise matching `0.96`.

## Falsification Checks & Alternative Explanations

Naive division by `1035` or `779` for Table 1 sex (`572/779 = 73.43%`), Table 1 no co-infection (`646/1035 = 62.42%`), and Table 3 tracheostomy (`444/1035 = 42.90%`, `353/779 = 45.31%`) would produce apparent rounding gaps of `0.6` to `1.7` percentage points. Checking the table footnotes resolves every case: sex is missing in `2` full-cohort and `1` ARDS-cohort patients (`572/778 = 73.52% -> 74%`), co-infection in `2` and `2`, and tracheostomy in `32` and `23` (`444/1003 = 44.27% -> 44%`, `353/756 = 46.69% -> 47%`).

## Limitations & Scope of Verdict

This audit verifies internal count conservation, Table 1–3 percentage arithmetic against footnote denominators, and Cox hazard ratio log-scale symmetry in the cached JATS XML. It does not re-estimate the competing-risks cumulative incidence curves or multivariable Cox regression on individual ELSO Registry records, and does not inspect the PDF supplement. One minor formatting omission was noted in Table 1 (`Bacterial pneumonia 337 (33)` omits the `%` symbol) without affecting numeric consistency. Crossref reference checking returned HTTP 429 during precheck.
