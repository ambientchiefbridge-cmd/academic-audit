# Audit Report: Physical distancing, face masks, and eye protection to prevent person-to-person transmission of SARS-CoV-2 and COVID-19: a systematic review and meta-analysis

- Work ID: `nutr-pmc7263814`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31142-9`
- PMCID: `PMC7263814`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2020 systematic review and meta-analysis by Chu and colleagues in The Lancet (DOI 10.1016/s0140-6736(20)31142-9), classed under the `nutrition-epi` track with 4,420 recorded citations. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc7263814`), recorded with its SHA-256 digest in `source_snapshot.json`.

All numerical values reported in this section appear in the printed XML unless marked as derived. The review identified 172 observational studies across 16 countries and included 44 comparative studies (`n=25 697`) in its quantitative meta-analysis. The study protocol was prospectively submitted to PROSPERO (`CRD42020177047`). The XML contains two tables (Table 1 and Table 2) and six figure captions. Two ClinicalTrials.gov identifiers mentioned in the Discussion (`NCT04296643` and `NCT04337541`) refer to external ongoing trials of masks rather than registrations of this systematic review, so they were excluded from registry-alignment checks.

## Audited Claims & Verbatim Quotes

Five quantitative claims from the Results and Table 2 were anchored to exact phrases in `pmc_pmc7263814`:

1. Meta-analysis sample total: `"fulfilled criteria for our meta-analysis (n=25 697; figure 1 ; table 1 )"`.
2. Physical distance adjusted odds ratio: `"Physical distance ≥1 m vs <1 m Nine adjusted studies (n=7782); 29 unadjusted studies (n=10 736) aOR 0·18 (0·09 to 0·38)"`.
3. Distance meta-regression slope: `"2·02 change in RR per m, 95% CI 1·08 to 3·76; p interaction =0·041"`.
4. Face mask adjusted odds ratio: `"Face mask vs no face mask Ten adjusted studies (n=2647); 29 unadjusted studies (n=10 170) aOR 0·15 (0·07 to 0·34)"`.
5. Eye protection unadjusted risk ratio: `"Eye protection (faceshield, goggles) vs no eye protection 13 unadjusted studies (n=3713) Unadjusted RR 0·34 (0·22 to 0·52)"`.

## Deterministic Forensic Verification

Five deterministic checks were executed using the repository forensic kernels:

1. `chk-tbl1-study-n-conservation` (`supplement_conservation`, `denominator_conservation`). Table 1 lists 44 comparative studies: 43 report individual participant sample sizes (`283` through `8662`), and one cluster study (Yu et al., 2007) reports `124 wards`. The 43 patient-level counts sum to `25,697`, matching `main_text_n = 25697` with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.
2. `chk-dist-aor-0-18` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `0.09` and `0.38` is `0.1849` (derived), which overlaps the 2-decimal rounding interval `[0.175, 0.185]` for the printed `aOR 0.18`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-dist-metareg-rr-2-02` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.08` and `3.76` is `2.0151` (derived), which falls inside `[2.015, 2.025]` for the printed `2.02`. The 95% CI excludes `1.0`, matching the printed `p_interaction = 0.041` (implied Wald `p = 0.027`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-mask-aor-0-15` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `0.07` and `0.34` is `0.1543` (derived), which falls inside `[0.145, 0.155]` for the printed `aOR 0.15`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-eye-rr-0-34` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `0.22` and `0.52` is `0.3382` (derived), which falls inside `[0.335, 0.345]` for the printed `RR 0.34`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five checks verify arithmetic conservation or log-scale confidence interval symmetry using only values printed in the paper. Under 2-decimal rounding (`half_step = 0.005`), the printed bounds allow small intervals around each geometric midpoint. In every audited frequentist effect estimate, the printed point estimate sits inside the rounding-feasible region, and in Table 1 the 43 participant-level studies conserve the headline sample size without missing participants or double-counted ward units.

Additional frequentist estimates in Table 2 and the Results text also align cleanly: unadjusted distance `RR 0.30 (0.20 to 0.44)` has geometric midpoint `0.2966`, unadjusted mask `RR 0.34 (0.26 to 0.45)` has midpoint `0.3421`, N95 subgroup `aOR 0.04 (0.004 to 0.30)` has midpoint `0.0346`, other-mask `aOR 0.33 (0.17 to 0.61)` has midpoint `0.3220`, and eye-protection `aOR 0.22 (0.12 to 0.39)` has midpoint `0.2163`.

## Falsification Checks & Alternative Explanations

We checked whether any discrepancy could arise from The Lancet typographical conventions (middle-dot decimals such as `0·18` and space thousands separators such as `25 697`) or from cluster-unit mixing in Table 1. Excluding the ward-level entry (`124 wards`) from the patient sum resolves the Table 1 denominator cleanly to `25,697`. We also checked whether Bayesian credible intervals reported in the sensitivity analysis (`aOR 0.16, 95% CrI 0.04-0.40`) or external ClinicalTrials.gov references (`NCT04296643`, `NCT04337541`) indicated internal inconsistencies; neither applies because Bayesian CrIs are posterior quantiles rather than frequentist Wald intervals and the two NCT records belong to external trials cited as future evidence.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the five audited checks in `proof.json` and does not re-extract primary study 2x2 counts from the 44 underlying observational papers or the PDF supplementary appendix. Figure forest plots were not digitized, and Bayesian sensitivity meta-analyses were not re-simulated.
