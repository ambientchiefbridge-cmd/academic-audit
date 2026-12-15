# Audit Report: Estimating global and regional disruptions to routine childhood vaccine coverage during the COVID-19 pandemic in 2020: a modelling study

- Work ID: `nutr-pmc8285122`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01337-4`
- PMCID: `PMC8285122`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GBD 2020 global and regional modelling study of disruptions to routine childhood DTP3 and MCV1 vaccination during 2020 published in The Lancet (DOI `10.1016/s0140-6736(21)01337-4`, PMCID `PMC8285122`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8285122`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a secondary global epidemiological modelling study using WHO/UNICEF administrative reports and mobility covariates.

The JATS document contains one main table (`tbl1`) and four figures. All audited counts, percentages, and regional missed-dose totals were extracted directly from `tbl1` and the Methods section.

## Audited Claims & Verbatim Quotes

Three quantitative claims were extracted and verified against the JATS XML:

1. Methods country inclusion: `Among 204 countries and territories, 94 (46%) had sufficient data for inclusion in this analysis`.
2. Methods MCV1 target-population age-schedule partition: `for MCV1 we used either this value (n=79) or population estimates for children aged 12–23 months (n=125)` across the 204 modelled locations.
3. Table 1 (`tbl1`) global and super-regional MCV1 missed doses in 2020: `18·2` million expected missed doses without COVID-19 (`0·3, 0·7, 1·0, 1·4, 2·6, 2·3, 9·9` million across the seven GBD super-regions) and `8·9` million additional missed doses attributable to COVID-19 (`0·4, 0·8, 0·7, 2·1, 2·2, 1·6, 1·1` million).

## Deterministic Forensic Verification

Three conservation and percentage checks were run with the `contingency` kernel verifier:

1. `chk-country-coverage-sample`: Checks `[[94, 110]]` against `204` total countries and territories and verifies `94/204 = 46.08%` against the printed `46%` at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-mcv1-schedule-split`: Checks the partition `79 + 125 = 204` across the 204 modelled locations. Verdict: `REPRODUCED_CLEAN`.
3. `chk-mcv1-regional-missed-doses`: Represents Table 1 MCV1 regional missed doses in exact units of `100 000` doses (tenths of a million) across the seven super-regions (`[3, 7, 10, 14, 26, 23, 99]` expected and `[4, 8, 7, 21, 22, 16, 11]` COVID-19-attributable). The sums (`182` and `89`, corresponding to `18.2` million and `8.9` million) match the printed Global totals exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all rows of Table 1, expected plus COVID-19-attributable missed doses match the printed total missed doses within one-decimal rounding (`0.1` million): for Global DTP3, `21.5 + 8.5 = 30.0` vs `30.0`; for Global MCV1, `18.2 + 8.9 = 27.1` vs `27.2`. Across the seven super-regions, DTP3 expected missed doses sum to `21.3` million vs `21.5` million printed, DTP3 COVID-attributable missed doses sum to `8.5` vs `8.5` million, DTP3 total missed doses sum to `29.9` vs `30.0` million, and MCV1 total missed doses sum to `27.2` vs `27.2` million. All differences are `0.2` million or less across seven one-decimal rounded entries (maximum rounding envelope `0.35` million).

## Falsification Checks & Alternative Explanations

All Table 1 intervals are explicitly labelled as 95% uncertainty intervals (`95% UI`) derived from Bayesian hierarchical spline and GBD simulation draws rather than symmetric Wald confidence intervals, so log-scale symmetry checks were not applied to those UIs. In the Introduction, a background citation to a May 2020 WHO pulse poll prints `53 (85%) of 61 countries`; that figure is a cited external poll summary rather than an output of the study's own modelling and was not audited against the external poll report.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited inclusion counts, location schedule split, and Table 1 regional missed-dose conservation. Country-level estimates in the online appendix (`table S2`), mobility input series, and time-series figures (`Figures 1–4`) were outside the JATS XML source snapshot and were not audited.
