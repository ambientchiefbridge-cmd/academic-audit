# Audit Report: Estimating global, regional, and national daily and cumulative infections with SARS-CoV-2 through Nov 14, 2021: a statistical analysis

- Work ID: `nutr-pmc8993157`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00484-6`
- PMCID: `PMC8993157`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a global statistical modelling analysis published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)00484-6`, PMCID `PMC8993157`). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc8993157`), recorded with its SHA-256 digest in `source_snapshot.json`. Because this is a population-level epidemiological estimation study across 190 countries and territories (399 administrative units), no clinical trial registry record applies.

Using an ensemble framework of 100 model iterations, the authors combined bias-corrected case counts, hospital admissions, excess-mortality-adjusted COVID-19 deaths, and seroprevalence surveys to estimate daily infections, cumulative infections, proportion ever infected, infection-detection ratios, infection-hospitalisation ratios, and infection-fatality ratios through Nov 14, 2021. All figures reported here come from the JATS full text and Table 1 unless noted as derived.

## Audited Claims & Verbatim Quotes

Three hierarchical summation checks were run on Table 1 cumulative infection counts (`Cumulative infections` column).

1. Global cumulative infections (`tbl1`): `3 800 000 000 (3 440 000 000-4 080 000 000)`, aggregated from seven GBD super-regions (`328 000 000`, `239 000 000`, `375 000 000`, `382 000 000`, `1 340 000 000`, `281 000 000`, and `855 000 000`).
2. Andean Latin America cumulative infections (`tbl1`): `50 400 000 (36 500 000-60 500 000)`, aggregated from Bolivia (`12 600 000`), Ecuador (`14 100 000`), and Peru (`23 700 000`).
3. Australasia cumulative infections (`tbl1`): `356 000 (328 000-392 000)`, aggregated from Australia (`340 000`) and New Zealand (`16 000`).

## Deterministic Forensic Verification

1. `chk-t1-global-superregion-infections` (`supplement_conservation`, `denominator_conservation`). Summing the seven GBD super-region cumulative infection estimates (`328 000 000 + 239 000 000 + 375 000 000 + 382 000 000 + 1 340 000 000 + 281 000 000 + 855 000 000`) equals `3 800 000 000`, matching the Global row in Table 1 with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-andean-infections` (`supplement_conservation`, `denominator_conservation`). Summing the constituent country infection counts for Andean Latin America (`12 600 000 + 14 100 000 + 23 700 000`) equals `50 400 000`, matching the regional row exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-australasia-infections` (`supplement_conservation`, `denominator_conservation`). Summing Australia (`340 000`) and New Zealand (`16 000`) equals `356 000`, matching the Australasia regional row exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All Table 1 counts are printed to three significant digits with empirical 95% uncertainty intervals derived from the 2.5th and 97.5th quantiles across 100 ensemble iterations. Because each row is rounded independently to three significant digits, summing across constituent regions or countries can introduce small rounding residuals on the order of 0.1% to 0.5% (for example, the seven super-region death estimates sum to `15 050 000` against the printed Global total `15 100 000`, a `-0.33%` rounding difference, and the five High-income regional infection estimates sum to `239 546 000` against `239 000 000`, a `+0.23%` difference). In the three audited hierarchical infection checks, those rounding effects cancel out to yield exact conservation.

## Falsification Checks & Alternative Explanations

Every country, region, and super-region row in Table 1 was scanned for point-estimate containment inside its printed 95% uncertainty interval, consistency between cumulative percentage infected and cumulative infections per 100 population (allowing for reinfections), and approximate ratio consistency (`deaths / infections` versus printed IFR). Across 420+ rows, one rounding-edge anomaly was observed in Chile (`38 000 [37 900-37 900]` deaths and `208.7 [208.5-208.5]` death rate per 100 000), where the point estimate sits `0.26%` (deaths) and `0.10%` (rate) above a zero-width UI. This occurs when complete vital-registration death counts yield an ensemble mean just above `37 950` (rounding to `38 000` at three significant digits) while the 97.5th quantile sits below `37 950` (rounding to `37 900`). Because 95% UIs represent ensemble draw quantiles rather than symmetric Wald intervals, this three-significant-digit boundary effect is noted rather than flagged. Similarly, Mauritius reports `269` deaths and `181 000` infections (naive ratio `0.15%`) against a posterior cumulative IFR of `0.4% (0.2-0.6)`, reflecting lagged infection-to-death timing during late-2021 transmission waves as described in the Methods.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the three exact hierarchical cumulative-infection summation checks in Table 1 and the full-table structural checks described above. It does not re-execute the external IHME GitHub modeling pipelines (`ihmeuw/covid-historical-model` and `ihmeuw/covid-model-infections`), verify the underlying seroprevalence survey adjustments, or audit the online appendices.
