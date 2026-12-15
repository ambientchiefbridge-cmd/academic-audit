# Audit Report: Measuring progress from 1990 to 2017 and projecting attainment to 2030 of the health-related Sustainable Development Goals for 195 countries and territories: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc6227911`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32281-5`
- PMCID: `PMC6227911`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2017 analysis of 41 health-related Sustainable Development Goal (SDG) indicators across 195 countries and territories, published in The Lancet in November 2018 (DOI 10.1016/s0140-6736(18)32281-5). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc6227911`), whose SHA-256 digest is recorded in `source_snapshot.json`. No ClinicalTrials.gov identifier is associated with this observational modeling study.

The JATS full text contains two main tables (`tbl1` defining all 52 health-related SDG indicators and `tbl2` presenting 2015 baselines, required annualised rates of change, 90th-percentile benchmarks, and 2030 projections across 40 indicators) alongside six figures. No figure image was digitized, and all checked quantities come directly from the JATS XML text and tables.

## Audited Claims & Verbatim Quotes

Four sets of quantitative claims and text integrity assertions were anchored verbatim to the JATS XML:

1. Indicator coverage in Table 1 footnote and Abstract: 41 measured indicators plus 11 unmeasured indicators out of 52 total health-related SDG indicators.
2. Demographic data-source coverage in Results (`cesec100`): between 2008 and 2017, 165 countries conducted at least one census, 30 had population registries (8 of which also conducted a census since 2008), and 8 countries lacked either source over the full period.
3. Non-communicable disease (NCD) mortality decomposition in Discussion (`cesec150`): of 12.9 million NCD deaths in ages 30 to 69 years in 2017, 6.3 million were due to cardiovascular diseases, 4.9 million to cancers, 1.1 million to chronic respiratory diseases, and 0.6 million to diabetes.
4. Manuscript text integrity in Methods (`cesec20`): full-text JATS XML screening for unedited assistant prompt or refusal artifacts.

## Deterministic Forensic Verification

All four deterministic kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-sdg-indicator-partition` (`supplement_conservation`, `denominator_conservation`). Summing the 41 indicators measured by GBD 2017 and the 11 unmeasured indicators listed in Table 1 yields 52, matching the Summary statement of 41 of 52 health-related SDG indicators. Verdict: `REPRODUCED_CLEAN`.
2. `chk-census-registry-195` (`supplement_conservation`, `denominator_conservation`). Removing the 8 overlapping countries from the 30 countries with population registries leaves 22 registry-only countries; summing 165 census countries, 22 registry-only countries, and 8 countries without either demographic source yields exactly 195 countries and territories. Verdict: `REPRODUCED_CLEAN`.
3. `chk-ncd-deaths-2017-sum` (`supplement_conservation`, `denominator_conservation`). Scaling the printed 2017 NCD death counts in tenths of millions gives 63 + 49 + 11 + 6 = 129, reproducing the printed 12.9 million total in Discussion. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue-6227911` (`llm_and_reference_forensics`, `llm_prompt_residue`). Automated scanning of the full JATS text found zero conversational LLM residue patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the four kernel checks, arithmetic checks were performed across Discussion percentages and Table 2 projections. In Discussion, the reported shares of countries with fewer than one physician per 1000 population (47.2%) and fewer than three nurses or midwives per 1000 population (46.2%) correspond to 92/195 (47.18%, derived) and 90/195 (46.15%, derived), respectively. In Table 2, comparing the 2015 global average and 2030 projected average at the 90th-percentile annualised rate of change shows consistent relative percentage changes (for example, indicator 3.4.1 NCD mortality changes from 382.7 to 258.2 per 100 000, a derived -32.53% change matching the printed -32.5%). Minor 0.1 to 0.8 percentage-point differences on small baseline rates (such as 0.2 to 0.05 or 1.0 to 0.5 per 100 000) reflect single-decimal rounding of unrounded model outputs rather than arithmetic error.

## Falsification Checks & Alternative Explanations

For the 195-country census and registry partition, an alternative naive sum without accounting for overlap (165 + 30 + 8 = 203) would exceed 195 by 8, which the text explicitly resolves by stating that 8 of the 30 registry countries also conducted a census since 2008. Because GBD 2017 uncertainty intervals represent 2.5th and 97.5th percentiles of 1000 posterior draws (`95% UI`) rather than Wald confidence intervals around log-ratios, log-midpoint symmetry tests were intentionally not applied.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation across printed indicator counts, demographic data-source coverage, 2017 NCD cause totals, and text integrity in the main JATS XML article. It does not re-execute the GBD Cause of Death Ensemble model, DisMod-MR, spatiotemporal Gaussian process regression, or the 1000-draw forecasting pipeline, nor does it audit supplementary appendix files not bundled in the JATS full text.
