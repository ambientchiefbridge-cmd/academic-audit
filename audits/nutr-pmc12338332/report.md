# Audit Report: Global, regional, and national trends in routine childhood vaccination coverage from 1980 to 2023 with forecasts to 2030: a systematic analysis for the Global Burden of Disease Study 2023

- Work ID: `nutr-pmc12338332`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01037-2`
- PMCID: `PMC12338332`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the GBD 2023 systematic analysis of routine childhood vaccination coverage from 1980 to 2023 with forecasts to 2030 across 204 countries and territories, published in The Lancet in 2025 (DOI 10.1016/s0140-6736(25)01037-2, 231 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc12338332`, SHA-256 recorded in `source_snapshot.json`).

The XML contains five figures (`F1` to `F5`), one Research in Context panel (`BX1`), and zero inline `<table-wrap>` elements. Coverage estimates and forecasts are generated via ST-GPR and MR-BRT models with 95% uncertainty intervals (95% UIs). No trial registration IDs appear, and OpenAlex reference checks returned HTTP 429 rate limits and were omitted.

## Audited Claims & Verbatim Quotes

Four verifiable deterministic claims were audited from the Results and full JATS text:

1. Historical AROC benchmarks for the 186 countries not yet achieving a 50% zero-dose reduction by 2023 (`S21`): "Of 186 countries and territories not meeting this target by 2023, only 18 (10%) require a future AROC below the median of historical AROCs, and nearly half (n = 80, 43%) would need to exceed the 80 th percentile of historical AROCs".
2. Countries requiring a >10 percentage-point DTP1 gain by 2030 (`S21`): "Conversely, compared to 2023 levels, 40 (20%) countries and territories require a >10 pp DTP1 coverage increase by 2030".
3. Reference-scenario forecasts of countries achieving 90% coverage by 2030 (`S22`): "85 of 204 countries and territories are estimated to have achieved 90% coverage by 2023 for DTP3, 56 for PCV3, and 57 for MCV2. Under the reference scenario, an additional 23 countries and territories are forecasted to reach 90% coverage for DTP3 by 2030 (108 of 204 total), 27 for PCV3 (83 of 204 total), and 34 for MCV2 (91 of 204 total; appendix 1 figure S9 )."
4. Full-text conversational assistant boilerplate screen (`S7` anchor).

## Deterministic Forensic Verification

All four deterministic checks passed cleanly:

1. `chk-aroc-non-achievers` (contingency): `18 / 186 = 9.68%` (rounds to 10% at zero decimals) and `80 / 186 = 43.01%` (rounds to 43% at zero decimals). Verdict: `REPRODUCED_CLEAN`.
2. `chk-dtp1-10pp-countries` (contingency): `40 / 204 = 19.61%`, rounding cleanly to 20% at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-forecast-2030-90pct` (contingency): Baseline 2023 achievers plus 2023–2030 additions equal `85 + 23 = 108` (DTP3), `56 + 27 = 83` (PCV3), and `57 + 34 = 91` (MCV2), matching all three printed totals out of 204 locations. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue` (llm_and_reference_forensics, `llm_prompt_residue`): Full JATS XML text screening returned zero unedited assistant boilerplate hits. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All three contingency checks verify exact integer counts and zero-decimal rounding boundaries (`9.5% <= 9.68% < 10.5%`, `42.5% <= 43.01% < 43.5%`, and `19.5% <= 19.61% < 20.5%`). No alternative denominator among plausible country totals changes the rounding match.

## Falsification Checks & Alternative Explanations

Modeled 95% UIs from ST-GPR posterior draws are intentionally asymmetric and were not subjected to symmetric Wald or log-ratio midpoint tests.

Discrepancies seen in the prose but not counted as kernel failures: (a) Section `S21` states there were `15·7 million` zero-dose children in 2023 compared with `14·7 million` in 2019 (`989 000 more` in the Discussion), yet describes this difference as `a 2·9% (2·6–3·2) increase`, whereas `0.989 / 14.7 = +6.73%` (`15.7 / 14.7 - 1 = +6.80%`); (b) the next sentence in `S21` states `increasing global DTP1 coverage from 87·4% (86·4–88·3) in 2019 to 94·0% (93·6–94·3) in 2023`, whereas `S18` reports 2019 DTP1 coverage as `89·0%`, `S20` reports a `1·6 pp` decline to 2023 (`87·4%`), and the IA2030 halving target applies to 2030; (c) `S21` writes `(4·22 million out of 8·34 million, 51·2%)`, where `4.22 / 8.34 = 50.6%` differs by 0.6 percentage points from `51.2%` (consistent with the posterior mean of ratios versus ratio of posterior means in draw-based GBD summaries).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four audited deterministic checks on printed country counts, zero-decimal percentages, forecast additions, and assistant-residue screening. It does not validate the underlying GBD ST-GPR/MR-BRT model code, supplementary tables (`table S7`), or reference DOIs.
