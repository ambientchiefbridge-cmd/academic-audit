# Audit Report: Global fertility in 204 countries and territories, 1950–2021, with forecasts to 2100: a comprehensive demographic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11122687`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)00550-6`
- PMCID: `PMC11122687`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2021 (GBD 2021) fertility analysis published in The Lancet in 2024, estimating total fertility rates (TFRs) and livebirths across 204 countries and territories from 1950 to 2021 and forecasting fertility scenarios to 2100 (DOI 10.1016/s0140-6736(24)00550-6, PMCID PMC11122687). The canonical anchor is the PubMed Central JATS full text (`pmc_pmc11122687`), whose SHA-256 digest is recorded in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because this is a demographic modelling study.

The JATS file contains two large location-level tables (Table 1 for TFR, livebirths, and net reproductive rate across 204 countries, 21 regions, and 7 super-regions; Table 2 for scenario forecasts) and five figures. No figure image was read for numerical extraction.

## Audited Claims & Verbatim Quotes

The audited claims cover the replacement-level fertility country counts and percentages out of 204 countries and territories across the Abstract and Results (`sec[@id='cesec110']`). Each locator in `proof.json` stores a quote verified against the JATS XML.

In the Summary, the paper reports TFR remaining above 2.1 in "94 (46·1%) countries and territories in 2021". In the Results, the paper reports "below-replacement levels of fertility (TFR <2·1) in 110 of 204 countries and territories", forecasts "that 155 (76·0%) countries and territories will have fertility rates below replacement level in 2050; by 2100, we project this number will increase to 198 (97·1%)", and compares those forecasts with the UN World Population Prospects (WPP) model predicting "that 142 (69·6%) of 204 countries and territories will have fertility rates below replacement level in 2050" and "197 countries and territories (96·6%) projected by WPP to reach TFR below replacement level" by 2100.

## Deterministic Forensic Verification

Four deterministic checks were run on the replacement-fertility counts and percentages.

1. `chk-countries-replacement-2021` (supplement_conservation). The 94 countries and territories above replacement (TFR >2.1) in 2021 and the 110 below replacement (TFR <2.1) in 2021 sum to 204, conserving the full set of 204 GBD locations. Verdict: REPRODUCED_CLEAN.
2. `chk-countries-2021-vs-2050-2100` (contingency). Across 2021, 2050, and 2100, the printed percentages out of 204 locations reproduce at one decimal place: 94/204 equals 46.08% (printed 46.1%), 155/204 equals 75.98% (printed 76.0%), and 198/204 equals 97.06% (printed 97.1%). Verdict: REPRODUCED_CLEAN.
3. `chk-ihme-vs-wpp-2050` (contingency). Comparing IHME (155 of 204) and UN WPP (142 of 204) below-replacement forecasts for 2050, both proportions reproduce at one decimal place (75.98% -> 76.0% and 69.61% -> 69.6%). Verdict: REPRODUCED_CLEAN.
4. `chk-ihme-vs-wpp-2100` (contingency). Comparing IHME (198 of 204) and UN WPP (197 of 204) below-replacement forecasts for 2100, both proportions reproduce at one decimal place (97.06% -> 97.1% and 96.57% -> 96.6%). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how every replacement-threshold percentage maps unambiguously onto integer country counts out of 204. With N = 204, one location equals 0.490 percentage points, so every printed one-decimal percentage uniquely identifies its numerator without rounding ambiguity.

In addition to the four counted checks, we verified Table 1 livebirth conservation across the seven GBD super-regions. Summing the seven super-region mean livebirths (in thousands) yields 129 383.5 against printed Global 129 383.6 in 2021 (difference 0.1 thousand), 112 073.5 against 112 073.6 in 2050 (difference 0.1 thousand), and 72 386.8 against 72 386.8 in 2100 (exact match). In the Abstract, sub-Saharan Africa's 2021 share of global livebirths (37 713.3 / 129 383.6 = 29.15%) matches the printed 29.2% (95% UI 28.7-29.6).

## Falsification Checks & Alternative Explanations

We verified whether the 95% uncertainty intervals (UIs) reported throughout Tables 1 and 2 could reflect asymmetric ratio-CI errors. The Methods explicitly state that uncertainty intervals were calculated as the 2.5th and 97.5th percentiles of 1000 draws for historical estimates and 500 draws for future forecasts, so asymmetric bounds reflect empirical draw distributions rather than Wald-scale miscalculations.

We noted one typographical spacing artefact in Table 1: the Global 2100 livebirths mean is formatted as "723 86·8" rather than "72 386·8" (with bounds "40 812·5-118 843·5"). Because the digits are 72386.8 and match the seven super-region sum (72 386.8) to zero rounding error, this is a thousands-separator spacing typo rather than a numerical error.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the four verified country-count and percentage checks out of 204 locations. Input registration and survey microdata, spatiotemporal Gaussian process regression parameters, MR-BRT forecast draws, and the online appendices were not re-executed.
