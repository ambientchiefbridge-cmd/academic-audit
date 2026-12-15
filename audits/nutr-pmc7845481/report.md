# Audit Report: Measuring human capital: a systematic analysis of 195 countries and territories, 1990-2016

- Work ID: `nutr-pmc7845481`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31941-x`
- PMCID: `PMC7845481`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease (GBD) expected human capital study by Lim et al., published in The Lancet on Oct 6, 2018 (DOI `10.1016/s0140-6736(18)31941-x`, PMCID `PMC7845481`). The study constructs an expected human capital metric (health-, education-, and learning-adjusted expected years lived from age 20 to 64 years) across 195 countries and territories from 1990 to 2016, synthesizing 2,522 censuses and surveys, 1,894 student learning tests, seven GBD 2016 functional health conditions, and GBD 2016 age-specific mortality rates.

The canonical anchor in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc7845481`), verified via SHA-256. No supplementary files or `<table-wrap>` tables are present in the JATS XML or PMC S3 manifest, so verification focuses on the Methods location-count accounting, Results uncertainty intervals, Discussion meta-analysis interval, and full-text integrity.

## Audited Claims & Verbatim Quotes

Six claims were verified directly against the canonical JATS XML:

1. **Learning assessment location counts**: Methods (`sec2`) states `"These data comprise1894 tests, covering 4345 location-subjects (mathematics, science, and reading) across 295 unique locations (132 countries and 163 subnational locations)."`
2. **Japan 2016 expected human capital**: Results (`sec3`) states `"Japan in 2016 had the highest expected human capital of 24·1 expected years lived (95% UI 23·2-25·0)"`.
3. **Turkey 2016 expected human capital**: Results (`sec3`) states `"yielding expected human capital of 20·3 years (18·6-21·8) in 2016, up from 8·4 years (7·9-8·9) in 1990."`
4. **Finland 1990 expected human capital**: Results (`sec3`) states `"with Finland (24・8 years; 95% UI 24・0-25・6)"`.
5. **Iron-supplementation IQ meta-analysis**: Discussion (`sec4`) states `"anaemic premenopausal women experiencing a 2・5-point (95% CI 1・24–3・76) improvement in IQ following iron supplementation."`
6. **Full-text integrity**: Discussion (`sec4`) states `"We provide the first comprehensive assessment of expected human capital for 195 countries from 1990 to 2016."`

## Deterministic Forensic Verification

All six deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-contingency-learning-locations` (`contingency`): `132` national plus `163` subnational testing locations sum to `295` unique locations (`132 + 163 = 295`).
2. `chk-reg-japan-ehc-2016` (`regression_consistency`): Japan's 2016 expected human capital (`24.1` years) sits at the exact midpoint of its 1000-draw 95% UI `[23.2, 25.0]`.
3. `chk-reg-turkey-ehc-2016` (`regression_consistency`): Turkey's 2016 expected human capital (`20.3` years) lies inside its 1000-draw 95% UI `[18.6, 21.8]` (midpoint `20.2`).
4. `chk-reg-finland-ehc-1990` (`regression_consistency`): Finland's 1990 expected human capital (`24.8` years) sits at the exact midpoint of its 95% UI `[24.0, 25.6]`.
5. `chk-reg-iron-iq-meta` (`regression_consistency`): The cited 14-RCT iron-supplementation IQ gain (`2.5` points) sits at the exact midpoint of its 95% CI `[1.24, 3.76]`.
6. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Automated screening of the full JATS XML detected zero conversational assistant prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Results text (`sec3`), every reported expected human capital value and component estimate (19 point estimates with 95% UIs or IQRs across Japan, Ethiopia, Turkey, Finland, Iceland, Denmark, Canada, Netherlands, Portugal, and GDP-growth quartiles) was also screened programmatically; all 19 satisfy `lower <= estimate <= upper`. Note that the composite formula in Methods (`sec2`) multiplies age-group survival-weighted functional health by age-group learning-adjusted education summed over 5-year age intervals (`20-64` and `5-24` years).

## Falsification Checks & Alternative Explanations

We tested whether Japan's overall component averages (`43.9` expected years lived, `12.4/18` years of education, `0.95` learning, `0.85` functional health) yield `24.1` when multiplied directly: `43.9 * 0.85 * (12.4 * 0.95 / 18) = 24.42`, differing slightly from `24.1` because the Methods equation sums age-group products (`nL_xt * FH_xt` and `Edu_xt * Learn_xt`) across 5-year age bands rather than multiplying overall aggregate means. The `0.32`-year difference is therefore an expected Jensen/covariance effect of age-stratified summation rather than an arithmetic contradiction.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the six audited checks and the programmatic screen of all 19 Results intervals. Underlying census microdata, international student test files, GBD 2016 posterior draws, and the external appendix were not included in the PMC archive and were not re-estimated.
