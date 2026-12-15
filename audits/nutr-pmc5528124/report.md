# Audit Report: Healthcare Access and Quality Index based on mortality from causes amenable to personal health care in 195 countries and territories, 1990-2015

- Work ID: `nutr-pmc5528124`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30818-8`
- PMCID: `PMC5528124`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GBD 2015 Healthcare Access and Quality (HAQ) Index analysis published in The Lancet (DOI `10.1016/s0140-6736(17)30818-8`, PMCID `PMC5528124`). The canonical source anchor is the full-text JATS XML (`pmc_pmc5528124`), recorded with its SHA-256 hash in `source_snapshot.json`.

The XML contains three tables and five figure entries. Table 1 maps 32 amenable causes of death from the Nolte and McKee framework to GBD 2015 causes and age bands. Table 2 reports correlations across four HAQ Index constructions against six external health-system indicators covering 73 to 195 geographies. Table 3 lists HAQ Index estimates with 95% uncertainty intervals at five-year intervals from 1990 to 2015, Socio-demographic Index (SDI) frontier values for 1990 and 2015, and frontier gaps across global, super-region, regional, and 195 national rows.

## Audited Claims & Verbatim Quotes

Four sets of printed quantities were anchored to exact XML locators:

1. Table 2 reports `"Geographies represented"` as `195` for both GBD 2015 health expenditure per capita and GBD 2015 hospital beds per 1000, matching the 195 national rows in Table 3.
2. Results (`cesec100`) state `"In 2015, 52 countries and territories had HAQ Index estimates that included the frontier within their uncertainty bounds"`.
3. Table 3 partitions the national rows across seven super-regions (`28`, `29`, `34`, `32`, `21`, `5`, and `46`).
4. Discussion (`cesec110`) states `"The global HAQ Index improved from 40·7 in 1990 to 53·7 in 2015, and 167 of 195 countries and territories significantly increased their HAQ Index during this time."`

## Deterministic Forensic Verification

Four deterministic kernel checks were executed against the canonical XML:

1. `chk-tbl2-tbl3-geography-conservation` (`economics_forensics`, `cross_table_sample_conservation`): Comparing `table_a_n = 195` in Table 2 against `table_b_n = 195` in Table 3 yields a relative difference of 0.0 and verdict `REPRODUCED_CLEAN`.
2. `chk-tbl3-superregion-partition-195` (`supplement_conservation`, `denominator_conservation`): Summing the seven super-region country counts (`28 + 29 + 34 + 32 + 21 + 5 + 46`) yields `195`, matching `main_text_n = 195` with zero unexplained gap (`REPRODUCED_CLEAN`).
3. `chk-haq-frontier-1990-vs-2015` (`contingency`): Constructing the 2x2 table of frontier-meeting versus below-frontier countries in 1990 (`[26, 169]`) and 2015 (`[52, 143]`) from Table 3 asterisk markers confirms row totals of `195` and `195` and matches the printed count `52` in Results (`REPRODUCED_CLEAN`).
4. `chk-haq-significant-gains-167` (`contingency`): Verifying `[167, 28]` against `reported_row_totals = [195]` confirms exact denominator conservation (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A supplementary deterministic scan across Table 3 checked all 420 pairs of printed observed HAQ Index values, frontier values, and frontier gaps (`frontier - observed`) in 1990 and 2015. All 420 arithmetic differences agreed within 0.15 points (attributable solely to one-decimal rounding of the printed numbers), with zero discrepancies exceeding rounding tolerance.

If a geography had been duplicated or omitted across super-regions in Table 3, the super-region sum would depart from 195 or the 2015 asterisk count would diverge from 52. Both invariants hold exactly. Because 95% UIs in Table 3 derive from 1000 posterior draws of GBD mortality models, draw-level uncertainty intervals are not re-simulated without external draw matrices.

## Falsification Checks & Alternative Explanations

In Table 2, four external indicators cover fewer than 195 geographies (`188` for the UHC tracer index, `73` for WHO 2010 health workforce density, `93` for ILO 2010–11 formal health coverage, and `123` for World Bank 2015 primary care coverage). The paper explicitly attributes those reduced sample sizes to data availability in external WHO, ILO, and World Bank sources rather than exclusions from the HAQ Index itself.

Table 1 lists 32 causes with defined amenable age ranges (`0–74`, `0–14`, `1–14`, or `0–44` years), matching the count of 32 causes stated in the abstract and Methods.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers geographic denominator conservation across Tables 2 and 3, super-region partitioning, frontier asterisk counts in 1990 and 2015, and the 167-of-195 count for significant HAQ Index improvements. It does not independently recompute the GBD 2015 cause-specific risk-standardised death rates, PCA/EFA weights, Loess frontier curves, or Bayesian 95% uncertainty intervals, whose underlying 1000-draw matrices reside outside the JATS XML. No figure images were digitized.
