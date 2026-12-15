# Audit Report: Hydroxycarbamide versus chronic transfusion for maintenance of transcranial doppler flow velocities in children with sickle cell anaemia-TCD With Transfusions Changing to Hydroxyurea (TWiTCH): a multicentre, open-label, phase 3, non-inferiority trial.

- Work ID: `clin-pmc5724392`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(15)01041-7`
- PMCID: `PMC5724392`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The audited article is the TWiTCH phase 3 randomised non-inferiority trial published in *The Lancet* (DOI `10.1016/s0140-6736(15)01041-7`, PMCID `PMC5724392`, NIHMS author-accepted manuscript). Canonical anchors are the NCBI PMC JATS full-text XML (`pmc_pmc5724392`) and ClinicalTrials.gov record `NCT01425307` (`ctgov_nct01425307`), both recorded with SHA-256 checksums in `source_snapshot.json`.

A total of 159 children with sickle cell anaemia consented and enrolled across 26 paediatric centres; 38 were ineligible during screening and 121 were randomly allocated (61 to standard transfusions, 60 to alternative hydroxyurea). The NHLBI terminated the trial early after interim analyses demonstrated non-inferiority on the primary index-side TCD velocity endpoint.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to Table 1 and Methods in the JATS XML. In Table 1 (`.//table-wrap[@id='T1']`), the 18 continuous baseline characteristics span `Age at study enrolment (years) 9.5 ± 2.6 9.7 ± 3.2 .782` through `Total bilirubin (mg/dL) 2.4 ± 1.1 2.9 ± 1.8 .039`, and categorical rows include `Male (%) 19 (31.1) 29 (48.3) .053`, `RBC alloantibodies (%) 9 (14.8) 11 (18.3) .632`, and `Current chelation usage (%) 51 (83.6) 48 (80.0) .607`. In Methods (`.//sec[@id='S6']`), trial registration is cited as `(ClinicalTrials.gov NCT01425307 )`.

## Deterministic Forensic Verification

1. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Evaluating all 18 continuous baseline variables (N=61 vs N=60) gives independent Stouffer Z = -1.6472 (p=0.0995) and correlation-adjusted Z = -0.5344 (p=0.5931 at rho=0.5), consistent with randomized allocation (adaptive randomization balanced baseline age and TCD velocity). Verdict: REPRODUCED_CLEAN.
2. `chk-t1-male` (`contingency`): Counts 19/61 (31.1%) and 29/60 (48.3%) yield uncorrected chi-squared p=0.0534, matching printed p=.053. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-alloantibodies` (`contingency`): Counts 9/61 (14.8%) and 11/60 (18.3%) yield two-sided Fisher exact p=0.6323, matching printed p=.632. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-chelation` (`contingency`): Counts 51/61 (83.6%) and 48/60 (80.0%) yield uncorrected chi-squared p=0.6071, matching printed p=.607. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct01425307` (`registry_diff`): Registration submission (2011-08-19) occurred in the same month as start date (2011-08, 18 days from nominal day 1, well under the 90-day window). Registered enrollment (159) matches total consented (159, with 121 randomized disclosed in Results), and primary endpoint matches. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Carlisle-Stouffer sensitivity across assumed inter-variable correlations from rho=0 to rho=0.5 shifts the two-sided p-value from 0.0995 to 0.5931, well above the 0.001 anomaly threshold. Note also that the Results primary comparison (`143 ± 1.6` vs `138 ± 1.6 cm/sec`, model-based difference `4.54 [0.10, 8.98]`, `post-hoc superiority p=0.023`) implies a difference standard error of `2.265` (matching `sqrt(1.6^2 + 1.6^2) = 2.263`), z = 2.004, and one-sided superiority p = 0.0225 (consistent with the one-sided testing framework stated in Methods).

## Falsification Checks & Alternative Explanations

Several uncounted discrepancies were observed in the author-accepted manuscript and investigated before deciding not to flag them:
- In Table 1, `Simple transfusions (%)` reports `36 (59.0)` vs `39 (65.0)` with `p=.806`, whereas a 2x2 chi-squared test gives `0.498`; Results text notes three transfusion modalities (simple 57%, partial exchange 31%, erythrocytapheresis 12%), indicating a 3x2 test rather than a 2x2 comparison.
- In Table 1, `HbF (%)` (`10.3 ± 6.5` vs `8.8 ± 5.5`) prints `p=.763` whereas an unadjusted t-test gives `0.173`; footnote `*` states HbF was calculated as `HbF/(HbF+HbS)`, which may reflect missing or non-normally distributed values.
- In Table 2, final-assessment liver iron concentration (`LIC`, `n=52` vs `n=58`: `11.3 ± 10.1` vs `9.5 ± 8.7`) prints `p=.0323` without a leading zero (all other rows use leading zeros), whereas an unadjusted two-sample t-test yields `0.318` (Student) or `0.322` (Welch). Because `LIC` is strongly right-skewed (`SD ≈ Mean`), had baseline imbalance (`8.4` vs `11.3`), and no test statistic (`t`) is printed in Table 2, a nonparametric, log-transformed, or baseline-adjusted test cannot be excluded versus a decimal-shift typo (`0.323` vs `.0323`), so it is recorded here rather than counted as a confirmed defect.

## Limitations & Scope of Verdict

This audit is limited to the five checks on Table 1 baseline characteristics and `NCT01425307` alignment. It does not re-estimate the general linear mixed model for primary TCD velocities or inspect individual participant recordssets or the supplementary appendix. Within the verified scope, all five checks reproduced cleanly.
