# Audit Report: Mapping the global prevalence, incidence, and mortality of Plasmodium falciparum and Plasmodium vivax malaria, 2000-22: a spatial and temporal modelling study

- Work ID: `nutr-pmc11928297`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)00038-8`
- PMCID: `PMC11928297`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a spatial and temporal geospatial modelling study in The Lancet estimating *Plasmodium falciparum* and *Plasmodium vivax* prevalence, clinical case incidence, and mortality globally for 2000 to 2022 (DOI 10.1016/s0140-6736(25)00038-8). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc11928297`), verified by its SHA-256 digest in `source_snapshot.json`.

The study combines a cartographic geospatial model for high-burden countries in sub-Saharan Africa with a routine surveillance disaggregation model for lower-burden countries, reporting mean estimates and 95% uncertainty intervals (UIs) across Table 1 (`tbl1`) and Table 2 (`tbl2`).

## Audited Claims & Verbatim Quotes

Four sets of printed quantities were audited against their XML anchors:

1. Data (`cesec60`), GBD cause-of-death input dataset: `4750 unique location-years for malaria endemic countries from 2000 to 2022, 280 of which are from sub-Saharan Africa`.
2. Results (`cesec110`), regional case proportions: `91·9% (207·7 of 226·0 million)` of global *P falciparum* cases in Africa in 2000, and `84·3% (10·48 million)` of `12·43 million` global *P vivax* cases outside sub-Saharan Africa in 2022.
3. Results (`cesec110`), global *P falciparum* mortality share in 2022: `697·2 (246·2–1456·8) thousand deaths, with sub-Saharan Africa disproportionately bearing 94·8% (661·1 thousand) of the global total`.
4. Table 1 (`tbl1`) versus Table 2 (`tbl2`), 2022 sub-Saharan Africa / cartographic *P falciparum* mortality with COVID-19 disruptions: `661·1` thousand in both tables (and `234·8` million incidence in both tables).

## Deterministic Forensic Verification

1. `chk-data-gbd-cod-location-years` (`contingency`). The GBD cause-of-death input partition (`280` sub-Saharan Africa and `4,470` non-SSA location-years) sums exactly to `4,750`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-res-pf-pv-regional-shares` (`contingency`). Scaling the printed million-case figures to tenths of millions (`2077` of `2260` in 2000 and `1048` of `1243` in 2022) reproduces both printed shares at one decimal place (`91.90%` -> `91.9%` and `84.31%` -> `84.3%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-res-pf-2022-mortality-share` (`contingency`). Scaling the 2022 *P falciparum* mortality estimates to hundreds of deaths (`6611` SSA out of `6972` global) reproduces the printed share (`94.82%` -> `94.8%`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-t2-ssa-2022-conservation` (`economics_forensics`, `cross_table_sample_conservation`). The 2022 *P falciparum* mortality estimate for sub-Saharan Africa in Table 1 (`661.1` thousand) matches the 2022 COVID-19-disruption mortality estimate for cartographic countries in Table 2 (`661.1` thousand) identically. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four checks hold within the printed precision of the tables and narrative. Independently, the Table 2 COVID-19 counterfactual percentage changes of the mean also recompute cleanly across all six entries: incidence increases of `(230.5-228.2)/228.2 = 1.01%` (printed `1.0%`) in 2020, `(230.9-228.7)/228.7 = 0.96%` (printed `1.0%`) in 2021, and `(234.8-232.9)/232.9 = 0.82%` (printed `0.8%`) in 2022; and mortality increases of `(725.5-662.2)/662.2 = 9.56%` (`9.6%`), `(715.4-659.9)/659.9 = 8.41%` (`8.4%`), and `(661.1-630.9)/630.9 = 4.79%` (`4.8%`).

## Falsification Checks & Alternative Explanations

In `cesec110`, the 2022 *P falciparum* Africa case share is printed as `96.0% (234.8 of 244.4 million)`, whereas `234.8 / 244.4 = 96.072%`; this 0.07 percentage-point difference is consistent with computing the share from unrounded model draws (for example, `234.76 / 244.44 = 96.04%`) prior to one-decimal table rounding. Similarly, `Sub-Saharan Africa` plus `Outside sub-Saharan Africa` totals in Table 1 (`234.8 + 9.7 = 244.5` vs `244.4` million) reflect independent one-decimal rounding of regional and global means. Modelled 95% UIs were not subjected to frequentist Wald interval checks.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the four verified count, percentage-share, and cross-table conservation checks in the JATS XML. It does not validate the underlying Bayesian geostatistical models, pixel-level raster predictions, or supplementary appendix country tables.
