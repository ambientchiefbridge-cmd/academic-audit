# Audit Report: Global minimum estimates of children affected by COVID-19-associated orphanhood and deaths of caregivers: a modelling study

- Work ID: `nutr-pmc8293949`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01253-8`
- PMCID: `PMC8293949`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the demographic modelling study by Hillis et al. published in The Lancet in July 2021 (DOI `10.1016/s0140-6736(21)01253-8`, PMCID `PMC8293949`). The canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc8293949`), recorded with its SHA-256 digest in `source_snapshot.json`.

The study models COVID-19-associated deaths and excess mortality from March 1, 2020, to April 30, 2021, across 21 countries accounting for `76.4%` of global COVID-19 deaths, combining age- and sex-stratified mortality, fertility rates, household composition, and secondary-attack-rate clustering adjustments to estimate minimum numbers of children younger than 18 years experiencing orphanhood or caregiver deaths, followed by a logistic regression extrapolation to a global minimum total.

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact XML XPaths in `proof.json`. In Table 1 (`tbl1`), the `Total` row across the 21 countries prints `195 867` maternal-only orphans, `592 703` paternal-only orphans, `134` double orphans, `788 704` total orphans, `37 076` losing one skip-generation grandmother, `36 332` losing one skip-generation grandfather, `253` losing both skip-generation grandparents, and `862 365` total primary caregiver losses. In Table 2 (`tbl2`), `Total of 21 included countries` prints `788 704` for orphanhood, `862 365` for loss of primary caregivers, `135 176` (female), `219 019` (male), and `1088` (two) for loss of secondary caregivers, and `1 217 648` for loss of primary or secondary caregivers, alongside `Estimated global total (95% CrI)` of `1 042 000 (806 000–1 083 000)`, `1 134 000 (884 000–1 185 000)`, and `1 562 000 (1 299 000–1 683 000)`. The Results prose (`cesec100`) summarizes `788 704` orphans, `73 661` losing at least one custodial grandparent, and `355 283` losing at least one co-residing grandparent or older kin.

## Deterministic Forensic Verification

All four kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-primary-caregiver-conservation` (`supplement_conservation`, `denominator_conservation`): The three orphanhood subcategories (`195 867 + 592 703 + 134 = 788 704`) plus the three custodial grandparent subcategories (`37 076 + 36 332 + 253 = 73 661`) sum exactly to `862 365`, matching the printed Table 1 total.
2. `chk-t2-primary-secondary-conservation` (`supplement_conservation`, `denominator_conservation`): Primary caregiver losses (`862 365`) plus secondary caregiver losses (`135 176 + 219 019 + 1088 = 355 283`) sum exactly to `1 217 648`, matching the printed Table 2 21-country total.
3. `chk-results-custodial-and-secondary` (`supplement_conservation`, `denominator_conservation`): The three Results prose components (`788 704 + 73 661 + 355 283`) conserve the `1 217 648` 21-country total with zero discrepancy.
4. `chk-t2-global-extrapolation-cri` (`regression_consistency`): The extrapolated global total of `1 562 000` children losing primary or secondary caregivers lies strictly inside its printed 95% credible interval (`1 299 000` to `1 683 000`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent row-by-row summation across all 21 country rows in Table 1 and Table 2 confirms zero discrepancy in every single column (`0` difference for maternal-only, paternal-only, double orphans, total orphans, skip-generation grandmothers, skip-generation grandfathers, both skip-generation grandparents, primary caregiver losses, secondary female, secondary male, secondary two, and combined primary or secondary caregiver losses). Across the 21 countries, the ratio of paternal-only to maternal-only orphans ranges from `1.62` in the Philippines (`4019 / 2481`) to `5.93` in Nigeria (`3297 / 556`), matching the Results text statement of `1·6-times to 5·9-times higher`.

## Falsification Checks & Alternative Explanations

We checked whether any country rows used excess mortality versus confirmed COVID-19 deaths inconsistently or produced non-integer subtotals. Table 1 footnote `†` and Table 2 footnote `‡` explicitly identify the nine countries where estimates used COVID-19 deaths because excess-death data were unavailable (or lower than confirmed deaths in Poland), while the remaining 12 countries used excess deaths. Global credible intervals (`95% CrI`) are Monte Carlo percentile intervals generated from 1,000 normal samples of UN Population Division total fertility rates; asymmetry around the central estimate is an expected property of combining country-level deterministic estimates with sampled extrapolations and was not flagged.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers internal arithmetic conservation across Table 1, Table 2, and Results summary figures, plus credible-interval containment in the cached JATS XML. It does not re-run the external R codebase, verify primary mortality or fertility datasets from national statistical offices, or inspect the supplementary appendix.
