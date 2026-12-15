# Audit Report: Trends in cause-specific mortality among children aged 5-14 years from 2005 to 2016 in India, China, Brazil, and Mexico: an analysis of nationally representative mortality studies

- Work ID: `nutr-pmc6418656`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30220-x`
- PMCID: `PMC6418656`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

The target paper examines cause-specific mortality trends from 2005 to 2016 among children aged 5-14 years in India, China, Brazil, and Mexico using four nationally representative mortality data sources: the Indian Million Death Study (MDS), the Chinese Disease Surveillance Points (DSP), the Mexican Instituto Nacional de Estadistica y Geografia, and the Brazilian Institute of Geography and Statistics. The canonical source anchor is the cached JATS full-text XML (`pmc_pmc6418656`, SHA-256 verified in `source_snapshot.json`). This observational surveillance study carries no clinical trial registration number. Figures 1 to 3 and the online appendix were not extracted as numeric inputs for kernel checks; all verified figures come from the Summary, Results, Methods, Table 1, and Table 2.

## Audited Claims & Verbatim Quotes

Five sets of printed numerical claims were anchored verbatim from `pmc_pmc6418656`:

1. Table 1 study death counts across four major cause categories (communicable or nutritional, non-communicable, injuries, and ill-defined) and country totals: India (`5239`, `2050`, `2580`, `240`; total `10 109`), China (`3160`, `14 887`, `24 191`, `331`; total `42 569`), Brazil (`17 160`, `46 880`, `45 401`, `6489`; total `115 930`), and Mexico (`9877`, `38 483`, `26 806`, `627`; total `75 793`), against the stated total of `244 401` study deaths.
2. Table 2 and Abstract 2016 India estimated deaths by sex and broad cause (`39 000 [51%]`, `16 100 [21%]`, `18 890 [25%]` of `76 690` girls; `34 920 [42%]`, `18 480 [22%]`, `27 770 [33%]` of `83 640` boys; combined `73 920 [46.1%] of 160 330`).
3. Table 2 and Abstract 2016 China estimated deaths by sex and broad cause (`1280 [8%]`, `7620 [45%]`, `7800 [46%]` of `16 930` girls; `1310 [6%]`, `7770 [35%]`, `13 170 [59%]` of `22 500` boys; combined `20 970 [53.2%] of 39 430`).
4. Table 1 average annual rate of reduction for all-cause mortality in Indian girls: `"6·3% (6·1 to 6·5)"`.
5. Results text average annual increase in suicide mortality for Mexican boys aged 10-14 years: `"increasing annually by an average of 2·8% (2·0-3·6)"`.

## Deterministic Forensic Verification

All five kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-study-deaths-by-country` (`contingency`): Each of the four country rows in Table 1 sums exactly to its printed row total (`5239 + 2050 + 2580 + 240 = 10 109`; `3160 + 14 887 + 24 191 + 331 = 42 569`; `17 160 + 46 880 + 45 401 + 6489 = 115 930`; `9877 + 38 483 + 26 806 + 627 = 75 793`), and the four country totals sum to `244 401`. Printed ill-defined proportions in Results (`2.4%` for India, `5.6%` for Brazil, and `0.8%` for Mexico) match exact percentages `2.374%`, `5.597%`, and `0.827%`.
2. `chk-t2-india-major-2016` (`contingency`): All six major-category percentages in Table 2 for India (`51%`, `42%`, `21%`, `22%`, `25%`, `33%`) and the Abstract's combined communicable share (`73 920 / 160 330 = 46.105%`, printed `46.1%`) reproduce cleanly.
3. `chk-t2-china-major-2016` (`contingency`): All six major-category percentages in Table 2 for China (`8%`, `6%`, `45%`, `35%`, `46%`, `59%`) and the Abstract's combined injury share (`20 970 / 39 430 = 53.183%`, printed `53.2%`) reproduce cleanly.
4. `chk-arr-india-allcauses-girls` (`regression_consistency`): The printed estimate `6.3` lies inside and centered on the printed 95% CI `[6.1, 6.5]`.
5. `chk-arr-mexico-suicide-boys` (`regression_consistency`): The printed estimate `2.8` lies inside and centered on the printed 95% CI `[2.0, 3.6]`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 2 reports UN IGME-adjusted estimated 2016 death counts rounded to the nearest 10 (for example, `1570`, `3120`, `2140`). When we tested all 16 country-sex groups in Table 2 against exact integer ratios of the printed rounded counts, six entries differed by 0.1 to 0.6 percentage points from standard half-up rounding of the printed rounded counts: India boys pneumonia (`4600 / 83 640 = 5.500%`, printed `6%`), Brazil girls non-communicable (`1570 / 3120 = 50.321%`, printed `51%`), Brazil girls injuries (`890 / 3120 = 28.526%`, printed `28%`), Brazil girls pneumonia (`170 / 3120 = 5.449%`, printed `6%`), Mexico girls non-communicable (`1250 / 2140 = 58.411%`, printed `59%`), and Mexico boys transport accidents (`460 / 3700 = 12.432%`, printed `13%`). Under counterfactual unrounded counts within `+-5` of each printed nearest-10 figure (for instance, `1574 / 3115 = 50.53%` and `464 / 3696 = 12.55%`), all six printed percentages are feasible. These differences therefore reflect rounding of modeled counts after percentage computation rather than arithmetic errors.

## Falsification Checks & Alternative Explanations

We verified the Methods and Table 1/Table 2 footnotes (`"Note ill-defined deaths are not shown but are included in the all cause totals"`), confirming why the three printed major categories in Table 2 sum to `97%` in India (`100% - 3%` ill-defined) and `95%` in Brazil (`100% - 5%` ill-defined). All Lancet middle-dot decimals (`·`) and space-separated thousands (`244 401`) were parsed natively without truncation. No p-values or odds/hazard ratios with confidence bounds appear in the main tables, and no reference-level integrity issues were flagged in precheck.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the printed study death totals in Table 1, the 2016 major-cause counts and percentages in Table 2 and the Abstract, and the verified annual rate-of-change intervals. It does not independently recompute the UN IGME mortality envelope adjustments, the WHO standard-population weights (`0.5026` and `0.4974`), the 2014-16 forward extrapolations for India, or values plotted solely in Figures 1-3 and the unexamined appendix.
