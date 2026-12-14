# Forensic audit report for PMC12459635

## Target Work & Canonical Source Anchors

This audit examines Deanes et al. (2025), "Relation of wind direction and coal terminal activity patterns with air pollution burden in a community bordering a coal export terminal, Curtis Bay, Maryland, USA," published in Air Quality Atmosphere & Health (DOI `10.1007/s11869-025-01773-w`, PMCID `PMC12459635`, OpenAlex `W4412510675`). Canonical JATS XML was retrieved from NCBI E-utilities (`pmc_pmc12459635`, SHA-256 `9d9c585c2f747a5f53218cdfd3fb21afb720cf4d64840d9971f3b2c6e04e5188`) alongside the publisher Word supplement from the PMC Open Access S3 bucket (`s3_moesm1_docx`, `11869_2025_1773_MOESM1_ESM.docx`, SHA-256 `6162862271653c65d090cfdd46956f076395fd79bda09bd33660440730d9c7d4`). Two cited bibliography DOIs (`10.1016/j.apt.2019.05.023` and `10.1016/j.earscirev.2024.104942`) were anchored through immutable OpenAlex JSON snapshots (`oa_bib6_barone_2019` and `oa_bib7_brahney_2024`).

All 20 regression estimates in main-text Tables 4 and 5 reproduce within rounding bounds, peer review spans 169 days (received 2024-12-19, accepted 2025-06-06), and all 27 bibliography DOIs are non-retracted on OpenAlex. Inside the Word supplement (`11869_2025_1773_MOESM1_ESM.docx`), four regression confidence intervals contradict their reported coefficients and t-statistics, and two sample-size partitions fail basic addition.

## Audited Claims & Verbatim Quotes

In Methods section `Sec11` (`p[4]`, `p[9]`, and `p[10]`), the authors specify conditional fixed-effects linear regression models in R 4.2.3 adjusted for temperature, wind speed, solar radiation, NO, and time of day (AM/PM). Paragraph `p[10]` states that the 1-minute distance-stratified analyses partition the network into Locations 1 through 4 (less than 0.5 km, Table S5) and Locations 5 through 10 (more than 0.5 km, Table S6). It further specifies that gas analyses in Tables S16 through S23 use the same wind-direction stratification across 1-, 5-, 15-, and 60-minute windows.

Main-text Table 4 (`//table-wrap[@id='Tab4']`) reports `TSP (ug/m3) Downwind of coal terminal (yes = 1; no = 0) 2,035,541 35.6 (215) 5.3 4.6, 6.0 15.1 < 0.0001`. Main-text Table 5 (`//table-wrap[@id='Tab5']`) reports `Wind direction (downwind of coal terminal) 578,530 10.0 (7.0) 0.88*** 0.85, 0.92 51.9 < 0.0001` for `PM2.5` and pooled or stratified `PM1` counts of `2,038,915 = 579,645 + 1,459,270`.

## Deterministic Forensic Verification

Kernel verification across `proof.json` and sandboxed extraction in `repro.py` confirm six arithmetic or Wald interval errors inside `11869_2025_1773_MOESM1_ESM.docx`:

1. Supplement Table S4 (Locations 5 to 10, 1-minute Black Carbon, `N = 149,156`): reported `beta = 0.07`, `t = 17.8`, and `95% CI = [0.06, 0.74]`. Under linear regression, `SE = 0.07 / 17.8 = 0.003933`, giving an expected 95% CI of `[0.0623, 0.0777]`. The printed upper bound `0.74` matches the adjacent `SD = 0.74` cell and exceeds `0.0777` by `0.6623` (`168.4 SE`).
2. Supplement Table S13 (5-minute TSP, downwind stratum, `N = 128,950`): reported `beta = 4.94***`, `t = 10.7`, and `95% CI = [3.5, 5.8]`. Here `SE = 4.94 / 10.7 = 0.461682` yields `[4.0351, 5.8449]`. The upper bound `5.8` rounds `5.8449`, whereas the lower bound `3.5` falls `0.5351` (`1.16 SE`) below `4.0351`.
3. Supplement Table S20 (1-minute O3, downwind stratum, `N = 591,404`): reported `beta = -0.33***`, `t = -12.6`, and `95% CI = [-0.4, -0.38]`. Here `SE = 0.33 / 12.6 = 0.026190` yields `[-0.3813, -0.2787]`. Both bounds sit left of the point estimate `-0.33`, and the upper bound `-0.38` misses `-0.2787` by `0.1013`.
4. Supplement Table S21 (5-minute O3, downwind stratum, `N = 131,564`): reported `beta = -0.16***`, `t = -3.0`, and `95% CI = [-0.16, -0.27]`. Here `SE = 0.16 / 3.0 = 0.053333` yields `[-0.2645, -0.0555]`. The printed bounds are reversed, repeat the point estimate `-0.16`, and leave a `0.2145` discrepancy.
5. Distance-stratified 1-minute TSP conservation: Table 4 and Table 5 report `N = 2,035,541` for TSP, while Table S5 prints `878,673` and Table S6 prints `1,154,868` (sum `2,033,541`, short by `2,000`). Inside Table S5, downwind `292,180` plus not-downwind `588,493` equals `880,673`, and `880,673 + 1,154,868 = 2,035,541`. The missing `2,000` sits inside Table S5's printed pooled TSP count (`878,673` instead of `880,673`).
6. Table S20 1-minute O3 wind-direction partition: pooled O3 reports `N = 2,110,787`, whereas downwind (`591,404`) plus not-downwind (`1,519,347`) equal `2,110,751` (short by `36` observations). All three companion gases in Table S20 (`CO`, `NO`, `NO2`) and the 5-, 15-, and 60-minute O3 models sum with zero residual.

![Supplementary verification mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To test whether one-decimal or two-decimal rounding in reported beta coefficients and t-statistics explains any flagged interval, we evaluated every candidate across the worst-case half-ULP hypercube (`beta +/- 0.5*10^-d`, `t +/- 0.05`). Minimum remaining gaps beyond rounding stayed `0.6517` for Table S4 Black Carbon, `0.4768` for Table S13 TSP, `0.0919` for Table S20 O3, and `0.2060` for Table S21 O3.

Screening all 27 tables also excluded six marginal rounding differences in Tables S6, S19, S21 (`NO2`), S22 (`NO2`), and S23 (`NO2`). Each collapses to zero or sub-rounding residuals (`<= 0.0204`) under half-ULP sensitivity and remains clean. Separate editorial typos observed in text include a duplicate `beta 7` label in `Eq. (1)`, `07.17.203` in Table S1 (Location 9), `<= 0.70` in Table S2a, `"213.1"` in Table S8, `"2891.1"` in Table S9, `"11,8"` in Table S13, `"*p-value <0.001"` in Table S21's footnote, and `"CO = carbon dioxide"` in Tables S16 to S23 notes.

## Falsification Checks & Alternative Explanations

Alternative methodological explanations fail across all six findings. Exponentiated ratio scales or asymmetric bootstrap limits do not apply because every flagged model estimates linear conditional fixed-effects slopes in units of `ug/m3` or `ppb`. Footnote checks show no missing-wind exclusions between pooled and stratified O3 rows in Table S20, and Table S5's stratified rows sum to `880,673` matching Location 1 to 4 PM2.5 and PM10 totals in Table S3.

Clean controls confirm specificity across the rest of the paper. Main-text Table 4 TSP (`t = 15.1`, `[4.6, 6.0]`), Table 5 PM2.5 (`t = 51.9`, `[0.85, 0.92]`), Table 5 PM1 ANOVA conservation (`2,038,915`, mean `8.3`, SD `6.4`), citations `CR6` and `CR7`, editorial timeline (`169` days), four NIH RePORTER grants (`P30ES032756`, `T32ES007141`, `P30ES023513`, `R01ES033739`), visual inspection of Figures 1 to 3 (`lab-sweep` found zero panel cloning across 35 author papers), and full-text LLM residue screening all pass. Three Zenodo URLs cited in Methods (`10793534`, `11200301`, `14456513`) host QuantAQ calibration notes instead of raw study data, and `Aff4` (QuantAQ) is disclosed among author affiliations. Cross-audit catalog links via shared NIEHS funding (`clin-pmc13099396`, `ml-pmc6528967`, `nutr-pmc10380089`) concern contingency-table margins elsewhere and show no cross-paper duplication here.

## Limitations & Scope of Verdict

Raw 1-minute air-sensor microdata and R version 4.2.3 scripts are not publicly deposited (`De-identified data will be made available upon request`). Because raw time series are unavailable, `repro.py` extracts published summary cells directly from the SHA-256-verified Word supplement instead of refitting individual observations. These findings bear strictly on tabular internal consistency in six supplementary cells and do not alter main-text Tables 4 and 5. Consigliere governance logging was inactive during this run.
