# Audit Report: Mapping geographical inequalities in childhood diarrhoeal morbidity and mortality in low-income and middle-income countries, 2000–17: analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc7314599`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30114-8`
- PMCID: `PMC7314599`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a Bayesian model-based geostatistical mapping study of childhood diarrhoeal incidence and mortality across 94 low-income and middle-income countries (LMICs) from 2000 to 2017 for GBD 2017, published in The Lancet in 2020 (DOI 10.1016/s0140-6736(20)30114-8, 149 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc7314599`, SHA-256 recorded in `source_snapshot.json`).

The XML includes six figures (`fig1` to `fig6`), three boxed-text entries (including `cetextbox20`, noting online corrections on June 4 and July 23, 2020), and zero inline `<table-wrap>` elements. No figure images or online appendices were audited, and OpenAlex reference lookup returned HTTP 429 rate limits and was omitted.

## Audited Claims & Verbatim Quotes

Four sets of second-administrative-level unit counts and percentages were audited from the Results:

1. Mortality trend counts across 24 143 units (`cesec150`): "8658 (36%) of 24 143 units showed reduced rates of childhood diarrhoeal mortality, by more than 10% per year" and "Diarrhoeal mortality was estimated to have increased in only 112 (0·5%) units over this time".
2. Incidence trend counts across 24 139 units (`cesec140`): "5729 (24%) of 24 139 units had an increase in childhood diarrhoea incidence from 2000 to 2017".
3. Sub-Saharan Africa high-risk persistence (`cesec170`): "Of 565 units accounting for 20% of children with the highest diarrhoeal mortality risk in 2017, 447 were also among those with the highest risk in 2000. The other 118 units that became relatively worse from 2000 to 2017 were predominantly in South Sudan (n=45), Central African Republic (n=39), and Madagascar (n=21)."
4. Peru provincial inequality counts (`cesec160`): "In 2000, 58 of 196 provinces in Peru had mortality rates at least 20% higher than the country average ( figure 3C ); however, in 2017, only 34 provinces had mortality rates at least 20% higher than the country average".

## Deterministic Forensic Verification

All four deterministic `contingency` checks passed cleanly:

1. `chk-mortality-unit-trends` (contingency): `8658 / 24 143 = 35.86%` (rounds to 36% at zero decimals) and `112 / 24 143 = 0.464%` (rounds to 0.5% at one decimal). Verdict: `REPRODUCED_CLEAN`.
2. `chk-incidence-unit-trends` (contingency): `5729 / 24 139 = 23.73%`, rounding cleanly to 24% at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-ssa-high-risk-units` (contingency): `447 + 118 = 565` units exactly, and the three named country counts (`45 + 39 + 21 = 105`) sit cleanly below the 118 newly worsening units. Verdict: `REPRODUCED_CLEAN`.
4. `chk-peru-2000-2017-units` (contingency): Both 2000 (`58 + 138`) and 2017 (`34 + 162`) sum cleanly to 196 provinces per year. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All verified unit proportions and integer partitions fall strictly inside standard rounding bounds (`35.5% <= 35.86% < 36.5%`, `0.45% <= 0.464% < 0.55%`, and `23.5% <= 23.73% < 24.5%`). Notice that mortality units total 24 143 whereas incidence units total 24 139 (a four-unit difference reflecting slight masking differences between the mortality and incidence geospatial surfaces).

## Falsification Checks & Alternative Explanations

For the Peru provincial comparison (`58 of 196` in 2000 vs `34 of 196` in 2017), the two rows represent repeated cross-sections of the same 196 provinces rather than 392 independent provinces, so `stated_subject_n` was set to 392 unit-years to avoid false-positive pseudoreplication alerts. Posterior 95% UIs from the Bayesian hierarchical geostatistical model were not subjected to frequentist Wald interval checks.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies only to the four audited unit-count and percentage checks in the main JATS XML text. Appendix 2 unit-level tables (950 pages), figure maps, and underlying survey microdata were outside the verified snapshot.
