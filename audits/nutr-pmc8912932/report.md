# Audit Report: Estimating excess mortality due to the COVID-19 pandemic: a systematic analysis of COVID-19-related mortality, 2020–21

- Work ID: `nutr-pmc8912932`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02796-3`
- PMCID: `PMC8912932`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the COVID-19 Excess Mortality Collaborators systematic analysis published in The Lancet (DOI 10.1016/s0140-6736(21)02796-3; PMCID PMC8912932; 2297 citations in OpenAlex). It estimates cumulative excess deaths and excess mortality rates from Jan 1, 2020, to Dec 31, 2021 across 191 countries and territories (and 252 subnational units). The canonical source anchor is the NCBI PMC JATS full text (`pmc_pmc8912932`), recorded with its SHA-256 digest in `source_snapshot.json`. No clinical trial registry record applies to this observational mortality modelling study.

The JATS XML contains one comprehensive 442-row table (`tbl1`, reported COVID-19 deaths, excess deaths, rates per 100 000, and excess-to-reported mortality ratios) and four figures. No figure image was read, and all audited quantities are printed in the JATS XML text and Table 1.

## Audited Claims & Verbatim Quotes

Three sets of printed claims from Table 1 (`tbl1`) and Discussion (`cesec100`) were audited. First, Discussion compares estimates against The Economist model across 187 shared countries: "For a majority of the countries and territories covered by both analyses (104 of 187), the uncertainty intervals from this study and those from The Economist overlap" and "at least a 25% difference is observed in 129 of 187 countries." Second, Table 1 reports the global excess-to-reported mortality ratio as `3·07 (2·88 to 3·30)`, derived from `120·3 (113·1 to 129·3)` excess deaths per 100 000 and `39·2` reported COVID-19 deaths per 100 000 (`18 200 000` excess vs `5 940 000` reported deaths). Third, Table 1 reports super-region death counts including High income (`1 840 000` reported; `2 640 000` excess) and Latin America and the Caribbean (`1 520 000` reported; `2 860 000` excess).

## Deterministic Forensic Verification

Three deterministic checks were executed against the JATS XML:

1. `chk-discussion-economist-187` (`contingency`, `REPRODUCED_CLEAN`). Counts `[[104, 83], [129, 58]]` conserve the 187-country denominator in both comparisons (`104 + 83 = 187` and `129 + 58 = 187`). No p value is printed for this comparison.
2. `chk-t1-global-ratio-307` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`, `REPRODUCED_CLEAN`). With `asymmetric_method_disclosed=true` reflecting the Methods disclosure that 95% UIs were produced from 100 posterior draws of covariates, coefficients, and residuals, the printed ratio `3.07` lies inside `2.88` to `3.30` and near the geometric midpoint `3.083`, matching `120.3 / 39.2 = 3.069` and `18 200 000 / 5 940 000 = 3.064`.
3. `chk-t1-superregion-counts` (`contingency`, `REPRODUCED_CLEAN`). Counts `[[1840000, 2640000], [1520000, 2860000]]` for High income and Latin America and the Caribbean conserve exact margins (`3 360 000` reported; `5 500 000` excess).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 440 data rows of Table 1 were scanned externally in Python for ratio consistency (`excess_rate / reported_rate` vs printed ratio) and population consistency (`reported_deaths / reported_rate` vs `excess_deaths / excess_rate`). Every row reproduces within the rounding interval of printed one-decimal rates (for example, China and North Korea have printed reported rates of `0.2` per 100 000, which round from approximately `0.16`, explaining `0.6 / 0.16 = 3.71`). Summing the seven super-regions in Table 1 yields `5 941 000` reported deaths and `18 220 000` excess deaths, matching the Global row (`5 940 000` and `18 200 000`) at 3 significant digits.

## Falsification Checks & Alternative Explanations

Sensitivity to Bayesian draw-based interval asymmetry was handled by setting `asymmetric_method_disclosed=true` per the Methods disclosure of 100-draw uncertainty estimation; notably, even without that flag, `3.07` agrees closely with the log-midpoint `3.083` of `[2.88, 3.30]`. One minor prose discrepancy not counted as a kernel defect was observed in Results: while Table 1 and two earlier Results sentences state the global excess mortality rate as `120·3` per 100 000, one later sentence comparing Indian states against the global average prints `120·6 per 100 000`. That isolated single-digit difference in prose does not alter Table 1 or the model estimates.

## Limitations & Scope of Verdict

This audit verifies internal count, ratio, and uncertainty-interval arithmetic in Table 1 and Discussion of the JATS full text. It does not re-estimate the six-model ensemble predictions, inspect vital registration inputs, or audit the appendix. Within those bounds, all three checks return `REPRODUCED_CLEAN`.
