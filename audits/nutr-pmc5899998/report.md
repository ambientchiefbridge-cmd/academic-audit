# Audit Report: Risk thresholds for alcohol consumption: combined analysis of individual-participant data for 599 912 current drinkers in 83 prospective studies

- Work ID: `nutr-pmc5899998`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30134-x`
- PMCID: `PMC5899998`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the individual-participant-data consortium analysis by Wood et al. published in The Lancet on April 14, 2018 (DOI 10.1016/s0140-6736(18)30134-x). The study pooled 83 prospective cohorts across ERFC, EPIC-CVD, and UK Biobank to evaluate dose-response associations between alcohol consumption and all-cause mortality and cardiovascular disease subtypes among 599 912 current drinkers. The canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc5899998`), recorded with its SHA-256 digest in `source_snapshot.json`.

All numerical figures analyzed here are taken directly from the JATS XML Results text and Tables 1 and 2. No supplementary appendix PDF or figure image was read.

## Audited Claims & Verbatim Quotes

Five claims were checked deterministically:

1. Consortium sample split in Results (`sec[@id='cesec60']`): "Of the 786 787 participants with sufficient information for inclusion in this consortium, 186 875 (19%) reported not drinking at baseline, leaving 599 912 current drinkers without a history of cardiovascular disease at baseline who were eligible for the prespecified principal analysis."
2. Known current drinkers by data source in Table 1 (`table-wrap[@id='tbl1']`): "Known current drinkers at baseline 247 504 26 036 326 372 71 011 Weekly baseline"
3. Sex distribution by data source in Table 1 (`table-wrap[@id='tbl1']`): "Male 162 685 (66%) 13 508 (52%) 157 809 (48%) 44 360 (62%) Female 84 819 (34%) 12 528 (48%) 168 563 (52%) 26 651 (38%) Smoking status"
4. Adjusted stroke hazard ratio per 100 g/week (`sec[@id='cesec60']`): "HR per 100 g/week higher consumption 1·14, 1·10–1·17), coronary disease excluding myocardial infarction (1·06, 1·00–1·11), heart failure (1·09, 1·03–1·15), fatal hypertensive disease (1·24, 1·15–1·33), and fatal aortic aneurysm (1·15, 1·03–1·28;"
5. Adjusted myocardial infarction hazard ratio per 100 g/week (`sec[@id='cesec60']`): "By contrast, there was an inverse and approximately log-linear association with myocardial infarction (0·94, 0·91–0·97;"

The Statistical analysis section (`sec[@id='cesec40']`) specifies Cox regression models pooled by random-effects meta-analysis: "Hazard ratios (HRs) for alcohol consumption were calculated separately within each study using Cox regression models, stratified by sex and with adjustment for known confounders: age, smoking status (current vs non-current) and history of diabetes. To account for EPIC-CVD's case-cohort design (which was used because lipids and other cardiovascular disease biomarkers were measured only in the case-cohort subset and not the full EPIC cohort), the Cox models for cardiovascular disease events were adapted using Prentice weights and stratified by centre. 26 For the four case-control studies nested within prospective cohorts of the ERFC, odds ratios were calculated using, as appropriate, conditional or unconditional logistic regression models, taking into account relevant matching factors. Study-specific estimates were then pooled across studies by random-effects meta-analysis."

## Deterministic Forensic Verification

Five checks were executed with the repository's forensic kernels:

1. `chk-results-nondrinker-pct` (contingency). The opening Results sentence gives a total of 786 787 eligible participants, partitioned into 186 875 baseline non-drinkers and 599 912 current drinkers (`186 875 + 599 912 = 786 787` exactly). Dividing `186 875` by `786 787` yields `23.7517%` (`24%` rounded to zero decimals), contradicting the printed `19%` by 4.75 percentage points. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-cohort-conservation` (supplement_conservation). Current drinkers across ERFC (`247 504`), EPIC-CVD (`26 036`), and UK Biobank (`326 372`) sum exactly to `599 912`. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-sex-by-source` (contingency). Male and female counts in Table 1 sum to each source's current-drinker total (`247 504`, `26 036`, `326 372`), yield 265 910 women (`44.32%` -> `44%` printed in Results), and match all six printed percentages at 0 decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-hr-stroke-1-14` (table_ratio_and_subgroup). For stroke (`HR 1.14, 95% CI 1.10-1.17`), the geometric midpoint of the bounds is `1.1345`, within rounding tolerance of `1.14`. Verdict: REPRODUCED_CLEAN.
5. `chk-hr-mi-0-94` (table_ratio_and_subgroup). For myocardial infarction (`HR 0.94, 95% CI 0.91-0.97`), the geometric midpoint is `0.9395`, matching `0.94`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In `chk-results-nondrinker-pct`, reproducing `19%` from `186 875` non-drinkers would require a denominator between `957 821` and `1 010 135` (for `18.5%` to `19.5%`), which exceeds the stated `786 787` by more than `171 000` participants. Conversely, if the consortium total was `786 787` and `599 912` were current drinkers, then `24%` (not `19%`) were non-drinkers. One plausible source of the printed `19%` is the Table 1 total-participants column (`356 819 + 30 702 + 358 833 = 746 354`), where `746 354 - 599 912 = 146 442` (`19.6%`), though even that differs from `186 875` and `19%`.

Additionally, the Results text reports `8.4%` drinking more than 350 g/week, whereas summing Table 1's `>=350 g/week` row (`25 432 + 1796 + 25 201 = 52 429`) over `599 912` gives `8.74%`. This 0.34-point difference is consistent with the boundary distinction between strictly greater than 350 g/week in text and `>=350` g/week in Table 1, and is not counted as an error.

## Falsification Checks & Alternative Explanations

Before confirming the `19%` defect, alternative explanations were checked: (a) rounding variation (`23.75%` cannot round or truncate to `19%`); (b) missing alcohol-status exclusions (`186 875 + 599 912 = 786 787` leaves zero residual participants); and (c) Lancet decimal/thousands formatting (verified spaces in `786 787`, `186 875`, and `599 912`). None reconciles `19%` with `186 875 / 786 787`.

## Limitations & Scope of Verdict

This audit verified descriptive counts, percentages, and selected primary hazard ratios printed in the main article. It does not re-estimate Cox models from individual-participant data, assess regression-dilution calibration slopes, or inspect supplementary appendix tables. Because the error is isolated to a single descriptive proportion in the cohort-selection sentence, the main findings on alcohol thresholds among the 599 912 current drinkers stand intact.
