# Audit Report: Efficacy and safety of an inactivated whole-virion SARS-CoV-2 vaccine (CoronaVac): interim results of a phase 3 trial in Turkey

- Work ID: `clin-pmc8266301`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01429-x`
- PMCID: `PMC8266301`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the interim analysis of the phase 3, double-blind, randomised, placebo-controlled trial of CoronaVac in Turkey reported by Tanrıöver et al. in *The Lancet* (2021; DOI `10.1016/s0140-6736(21)01429-x`). Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML full text (`pmc_pmc8266301`, which incorporates the Jan 27, 2022 online correction) and ClinicalTrials.gov record `NCT04582344` (`ctgov_nct04582344`).

Between Sept 15, 2020, and Jan 6, 2021, `11 303` volunteers were screened and `10 218` were randomly allocated (`6650` vaccine, `3568` placebo) across 24 centres. Four participants older than 59 years were excluded for protocol violation, leaving `10 214` in the intention-to-treat population (`6646` vaccine, `3568` placebo) and `10 029` in the per-protocol population (`6559` vaccine, `3470` placebo).

## Audited Claims & Verbatim Quotes

Six deterministic checks cover ClinicalTrials.gov registration alignment, per-protocol symptomatic COVID-19 case counts, vaccine efficacy confidence intervals converted to incidence rate ratios (`IRR = 1 - VE`), Table 1 baseline demographics, and intention-to-treat safety comparisons:

1. Registry link (`cesec70`): `"This study is registered with ClinicalTrials.gov ( NCT04582344 )."`; primary outcome (`cesec60`): `"The primary outcome was the incidence of symptomatic COVID-19 cases confirmed by RT-PCR at least 14 days after the second dose of vaccination"`.
2. Per-protocol symptomatic COVID-19 cases (`cesec90`): `"nine were reported in the vaccine group (n=6559; 31·7 cases [14·6-59·3] per 1000 person-years) and 32 in the placebo group (n=3470; 192·3 cases [135·7-261·1] per 1000 person-years)"`.
3. Primary vaccine efficacy (`cesec90`): `"yielding a vaccine efficacy of 83·5% (95% CI 65·4-92·1; p<0·0001)"`.
4. Secondary first-dose efficacy between days 14 and 27 (`cesec90`): `"efficacy 46·4% [0·4-71·2], p=0·0486"`.
5. Table 1 (`tbl1`) age distribution: `"18-44 3259 (49·0%) 1764 (49·4%) 45-59 3387 (51·0%) 1804 (50·6%)"`.
6. Overall adverse events (`cesec90`): `"3845 adverse events were reported among 1862 participants (1259 [18·9%] in the vaccine group and 603 [16·9%] in the placebo group, p=0·0108"`.

## Deterministic Forensic Verification

All six checks returned `REPRODUCED_CLEAN`:

1. `chk-registry-nct04582344` (`registry_diff` -> `REPRODUCED_CLEAN`): ClinicalTrials.gov record `NCT04582344` lists start date `2020-09-14` and first submission `2020-10-01` (`17` days, below the 90-day retrospective threshold), actual enrollment `10 214` matching `6646 + 3568`, and primary outcome `"Protection Indexes of Two Vaccine Doses For Symptomatic COVID-19"` at `2 weeks after the second dose`.
2. `chk-primary-covid19-pp` (`contingency` -> `REPRODUCED_CLEAN`): Per-protocol counts (`9/6559` vs `32/3470`) sum to `41` cases across `10 029` participants and yield two-sided Fisher exact `p = 4.20e-08` (Pearson chi-squared `p = 2.03e-09`), matching `p < 0.0001`.
3. `chk-ve-primary-irr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`): Converting `VE = 83.5% (95% CI 65.4–92.1)` via `IRR = 1 - VE` yields `0.165 (0.079–0.346)`, matching the person-year rate ratio `31.7 / 192.3 = 0.1648`. Its geometric midpoint is `0.1653` (`asymmetry_z = 0.0053`), matching `0.165`.
4. `chk-ve-dose1-irr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`): Converting `VE = 46.4% (95% CI 0.4–71.2)` gives `IRR = 0.536 (0.288–0.996)` with geometric midpoint `0.5356` (`asymmetry_z = 0.0025`) and implied Wald `p = 0.0488`, matching `p = 0.0486`.
5. `chk-t1-age-itt` (`contingency` -> `REPRODUCED_CLEAN`): Age-stratum counts sum to `6646` and `3568` (`5023` aged `18–44` and `5191` aged `45–59`; `10 214` total), and all four percentages reproduce at one decimal place.
6. `chk-safety-any-ae` (`contingency` -> `REPRODUCED_CLEAN`): Any adverse event counts (`1259/6646 = 18.94% -> 18.9%`; `603/3568 = 16.90% -> 16.9%`) sum to `1862` participants and yield uncorrected chi-squared `p = 0.010765` (Fisher exact `p = 0.010676`), matching `p = 0.0108`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A full programmatic check of all 16 demographic and comorbidity rows in Table 1—applying the full ITT denominators (`6646`, `3568`) for age, sex, cohort (`K1`/`K2`), and health-care worker rows, the BMI subset denominators (`6099`, `3278`) per footnote `*`, and the comorbidity subset denominators (`4076`, `2141`) per footnote `‡`—confirmed exact agreement across all 32 cells to `0.1` percentage points. Similarly, recomputing every safety p-value reported in Results (`1148/6646` vs `537/3568` solicited events `p=0.0039`; local reactions `p<0.0001`; systemic events `p=0.0263`; fatigue `p=0.0228`; myalgia `p=0.0071`; chill `p=0.0217`; nausea `p=0.0008`) matched the printed four-decimal values.

## Falsification Checks & Alternative Explanations

In `NCT04582344`, the `17`-day interval between trial start (`2020-09-14`) and first submission (`2020-10-01`) falls well below the 90-day retrospective threshold, and the post-completion update (`2024-05-24`, `696` days after `2022-06-30`) reflects final completion updates long after the July 2021 interim publication. Implied person-years derived from `9 / 0.0317 = 283.9` and `32 / 0.1923 = 166.4` sum to `450.3` person-years (`41 / 0.4503 = 91.05`, matching the printed `91.1` cases per `1000` person-years).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the six counted checks on `NCT04582344` alignment, per-protocol efficacy counts and rate-ratio confidence intervals, Table 1 demographics, and intention-to-treat adverse event comparisons. It does not inspect individual participant-level datasets, Kaplan-Meier censoring dates, or supplementary appendix tables (`pp 1–14`).
