# Audit Report: Forecasting life expectancy, years of life lost, and all-cause and cause-specific mortality for 250 causes of death: reference and alternative scenarios for 2016-40 for 195 countries and territories

- Work ID: `nutr-pmc6227505`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31694-5`
- PMCID: `PMC6227505`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease (GBD) 2016-2040 mortality and life-expectancy forecasting study published in *The Lancet* (2018; DOI `10.1016/s0140-6736(18)31694-5`, PMCID `PMC6227505`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6227505`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies to this observational forecasting study.

Table 1 (`tbl1`, 253 rows) presents global years of life lost (YLLs) and deaths (in thousands, to two decimal places) for `2016` and three `2040` scenarios (`forecast`, `better health`, `worse health`) across the GBD cause hierarchy (`250` causes and cause groups across `195` locations).

## Audited Claims & Verbatim Quotes

Four additive hierarchy-conservation checks audit Table 1 (`tbl1`) totals against the Methods specification (`cesec20`): `"We modelled 250 causes and cause groups organised by the GBD hierarchical cause structure, using GBD data from 1990–2016 to generate predictions from 2017–2040."`

1. Level 1 YLLs in `2016` (`tbl1`): `All causes` (`1 585 864·98`) versus `Communicable, maternal, neonatal, and nutritional diseases` (`566 351·51`), `Non-communicable diseases` (`819 437·12`), and `Injuries` (`200 076·35`).
2. Level 1 deaths in the `2040 worse health scenario` (`tbl1`): `All causes` (`96 717·00`) versus CMNN (`14 412·69`), NCD (`76 275·86`), and Injuries (`6028·45`).
3. Level 2 CMNN YLLs in `2016` (`tbl1`): CMNN (`566 351·51`) versus its seven constituent Level 2 rows (`94 262·23`, `209 304·89`, `61 330·01`, `12 817·77`, `149 832·24`, `19 504·73`, and `19 299·64`).
4. Level 2 CMNN deaths in the `2040 forecast` (`tbl1`): CMNN (`9045·20`) versus its seven constituent Level 2 rows (`1615·03`, `5298·39`, `574·29`, `144·68`, `826·50`, `327·61`, and `258·70`).

## Deterministic Forensic Verification

Values printed in thousands to two decimal places were scaled by 100 (tens of deaths or tens of YLLs) for exact integer conservation checks.

1. `chk-t1-l1-ylls-2016` (`supplement_conservation`): `566 351.51 + 819 437.12 + 200 076.35` equals `1 585 864.98` thousand exactly (discrepancy `0.00`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-l1-deaths-2040-worse` (`supplement_conservation`): `14 412.69 + 76 275.86 + 6028.45` equals `96 717.00` thousand exactly (discrepancy `0.00`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-cmnn-l2-ylls-2016` (`supplement_conservation`): All seven Level 2 CMNN rows sum to `566 351.51` thousand YLLs in `2016` (discrepancy `0.00`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-cmnn-l2-deaths-2040-forecast` (`supplement_conservation`): All seven Level 2 CMNN rows sum to `9045.20` thousand deaths in the `2040` reference forecast (discrepancy `0.00`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the remaining four scenarios and cause-level columns in Table 1 not selected above, Level 1 and Level 2 sums also align within `±0.02` thousand (`0.001%` or less), reflecting independent two-decimal rounding of each row. For instance, `2016` deaths sum to `10 557.99 + 39 529.59 + 4610.99 = 54 698.57` against the printed `54 698.58` (`0.01` rounding difference), and `2040` reference forecast deaths sum to `9045.20 + 60 993.19 + 5224.86 = 75 263.25` against `75 263.26`.

Results prose percentages also match Table 1: the `37.6%` increase in global deaths (`54 698.58` to `75 263.26` yields `+37.596%`), and the `2040` reference death shares (`12.0%` CMNN, `81.0%` NCD, `7.0%` Injuries) reproduce cleanly (`12.02% + 81.04% + 6.94% = 100.00%`).

## Falsification Checks & Alternative Explanations

In Table 1, several individual causes show a `2040` reference forecast outside the `2040 better health` and `2040 worse health` bounds (for example, `Conflict and terrorism` deaths are `33.50`, `33.70`, and `34.03` thousand). We checked the Table 1 footnote, which explicitly discloses this behavior: `"Because of differences in population and Socio-demographic Index across the scenarios, forecasts of numbers might result in reference values outside the better and worse estimates."` This is an expected demographic-denominator effect rather than a numerical error.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four Table 1 conservation checks and cross-checked Results percentages in the JATS XML. Country-specific forecasts, life-expectancy projections, and risk-attributable YLL tables in external `appendix 1` and `appendix 2` were not part of the canonical source snapshot and were not audited.
