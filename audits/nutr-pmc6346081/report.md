# Audit Report: An evaluation of the effects of lowering blood alcohol concentration limits for drivers on the rates of road traffic accidents and alcohol consumption: a natural experiment

- Work ID: `nutr-pmc6346081`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32850-2`
- PMCID: `PMC6346081`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2019 natural experiment evaluating Scotland's December 2014 reduction in the legal driving blood alcohol concentration (BAC) limit from 0.08 g/dL to 0.05 g/dL against England and Wales as controls, published in The Lancet (DOI 10.1016/s0140-6736(18)32850-2; PMCID PMC6346081). The canonical source anchor is the NCBI PMC JATS XML (`pmc_pmc6346081`), hashed in `source_snapshot.json`. The study is registered on ISRCTN (`ISRCTN38602189`) as an observational comparative interrupted time-series study rather than a ClinicalTrials.gov trial.

All audited figures come from the JATS XML Tables 1 and 2 and Methods/Results text. Table 1 summarizes 34 578 road traffic accidents (RTAs) in Scotland and 527 068 RTAs in England and Wales (561 646 total) from Jan 1, 2013 to Dec 31, 2016. Table 2 presents negative binomial panel regression rate ratios (models a-j) and SARIMA alcohol sales estimates (models k-l).

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 1 driver sex and deprivation counts and four Table 2 negative binomial rate ratios with 95% CIs and p-values. In Table 1 (`tbl1`), driver sex counts are "Male 27 075 (78·3%) 426 533 (80·9%) Female 6938 (20·1%) 88 087 (16·7%) Data missing 565 (1·6%) 12 448 (2·4%)", and socioeconomic deprivation spans deciles 1 to 10 plus missing. In Table 2 (`tbl2`), the primary RTA rate models report Scotland Model c "1·01 (0·94 to 1·08) 0·77", Differences-in-Differences Model c "1·07 (0·98 to 1·17) 0·10", Differences-in-Differences Model d "1·07 (1·02 to 1·13) 0·007", and serious/fatal RTA Differences-in-Differences Model h "1·04 (0·92 to 1·17) 0·54".

## Deterministic Forensic Verification

1. `chk-t1-sex-counts` (contingency). Scotland sex counts (27 075 + 6938 + 565 = 34 578) and England and Wales counts (426 533 + 88 087 + 12 448 = 527 068) match printed column totals, and all six printed percentages reproduce at one decimal. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-deprivation-counts` (contingency). All 11 deprivation rows sum exactly to 34 578 (Scotland) and 527 068 (England and Wales). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-model-c-scotland` (table_ratio_and_subgroup). Geometric midpoint of 0.94 and 1.08 is 1.008 (rounds to 1.01); implied Wald p is 0.779 against printed 0.77. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-model-c-did` (table_ratio_and_subgroup). Geometric midpoint of 0.98 and 1.17 is 1.071; implied Wald p is 0.135 against printed 0.10. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-model-d-did` (table_ratio_and_subgroup). Geometric midpoint of 1.02 and 1.13 is 1.074; implied Wald p is 0.0096 against printed 0.007. Verdict: REPRODUCED_CLEAN.
6. `chk-t2-model-h-did` (table_ratio_and_subgroup). Geometric midpoint of 0.92 and 1.17 is 1.037; implied Wald p is 0.523 against printed 0.54. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Outside the six formally encoded checks, we verified Table 1 age-group totals (sum to 34 578 and 527 068) and all remaining 20 negative binomial rate ratios and CIs in Table 2 (models a through j across Scotland, England and Wales, and DiD). Every ratio lies inside its bound-rounding geometric midpoint interval and agrees with the printed p-value decision threshold at alpha = 0.05. In Model d for Scotland, printed RR 1.00 (0.96 to 1.06) has a geometric midpoint of 1.009 (which rounds to 1.00 under half-unit bound shifts such as 0.955 and 1.055), and the implied Wald p of an unrounded 1.009 is 0.726, matching the printed p=0.73. The SARIMA log-sales models (models k and l) are reported on an additive percentage-change scale (`-0.003 [-0.017 to 0.011]` and `-0.007 [-0.008 to -0.005]`), where arithmetic midpoints equal `-0.003` and `-0.0065`.

## Falsification Checks & Alternative Explanations

We checked whether any registration divergence exists: the study is an observational natural experiment registered on ISRCTN (`ISRCTN38602189`) rather than a randomized trial, so ClinicalTrials.gov endpoint rules do not apply. Precheck reference checks returned HTTP 429 from external servers, so reference-level citation checks were not run.

Discrepancy seen but not counted: in Table 1 (`tbl1`), the most deprived decile in Scotland prints `4687 (13·5%)` out of `n=34 578`, whereas `4687 / 34 578 = 13.5549%` rounds to `13.6%` (a 0.055 percentage-point truncation difference, leaving the 11 Scotland deprivation percentages summing to 100.1%). All 43 other cells across Sex, Age group, and Socioeconomic deprivation in Table 1 match exact one-decimal rounding, and all 11 Scotland deprivation counts sum exactly to 34 578. Following audit policy against flagging minor single-cell rounding/truncation quirks when margins conserve, this observation is documented here without counting it as a finding.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic and statistical consistency of printed counts, percentages, rate ratios, CIs, and p-values in the published JATS XML. Underlying STATS19 police records, automatic traffic counter imputations, and Nielsen alcohol retail data were not deposited or re-executed. Within the audited tables, all checked figures reproduce cleanly.
