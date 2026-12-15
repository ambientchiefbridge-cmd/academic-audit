# Audit Report: Non-invasive detection of coronary inflammation using computed tomography and prediction of residual cardiovascular risk (the CRISP CT study): a post-hoc analysis of prospective outcome data

- Work ID: `nutr-pmc6137540`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31114-0`
- PMCID: `PMC6137540`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the CRISP-CT post-hoc prospective cohort analysis published in *The Lancet* (2018; DOI `10.1016/s0140-6736(18)31114-0`, PMCID `PMC6137540`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6137540`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier is listed in the catalog record or manuscript.

The study analyses coronary computed tomography angiography (CTA) scans from two consecutive cohorts: a derivation cohort in Erlangen, Germany (1993 original patients, 121 excluded, 1872 eligible patients analysed) and a validation cohort in Cleveland, OH, USA (2246 original patients, 206 excluded, 2040 eligible patients analysed). Primary endpoints are all-cause mortality (114 events in derivation, 85 in validation) and confirmed cardiac mortality (26 events in derivation, 48 in validation).

## Audited Claims & Verbatim Quotes

Six deterministic checks audit Table 1 baseline contingency counts and percentages and Table 2 adjusted Cox regression hazard ratios.

1. Table 1 CT scanner distribution (`tbl1`): `"CT scanner type <0·0001 2 × 64 Definition Flash (Siemens Healthcare) 1482 (79%) .. .. 1 × 64 Sensation 64 (Siemens Healthcare) 339 (18%) .. .. 2 × 128 Definition Flash (Siemens Healthcare) 71 (3%) 221 (11%) .. 1 × 256 Brilliance iCT (Philips Healthcare) .. 1777 (87%) .. 2 × 192 Somatom Force (Siemens Healthcare) .. 42 (2%) .."` paired with `"Eligible patients included in study 1872 2040 .."`.
2. Table 1 male sex counts (`tbl1`): `"Men 1178 (63%) 1126 (55%) <0·0001"`.
3. Table 1 tube voltage counts (`tbl1`): `"Tube voltage <0·0001 100 kVp 415 (22%) 673 (33%) .. 120 kVp 1457 (78%) 1367 (67%) .."`.
4. Table 1 maximum stenosis categories (`tbl1`): `"Maximum stenosis None to mild (<25%) 673 (36%) 1033 (51%) <0·0001 Mild (25–49%) 732 (39%) 721 (35%) .. Moderate (50–69%) 226 (12%) 196 (10%) .. Severe (≥70%) 241 (13%) 90 (4%) .."`.
5. Table 2 multivariable Cox hazard ratios (`tbl2`): `"RCA Derivation cohort 1·49 (1·20–1·85) 0·0003 2·15 (1·33–3·48) 0·0017"` and `"LAD Derivation cohort 1·78 (1·42–2·23) <0·0001 2·61 (1·60–4·27) 0·0001"`.

## Deterministic Forensic Verification

1. `chk-t1-ct-scanner-deriv` (`contingency`): In Table 1, the three derivation-cohort CT scanner counts (`1482`, `339`, and `71`) sum to `1892`, which exceeds the stated `1872` eligible patients by 20 scans (`3932` combined across both cohorts vs `3912` eligible patients). In addition, `71 / 1872` equals `3.79%` (rounding to `4%`), whereas Table 1 prints `3%`. By contrast, the validation-cohort scanner counts (`221 + 1777 + 42 = 2040`) sum exactly to `2040`, and their printed percentages (`11%`, `87%`, `2%`) reproduce cleanly. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-sex-by-cohort` (`contingency`): Male counts (`1178 / 1872 = 62.93%` -> `63%`; `1126 / 2040 = 55.20%` -> `55%`) and Pearson's chi-square p value (`9.13e-7 < 0.0001`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-tube-voltage` (`contingency`): Tube voltage counts sum to `1872` (`415 + 1457`) and `2040` (`673 + 1367`); all four percentages (`22%`, `78%`, `33%`, `67%`) and chi-square p (`4.50e-14 < 0.0001`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-max-stenosis` (`contingency`): Stenosis counts sum to `1872` (`673 + 732 + 226 + 241`) and `2040` (`1033 + 721 + 196 + 90`); all eight percentages and chi-square p (`3.58e-30 < 0.0001`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-hr-rca-cardiac-deriv` (`table_ratio_and_subgroup`): For right coronary artery perivascular FAI and cardiac mortality in the derivation cohort, the printed HR `2.15` (`95% CI 1.33–3.48`) matches the log-scale geometric midpoint `2.1514`, and the implied Wald p (`0.0018`) matches `0.0017`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t2-hr-lad-cardiac-deriv` (`table_ratio_and_subgroup`): For left anterior descending artery perivascular FAI and cardiac mortality in the derivation cohort, the printed HR `2.61` (`95% CI 1.60–4.27`) matches the log-scale geometric midpoint `2.6138`, and the implied Wald p (`0.0001`) matches `0.0001`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under integer-count conservation, mutually exclusive scanner categories in the derivation cohort cannot exceed the `1872` eligible scans (`1892 - 1872 = +20`). Evaluating percentage consistency confirms why `71` is the anomalous entry: `1482 / 1872 = 79.17%` (prints `79%`) and `339 / 1872 = 18.11%` (prints `18%`), leaving `1872 - 1482 - 339 = 51` scans (`51 / 1872 = 2.72%`, which rounds to the printed `3%` and makes `79% + 18% + 3% = 100%`). Even if the true scanner denominator had been `1892`, `1482 / 1892 = 78.33%` (`78%`) and `71 / 1892 = 3.75%` (`4%`) would still fail to match the printed `79%` and `3%`.

All other checked Table 1 rows, Table 2 hazard ratios, and Table 3 net reclassification values (`0.94`, `0.72`, `0.58`, `0.60` derived from `(Risk up_events - Risk down_events) + (Risk down_nonevents - Risk up_nonevents)`) are internally consistent.

## Falsification Checks & Alternative Explanations

Missing-data adjustment was checked against Table 1 footnotes (`"Some denominators differ because of missing data... *9·2% maximum missingness in derivation cohort. †13·9% maximum missingness in derivation cohort."`). First, `CT scanner type` carries no missing-data marker, whereas risk factors (`*`, `1700–1723` denominator) and baseline drugs (`†`, `1612` denominator) do. Second, missing data reduce a denominator below `1872` and cannot explain a category sum of `1892` exceeding `1872`.

Duplicate scans across scanner types were also considered: Methods state that consecutive patients were included and 121 scans were excluded, yielding 1872 patient-level scans, and the validation cohort scanner counts sum exactly to `2040`. The simultaneous match of `1482` (`79%`), `339` (`18%`), and `51` (`3%`) to `1872` indicates a likely typographical substitution of `71` for `51` in the third derivation scanner cell.

## Limitations & Scope of Verdict

This audit relies solely on the published JATS XML and does not inspect the external appendix or patient-level CT data. Because the `20`-scan overcount and 1-percentage-point mismatch occur only in the derivation-cohort CT scanner rows of Table 1, while non-missing baseline counts, Table 2 multivariable Cox hazard ratios (adjusted for tube voltage alongside clinical covariates), and Table 3 reclassification indices reproduce cleanly, the finding does not alter the study's main prognostic conclusions.
