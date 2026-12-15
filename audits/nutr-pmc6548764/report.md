# Audit Report: Past, present, and future of global health financing: a review of development assistance, government, out-of-pocket, and other private spending on health for 195 countries, 1995-2050

- Work ID: `nutr-pmc6548764`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30841-4`
- PMCID: `PMC6548764`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

The target paper estimates historical (1995-2016) and projected (2017-2050) health spending across 195 countries and territories disaggregated into government, out-of-pocket, prepaid private, and development assistance for health (DAH) using spatiotemporal Gaussian process regression and ensemble forecasting models. The canonical source anchor is the cached JATS full-text XML (`pmc_pmc6548764`, SHA-256 recorded in `source_snapshot.json`). As an observational global macro-financing synthesis, it has no clinical trial registration identifier. Figures 1-7 and the online appendix were not parsed as numeric inputs for kernel checks.

## Audited Claims & Verbatim Quotes

Five headline point estimates and 95% uncertainty intervals (UIs) were anchored verbatim from Table 1, Table 2, and the Results of `pmc_pmc6548764`:

1. Table 1 global health spending per capita in 2016 (2018 US dollars): `"Global Total 1077 (1058 to 1096)"`.
2. Table 1 global annualised rate of change in total health spending (1995-2016): `"4·00% (3·89 to 4·12)"`.
3. Table 2 projected global health spending per capita in 2050 (2018 US dollars): `"Global Total 1667 (1567 to 1767)"`.
4. Results high-income to low-income per-capita health spending ratio in 2016: `"130·2 (122·9-136·9)"`.
5. Results projected high-income to low-income per-capita health spending ratio in 2050: `"125·9 (113·7-138·1)"`.

## Deterministic Forensic Verification

All five `regression_consistency` containment checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-global-spending-2016`: Point estimate `1077` lies at the exact midpoint of `[1058, 1096]`.
2. `chk-t1-global-growth-1995-2016`: Point estimate `4.00%` lies cleanly inside `[3.89%, 4.12%]`.
3. `chk-t2-global-spending-2050`: Point estimate `1667` lies at the exact midpoint of `[1567, 1767]`.
4. `chk-high-low-ratio-2016`: Point estimate `130.2` lies cleanly inside `[122.9, 136.9]`.
5. `chk-high-low-ratio-2050`: Point estimate `125.9` lies at the exact midpoint of `[113.7, 138.1]`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We ran two full-document automated consistency scans across `pmc_pmc6548764`. First, scanning all `2110` printed `estimate (low-to-high)` intervals in the Abstract, Results, Table 1, and Table 2 confirmed zero inverted intervals and zero point estimates outside their uncertainty intervals. Second, summing the three printed source-share columns in Table 1 (government, out-of-pocket, and DAH; prepaid private spending is omitted from Table 1) across every global, income-group, GBD super-region, and 195-country row showed zero rows exceeding `100.15%`. Cross-checks of printed macro ratios against Table 1 and Table 2 income-group totals also reconcile cleanly within integer rounding: for 2016, `5252 / 40 = 131.3` (unrounded low-income spending of `40.34` yields `130.2`), and for 2050, `8286 / 66 = 125.5` (unrounded `65.8` yields `125.9`). Global income-group spending shares sum to `81.0% + 15.7% + 3.0% + 0.4% = 100.1%` in 2016 and `69.4% + 25.1% + 4.9% + 0.6% = 100.0%` in 2050. The range between lowest and highest country per-capita spending reconciles identically in 1995 (`7318 - 5 = 7313`) and 2016 (`10 802 - 15 = 10 787`).

## Falsification Checks & Alternative Explanations

Methods specify that every uncertainty interval represents the `2.5th` and `97.5th` percentiles of `1000` posterior/simulation draws rather than symmetric normal Wald bounds, so normal-theory symmetry assumptions were not imposed. One minor XML typographical artifact was observed and not counted as a defect: in Table 1, Cuba's out-of-pocket spending share prints `"9·3% (fv7·4 to 11·4)"` with stray letters `"fv"` preceding `"7·4"`; the numeric bounds `[7.4, 11.4]` properly bracket `9.3%`.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers internal arithmetic, source-share bounds across 195 countries, and uncertainty-interval containment in the published tables and text. Underlying WHO Global Health Expenditure Database extracts, Gaussian process regression fits, and 1,000-draw simulation ensembles are external to the JATS XML and were not re-executed.
