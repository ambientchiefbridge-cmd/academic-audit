# Audit Report: Effectiveness of mRNA BNT162b2 COVID-19 vaccine up to 6 months in a large integrated health system in the USA: a retrospective cohort study

- Work ID: `clin-pmc8489881`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02183-8`
- PMCID: `PMC8489881`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2021 retrospective cohort study of BNT162b2 COVID-19 vaccine effectiveness in Kaiser Permanente Southern California (KPSC) by Tartof and colleagues in The Lancet (DOI 10.1016/s0140-6736(21)02183-8), classed under `clinical-trials` with 985 recorded citations. The canonical anchors are the NCBI PMC JATS full-text XML (`pmc_pmc8489881`) and the ClinicalTrials.gov record `NCT04848584` (`ctgov_nct04848584`), both recorded with SHA-256 digests in `source_snapshot.json`.

Among 4,920,549 KPSC members assessed for eligibility between December 14, 2020, and August 8, 2021, 3,436,957 fulfilled inclusion criteria (`3,252,916` uninfected and `184,041` infected with SARS-CoV-2, of whom `12,130` were admitted to hospital).

## Audited Claims & Verbatim Quotes

Five claims from the baseline Table, Results, Methods, and registry link were anchored verbatim:

1. Table 1 sex counts by infection status: `"1 552 606 (47·7%) 84 788 (46·1%) 6608 (54·5%) 1 637 394 (47·6%)"`.
2. Table 1 age counts by infection status: `"Total (N=3 436 957) Age, years 12-15 104 918 (4·6%) ... 192 999 (5·9%) 8623 (4·7%)"`.
3. Overall adjusted vaccine effectiveness against infection: `"adjusted vaccine effectiveness of 73% (95% CI 72-74) against SARS-CoV-2 infections"`.
4. Adjusted vaccine effectiveness against the delta variant: `"vaccine effectiveness against infection with the delta variant for the fully vaccinated was 75% (95% CI 71-78)"`.
5. Registry link and study-design disclosure: `"This study was registered with ClinicalTrials.gov , NCT04848584"` and `"The test-negative design described in the study protocol will be performed in future work"`.

## Deterministic Forensic Verification

Five deterministic checks were run with the repository forensic verifiers:

1. `chk-t1-sex-by-infection` (`contingency`). Sex counts across uninfected (`1,552,606` male, `1,700,146` female, `164` other or unknown) and infected (`84,788` male, `99,249` female, `4` other or unknown) sum to the printed row totals (`3,252,916` and `184,041`), column totals (`1,637,394`, `1,799,395`, `168`), grand total (`3,436,957`), and 1-decimal percentages (`47.7%`, `52.3%`, `46.1%`, `53.9%`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-age-by-infection` (`contingency`). Age-band counts (`12-15`, `16-44`, `45-64`, `>=65`) across uninfected (`192,999`, `1,417,518`, `990,866`, `651,533`) and infected (`8,623`, `90,303`, `60,377`, `24,738`) reproduce every printed column total, row total, grand total (`3,436,957`), and audited percentage. Verdict: `REPRODUCED_CLEAN`.
3. `chk-ve-infection-overall` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Transforming `VE = 73% (95% CI 72-74)` via `HR = 1 - VE` yields `HR 0.27 (0.26 to 0.28)`. The geometric midpoint of `0.26` and `0.28` is `0.2698`, matching `0.27` at 2 decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-ve-delta-infection` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Transforming `VE = 75% (95% CI 71-78)` yields `HR 0.25 (0.22 to 0.29)`. The geometric midpoint is `0.2526`, falling inside the 2-decimal rounding interval `[0.245, 0.255]`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct04848584` (`registry_diff`). `NCT04848584` is an observational study first submitted on `2021-03-30`, 46 days before the recorded `2021-05-15` start date. Its cohort design outcome matches `VE = 1 - HR`, and the Methods explicitly explain that the test-negative arm in the protocol will be reported separately. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 partitions the `3,436,957` cohort across two independent margins: four vaccination status columns (`2,290,189 + 27,274 + 76,205 + 1,043,289 = 3,436,957`) and two mutually exclusive infection status columns (`3,252,916 + 184,041 = 3,436,957`), while hospital admissions (`12,130`) are a nested subset of infected cases (`12,130 / 184,041 = 6.59%`, matching `6.6%`). Vaccine effectiveness estimates derived from Cox proportional hazards models transform monotonically via `HR = 1 - VE`, keeping log-scale symmetry preserved within integer percentage rounding (`+/-0.5` percentage points).

## Falsification Checks & Alternative Explanations

We checked the `NCT04848584` enrollment value of `1` against the `3,436,957` EHR cohort. In ClinicalTrials.gov observational records for large health-system EHR protocols, `1` functions as a placeholder entry rather than an analysed sample size; furthermore, the paper discloses both its exact KPSC cohort construction (`4,920,549` assessed, `3,436,957` eligible) and the deferral of the protocol's test-negative analysis to future work. Because this is an observational cohort study rather than a clinical trial, retrospective-trial-registration flags do not apply, and submission preceded the `2021-05-15` registry start date.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the five checks in `proof.json`. Patient-level time-varying Cox models, whole-genome sequencing subgroup tables in the appendix, and sensitivity analyses for unvaccinated subcohorts (`1,010,516` mRNA-1273, `109,911` Ad26.COV2.S, `2,972` other/mixed, `1,166,790` unvaccinated, summing to `2,290,189`) were not re-estimated from raw EHR records.
