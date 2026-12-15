# Audit Report: Global, regional, and national burden of diabetes from 1990 to 2021, with projections of prevalence to 2050: a systematic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc10364581`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)01301-6`
- PMCID: `PMC10364581`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the GBD 2021 systematic analysis of diabetes prevalence, DALYs, and risk-attributable burden from 1990 to 2021 with prevalence projections to 2050 across 204 countries and territories, published in The Lancet on July 15, 2023 (DOI `10.1016/s0140-6736(23)01301-6`, cited 6479 times in OpenAlex). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc10364581`, SHA-256 `6d40feb04dc5df10b7f74a41e09232087dd44b3bc53ef86db2d494ed123072ec`). All modelled epidemiological rates and forecasts are accompanied by 95% uncertainty intervals (95% UI) from posterior simulation draws, and all geographic proportions use the 204-country GBD location hierarchy as the explicit denominator.

## Audited Claims & Verbatim Quotes

We anchored and verified the sex-ratio country counts and multiple country-threshold percentages reported in the Results section (`sec[@id='cesec130']`). The sex-split statements read: "In 64 (31·4%) countries and territories, age-standardised diabetes prevalence was lower in males" and "Of the 140 (68·6%) countries and territories where diabetes was more prevalent in males than in females". The country-threshold statements include: "more than 90% of total diabetes cases in 183 (89·7%) countries and territories", "High BMI contributed more than 50% of DALYs in 167 (81·9%) countries and territories", "increased by more than 100% in 97 (47·5%) of 204 countries and territories", and "projected to exceed 10% in 89 (43·6%) countries and territories and to surpass 20% in 24 (11·8%) countries and territories."

## Deterministic Forensic Verification

All three deterministic checks passed with `REPRODUCED_CLEAN`.

1. `chk-cnt-sex-prevalence-countries` (`contingency`). The partition `[64, 140]` sums to 204, with 64/204 = 31.3725% (rounding to 31.4%) and 140/204 = 68.6275% (rounding to 68.6%). Verdict: `REPRODUCED_CLEAN`.
2. `chk-supp-204-country-sex-conservation` (`supplement_conservation`, mode `denominator_conservation`). The two mutually exclusive sex-comparison counts (64 + 140) equal 204 with zero missing countries. Verdict: `REPRODUCED_CLEAN`.
3. `chk-cnt-204-country-thresholds` (`contingency`). Across the five threshold classifications out of 204 countries and territories, every printed one-decimal percentage reproduces exactly: 183/204 = 89.7059% (89.7%), 167/204 = 81.8627% (81.9%), 97/204 = 47.5490% (47.5%), 89/204 = 43.6275% (43.6%), and 24/204 = 11.7647% (11.8%). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces how each printed country count maps uniquely to its printed one-decimal percentage under `N = 204`. Because `100 / 204 = 0.4902` percentage points per country exceeds 0.1 percentage points, each one-decimal percentage uniquely identifies its integer numerator out of 204: no adjacent integer (`n - 1` or `n + 1`) rounds to the same printed percentage. Additionally, the two-component forecast decomposition in Results ("49·6% is driven by trends in obesity, and the remaining 50·4% is driven by demographic shifts") sums to 100.0%, and summing the seven super-region 2021 DALY counts in Table 1 (4370 + 12800 + 9160 + 6650 + 18000 + 20800 + 7560 = 79,340 thousand) matches the printed Global total (79,200 thousand) within 0.18%, consistent with three-significant-figure rounding.

## Falsification Checks & Alternative Explanations

In Table 1, summing the printed country rows inside the Caribbean (891.9 thousand vs regional total 924 thousand) and Oceania (293.89 thousand vs regional total 308 thousand) falls slightly below the regional totals by 3.5% and 4.6%, respectively. In the GBD 2021 location hierarchy, regional aggregates include non-sovereign territories not listed individually among the 204 countries and territories, whereas the audited country-count percentages explicitly restrict their denominator to the 204 listed countries and territories ("Diabetes estimates were generated for 204 countries and territories"). Therefore, `N = 204` is confirmed as the exact denominator for every audited percentage.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited country-count conservation and percentage calculations in the published JATS full text. External supplementary tables (tables S1–S26), underlying 27 193 data sources, and the linked forecast codebase were not executed in this bundle.
