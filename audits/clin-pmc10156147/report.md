# Audit Report: Higher dose corticosteroids in patients admitted to hospital with COVID-19 who are hypoxic but not requiring ventilatory support (RECOVERY): a randomised, controlled, open-label, platform trial

- Work ID: `clin-pmc10156147`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)00510-x`
- PMCID: `PMC10156147`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the RECOVERY platform trial evaluation of higher dose corticosteroids versus usual care (lower dose corticosteroids) among 1272 hospitalised patients with COVID-19 receiving no oxygen or simple oxygen only (659 higher dose steroids, 613 usual care), published in The Lancet in 2023 (DOI `10.1016/s0140-6736(23)00510-x`, PMCID `PMC10156147`). The canonical anchors recorded in `source_snapshot.json` are the PMC JATS XML full text (`pmc_pmc10156147`) and ClinicalTrials.gov record `NCT04381936` (`ctgov_nct04381936`). The trial is also registered with ISRCTN (`50189673`).

## Audited Claims & Verbatim Quotes

Six quantitative claims were anchored to exact spans in the JATS XML:

1. Table 1 baseline sex distribution (`.//table-wrap[@id='tbl1']`): `"Sex Male 393 (60%) 376 (61%) Female 266 (40%) 237 (39%)"`.
2. Table 1 baseline age bands (`.//table-wrap[@id='tbl1']`): `"Higher dose steroids (n=659) Usual care (n=613) Age, years 60·2 (18·3) 62·1 (16·6) <70 426 (65%) 395 (64%) 70-79 128 (19%) 123 (20%) ≥80 105 (16%) 95 (15%)"`.
3. Table 2 primary outcome 28-day mortality (`.//table-wrap[@id='tbl2']`): `"28-day mortality 123 (19%) 75 (12%) 1·59 (1·20-2·10)"`.
4. Table 2 secondary composite outcome of invasive mechanical ventilation or death within 28 days (`.//table-wrap[@id='tbl2']`): `"Invasive mechanical ventilation or death within 28 days 131 (20%) 80 (13%) 1·52 (1·18-1·97)"`.
5. Abstract trial registration statement (`.//abstract`): `"The RECOVERY trial is registered with ISRCTN (50189673) and ClinicalTrials.gov ( NCT04381936 )"`.

## Deterministic Forensic Verification

All six checks returned clean results:

1. `chk-t1-sex` (contingency): Sex counts (`[393, 266]` and `[376, 237]`) sum to `659` and `613` (`1272` total) and reproduce `60%`, `40%`, `61%`, and `39%` at zero decimals.
2. `chk-t1-age-bands` (contingency): Age-band counts (`[426, 128, 105]` and `[395, 123, 95]`) sum to `659` and `613` and reproduce `65%`, `19%`, `16%`, `64%`, `20%`, and `15%`.
3. `chk-t2-mortality-counts` (contingency): 28-day mortality counts (`123/659 = 18.66%` -> `19%`; `75/613 = 12.23%` -> `12%`) reproduce the printed percentages, and unadjusted chi-square (`p=0.0015`) agrees with the printed log-rank p-value (`0.0012`).
4. `chk-t2-mortality-rr` (table_ratio_and_subgroup): The geometric midpoint of `[1.20, 2.10]` is `1.587`, matching `1.59`, and the implied Wald p-value (`0.0011`) matches `0.0012`.
5. `chk-t2-imv-or-death-rr` (table_ratio_and_subgroup): The geometric midpoint of `[1.18, 1.97]` is `1.525`, matching `1.52`.
6. `chk-registry-nct04381936` (registry_diff): `NCT04381936` lists `28-day all-cause mortality` as the primary outcome and `70 000` estimated platform enrollment versus `1272` analyzed in this specific comparison (a disclosed platform-trial subset). Platform first submission (`2020-05-07`) followed platform launch (`2020-03-19`) by 49 days, under the 90-day retrospective threshold, and preceded recruitment to the higher-dose corticosteroid comparison (`2021-05-25`) by more than one year.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All seven rate and risk ratios in Table 2 have log-scale geometric midpoints within `0.005` of the printed point estimates (`1.587` vs `1.59`; `0.922` vs `0.92`; `1.525` vs `1.52`; `1.303` vs `1.30`; `1.212` vs `1.21`; `1.457` vs `1.46`; `1.282` vs `1.28`). All absolute risk differences in Table 3 (`Pneumonia 3.7%`, `Hyperglycaemia 7.4%`) match the raw arm percentages (`64/659 - 37/613 = 3.68%`; `142/659 - 87/613 = 7.36%`).

## Falsification Checks & Alternative Explanations

Notice that the live `NCT04381936` API record updated in 2026 reflects currently open influenza and community-acquired pneumonia arms (`"All COVID-19 arms of the protocol (Part A to F, and J to L) have now been discontinued with results reported"`). This platform evolution explains why `NCT04381936` lists pneumonia and influenza primary outcomes while retaining the shared 28-day all-cause mortality endpoint, and why the analyzed N (`1272`) is a subset of the overall platform target (`70 000`).

## Limitations & Scope of Verdict

This audit verified Table 1 demographics, all Table 2 primary and secondary ratios and mortality counts, Table 3 absolute risk differences, and alignment with `NCT04381936`. Individual-level patient survival records and subgroup interaction tests from appendix figures were not re-executed.
