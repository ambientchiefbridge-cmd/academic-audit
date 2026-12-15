# Audit Report: Estimating the health impact of vaccination against ten pathogens in 98 low-income and middle-income countries from 2000 to 2030: a modelling study

- Work ID: `nutr-pmc7846814`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)32657-x`
- PMCID: `PMC7846814`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a multi-model mathematical and statistical estimation study published in The Lancet in 2021 (DOI `10.1016/s0140-6736(20)32657-x`, PMCID `PMC7846814`). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc7846814`), recorded with its SHA-256 digest in `source_snapshot.json`. Because this is a disease-burden modelling study rather than an interventional clinical trial, no clinical trial registry record applies.

Sixteen independent research groups in the Vaccine Impact Modelling Consortium (VIMC) produced pathogen-specific burden estimates for ten pathogens across 98 low-income and middle-income countries (LMICs) from 2000 to 2030, comparing reported and projected vaccination coverage against a counterfactual scenario of no vaccination. All values discussed here come directly from the printed JATS full text and Tables 1-2 unless labelled as derived.

## Audited Claims & Verbatim Quotes

Four deterministic conservation checks were conducted on the country sample partition in the Discussion and the time-period mortality totals in Table 2.

1. Country partition in the Discussion (`cesec70`) reads: `These 98 countries include the 73 countries eligible for Gavi support 1 and 25 other countries that are of interest to the funders.`
2. Table 2 total all-age deaths averted (in thousands) reads `37 000 (30 000-48 000)` for `2000-19`, `32 000 (17 000-41 000)` for `2020-30`, and `69 000 (52 000-88 000)` for `2000-30`.
3. Table 2 total deaths averted in children younger than 5 years (in thousands) reads `36 000 (29 000-46 000)` for `2000-19`, `28 000 (15 000-36 000)` for `2020-30`, and `64 000 (48 000-82 000)` for `2000-30`.
4. Table 2 measles deaths averted (in thousands) reads `33 000 (26 000-44 000)` for `2000-19`, `23 000 (9400-31 000)` for `2020-30`, and `56 000 (39 000-74 000)` for `2000-30`.

## Deterministic Forensic Verification

1. `chk-country-partition-98` (`supplement_conservation`, `denominator_conservation`). Summing the `73` Gavi-eligible countries and `25` non-Gavi countries of interest equals `98`, matching the `98` LMICs analysed with zero gap. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-total-deaths-averted` (`supplement_conservation`, `denominator_conservation`). Adding the 2000-2019 estimate (`37 000` thousand) and the 2020-2030 projection (`32 000` thousand) equals `69 000` thousand, matching the printed `2000-30` total (`69 000` thousand) exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-u5-deaths-averted` (`supplement_conservation`, `denominator_conservation`). Adding the 2000-2019 under-five estimate (`36 000` thousand) and the 2020-2030 projection (`28 000` thousand) equals `64 000` thousand, matching the printed `2000-30` total (`64 000` thousand) exactly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-measles-deaths-averted` (`supplement_conservation`, `denominator_conservation`). Adding the 2000-2019 measles estimate (`33 000` thousand) and the 2020-2030 projection (`23 000` thousand) equals `56 000` thousand, matching the printed `2000-30` total (`56 000` thousand) exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All deterministic checks verified additive conservation across mutually exclusive country sets and calendar-year sub-periods. Across the ten individual pathogens in Table 2, sub-period sums (`2000-19` plus `2020-30`) also align with the `2000-30` totals under two-significant-figure rounding: exact matches occur for Haemophilus influenzae type B (`1600 + 2000 = 3600`), measles (`33 000 + 23 000 = 56 000`), rotavirus (`150 + 590 = 740`), rubella (`80 + 260 = 340`), and yellow fever (`1300 + 2300 = 3600`), while hepatitis B (`640 + 1600 = 2240` vs `2200`), Japanese encephalitis (`75 + 160 = 235` vs `240`), Neisseria meningitidis serogroup A (`73 + 140 = 213` vs `210`), Streptococcus pneumoniae (`610 + 1600 = 2210` vs `2200`), and HPV (`0.013 + 7.4 = 7.413` vs `7.4`) differ solely by two-significant-figure rounding of the constituent means.

## Falsification Checks & Alternative Explanations

Summing the rounded Table 2 means across all ten pathogens gives `37 528.013` thousand for `2000-19` (vs printed `37 000`), `31 657.4` thousand for `2020-30` (vs printed `32 000`), and `69 137.4` thousand for `2000-30` (vs printed `69 000`). The Methods explain that aggregate totals and 95% credible intervals were computed via 100 000 bootstrap samples from underlying unrounded model runs and subsequently rounded to two significant digits. A gap of roughly 0.2% to 1.4% between the sum of independently rounded pathogen means and the rounded bootstrap aggregate mean is therefore expected under two-significant-figure reporting and does not indicate an arithmetic error.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four exact additive conservation checks on the printed country counts and Table 2 calendar-year totals. It does not independently re-run the 20 pathogen-specific static and dynamic transmission models, re-sample the 200 probabilistic parameter runs per model, verify the 95% Bayesian/bootstrap credible intervals, or audit the disability-adjusted life-year tables in the online appendix (`appendix 2` and `appendix 3`).
