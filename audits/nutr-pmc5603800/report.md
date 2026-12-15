# Audit Report: Measuring progress and projecting attainment on the basis of past trends of the health-related Sustainable Development Goals in 188 countries

- Work ID: `nutr-pmc5603800`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32336-x`
- PMCID: `PMC5603800`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the GBD 2016 health-related Sustainable Development Goals (SDG) assessment published in The Lancet (DOI `10.1016/s0140-6736(17)32336-x`, PMCID `PMC5603800`). The canonical source anchor is the full-text JATS XML (`pmc_pmc5603800`), hashed in `source_snapshot.json`.

The study estimates 37 of 50 health-related SDG indicators across 188 countries from 1990 to 2016 and projects attainment to 2030 on the basis of past trends. The XML contains one table (`tbl1`) defining the indicators, targets, and MDG/non-MDG index groupings, along with nine figure entries.

## Audited Claims & Verbatim Quotes

Three quantitative claims in Results (`cesec120` and `cesec140`) were anchored verbatim to the XML:

1. Results (`cesec120`): `"Of the 188 countries in this analysis, 184 had estimates of total health expenditure per capita; North Korea, Palestine, Taiwan (Province of China), and Zimbabwe were excluded due to missing data on national health expenditure."`
2. Results (`cesec140`): `"At the other end of the scale, more than 20% of countries (44 of 188) are projected, on the basis of past trends, to meet fewer than two indicator targets in 2030"`
3. Results (`cesec140`): `"By contrast, of the 24 SDG indicators with defined targets, 11 indicators had fewer than 5% of countries projected to meet corresponding targets on the basis of past trends."`

## Deterministic Forensic Verification

1. `chk-sdg-health-exp-conservation` (`supplement_conservation`, `denominator_conservation`): Checking `main_text_n = 188` against `supplement_subgroup_ns = [184]` and `declared_missing_or_excluded = 4` confirms exact country-count conservation (`184 + 4 = 188`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-sdg-fewer-than-2-targets` (`contingency`): Verifying `[44, 144]` against `reported_row_totals = [188]` confirms exact margin conservation and `44/188 = 23.40%`, consistent with `"more than 20% of countries"`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-tbl1-defined-targets-24` (`contingency`): Verifying `[11, 13]` against `reported_row_totals = [24]` confirms exact indicator accounting (`11 + 13 = 24`) against the 24 indicators with defined targets in Table 1. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A cross-check of Table 1 (`tbl1`) explains why 39 indicator rows correspond to 37 unique health-related SDG indicators: SDG indicator `1.5.1` (mortality due to exposure to forces of nature / disaster mortality) is mapped identically to Targets `11.5` (`11.5.1`) and `13.1` (`13.1.1`), accounting for two repeated rows (`39 - 2 = 37`). Counting non-missing targets in Table 1 (`target != '..'` and `target != 'Undefined'`) yields exactly `24`, matching the `24` denominator stated in `cesec140`.

In `cesec140`, the paper also lists `18` countries projected to meet at least ten indicator targets and `31` countries meeting eight or nine indicator targets alongside the `44` countries meeting fewer than two targets; `18 + 31 + 44 = 93`, leaving `95` countries meeting two to seven targets (`93 + 95 = 188`).

## Falsification Checks & Alternative Explanations

We checked whether any excluded country in the health-expenditure analysis (`North Korea`, `Palestine`, `Taiwan`, `Zimbabwe`) was omitted from the 188-country SDG index itself. Results (`cesec120`) restrict the 4-country exclusion strictly to total health expenditure per capita (`184` countries) and retain all 188 countries for the composite SDG index and 2030 projections.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers country-denominator conservation (`188`), the `44/188` threshold statement, and Table 1 indicator-target accounting (`24` defined targets across `37` unique indicators). Individual country-level SDG scores and 2030 uncertainty intervals appear in Figure 1–9 plots and external GBD appendices rather than JATS XML tables and were not recomputed.
