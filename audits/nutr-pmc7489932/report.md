# Audit Report: The Lancet NCDI Poverty Commission: bridging a gap in universal health coverage for the poorest billion

- Work ID: `nutr-pmc7489932`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31907-3`
- PMCID: `PMC7489932`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a Lancet Commission report published in 2020 (DOI `10.1016/s0140-6736(20)31907-3`, PMCID `PMC7489932`). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc7489932`), recorded with its SHA-256 digest in `source_snapshot.json`. No clinical trial registration applies because this is a global Commission report combining multidimensional poverty household survey microdata, Global Burden of Disease 2017 estimates, Disease Control Priorities 3rd edition (DCP3) intervention costing, and National Health Accounts and Institute for Health Metrics and Evaluation (IHME) financing analyses.

All values discussed here are printed in the JATS full text unless labelled as derived.

## Audited Claims & Verbatim Quotes

Three deterministic proportion checks were performed on quantitative population, intervention-cost, and development-assistance claims in Sections 1, 2, and 5 (`Panel 14`).

1. Section 1 (`cesec30`) poverty concentration claim reads: `low-income and poorer lower-middle-income countries (the poorest billion countries) accounted for 820 million (94%) of the world's poorest billion people in 2017`, paired with the conservative poorest-billion headcount of `873 million people`.
2. Section 2 (`cesec190`) essential universal health coverage (EUHC) costing claim reads: `At full coverage, the DCP3 EUHC package was thought to cost around US$84 per capita annually in LICs and US$120 per capita in LLMICs` and `NCDI interventions accounted for around 62% (US$52 per capita) of the EUHC costs in LICs and 70% (US$84 per capita) in LLMICs.`
3. Section 5 (`cesec470`, Panel 14) external financing claim reads: `Between 2011 and 2016, the fraction of development assistance for NCDIs (US$532 million in 2011) that was allocated to countries where the poorest billion live declined from 14% (US$74 million)`.

## Deterministic Forensic Verification

1. `chk-poorest-billion-55-share` (`contingency`). Evaluating `820` million out of the conservative `873` million poorest-billion population gives `820 / 873 = 93.93%` (derived), which rounds to `94%` at zero decimal places and reproduces the printed `94%`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-euhc-ncdi-cost-shares` (`contingency`). Evaluating per-capita NCDI intervention costs against total EUHC per-capita costs in low-income countries (`52 / 84 = 61.90%`, derived) and lower-middle-income countries (`84 / 120 = 70.00%`, derived) reproduces both printed zero-decimal percentages (`62%` and `70%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-dah-2011-share` (`contingency`). Evaluating `US$74 million` out of `US$532 million` in 2011 global NCDI development assistance gives `74 / 532 = 13.91%` (derived), which rounds to `14%` at zero decimal places and reproduces the printed `14%`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All three verified percentages follow directly from integer division of printed numerator and denominator quantities (`820/873`, `52/84`, `84/120`, and `74/532`) under standard half-up rounding to whole percentages. Additional cross-checked proportions in the main text also agree within rounding: in Section 2 (`cesec190`), `400 000` averted under-40 deaths from injury prevention plus `920 000` from health-sector interventions sum to `1 320 000`, consistent with the printed `1.3 million`; in Section 3 (`cesec330`), `US$83 million` out of `US$24.6 billion` country-allocable development assistance in 2016 equals `0.337%`, consistent with `0.3%`.

## Falsification Checks & Alternative Explanations

Two internal text discrepancies were identified during full-text inspection and evaluated as non-counted prose/typographical observations rather than deterministic kernel failures:
- First, the `Key messages` box (`cesec10`) states that `between 19 million and 50 million of the poorest billion spend a catastrophic amount of money each year`, whereas Section 3 (`cesec370`) reports `Between 27 million and 50 million of the world's poorest billion people were estimated to spend a catastrophic amount each year`. Because the underlying catastrophic-expenditure simulation model (`appendix p 102`) is not included in the JATS XML, this `19 million` versus `27 million` lower-bound difference cannot be deterministically adjudicated from the JATS file alone.
- Second, Section 1 (`cesec30`) defines the poorest-billion range as `between 873 million and 1·3 billion people` and immediately restates the upper end as `at the higher end, 1·3 million people live with at least four of eight deprivations`, a unit typo (`million` instead of `billion`) contradicted by the preceding sentence and the `873 million` lower bound.
- Also verified to avoid a false positive: Section 3 states `23 of the 55 poorest billion countries (45% of the poorest population)`, where `45%` refers to share of the poorest population rather than `23/55 = 41.8%` of countries.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the three deterministic numerator-denominator proportion checks in `proof.json`. It does not audit the online appendix (`appendix pp 1-108`), primary INDEPTH verbal-autopsy microdata, GBD 2017 DALY tables embedded in figures, or the unpublished catastrophic-expenditure model that underlies the `19 million` versus `27 million` lower-bound discrepancy noted above.
