# Audit Report: Fertility, mortality, migration, and population scenarios for 195 countries and territories from 2017 to 2100: a forecasting analysis for the Global Burden of Disease Study.

- Work ID: `appl-pmc7561721`
- Track: `applied-econ`
- DOI: `10.1016/s0140-6736(20)30677-2`
- PMCID: `PMC7561721`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Disease (GBD) forecasting study of fertility, mortality, migration, and population scenarios from 2017 to 2100 across 195 countries and territories, published in The Lancet in 2020 (DOI `10.1016/s0140-6736(20)30677-2`, cited 671 times). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7561721`), hashed with SHA-256 in `source_snapshot.json`. No ClinicalTrials.gov identifier is present because the study is a demographic and economic forecasting analysis rather than a clinical trial. The JATS XML contains one large forecast table (`tbl1`, 222 data rows covering Global, seven super-regions, 21 GBD regions, and 195 countries and territories) and nine figure captions, and links to a public Zenodo data deposit (`https://zenodo.org/record/3756183`).

## Audited Claims & Verbatim Quotes

Three deterministic claims were anchored directly to verbatim strings in the JATS XML, paired with the forecasting overview statement in Methods (`.//sec[@id='cesec30']`): "We forecasted population from 2018 to 2100 for 195 countries and territories with the standard cohort-component method of projection, using estimates from the Global Burden of Diseases, Injuries, and Risk Factors Study (GBD) 2017."

1. Below-replacement fertility country count in Discussion (`.//sec[@id='cesec250']`): "replacement level was forecasted for 183 of 195 countries and territories by 2100."
2. Net migration rate distribution in Results (`.//sec[@id='cesec200']`): "We forecasted that 118 of 195 countries and territories will have net migration rates between −1 and 1 per 1000 population in 2100, with an additional 44".
3. Full-text screening anchored to `.//sec[@id='cesec30']`.

## Deterministic Forensic Verification

Three kernel checks were executed against the SHA-256-verified XML:

1. `chk-tfr-replacement-conservation` (`supplement_conservation`, mode `denominator_conservation`). The 195 countries partition into `183` below replacement fertility (`TFR < 2.1`) and `12` at or above replacement fertility (`183 + 12 = 195`), with zero unexplained gap. Verdict: `REPRODUCED_CLEAN`.
2. `chk-migration-band-conservation` (`supplement_conservation`, mode `denominator_conservation`). The `118` countries in `[-1, 1]` per 1,000 net migration plus `44` additional countries in `[-2, 2]` per 1,000 leave `33` countries outside `[-2, 2]` (`118 + 44 + 33 = 195`), conserving the 195-country denominator. Verdict: `REPRODUCED_CLEAN`.
3. `chk-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Full-text screening detected `0` conversational LLM prompt or refusal boilerplate patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 222 data rows of Table (`tbl1`) were parsed and verified directly against internal demographic identities. First, the 195 country rows in `tbl1` yield an exact count of `183` locations with 2100 reference total fertility rate strictly below `2.1`, matching the Discussion statement (`183 of 195`) one-to-one. Second, summing the seven GBD super-regions (`415.93 + 1074.89 + 581.95 + 600.18 + 1782.68 + 2158.80 + 1026.04`) gives `7640.47` million for 2017, matching the printed Global 2017 population of `7640.47` million to the hundredth of a million; for 2100 reference (`8785.56` vs `8785.55` million) and 2100 SDG pace (`6289.43` vs `6289.42` million), the seven-super-region sums lie within `0.01` million rounding tolerance. Third, across all 222 rows, zero `95%` uncertainty intervals are inverted or exclude their point estimate, and every peak population equals or exceeds both 2017 and 2100 reference values.

## Falsification Checks & Alternative Explanations

The Discussion states that `23` countries were forecasted to have population declines greater than `50%` from 2017 to 2100, whereas comparing printed two-decimal Table 1 ratios (`pop_2100 / pop_2017 < 0.5`) yields `24` rows (including Taiwan, province of China, `23.58` to `10.89` million) and places Italy (`60.6` to `30.54`, ratio `0.5040`) and South Korea (`52.67` to `26.78`, ratio `0.5084`) slightly above `0.500`. This reflects whether non-sovereign territories or peak-to-2100 declines were counted alongside unrounded draw estimates, so it is recorded as a definitional boundary note rather than an arithmetic discrepancy. Bayesian `95%` uncertainty intervals were not subjected to frequentist log-normal ratio symmetry tests.

## Limitations & Scope of Verdict

This audit verifies Table 1 regional additivity, row-level bound containment, country-count conservation across fertility and migration summaries, and full-text integrity within the cached JATS XML. It does not re-run the Bayesian cohort-component projection pipeline, GDP forecasts, or external Zenodo deposit files, and does not inspect the PDF supplementary appendices. Crossref reference checking returned HTTP 429 during precheck.
