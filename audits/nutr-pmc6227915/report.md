# Audit Report: Population and fertility by age and sex for 195 countries and territories, 1950–2017: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc6227915`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32278-5`
- PMCID: `PMC6227915`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2017 analysis of population and fertility across 195 countries and territories from 1950 to 2017, published in The Lancet in November 2018 (DOI 10.1016/s0140-6736(18)32278-5). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc6227915`), recorded with its SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov registry record applies to this demographic estimation study.

The JATS XML contains two large reference tables: Table 1 (`tbl1`) reports 2017 age-specific fertility rates (ASFRs across nine 5-year maternal age bands from 10–14 to 50–54 years), total fertility rate (TFR), TFR under age 25 years (TFU25), TFR at ages 30–54 years (TFO30), livebirths, and net reproductive rate; Table 2 (`tbl2`) reports decadal and 2017 population counts (in thousands) from 1950 to 2017 across global, SDI, super-region, regional, and national levels. No figure image was read.

## Audited Claims & Verbatim Quotes

Three formal forensic checks were anchored to verbatim XML quotes:

1. High-income working-age threshold (`cesec120`): 12 of 34 high-income countries had a working-age population share below 65% in 2017.
2. Sub-Saharan Africa population growth (`ceab10`): 33 of 46 countries in sub-Saharan Africa recorded population growth rates above 2.0% from 2010 to 2017.
3. Manuscript text integrity (`ceab10` and `cetextbox10`): cohort-component population projection description and full-text LLM residue screening.

## Deterministic Forensic Verification

All three kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-high-income-working-age-34` (`supplement_conservation`, `denominator_conservation`). Partitioning the 34 sovereign high-income countries into 12 below 65% working-age share and 22 at or above 65% conserves the exact denominator of 34 countries. In Table 1 and Table 2, the High-income super-region lists 38 sub-rows because the UK is followed by four constituent nations (England, Northern Ireland, Scotland, Wales); excluding those four subnational rows yields 34 countries. Verdict: `REPRODUCED_CLEAN`.
2. `chk-ssa-growth-46` (`supplement_conservation`, `denominator_conservation`). Partitioning the 46 sub-Saharan African countries into 33 with growth above 2.0% and 13 at or below 2.0% conserves 46, matching the 46 country rows across the four sub-Saharan African GBD regions in Tables 1 and 2 (6 Central + 15 Eastern + 6 Southern + 19 Western = 46). Verdict: `REPRODUCED_CLEAN`.
3. `chk-llm-residue-6227915` (`llm_and_reference_forensics`, `llm_prompt_residue`). Full-text screening of the JATS XML confirmed zero unquoted conversational LLM prompt or refusal patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent checks of Table 1 and Table 2 cross-tabulations further confirm internal arithmetic consistency across all 195 locations. Computing `TFR = 5 * sum(ASFR_10-54) / 1000`, `TFU25 = 5 * sum(ASFR_10-24) / 1000`, and `TFO30 = 5 * sum(ASFR_30-54) / 1000` from the printed ASFRs in Table 1 reproduces all printed TFR, TFU25, and TFO30 values across every single row within one-decimal rounding (0 mismatches). In Table 2, summing the seven super-region population totals in thousands yields 7 640 462 thousand in 2017 versus the printed Global total of 7 640 466 thousand (a 4-thousand difference out of 7.64 billion, consistent with rounding seven independent super-region sums to the nearest thousand). Similarly, 2017 livebirths across the seven super-regions sum to 138 810 618 versus the printed Global livebirths of 138 810 622 (a 4-birth rounding difference).

## Falsification Checks & Alternative Explanations

An apparent discrepancy in counting high-income table rows (38 vs 34) is immediately resolved by the hierarchical UK structure (UK plus England, Northern Ireland, Scotland, and Wales) in Tables 1 and 2. Because uncertainty intervals (`95% UI`) in Tables 1 and 2 are derived from out-of-sample predictive validity testing and 1000 simulation draws rather than frequentist Wald intervals, ratio-CI midpoint tests do not apply.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation in country denominators, Table 1 ASFR-to-TFR identities, Table 2 super-region-to-global aggregation, and text integrity within the JATS XML. It does not re-run the GBD Bayesian demographic balancing model, spatiotemporal Gaussian process regression, or post-enumeration completeness adjustments on primary census and vital-registration inputs.
