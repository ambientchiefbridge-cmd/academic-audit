# Audit Report: Ten Americas: a systematic analysis of life expectancy disparities in the USA

- Work ID: `nutr-pmc11694013`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01495-8`
- PMCID: `PMC11694013`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2024 IHME and Council on Foreign Relations systematic analysis in The Lancet defining ten mutually exclusive and collectively exhaustive US population strata ("Ten Americas") and estimating life expectancy disparities from 2000 to 2021 (`10.1016/s0140-6736(24)01495-8`, `PMC11694013`). The canonical anchor is the archived PubMed Central JATS XML (`pmc_pmc11694013`), hashed in `source_snapshot.json`. Because this is a population mortality modeling study rather than a clinical trial, no trial registry identifier applies.

Table 1 defines the ten Americas by race, ethnicity, geography, metropolitan status, income per capita, and residential segregation, listing county counts, 2021 population in millions (against a national total of 332.64 million), and within-group shares. Table 2 reports life expectancy at birth (means and 95% uncertainty intervals) in 2000, 2010, 2019, 2020, and 2021 together with period changes across 2000–10, 2010–19, 2019–20, 2020–21, 2000–19, and 2019–21.

## Audited Claims & Verbatim Quotes

Three structural claims from Table 1 were anchored to exact verbatim passages in `PMC11694013_fullText.xml`:

1. County-universe partition (`tbl1` footnote and rows): "This reduced the number of units analysed from 3143 counties to 3110 counties or groups of counties", paired with the county counts per America (for example, `2803 (Asian)` in America 1).
2. Black and White population shares (`tbl1`): `31·78` (`71·95%`), `10·26` (`23·23%`), and `2·13` (`4·82%`) of `n=44·17 million` Black Americans; and `190·66` (`94·72%`), `0·29` (`0·14%`), and `10·34` (`5·14%`) of `n=201·29 million` White Americans.
3. National population scale (`tbl1` header): `n=332·64 million`.

## Deterministic Forensic Verification

All three kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-county-partition-3143` (`contingency`): Each of the five racial and ethnic strata partitions all 3143 baseline US counties without overlap or omission: Asian/NHPI (`2803 + 340 = 3143`), Latino (`2777 + 366 = 3143`), White (`2662 + 47 + 434 = 3143`), Black (`2700 + 88 + 355 = 3143`), and AIAN (`2381 + 762 = 3143`).
2. `chk-t1-black-white-pop-shares` (`contingency`): Expressed in 0.01-million (10,000-person) units, the three Black Americas sum to `3178 + 1026 + 213 = 4417` (`44.17 million`) and reproduce `71.95%`, `23.23%`, and `4.82%` exactly to two decimal places; the three White Americas sum to `19066 + 29 + 1034 = 20129` (`201.29 million`) and reproduce `94.72%`, `0.14%`, and `5.14%` exactly to two decimal places.
3. `chk-t1-county-total-conservation` (`economics_forensics`, `cross_table_sample_conservation`): The 3143-county partition sum across all five groups matches the 3143-county baseline cited in the Table 1 footnote.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To check internal consistency beyond the three formal kernel checks, Table 1's remaining population sums and all 60 period-change cells in Table 2 were recomputed. Across all ten Americas, the printed 2021 population components sum to `332.63 million` versus the printed national total of `332.64 million`, a 0.01-million discrepancy fully explained by summing twelve figures rounded independently to two decimal places (maximum cumulative rounding width +/- 0.06 million). Similarly, national share percentages in Table 1 (`20.67/332.64 = 6.21%`, `46.17/332.64 = 13.88%`, `190.66/332.64 = 57.32%`) all match within 0.01 percentage point. In Table 2, every single printed change across 2000–10, 2010–19, 2019–20, 2020–21, 2000–19, and 2019–21 across all 10 Americas matches the difference between the corresponding printed life-expectancy estimates within 0.1-year rounding (for example, America 10 AIAN 2019–21: `63.6 - 70.2 = -6.6`, printed `-6.6`).

## Falsification Checks & Alternative Explanations

Two potential false-positive triggers were evaluated and excluded. First, the AIAN and Latino within-group percentages in Table 1 (`1.47/2.79 = 52.69%` vs printed `52.60%`, `1.32/2.79 = 47.31%` vs printed `47.40%`, and `16.47/62.65 = 26.29%` vs printed `26.30%`) differ by less than 0.1 percentage point when computed from two-decimal rounded millions, which resolves under unrounded underlying population counts (for example, 1.468 million / 2.791 million = 52.60%). Second, Table 2 intervals are Bayesian posterior 95% uncertainty intervals derived from small-area demographic models (`95% UI`) rather than symmetric normal-approximation Wald confidence intervals, so minor interval asymmetry is expected by construction.

## Limitations & Scope of Verdict

This audit verifies Table 1 county-partition conservation, population-share arithmetic, and Table 2 period-change consistency in `PMC11694013`. Underlying US Vital Statistics death microdata, census bridged-race denominators, and the modeling code linked at the repository `ihmeuw/USHD` were not executed. Precheck external DOI lookups returned HTTP 429 and were skipped.
