# Audit Report: Prevalence of sexual violence against children and age at first exposure: a global analysis by location, age, and sex (1990-2023)

- Work ID: `nutr-pmc12100463`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)00311-3`
- PMCID: `PMC12100463`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a global spatiotemporal modelling and survey analysis in The Lancet estimating the prevalence of sexual violence against children (SVAC) across 204 countries and territories from 1990 to 2023 and the distribution of age at first exposure among respondents aged 13 to 24 years (DOI 10.1016/s0140-6736(25)00311-3). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc12100463`), verified by its SHA-256 hash in `source_snapshot.json`.

Table 1 presents modelled age-standardised and age-specific prevalence estimates with Bayesian 95% uncertainty intervals (UIs), derived from posterior draws rather than closed-form frequentist standard errors. By contrast, the Results narrative (`cesec110`) and Table 2 (`tbl2`) report exact integer counts of national locations, empirical input sources, and individual survey respondents from Demographic and Health Surveys (DHS) and Violence Against Children and Youth Surveys (VACS).

## Audited Claims & Verbatim Quotes

Four sets of printed quantities were audited against their XML anchors:

1. Results (`cesec110`), national location coverage out of 204 locations: `no usable data sources for female SVAC in 63 (30·9%) locations` (leaving 141 locations with female data) and `127 locations (62·3%) having no usable input data` for males (leaving 77 locations with male data).
2. Results (`cesec110`), recent data availability across 451 female sources and 195 male sources: `123 (27·3%) identified sources coming from the last decade (2014–23)` for females and `23·1%, n=45` for males.
3. Table 2 (`tbl2`), female respondent counts in the three super-regions with both VACS and DHS data: Latin America and Caribbean (`1092` VACS + `1049` DHS = `2141` Aggregate), Southeast Asia, east Asia, and Oceania (`89` VACS + `657` DHS = `746` Aggregate), and Sub-Saharan Africa (`4697` VACS + `8930` DHS = `13 627` Aggregate).
4. Table 2 (`tbl2`), total `All data` female Aggregate respondent count (`16 786`) conserved across the five contributing super-regions (`163`, `2141`, `109`, `746`, `13 627`).

## Deterministic Forensic Verification

1. `chk-results-country-data-coverage` (`contingency`). The 204-location coverage matrix `[[141, 63], [77, 127]]` matches both row totals of `204`, and both printed missing-data percentages reproduce at one decimal place (`63/204 = 30.88%` rounds to `30.9%`; `127/204 = 62.25%` rounds to `62.3%`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-results-recent-sources` (`contingency`). The 2014-2023 source counts across `451` female and `195` male sources (`[[123, 328], [45, 150]]`) reproduce both printed percentages at one decimal place (`123/451 = 27.27%` -> `27.3%`; `45/195 = 23.08%` -> `23.1%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-female-vacs-dhs-regions` (`contingency`). All three super-region VACS and DHS counts sum exactly to their printed Aggregate row totals (`2,141`, `746`, and `13,627`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-all-female-n-conservation` (`supplement_conservation`, `denominator_conservation`). The five super-region female counts (`163 + 2,141 + 109 + 746 + 13,627`) sum exactly to `16,786`, matching the printed `All data` Aggregate N with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every verified count and percentage is invariant under exact integer division and summation. In addition to the four kernel checks, the Table 2 `All data` female Aggregate percentiles (`7.7%` before age 12, `41.6%` before age 16, and `67.3%` before age 18) match the N-weighted combination of `All data` VACS (`6,041`: `10.3%`, `49.1%`, `74.6%`) and DHS (`10,745`: `6.2%`, `37.4%`, `63.2%`) within `0.02` percentage points (`7.68%`, `41.61%`, `67.30%`), and the single-year-of-data counts (`56/141 = 39.7%` for females; `43/77 = 55.8%` for males) also reproduce within one decimal place.

## Falsification Checks & Alternative Explanations

No footnotes or missingness disclosures contradict the audited counts. Table 2 explicitly discloses that high-income and North Africa and the Middle East super-regions lacked eligible DHS or VACS microdata and that South Asia lacked male VACS data, matching the `NA` entries and the exclusion of those super-regions from the `16,786` female and `3,088` male totals. Modelled Table 1 `95% UI` intervals were intentionally excluded from Wald log-CI symmetry checks because the Methods specify posterior draw quantiles (`2.5th` and `97.5th` percentiles).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four deterministic source-count and Table 2 respondent-conservation checks documented above. It does not independently re-run the spatiotemporal Bayesian prevalence model or audit individual survey microdata from the 460 underlying sources or supplementary appendix tables.
