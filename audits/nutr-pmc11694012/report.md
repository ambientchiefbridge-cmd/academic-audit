# Audit Report: Global, regional, and national stillbirths at 20 weeks' gestation or longer in 204 countries and territories, 1990–2021: findings from the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11694012`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01925-1`
- PMCID: `PMC11694012`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study (GBD) 2021 analysis of global, regional, and national stillbirths at 20 weeks' gestation or longer from 1990 to 2021 across 204 countries and territories, published in The Lancet (DOI `10.1016/s0140-6736(24)01925-1`, PMCID `PMC11694012`). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc11694012`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier is applicable to this demographic and burden modelling study.

The paper synthesises 11 412 data sources using Bayesian meta-regression and spatiotemporal Gaussian process regression to estimate stillbirth counts and stillbirth rates per 1000 births across five Socio-demographic Index (SDI) quintiles, seven GBD super-regions, 21 regions, and 204 countries and territories, reporting 95% uncertainty intervals (UIs) derived from 1000 posterior draws.

## Audited Claims & Verbatim Quotes

Three country-count claims were anchored verbatim to the JATS XML. First, in the Introduction (`cesec10`), the Every Newborn Action Plan (ENAP) progress statement reads: `"Only 129 (63%) of 204 countries and territories achieved the 2030 ENAP target for stillbirths occurring at 28 weeks or longer in 2021 (≤12 stillbirths per 1000 births). This means that 75 countries and territories"`. Second and third, in Methods (`cesec40`), the input coverage statement reads: `"In total, we extracted stillbirth data from 11 412 sources across 185 of 204 countries and territories"` followed by `"The 19 countries with no data were"` and an explicit list of 19 countries.

## Deterministic Forensic Verification

Three deterministic checks were executed via the repository verification kernel:

1. `chk-enap-target-countries` (`contingency`). The partition `[[129, 75]]` sums to 204 countries and territories, and `129 / 204 = 63.24%` reproduces the printed `63%` at zero decimal places. Verdict: `REPRODUCED_CLEAN`.
2. `chk-data-coverage-countries` (`contingency`). The partition `[[185, 19]]` (countries with input data vs named countries with no data) sums exactly to 204. Verdict: `REPRODUCED_CLEAN`.
3. `chk-country-coverage-conservation` (`supplement_conservation`). Using `denominator_conservation`, the mutually exclusive country counts (`185` and `19`) conserve `main_text_n = 204` with zero unexplained gap. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent arithmetic recomputation across Table 1 and the Results text confirms consistency within three-significant-figure GBD draw rounding. In Table 1, summing the five SDI quintiles in 2021 (`1370 + 1070 + 465 + 79.9 + 53.7 = 3038.6` thousand) matches the printed global total of `3040` thousand (`3.04 million`), as do the earlier benchmark years (`5083` vs `5080` in 1990; `4534.7` vs `4540` in 2000; `3606.9` vs `3610` in 2015; `3142.4` vs `3140` in 2020). Summing the seven GBD super-regions in 2021 (`56.0 + 48.9 + 102 + 237 + 922 + 244 + 1430 = 3039.9` thousand) likewise reproduces `3040` thousand. In Results, every printed regional and SDI share reproduces from its printed numerator and denominator (`0.922 / 3.04 = 30.33%` vs `30.3%` for south Asia; `0.775 / 3.04 = 25.49%` vs `25.5%` for western sub-Saharan Africa; `0.456 / 3.04 = 15.00%` vs `15.0%`; `0.926 / 3.04 = 30.46%` vs `30.5%` before 28 weeks; `2.44 / 3.04 = 80.26%` vs `80.3%` in low and low-middle SDI quintiles).

## Falsification Checks & Alternative Explanations

In Methods (`cesec40`), the listed source breakdown (`234` surveys, `231` published studies, `1633` vital statistics reports, and `10 585` unique location-year combinations of vital registration) sums to `12 683`, which exceeds `11 412` total sources. That difference is explained by the unit description: `10 585` counts location-year vital registration combinations rather than distinct source records, so it is not an arithmetic error. Because GBD 95% UIs come from 1000 empirical posterior draws rather than normal-approximation regressions, log-scale midpoint tests were not applied to those UIs.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the country-level conservation checks, percentage calculations, and Table 1 hierarchical sums verifiable from the JATS XML. Posterior draw inputs, spatiotemporal Gaussian process regression scripts, and appendix tables were not re-executed.
