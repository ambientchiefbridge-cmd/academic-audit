# Audit Report: Global, regional, and national life expectancy, all-cause mortality, and cause-specific mortality for 249 causes of death, 1980-2015: a systematic analysis for the Global Burden of Disease Study 2015.

- Work ID: `nutr-pmc5388903`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)31012-1`
- PMCID: `PMC5388903`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the Global Burden of Diseases, Injuries, and Risk Factors Study (GBD) 2015 systematic analysis of life expectancy, all-cause mortality, and 249 causes of death across 195 countries and territories from 1980 to 2015 (DOI `10.1016/s0140-6736(16)31012-1`, PMCID `PMC5388903`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc5388903`), recorded with its SHA-256 hash in `source_snapshot.json`. The XML contains seven tables (Tables 1 to 7) and 17 figures.

## Audited Claims & Verbatim Quotes

Four sets of claims across Tables 3 and 4 and the Results and Discussion prose were audited:

1. Table 3 (`.//table-wrap[@id='tbl3']`), empirical life tables by super-region and decade: totals `"556 848 1223 3946 4109 5825"`.
2. Table 4 (`.//table-wrap[@id='tbl4']`), 2015 global deaths in millions: Male `"30·9 (30·3-31·5)"`, Female `"24·9 (24·5-25·5)"`, Both sexes `"55·8 (55·0-56·6)"`.
3. Results (`.//sec[@id='cesec280']`), global life expectancy at birth: `"rising from 61·7 years (95% uncertainty interval [UI] 61·4-61·9) in 1980 to 71·8 years (71·5-72·2) in 2015"`.
4. Discussion (`.//sec[@id='cesec430']`), country counts: `"During 2005-15, life expectancy increased in 188 of 195 countries and territories and those increases were faster than expected on the basis of SDI improvements in 120 countries and territories"`.

## Deterministic Forensic Verification

Four deterministic kernel checks were executed:

1. `chk-t3-empirical-life-tables` (`contingency`): Summing all seven super-region rows in Table 3 across the six decade columns (`1950-59` through `2000-14`) reproduces `[556, 848, 1223, 3946, 4109, 5825]` exactly (`REPRODUCED_CLEAN`, grand total `16,507`).
2. `chk-t4-global-deaths-2015` (`regression_consistency`): Global 2015 total deaths (`55.8 million`) lie at the midpoint of `[55.0, 56.6]` (`REPRODUCED_CLEAN`), and `30.9 + 24.9 = 55.8`.
3. `chk-t4-life-expectancy-2015` (`regression_consistency`): Global 2015 life expectancy (`71.8 years`) lies inside `[71.5, 72.2]` (`REPRODUCED_CLEAN`).
4. `chk-disc-188-countries` (`supplement_conservation`, `mode=denominator_conservation`): `120 + 68 + 7 = 195` (`REPRODUCED_CLEAN`).

Programmatic checks across the remaining large tables also confirmed consistency: across all 36 annual rows (1980-2015) of Table 4, Male plus Female deaths match Both sexes within `0.2` million rounding; across all 249 causes in Table 5, zero point estimates fall outside their printed 95% UIs; and across Table 6, neonatal (`2,621.5` thousand) plus 1-59 month (`3,199.4` thousand) deaths match under-5 total deaths (`5,820.9` thousand) cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Any omitted super-region life-table count in Table 3 would break one or more of the six decade column totals (`556, 848, 1223, 3946, 4109, 5825`). In Table 5, apparent differences between `(count_2015 - count_2005) / count_2005` and the printed percentage change for very small causes (such as `0.6` to `0.7` thousand deaths printing `+7.7%`) reflect computation on unrounded underlying estimates prior to 1-decimal table rounding (`0.65` to `0.70` gives `+7.7%`).

## Falsification Checks & Alternative Explanations

All Table 4, Table 5, and Table 6 rows were scanned for point estimates outside 95% UIs or inverted UI bounds; zero violations occurred. No GATHER-noncompliant missing-data inconsistencies were identified in the printed summary tables.

## Limitations & Scope of Verdict

This audit checks internal arithmetic conservation, regional/sex additivity, and 95% UI containment in the published JATS XML tables and narrative. Underlying vital registration, verbal autopsy, and CODEm / Bayesian model inputs were not re-executed.
