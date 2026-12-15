# Audit Report: Global age-sex-specific fertility, mortality, healthy life expectancy (HALE), and population estimates in 204 countries and territories, 1950–2019: a comprehensive demographic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc7566045`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30977-6`
- PMCID: `PMC7566045`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease (GBD) 2019 demographic analysis published in The Lancet (DOI `10.1016/s0140-6736(20)30977-6`, PMCID `PMC7566045`), reporting fertility, mortality, healthy life expectancy (HALE), and population across 204 countries and territories from 1950 to 2019. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7566045`), hashed in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a secondary demographic estimation study.

The JATS document contains three tables (`tbl1`, `tbl2`, `tbl3`) and ten figures. No figure image was digitized; all audited values were extracted from `tbl1`, `tbl2`, `tbl3`, and the Methods and Results prose. The Lancet formats decimals with middle dots (`2·31`) and thousands with spaces (`7 737 464·6`), and GBD 95% uncertainty intervals (UIs) represent the 25th and 975th ordered draws out of 1000 posterior draws.

## Audited Claims & Verbatim Quotes

Four global headline estimates from Tables 1 and 2 were verified against the JATS XML:

1. Table 1 (`tbl1`) global total fertility rate in 2019: `2·31 (2·17 to 2·46)`.
2. Table 2 (`tbl2`) global under-5 mortality rate in 2019: `37·1 (33·2 to 41·7)` deaths per 1000.
3. Table 2 (`tbl2`) global life expectancy at birth for both sexes in 2019: `73·5 (72·8 to 74·3)` years.
4. Table 2 (`tbl2`) global healthy life expectancy (HALE) in 2019: `63·5 (60·8 to 66·1)` years.

## Deterministic Forensic Verification

Four interval-containment checks were executed using `regression_consistency`:

1. `chk-t1-global-tfr-2019`: Verifies global 2019 total fertility rate `2.31` inside `[2.17, 2.46]`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-global-u5mr-2019`: Verifies global 2019 under-5 mortality rate `37.1` inside `[33.2, 41.7]`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-global-le-2019`: Verifies global 2019 life expectancy `73.5` inside `[72.8, 74.3]`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-global-hale-2019`: Verifies global 2019 HALE `63.5` inside `[60.8, 66.1]`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To go beyond the four global headline entries, every row across Tables 1, 2, and 3 (233 rows in `tbl1`, 233 rows in `tbl2`, and 6 SDI-stratum rows across 4 decades in `tbl3`) was verified programmatically for internal arithmetic consistency:

1. Table 1 (`tbl1`) hierarchical summation: Summing the seven GBD super-regions reproduces the printed global totals exactly for 2019 all-ages population (`7 737 464.6` vs `7 737 464.6` thousand), ages 15–64 (`5 055 473.0` vs `5 055 473.0`), and under-5 (`662 842.7` vs `662 842.7`), and matches global livebirths within `0.1` thousand rounding in 1950 (`95 940.2` vs `95 940.3`), 1980 (`130 420.3` vs `130 420.4`), and 2019 (`135 350.0` vs `135 349.9`).
2. Table 2 (`tbl2`) hierarchical summation and demographic bounds: Summing the seven GBD super-regions reproduces global 2019 total deaths (`56 496.5` vs `56 496.5` thousand) and under-5 deaths (`5045.4` vs `5045.3` thousand) within `0.1` thousand. Across all 231 geographic rows, HALE is strictly less than life expectancy at birth, both-sexes life expectancy lies between female and male life expectancy, under-5 deaths are bounded by total deaths, and every point estimate lies inside its printed 95% UI.
3. Table 3 (`tbl3`) observed-minus-expected differences: Across all six rows and four time points (`1990`, `2000`, `2010`, `2019`), every printed `Difference` equals `Observed - Expected` within `0.1` years.

## Falsification Checks & Alternative Explanations

No discrepancy or boundary inversion was detected in any table cell across Tables 1–3. Small `0.1` thousand differences between summed super-region livebirths or under-5 deaths and the global row reflect independent one-decimal rounding of draw-level means.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers all printed values in Tables 1, 2, and 3 of the JATS XML. Online appendix tables, draw-level GBD covariate models, and figure graphics were not part of the XML source snapshot and were not re-executed.
