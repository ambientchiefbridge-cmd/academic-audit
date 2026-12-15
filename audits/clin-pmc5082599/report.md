# Audit Report: Dexamethasone and supportive care with or without whole brain radiotherapy in treating patients with non-small cell lung cancer with brain metastases unsuitable for resection or stereotactic radiotherapy (QUARTZ)

- Work ID: `clin-pmc5082599`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)30825-x`
- PMCID: `PMC5082599`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the phase 3, non-inferiority randomised QUARTZ trial published in The Lancet in 2016 (DOI `10.1016/s0140-6736(16)30825-x`, PMCID `PMC5082599`), registered under `ISRCTN3826061`. The canonical source anchor is the JATS XML full text (`pmc_pmc5082599`), whose SHA-256 hash is recorded in `source_snapshot.json`. The trial randomly assigned 538 participants 1:1 to optimal supportive care (OSC) plus whole brain radiotherapy (WBRT, n=269) or OSC alone (n=269). All numeric tokens in the source use The Lancet middle-dot decimal convention (`0·90`) and spaces for thousands, which were parsed as standard decimal points during verification.

## Audited Claims & Verbatim Quotes

Five claims were extracted and anchored to exact JATS XML locations: (1) Table 1 sex counts by arm (`Men 157 (58%) 157 (58%) Women 112 (42%) 112 (42%)`); (2) Table 3 any serious adverse event (`89 (33%) 82 (30%) 0·5786`); (3) Table 3 gastric serious adverse events (`1 (<1%)` vs `7 (3%)`, `0·0683`); (4) Results text 4-week moderate or severe drowsiness (`67 [42%] of 159 vs 39 [28%] of 139, respectively, p=0·0151`); and (5) Results text overall survival hazard ratio (`HR 1·06, 95% CI 0·90-1·26, p=0·8084`).

## Deterministic Forensic Verification

All five deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-t1-sex-by-arm` (`contingency`): Sex counts in both arms (157 men, 112 women) sum exactly to 269 per arm and 538 overall; percentages 58.36% and 41.64% round to 58% and 42%.
2. `chk-t3-any-sae` (`contingency`): Serious adverse event counts (89/269 vs 82/269) yield 33.09% and 30.48% (printed 33% and 30%) and a two-sided Fisher exact p value of 0.5786, matching the printed 0.5786 to four decimal places.
3. `chk-t3-gastric-sae` (`contingency`): Gastric event counts (1/269 vs 7/269) yield a two-sided Fisher exact p value of 0.0683, matching the printed 0.0683 to four decimal places.
4. `chk-res-drowsiness-4w` (`contingency`): Four-week drowsiness counts (67/159 vs 39/139) yield 42.14% and 28.06% (printed 42% and 28%) and a two-sided Fisher exact p value of 0.0151, matching the printed 0.0151 to four decimal places.
5. `chk-os-hr-1-06` (`table_ratio_and_subgroup`): The overall survival HR 1.06 (95% CI 0.90 to 1.26) has a log-scale geometric midpoint of 1.0649, whose bound-rounding window overlaps the printed 1.06 rounding interval [1.055, 1.065].

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every contingency p value reported in Table 3 and in the Results text for 4-week symptoms and dexamethasone reduction aligns with a two-sided Fisher exact test rather than an uncorrected Pearson chi-square test (which would yield p=0.5169 for any serious adverse event and p=0.0326 for gastric events). Sensitivity of the Table 3 and Results p values to alternative denominators is zero because the exact denominators are printed alongside each numerator.

## Falsification Checks & Alternative Explanations

Several baseline percentages in Table 1 (for example, controlled primary NSCLC 87/269 = 32.34% printed as 33%, and RPA class 2 156/269 = 57.99% printed as 59%) appear higher than if divided by 269. Checking the Table 1 footnote resolves this immediately: it states that all percentages were calculated out of non-missing participants rather than total randomised participants. Summing non-missing counts (11+87+169 = 267, giving 87/267 = 32.58% -> 33%; and 8+156+102 = 266, giving 156/266 = 58.65% -> 59%) reproduces the printed percentages exactly. Similarly, the overall survival log-rank p value (0.8084) differs from an unstratified Wald p value derived from the Cox CI (0.483) because the Methods specify a stratified log-rank test alongside a stratified Cox model, and both indicate no statistically significant survival difference.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the verified Table 1 and Table 3 counts, proportions, Fisher exact p values, symptom proportions, and the overall survival hazard ratio CI midpoint. The primary QALY difference (-4.7 days, 90% CI -12.7 to 3.3) was estimated by combining survival curves with weekly EQ-5D utility trajectories and bootstrapping, which requires individual-level longitudinal inputs not present in the JATS XML and therefore was not recomputed here.
