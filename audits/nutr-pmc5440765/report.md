# Audit Report: Future and potential spending on health 2015-40: development assistance for health, and government, prepaid private, and out-of-pocket health spending in 184 countries

- Work ID: `nutr-pmc5440765`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30873-5`
- PMCID: `PMC5440765`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease Health Financing Collaborator Network forecasting study published in The Lancet (2017; 389: 2005-2030, DOI `10.1016/s0140-6736(17)30873-5`), which projects GDP, all-sector government spending, and health spending by source for 184 countries through 2040 and estimates potential spending via stochastic frontier analysis. The canonical anchor is the PMC JATS XML full text (`pmc_pmc5440765`), recorded with its SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov or other trial registry record applies because this is a macroeconomic and health-financing forecasting study rather than a clinical trial.

The JATS XML includes a `correction-forward` link to a Department of Error notice (`PMC6891236`), which added three collaborator names to the online version on May 18, 2017 and did not alter any numerical tables or abstract text. All figures analyzed here are taken directly from the Abstract, Results, and Tables 1-3 of the cached JATS XML.

## Audited Claims & Verbatim Quotes

Three quantitative claims were selected for deterministic interval-containment verification, alongside structural cross-checks of Table 1, Table 2, and Table 3 across all 184 countries:

1. Abstract Findings claim for low-income potential 2040 per-capita health spending: "would mean $321 (157-258) per capita was available for health in 2040 in low-income countries" (`.//abstract`).
2. Table 3 low-income row (`Low income`): Expected 2040 total health spending per capita "195 (157-258)" and Potential 2040 total health spending per capita "321 (255-394)" (`.//table-wrap[@id='tbl3']`).
3. Table 1 global 2040 forecast (`Global`): "2872 (2426 to 3522)" in 2015 purchasing-power-parity US dollars (`.//table-wrap[@id='tbl1']`).

## Deterministic Forensic Verification

Three checks were executed using the `regression_consistency` kernel, supplemented by a programmatic cross-table scan of all 184 country rows across Tables 1, 2, and 3:

1. `chk-abstract-potential-321-outside-ui` (`regression_consistency`). Testing `beta = 321.0` against printed bounds `[157.0, 258.0]` yields `REGRESSION_CI_STAT_IMPOSSIBILITY` (`point_estimate_outside_ci`). The printed point estimate of `$321` exceeds the printed upper bound of `$258` by `$63`.
2. `chk-tbl3-low-income-potential-clean` (`regression_consistency`). Testing Table 3's printed Potential 2040 low-income estimate (`beta = 321.0`, `ci_low = 255.0`, `ci_high = 394.0`) yields `REPRODUCED_CLEAN`.
3. `chk-tbl1-global-2040-clean` (`regression_consistency`). Testing Table 1's global 2040 expected spending per capita (`beta = 2872.0`, `ci_low = 2426.0`, `ci_high = 3522.0`) yields `REPRODUCED_CLEAN`.

All 184 country rows in Table 2 sum to `100.0%` across the four financing sources (within rounding tolerance of `0.3` percentage points) for both 2014 and 2040. All point estimates in Table 1 and Table 3 fall inside their printed uncertainty intervals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Abstract reports two consecutive numbers for low-income countries in 2040: expected spending of `$195 (157-258)` and potential frontier spending of `$321 (157-258)`. Comparison against Table 3 shows that Expected 2040 spending is `195 (157-258)` while Potential 2040 spending is `321 (255-394)`. Thus, the Abstract retains the correct point estimate (`$321`) from Table 3's Potential column but duplicates the `(157-258)` uncertainty interval from the preceding Expected figure rather than `(255-394)`. Because uncertainty intervals in this study are constructed as the mean and 2.5th-97.5th percentiles of 10 064 ensemble draws (as stated in the Methods), a positive forecast mean cannot lie outside its own 2.5th-97.5th percentile interval unless the interval was mispaired during manuscript preparation.

## Falsification Checks & Alternative Explanations

Right-skewed or asymmetric uncertainty intervals from ensemble simulation draws or stochastic frontier models are expected in GBD forecasts and are not treated as errors when the mean lies inside the bounds. That explanation cannot account for `$321 (157-258)`, because `321 > 258` violates basic interval containment regardless of distributional skewness or quantile asymmetry. Table 3 confirms the correct interval `(255-394)` in the primary results table.

Cross-checking Table 3 against Table 1 also identified a separate row-labeling mismatch not counted as a separate kernel check: Table 3 lists only low-income and middle-income countries (Methods: "This analysis was completed with only low-income and middle-income countries"), yet prints a row labeled `Andorra` with Expected 2040 spending of `308 (154-414)` while `Angola` is absent from Table 3. In Table 1, `Andorra` is a high-income country with expected 2040 spending of `8357 (5791 to 10 773)`, whereas `Angola` has expected 2040 spending of `308 (154 to 414)`, showing that `Angola`'s Table 3 row was mislabeled as `Andorra`. Minor 1-dollar differences also appear in Results prose versus Tables 1 and 3 (`844 [738-1004]` vs `844 [739-1004]` for lower-middle-income 2040, and `$42 [UI $23-72]` vs `42 [27 to 72]` for Somalia 2040).

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies strictly to the Abstract interval mispairing (`$321 [157-258]` instead of `$321 [255-394]`). The underlying ensemble model draws, stochastic frontier estimates, and supplementary appendix tables were not re-estimated from raw IMF/UN/IHME microdata, and figure images were not digitized. As summarized in `what_still_stands`, the primary tables' numerical projections and financing-share totals remain internally consistent aside from the Abstract interval transcription and the Table 3 `Andorra`/`Angola` country label.
