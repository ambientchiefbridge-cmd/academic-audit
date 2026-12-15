# Audit Report: Worldwide trends in diabetes prevalence and treatment from 1990 to 2022: a pooled analysis of 1108 population-representative studies with 141 million participants

- Work ID: `nutr-pmc7616842`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)02317-1`
- PMCID: `PMC7616842`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines Zhou et al. (2024), the NCD Risk Factor Collaboration (NCD-RisC) pooled Bayesian hierarchical meta-regression analysis of diabetes prevalence and treatment across 200 countries and territories from 1990 to 2022, published in The Lancet. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7616842`, PMCID PMC7616842), recorded with its SHA-256 digest in `source_snapshot.json`.

The study pools 1,108 population-representative studies conducted between 1980 and 2022 comprising 141 million adults aged 18 years or older with measured fasting plasma glucose, HbA1c, or both. Diabetes prevalence was modelled for adults aged 18 years or older, and pharmacological treatment coverage for adults aged 30 years or older, in R version 4.3.1, with 95% credible intervals (CrIs) defined as the 2.5th to 97.5th percentiles of posterior draws.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim passages in `PMC7616842_fullText.xml`. First, Methods (`S7`) reports that out of `1108` studies, `833 (75%)` had data on treatment and `275 (25%)` did not, and `175 (88%)` of `200` countries had at least one study. Second, Results (`S13`) partitions the `200` countries by 1990-2022 age-standardised prevalence change at posterior probability >0.80: decreased in women in Japan, Spain, and France (`3`) and men in Nauru (`1`); unchanged in `66` (women) and `44` (men); and increased in `131` (women) and `155` (men). Third, Results (`S13`) partitions the `200` countries by treatment coverage change: increased in `118 (59%)` for women and `98 (49%)` for men; unchanged in `82` (women) and `101` (men); and decreased in men in Jamaica (`1`). Fourth, Results (`S13`) reports `828 million (95% CrI 757-908)` adults with diabetes in 2022, composed of `420 million (372-473)` women and `408 million (356-467)` men. Fifth, all printed 95% CrIs in the text were checked for bound ordering.

## Deterministic Forensic Verification

1. `chk-pooled-studies-treatment-data` (`contingency`): **REPRODUCED_CLEAN**. The study counts `833 + 275 = 1,108`, and `833 / 1,108 = 75.18%` (`75%`) and `275 / 1,108 = 24.82%` (`25%`) reproduce cleanly at zero decimal places.
2. `chk-prevalence-trend-countries` (`contingency`): **REPRODUCED_CLEAN**. Prevalence trend categories sum exactly to `200` countries for women (`131 + 66 + 3 = 200`) and `200` countries for men (`155 + 44 + 1 = 200`).
3. `chk-treatment-trend-countries` (`contingency`): **REPRODUCED_CLEAN**. Treatment trend categories sum exactly to `200` countries for women (`118 + 82 + 0 = 200`; `118 / 200 = 59.0%`) and `200` countries for men (`98 + 101 + 1 = 200`; `98 / 200 = 49.0%`).
4. `chk-2022-global-sex-counts` (`supplement_conservation`): **REPRODUCED_CLEAN**. Women (`420` million) plus men (`408` million) equal the global total (`828` million) without rounding drift.
5. `chk-2022-global-diabetes-cri` (`regression_consistency`): **REPRODUCED_CLEAN**. The 2022 global adult diabetes estimate (`828` million) lies inside its Bayesian 95% credible interval (`757` to `908` million).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Additional numerical claims in Results and Table 1 were checked for internal consistency. First, `175 / 200 = 87.5%`, which rounds to the printed `88%` country data coverage. Second, `445 million (95% CrI 401-496)` adults aged 30 years or older with untreated diabetes in 2022 divided by `129 million (112-147)` in 1990 equals `3.45`, matching the printed `3.5 times`. Third, India's untreated diabetes count (`133` million) divided by the global untreated count (`445` million) equals `29.89%`, matching the printed `30%`. Fourth, every Bayesian 95% CrI printed in Results (`13.9% [12.3-15.8]`, `14.3% [12.5-16.4]`, `828 [757-908]`, `630 [554-713]`, `420 [372-473]`, `408 [356-467]`, `445 [401-496]`, `86% [74-95]`, `77% [60-89]`) is non-inverted with the point estimate strictly interior.

## Falsification Checks & Alternative Explanations

Because the Methods explicitly state that uncertainty intervals are 2.5th to 97.5th percentiles of Bayesian posterior draws (`95% CrI`), slight asymmetry on the natural or percentage scale is expected and does not indicate an error. Table 1 (proportion of people with untreated diabetes who were undiagnosed across eight super-regions, 2005-22) omits credible intervals and explicitly discloses in its footnote that values are sample-size-weighted averages across studies rather than model posterior draws, so Table 1 was not tested for interval symmetry.

## Limitations & Scope of Verdict

This audit is restricted to deterministic verification of study counts, country-level trend partitions, sex-sum conservation, and Bayesian interval consistency in `PMC7616842_fullText.xml`. Individual-level survey datasets across the 1,108 pooled studies and country-level posterior draws in the online appendix were not re-run. Within this scope, all five checks support the verdict `REPRODUCED_CLEAN`.
