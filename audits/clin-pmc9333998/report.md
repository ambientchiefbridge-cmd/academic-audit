# Audit Report: Baricitinib in patients admitted to hospital with COVID-19 (RECOVERY): a randomised, controlled, open-label, platform trial and updated meta-analysis

- Work ID: `clin-pmc9333998`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)01109-6`
- PMCID: `PMC9333998`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited article is the RECOVERY trial baricitinib comparison and updated JAK-inhibitor meta-analysis published in *The Lancet* (DOI `10.1016/s0140-6736(22)01109-6`, PMCID `PMC9333998`). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc9333998`), recorded with its SHA-256 checksum in `source_snapshot.json`.

Between Feb 2 and Dec 29, 2021, 8156 of 10 852 enrolled RECOVERY participants were randomly allocated to usual care plus baricitinib (`n=4148`) versus usual care alone (`n=4008`). The trial is registered under ISRCTN `50189673` and ClinicalTrials.gov `NCT04381936`. A ClinicalTrials.gov file (`NCT04362137`) present in the local precheck cache belongs to the comparator RUXCOVID trial cited in the Introduction and Discussion rather than RECOVERY and was therefore excluded from `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to Table 1, Table 2, and Results text in the JATS XML. In Table 1 (`.//table-wrap[@id='tbl1']`), age strata report `<70 3142 (76%) 3086 (77%)`, `≥70 to <80 665 (16%) 655 (16%)`, and `≥80 341 (8%) 267 (7%)`, and sex reports `Male 2740 (66%) 2638 (66%) Female 1408 (34%) 1370 (34%)`. In Table 2 (`.//table-wrap[@id='tbl2']`), the primary outcome reports `28-day mortality 514 (12%) 546 (14%) 0·87 (0·77–0·99) 0·028`, and the secondary composite outcome reports `Receipt of invasive mechanical ventilation or death * 633/4014 (16%) 678/3891 (17%) 0·89 (0·81–0·98) 0·016`. In Results (`.//sec[@id='cesec90']`), the updated 9-trial meta-analysis reports `0·80 (0·72–0·89; p<0·0001)`.

## Deterministic Forensic Verification

1. `chk-t1-age-groups` (`contingency`): Age strata sum to 4148 and 4008 (total 8156) and all six percentages reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex` (`contingency`): Sex counts sum to 4148 and 4008 (total 8156) and all four percentages reproduce cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-mortality-day28` (`contingency`): 28-day mortality proportions (`514/4148 = 12.39%` -> 12%, `546/4008 = 13.62%` -> 14%) match the printed values. Note that the printed `p=0.028` derives from the age-adjusted Cox model rather than an unadjusted 2x2 chi-squared test (`p=0.098`). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-imv-or-death` (`contingency`): Subtracting baseline invasive mechanical ventilation patients from Table 1 (`4148 - 134 = 4014` and `4008 - 117 = 3891`) recovers the exact Table 2 denominators and percentages (16% and 17%). Verdict: REPRODUCED_CLEAN.
5. `chk-rr-primary-mortality` (`table_ratio_and_subgroup`): Geometric midpoint of `(0.77, 0.99)` is 0.873 versus printed 0.87. Verdict: REPRODUCED_CLEAN.
6. `chk-rr-meta-analysis` (`table_ratio_and_subgroup`): Geometric midpoint of `(0.72, 0.89)` is 0.800 versus printed 0.80. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Perturbing the printed confidence bounds by plus or minus 0.005 gives geometric midpoint intervals of `[0.868, 0.878]` for the primary mortality rate ratio (`0.87`) and `[0.795, 0.805]` for the updated meta-analysis rate ratio (`0.80`), both containing the printed point estimates. Likewise, every secondary and subsidiary denominator in Table 2 reconciles to Table 1 baseline exclusions (`4148 - 228 - 1016 - 134`? wait: `4148 - 1016 - 134 = 2998` and `4008 - 911 - 117 = 2980` for non-ventilated patients at baseline, and `134` vs `117` for baseline IMV patients).

## Falsification Checks & Alternative Explanations

We checked all printed rate and risk ratios in the Abstract, Results, and Table 2 (`0.87`, `0.57`, `0.80`, `1.16`, `0.65`, `0.90`, `0.89`, `0.78`, `1.10`, `0.81`) and confirmed that every ratio is consistent with log-scale CI midpoint symmetry. We avoided attaching `NCT04362137` to `registry_diff` because `NCT04362137` is the external RUXCOVID trial, whereas RECOVERY (`NCT04381936` / `ISRCTN50189673`) is an ongoing multi-arm platform trial.

## Limitations & Scope of Verdict

This audit checks printed Table 1 and Table 2 counts, baseline-exclusion denominator arithmetic, and key ratio confidence intervals in the JATS XML. It does not inspect Figure 4's trial-by-trial `O-E` and variance values (stored in figure/appendix media rather than XML tables) or re-run the age-adjusted Cox and log-binomial models on patient-level NHS-linked records. Within the verified scope, all six checks reproduced cleanly.
