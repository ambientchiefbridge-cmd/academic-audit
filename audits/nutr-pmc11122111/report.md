# Audit Report: Global incidence, prevalence, years lived with disability (YLDs), disability-adjusted life-years (DALYs), and healthy life expectancy (HALE) for 371 diseases and injuries in 204 countries and territories and 811 subnational locations, 1990–2021: a systematic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11122111`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)00757-8`
- PMCID: `PMC11122111`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the Global Burden of Disease Study 2021 systematic analysis of 371 diseases and injuries across 204 countries and territories and 811 subnational locations from 1990 to 2021, published in The Lancet on May 18, 2024 (DOI `10.1016/s0140-6736(24)00757-8`, cited 6640 times in OpenAlex). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc11122111`, SHA-256 `fda8b6c0212ca94e2a2ecc4e8abe4b1df6b7f7c55ba5d3664d52b564e86edfbf`). The study synthesizes 100 983 data sources, including 75 459 non-fatal sources, using Bayesian meta-regression (MR-BRT) and compartmental modelling. All modelled burden estimates and percentage changes are reported with 95% uncertainty intervals (95% UI) derived from posterior simulation draws rather than frequentist confidence intervals or null-hypothesis significance tests.

## Audited Claims & Verbatim Quotes

Three deterministic claims from the Results section (`sec[@id='cesec190']`) were anchored and tested. First, the count and percentage of countries where COVID-19 was the leading cause of age-standardised DALY rates: "COVID-19 was the leading cause of age-standardised DALY rates in 95 (47%) of 204 countries and territories." Second, the count and percentage of countries showing improvement in HALE at birth between 2010 and 2021: "We estimated improvement in HALE at birth in 59 (29%) of 204 countries and territories between 2010 and 2021". Third, the mutually exclusive cause-group composition of the 25 leading Level 3 causes of DALYs in 2021: "In total, 15 non-communicable diseases, seven CMNN diseases, two types of injuries, and other COVID-19 pandemic-related outcomes featured within", paired with the YLD top-25 composition "21 non-communicable diseases, three CMNN diseases, and one injury featured within the 25 leading Level 3 causes of YLDs globally in".

## Deterministic Forensic Verification

All three deterministic checks passed with `REPRODUCED_CLEAN`.

1. `chk-cnt-countries-covid-daly-lead` (`contingency`). For 95 of 204 countries and territories, the exact percentage is 46.5686%, which rounds to 47% at zero decimal places under both half-up and half-even rounding. The implicit complement is 109 countries (53.43%). Verdict: `REPRODUCED_CLEAN`.
2. `chk-cnt-countries-hale-improvement` (`contingency`). For 59 of 204 countries and territories, the exact percentage is 28.9216%, which rounds to 29% at zero decimal places. The implicit complement is 145 countries (71.08%). Verdict: `REPRODUCED_CLEAN`.
3. `chk-supp-top25-daly-yld-causes` (`supplement_conservation`, mode `denominator_conservation`). Summing the four cause groups among the top 25 Level 3 causes of DALYs (15 + 7 + 2 + 1) equals 25 exactly, with zero missing items. Likewise, the three groups among the top 25 Level 3 causes of YLDs (21 + 3 + 1) sum to 25. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram maps the extracted counts (`n = 95`, `n = 59` out of `N = 204`, and `[15, 7, 2, 1]` out of `25`) through exact Decimal rounding and additive conservation. At zero decimal places, any integer count from 95 to 96 out of 204 maps to 47% (exact range 46.569% to 47.059%), and any integer count from 59 to 60 out of 204 maps to 29% (exact range 28.922% to 29.412%). Both printed percentages lie strictly inside the feasible rounding interval for `N = 204`. In addition, the main-text decomposition of 2021 global all-cause DALYs (2.88 billion) into 907 million YLDs (31.3%) and 1.98 billion YLLs (68.7%) sums to 2.887 billion (within three-significant-figure rounding of 2.88 billion), and 31.3% + 68.7% = 100.0%. Similarly, male DALYs (1.55 billion) plus female DALYs (1.33 billion) equal 2.88 billion exactly, and the percentages in the Top 25 YLD table match counts divided by 907 million within three-significant-figure rounding.

## Falsification Checks & Alternative Explanations

Alternative denominators were checked for the country-level percentages. Because GBD 2021 explicitly defines its national location hierarchy as 204 countries and territories, no subnational or missing-location adjustment applies to these proportions. The apparent gap between the sum of the three standard Level 1 DALY groups in 2021 (1.73 billion NCDs + 831 million CMNN + 248 million injuries = 2.809 billion) and total all-cause DALYs (2.88 billion) is explained in the paper by the separate classification of other COVID-19 pandemic-related outcomes alongside the standard Level 1 categories, matching the 2021 top-25 breakdown where that category is counted as a fourth group. Because the reported 95% UIs come from posterior draw quantiles of Bayesian models rather than symmetric normal approximations, log-ratio CI midpoint tests were appropriately not applied.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited count, percentage, and cause-group conservation checks in the JATS full text. Underlying GBD 2021 input datasets, Appendix 1 and Appendix 2 supplementary tables, and draw-level posterior simulations were not part of the canonical snapshot and were not independently re-executed.
