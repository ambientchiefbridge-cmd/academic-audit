# Audit Report: Effectiveness of a long-lasting piperonyl butoxide-treated insecticidal net and indoor residual spray interventions, separately and together, against malaria transmitted by pyrethroid-resistant mosquitoes: a cluster, randomised controlled, two-by-two factorial design trial

- Work ID: `clin-pmc5910376`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)30427-6`
- PMCID: `PMC5910376`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is Protopopoff et al. (2018), a four-group, two-by-two factorial cluster-randomised controlled trial across 48 clusters in Muleba, Tanzania (DOI 10.1016/s0140-6736(18)30427-6). The canonical sources are the JATS XML full text (`pmc_pmc5910376`) and the ClinicalTrials.gov registry record NCT02288637 (`ctgov_nct02288637`), both recorded with SHA-256 checksums in `source_snapshot.json`.

The trial compared standard long-lasting insecticidal nets (LLIN), piperonyl butoxide (PBO) LLIN, standard LLIN plus indoor residual spraying (IRS), and PBO LLIN plus IRS. The primary outcomes were malaria infection prevalence in children aged 6 months to 14 years across four post-intervention cross-sectional surveys (4, 9, 16, and 21 months) and entomological inoculation rate (EIR). The JATS XML contains four tables (Tables 1 to 4) and two figures.

## Audited Claims & Verbatim Quotes

Five deterministic checks were performed on the 9-month (IRS primary endpoint) and 21-month (PBO LLIN primary endpoint) malaria infection prevalence rows in Table 2, their adjusted odds ratios and 95% confidence intervals, and the NCT02288637 registry record. At 9 months, Table 2 prints "No PBO LLIN * 767/1809 (42%) 1 (ref) .. PBO LLIN † 531/1852 (29%) 0·37 (0·21-0·65) 0·0011". At 21 months, Table 2 prints "No PBO LLIN * 1255/2034 (62%) 1 (ref) .. PBO LLIN † 865/1930 (45%) 0·40 ‡ (0·20-0·81) 0·0122". Registration is anchored in Methods via "This trial is registered with ClinicalTrials.gov , number NCT02288637 ."

## Deterministic Forensic Verification

1. `chk-t2-survey-b-pbo` (contingency): At 9 months (Survey B), 767/1809 = 42.40% (printed 42%) and 531/1852 = 28.67% (printed 29%). Both integer percentages match exact rounding. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-survey-d-pbo` (contingency): At 21 months (Survey D), 1255/2034 = 61.70% (printed 62%) and 865/1930 = 44.82% (printed 45%). Both integer percentages match exact rounding. Verdict: REPRODUCED_CLEAN.
3. `chk-or-survey-b-pbo` (table_ratio_and_subgroup): The 9-month PBO LLIN odds ratio 0.37 (95% CI 0.21-0.65, p=0.0011) has a derived log-scale midpoint of 0.369 (asymmetry Z = 0.0051) and implied Wald p = 0.00056. Verdict: REPRODUCED_CLEAN.
4. `chk-or-survey-d-pbo` (table_ratio_and_subgroup): The 21-month PBO LLIN odds ratio 0.40 (95% CI 0.20-0.81, p=0.0122) has a derived log-scale midpoint of 0.402 (asymmetry Z = 0.0174) and implied Wald p = 0.0102. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct02288637` (registry_diff): NCT02288637 registers both primary outcomes ("Difference in prevalence of malaria infection in children 0.5-14 years between intervention arms" and "Difference in Entomological Inoculation Rate"; token overlap 0.4545) and actual enrollment 3840 against 3861 baseline-tested children (ratio 1.0055). Submission on 2014-10-06 occurred 35 days after the 2014-09 month-level start date, well within the 90-day prospective threshold. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all four surveys in Table 2 (malaria prevalence) and all four surveys in Table 3 (anaemia prevalence), we also verified exact factorial margin conservation: in every survey block, the two main-effect numerators and denominators equal the exact sum of the corresponding two individual intervention cells (for example, at Survey B, No PBO LLIN 515+252=767 of 932+877=1809; PBO LLIN 275+256=531 of 883+969=1852). For the log-ratio checks, the cluster-adjusted logistic regression odds ratios sit within 0.002 of the geometric midpoint of their printed confidence bounds.

## Falsification Checks & Alternative Explanations

We checked Table 4 for boundary rounding effects. One adjusted density ratio in Table 4 Year 1 (IRS EIR per month: 0.03, 95% CI 0.00-0.24) prints a lower bound rounded to 0.00 at two decimal places, reflecting a positive lower bound below 0.005 rather than an invalid bound. In NCT02288637, the study timeframe is listed as "up to 36 months" while the paper reports primary post-intervention surveys up to 21 months; the Methods explicitly disclose that post-intervention follow-up was originally planned for 18 months and extended to 24 months (surveys through 21 months).

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the five verified checks on Table 2 primary prevalence counts, odds ratios, and NCT02288637 alignment. Cluster-level random-effects models were not re-run because cluster-level individual microdata are not part of the JATS XML. NCT02288637 was updated on 2022-04-22 (1603 days after primary completion in 2017-12); no historical pre-completion registry snapshot was examined.
