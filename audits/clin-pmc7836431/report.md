# Audit Report: Azithromycin in addition to standard of care versus standard of care alone in the treatment of patients admitted to the hospital with severe COVID-19 in Brazil (COALITION II): a randomised clinical trial

- Work ID: `clin-pmc7836431`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31862-6`
- PMCID: `PMC7836431`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited article is the COALITION II open-label randomised clinical trial published in *The Lancet* (DOI `10.1016/s0140-6736(20)31862-6`, PMCID `PMC7836431`). Canonical sources are the NCBI PMC JATS full-text XML (`pmc_pmc7836431`) and the ClinicalTrials.gov record `NCT04321278` (`ctgov_nct04321278`), with SHA-256 checksums recorded in `source_snapshot.json`.

The trial screened 835 patients at 57 centres in Brazil from March 28 to May 19, 2020, and randomly assigned 447 patients (versus a target sample size of 440). Following a May 13, 2020 protocol amendment enacted prior to the first interim analysis, 397 patients with laboratory-confirmed SARS-CoV-2 formed the modified intention-to-treat (mITT) primary analysis population (214 azithromycin plus standard of care, 183 standard of care alone). The safety population comprised 439 patients who received at least one dose of study medication (241 azithromycin, 198 control).

## Audited Claims & Verbatim Quotes

Six checks were anchored to exact JATS XML text. In Table 1 (`.//table-wrap[@id='tbl1']`), sex counts read `Men 140 (65%) 122 (67%) Women 74 (35%) 61 (33%)`. In Table 2 (`.//table-wrap[@id='tbl2']`), the day-15 six-point ordinal outcome rows span `1: not admitted to hospital 46 (21%) 49 (27%)` through `6: death 66 (31%) 55 (30%)`. In Table 3 (`.//table-wrap[@id='tbl3']`), acute kidney failure reads `147 (61%) 103 (52%) 0·059`. In Methods (`.//sec[@id='cesec20']`), registration reads `This trial was registered at ClinicalTrials.gov, NCT04321278.` In Results (`.//sec[@id='cesec90']`), the primary day-15 ordinal outcome reports `OR 1·36 [95% CI 0·94–1·97], p=0·11` and 29-day mortality reports `HR 1·08 [95% CI 0·79–1·47], p=0·63`.

## Deterministic Forensic Verification

1. `chk-t1-sex` (`contingency`): Counts sum to 214 and 183 (grand total 397), and all four percentages reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-ordinal-day15` (`contingency`): The six mutually exclusive day-15 ordinal categories sum exactly to 214 and 183, and all 12 printed percentages match exact proportions. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-aki` (`contingency`): Acute kidney failure counts (`147/241` and `103/198`) match 61% and 52%, and the uncorrected chi-squared p-value is 0.0588, matching the printed 0.059. Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct04321278` (`registry_diff`): Registration was submitted on 2020-03-23, five days before the 2020-03-28 start date. Primary endpoint (day-15 six-point ordinal status) and timeframe match `NCT04321278`, and the mITT sample of 397 versus 440 registered enrollment (ratio 0.9023) is disclosed in Results. Verdict: REPRODUCED_CLEAN.
5. `chk-or-day15-ordinal` (`table_ratio_and_subgroup`): Log-scale midpoint of `(0.94, 1.97)` is 1.361 versus printed 1.36. Verdict: REPRODUCED_CLEAN.
6. `chk-hr-mortality-day29` (`table_ratio_and_subgroup`): Log-scale midpoint of `(0.79, 1.47)` is 1.078 versus printed 1.08. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Perturbing the printed confidence bounds by plus or minus 0.005 yields geometric midpoint intervals of `[1.354, 1.368]` for the primary day-15 ordinal odds ratio (`1.36`) and `[1.071, 1.085]` for the 29-day mortality hazard ratio (`1.08`). Both intervals contain the printed point estimates. Similarly, Table 2 ordinal counts allow no rounding ambiguity because integer denominators 214 and 183 uniquely recover every printed percentage.

## Falsification Checks & Alternative Explanations

We also inspected Table 2 median-difference intervals (ventilation-free days `-3.33 [-5.89 to -0.77]` and survivor length of stay `8.00 [0.81 to 15.19]`); both are linear-scale differences from asymmetric Laplace quantile regression rather than log ratios, with exact arithmetic midpoints `-3.33` and `8.00`. In Table 3, serious adverse events (`102/241` vs `75/198`) print `p=0.35`, whereas uncorrected Pearson chi-squared yields `0.3448` (`0.379` by Fisher exact and `0.397` with Yates correction); because the safety table does not specify which test produced `0.35` (and `0.3448` lies 0.0052 from `0.35`), it is recorded as an unverified minor rounding or test-choice difference rather than a defect.

## Limitations & Scope of Verdict

This audit verifies printed tabular counts, percentages, selected ratio confidence intervals, and alignment with `NCT04321278`. It does not re-run the mixed-effects ordinal logistic regression or Cox proportional-hazards models on individual participant records, nor does it examine the supplementary appendix (pp 1–115) or subgroup interaction plots. Within the verified scope, all six deterministic checks passed with zero discrepancies.
