# Audit Report: Revisiting maternal and child undernutrition in low-income and middle-income countries: variable progress towards an unfinished agenda

- Work ID: `nutr-pmc7613170`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00394-9`
- PMCID: `PMC7613170`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines Victora et al. (2021), the Series review and 50-country Demographic and Health Survey (DHS) trend analysis on maternal and child undernutrition in low-income and middle-income countries published in The Lancet. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7613170`, PMCID PMC7613170), recorded with its SHA-256 digest in `source_snapshot.json`.

The study combines literature synthesis with new analyses of national household surveys across 50 LMICs spanning two periods: 1996-2005 (labelled 2000) and 2010-2018 (labelled 2015), weighted by target population counts. Table 1 (`T1`) presents prevalence means and 95% confidence intervals for low BMI, low height, anaemia, and anaemia during pregnancy across low-income countries, middle-income countries, and all LMICs.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to Table 1 (`T1`) in `PMC7613170_fullText.xml`. First, Table 1 lists country counts across low-income, middle-income, and All LMICs for low BMI (`30`, `10`, `40`), low height (`30`, `11`, `41`), and anaemia (`19`, `5`, `24`). Second through fifth, four representative prevalence means and 95% confidence intervals were checked: low BMI in low-income countries in 2000 for women aged 20-49 years (`31.0%`, `95% CI 26.7-35.4`), low height in All LMICs in 2015 for women aged 15-19 years (`22.7%`, `18.5-26.9`), anaemia in low-income countries in 2000 for women aged 15-49 years (`52.8%`, `49.1-56.4`), and anaemia during pregnancy in All LMICs in 2015 (`46.9%`, `42.9-51.0`).

## Deterministic Forensic Verification

1. `chk-t1-country-counts` (`contingency`): **REPRODUCED_CLEAN**. All three indicator blocks conserve country counts across income strata: `30 + 10 = 40` (low BMI), `30 + 11 = 41` (low height), and `19 + 5 = 24` (anaemia and pregnancy anaemia).
2. `chk-t1-low-bmi-20-49-lic` (`regression_consistency`): **REPRODUCED_CLEAN**. The printed mean (`31.0%`) sits within `0.05` percentage points of the symmetric CI midpoint (`31.05%` for `26.7` to `35.4`).
3. `chk-t1-low-height-15-19-all` (`regression_consistency`): **REPRODUCED_CLEAN**. The printed mean (`22.7%`) equals the exact midpoint (`22.70%`) of `[18.5, 26.9]`.
4. `chk-t1-anaemia-15-49-lic` (`regression_consistency`): **REPRODUCED_CLEAN**. The printed mean (`52.8%`) sits within `0.05` percentage points of the midpoint (`52.75%` for `49.1` to `56.4`).
5. `chk-t1-anaemia-preg-all` (`regression_consistency`): **REPRODUCED_CLEAN**. The printed mean (`46.9%`) sits within `0.05` percentage points of the midpoint (`46.95%` for `42.9` to `51.0`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

An exhaustive check across all 36 prevalence and 95% confidence interval cells in Table 1 showed that 35 of 36 intervals have midpoints within `0.05` percentage points of the printed mean. The sole exception is low height (<145 cm) among women aged 20-49 years in middle-income countries in 2015, which prints `2.4% (95% CI 0.0-5.3)` (midpoint `2.65%`); this occurs because the symmetric lower bound (`2.4 - 2.9 = -0.5%`) is truncated at the natural `0.0%` floor. Because Table 1 means are population-weighted across countries rather than unweighted country averages, the All LMICs means sit between the low-income and middle-income means (for example, `27.2%` between `31.0%` and `2.1%`) rather than at the country-count-weighted average.

## Falsification Checks & Alternative Explanations

Two minor prose discrepancies were observed in Section `S10` and are recorded here without rising to arithmetic or statistical errors. First, paragraph 4 of `S10` refers to "trends of low BMI and low height among girls and women in 40 LMICs (table) using data from the two survey time periods referred to previously, 2010 and 2015", whereas Table 1 includes `40` countries for low BMI and `41` for low height, and the 2000 survey window was `1996-2005` (`2010` appears to be a prose slip for `2000`). Second, paragraph 2 and paragraph 3 of `S10` contain a unit typo (`18·5 kg/mg2` instead of `18·5 kg/m2`). Neither slip affects Table 1 country counts, means, or confidence intervals.

## Limitations & Scope of Verdict

This audit covers deterministic arithmetic conservation and interval symmetry across Table 1 of `PMC7613170_fullText.xml`. Underlying DHS microdata, country-level population weights, and supplementary figures in the online appendix were not examined. All five counted checks support the verdict `REPRODUCED_CLEAN`.
