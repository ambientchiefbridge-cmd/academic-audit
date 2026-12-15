# Audit Report: Global, regional, and national prevalence of adult overweight and obesity, 1990–2021, with forecasts to 2050: a forecasting study for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11920007`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)00355-1`
- PMCID: `PMC11920007`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Diseases, Injuries, and Risk Factors Study (GBD) 2021 analysis of adult overweight and obesity prevalence from 1990 to 2021 with reference-scenario forecasts to 2050 across 204 countries and territories (DOI 10.1016/s0140-6736(25)00355-1, PMCID PMC11920007, 1875 citations in the catalog). The canonical source anchor in `source_snapshot.json` is the full-text JATS XML file (`pmc_pmc11920007`), verified by SHA-256 hash. No trial registry entry applies because this is a population-level Bayesian spatiotemporal modelling and forecasting study rather than a clinical trial. The JATS XML contains 26 sections, 1 boxed panel, 5 figure captions, and 0 XML `<table-wrap>` tables.

## Audited Claims & Verbatim Quotes

Three country-level count partitions from the Results sections were audited:

1. Latin America obesity prevalence in 2021 (`.//sec[@id='cesec100']`): "In Latin America, 15 of the 17 countries had a prevalence of obesity among females of more than 30%, although the prevalence among males was slightly lower, with only seven countries exceeding 30%."
2. Global 2021 overweight and obesity threshold count (`.//sec[@id='cesec100']`): "Nearly two-thirds of countries and territories, 133 of 204, recorded an age-standardised prevalence of over 50% for males and females."
3. Global 2050 forecasted threshold counts (`.//sec[@id='cesec130']`): "60 countries and territories are forecasted to have an overweight and obesity prevalence over 80% among females, with 22 of these countries expected to exceed 90%. Among males, 54 countries and territories are forecasted to have an overweight and obesity prevalence above 80%, with 19 countries having a prevalence exceeding 90%."

## Deterministic Forensic Verification

Three deterministic `contingency` checks were executed:

1. `chk-latam-obesity-gt30-by-sex`: The 2x2 table (`[[15, 2], [7, 10]]`) matches the stated 17 Latin American countries in both rows (`17, 17`). The derived two-sided Fisher exact p-value is `0.0104`, which the paper does not print (`REPRODUCED_CLEAN`).
2. `chk-global-2021-gt50-133-of-204`: `133` of `204` countries (`[[133, 71]]`) corresponds to `65.196%` (`65.2%`), matching the stated total of `204` modelled countries and territories and the verbal description of nearly two-thirds (`REPRODUCED_CLEAN`).
3. `chk-forecast-2050-gt80-by-sex`: The 2050 forecast counts (`[[60, 144], [54, 150]]`) conserve the `204` modelled countries per sex, and the nested >90% threshold counts (`22 <= 60` for females; `19 <= 54` for males) obey subset bounds (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All checked country counts represent exact integer partitions of either the 17-country Latin America region or the 204-country GBD location hierarchy (which explicitly notes excluding Western Sahara, French Guiana, and Svalbard). Population totals and relative percentage changes printed in the text were also cross-checked for arithmetic plausibility against rounding bounds: in 2021, `1.00 billion` males plus `1.11 billion` females equals the printed `2.11 billion` global total. Between 1990 and 2021, female obesity rose from `10.2%` to `20.8%` (point-estimate ratio `(20.8 - 10.2) / 10.2 = 103.9%`; 1-decimal rounding bounds allow `102.4%` to `105.4%`, containing the printed `104.9%`), and male obesity rose from `5.8%` to `14.8%` (rounding bounds allow `152.1%` to `158.3%`, containing the printed `155.1%`).

## Falsification Checks & Alternative Explanations

Disclosed `95% uncertainty intervals` (`95% UI`) in this study are explicitly defined in the Methods (`cesec60`) as the 2.5th and 97.5th percentiles of 1000 draws from the posterior distribution of spatiotemporal Gaussian process regression (ST-GPR) and generalised ensemble modelling (GenEM). Applying symmetric Wald log-ratio tests to posterior quantile intervals or draw-level ratios of means would misclassify valid Bayesian asymmetry as error, so no such test was run. Similarly, the Nigerian population forecast change (`36.6 million` in 2021 to `141 million` in 2050, reported as `287.4%`) falls within the draw-level and rounding-bound interval (`287.1%` to `287.5%`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to the audited country-level count partitions in the JATS XML text and arithmetic consistency of global sums and percentage changes within printed rounding intervals. Underlying survey microdata from the 1350 sources, appendix tables (Appendix 1 pp 1–112), and ST-GPR or GenEM model draw files are not included in the JATS XML snapshot and were not re-executed.
