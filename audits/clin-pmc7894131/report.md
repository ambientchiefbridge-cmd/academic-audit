# Audit Report: Single-dose administration and the influence of the timing of the booster dose on immunogenicity and efficacy of ChAdOx1 nCoV-19 (AZD1222) vaccine: a pooled analysis of four randomised trials

- Work ID: `clin-pmc7894131`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00432-3`
- PMCID: `PMC7894131`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2021 pooled analysis of four randomised trials of the ChAdOx1 nCoV-19 vaccine by Voysey and colleagues in The Lancet (DOI 10.1016/s0140-6736(21)00432-3), classed under `clinical-trials` with 1,178 recorded citations. The canonical anchors are the NCBI PMC JATS full-text XML (`pmc_pmc7894131`) and three ClinicalTrials.gov JSON snapshots (`NCT04324606` for COV001, `NCT04400838` for COV002, and `NCT04444674` for COV005), all verified by SHA-256 digests in `source_snapshot.json`. The fourth pooled trial, COV003 in Brazil, is registered at `ISRCTN89951424`.

Across the four studies, 24,422 participants were recruited and vaccinated by December 6, 2020, and 17,178 baseline-seronegative participants with at least 14 days of follow-up after the second dose were included in the primary efficacy analysis (`8,597` ChAdOx1 nCoV-19 and `8,581` control).

## Audited Claims & Verbatim Quotes

Six claims from Table 1, Results, Methods, and the trial registrations were anchored to exact verbatim passages:

1. Primary symptomatic COVID-19 vaccine efficacy: `"Primary symptomatic COVID-19 332 84/8597 (1·0%) 248/8581 (2·9%) 66·7% (57·4 to 74·0)"`.
2. Two-standard-dose primary efficacy: `"Two standard doses 271 74/7201 (1·0%) 197/7179 (2·7%) 63·1% (51·8 to 71·7)"`.
3. Prime-boost interval antibody geometric mean ratio: `"GMR 2·32 [95% CI 2·01-2·68]"`.
4. Primary analysis sample size: `"24 422 participants were recruited and vaccinated across the four studies, of whom 17 178 were included in this primary efficacy analysis (8597 receiving ChAdOx1 nCoV-19 and 8581 receiving control vaccine)"`.
5. Pooled trial registrations: `"The four trials are registered at ISRCTN89951424 (COV003) and ClinicalTrials.gov , NCT04324606 (COV001), NCT04400838 (COV002), and NCT04444674 (COV005)"`.

## Deterministic Forensic Verification

Six deterministic checks were run with the repository forensic verifiers:

1. `chk-t1-primary-ve-rr` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Transforming `VE = 66.7% (57.4 to 74.0)` via `RR = 1 - VE` yields `RR 0.333 (0.260 to 0.426)`. The geometric midpoint of `0.260` and `0.426` is `0.3328`, matching `0.333` at 3 decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-two-sd-ve-rr` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Transforming `VE = 63.1% (51.8 to 71.7)` yields `RR 0.369 (0.283 to 0.482)`. Its geometric midpoint is `0.3693`, matching `0.369` within rounding bounds. Verdict: `REPRODUCED_CLEAN`.
3. `chk-gmr-interval-2-32` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). For `GMR 2.32 (2.01-2.68)`, the geometric midpoint is `2.3209`, matching `2.32` at 2 decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-dose-subgroup-conservation` (`supplement_conservation`, `denominator_conservation`). Table 1 dose-regimen subgroups (`7,201 + 1,396 = 8,597` vaccine; `7,179 + 1,402 = 8,581` control) sum exactly to `17,178`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct04324606` (`registry_diff`). `NCT04324606` (COV001) was submitted `2020-03-20`, 34 days before its `2020-04-23` start date. Registered efficacy and safety outcomes match, and the pooled sample scope is explicitly disclosed. Verdict: `REPRODUCED_CLEAN`.
6. `chk-registry-nct04444674` (`registry_diff`). `NCT04444674` (COV005) was submitted `2020-06-15`, 9 days before its `2020-06-24` start date, with pooled multi-trial scope explicitly disclosed. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under robust Poisson models (`proc genmod` in SAS) and log-linear antibody decay models, vaccine efficacy is defined as `1 - RR`, so confidence bounds transform linearly onto the relative-risk scale where symmetric Wald intervals have geometric midpoints matching `1 - VE`. Additional Table 1 and Table 2 rows show the same exact agreement: low-dose plus standard-dose primary `VE 80.7% (62.1 to 90.2)` maps to `RR 0.193` versus geometric midpoint `0.1927`; any-NAAT-positive `VE 54.1% (44.7 to 61.9)` maps to `RR 0.459` versus midpoint `0.4590`; and single-dose 22-90 day `VE 76.0% (59.3 to 85.9)` maps to `RR 0.240` versus midpoint `0.2396`.

## Falsification Checks & Alternative Explanations

We checked whether any registration timing or enrollment gap existed across the four pooled trials. All three ClinicalTrials.gov trials (`NCT04324606`, `NCT04400838`, `NCT04444674`) were submitted before participant enrollment began (`-34`, `-16`, and `-9` days), and the fourth trial (`COV003`) is registered in WHO/ICMJE primary registry `ISRCTN89951424`. The difference between the `17,178` primary-analysis cohort and total recruited `24,422` participants (or individual trial enrollments) is explained by the baseline serostatus, post-second-dose 14-day follow-up window, and multi-study pooling disclosed in the Methods and Results.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the six audited checks in `proof.json`. Individual participant data, Brazil `ISRCTN89951424` registry XML, Kaplan-Meier survival curves, and supplementary appendix tables were not re-analyzed.
