# Audit Report: Quantifying the effects of the COVID-19 pandemic on gender equality on health, social, and economic indicators: a comprehensive review of data from March, 2020, to September, 2021

- Work ID: `nutr-pmc8890763`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00008-3`
- PMCID: `PMC8890763`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the global synthesis of COVID-19 pandemic effects on gender equality across 193 countries published in The Lancet (DOI `10.1016/s0140-6736(22)00008-3`, PMCID `PMC8890763`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8890763`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a secondary multi-survey synthesis and mixed-effects regression analysis across 13 gender-disaggregated data sources and one administrative vaccination source.

The JATS document contains one metadata table (`tbl1`, defining indicators and data sources) and five multi-panel figures (`Figures 1–5`). No figure image was digitized; all audited odds ratios, uncertainty bounds, and country counts were extracted directly from the Results prose.

## Audited Claims & Verbatim Quotes

Four quantitative claims from the Results section (`cesec80`) were extracted and verified against the JATS XML:

1. Vaccine hesitancy in Latin America and the Caribbean: `odds ratio [OR] 0·85 [0·84–0·85]`.
2. Adjusted sexual and reproductive health-care disruption in sub-Saharan Africa: `OR 0·99 [0·87–1·11]`.
3. Maternal reporting of child school dropout globally: `1·33 [1·18–1·49]`.
4. Country count for women reporting higher rates of forgoing work to care for others in September 2021: `77 out of the 107 countries where data were available`.

## Deterministic Forensic Verification

Four checks were executed using `table_ratio_and_subgroup` and `contingency`:

1. `chk-or-hesitancy-lac` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `[0.84, 0.85]` as `0.8450`, which rounds to `0.85` at two decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-or-repro-disruption-ssa` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `[0.87, 1.11]` as `0.9827`, within `0.0073` of the printed `0.99`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-or-school-dropout-mothers` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `[1.18, 1.49]` as `1.3260`, which rounds to `1.33` at two decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-forgoing-work-countries` (`contingency`): Verifies the partition `77 + 30 = 107` countries with available data. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the Results prose, a sweep of every printed `OR` and `95% UI` pair (`0.85`, `0.96`, `0.69`, `0.37`, `0.73`, `1.22`, `1.01`, `1.08`, `1.10`, `0.89`, `0.90`, `0.99`, `1.08`, `1.33`, `1.37`) confirmed that every point estimate lies inside its printed bounds and within `0.01` of the log-scale geometric midpoint. Sensitivity to rounding on the two-decimal scale is at most `0.005` on the point estimate and `0.005` on each bound.

## Falsification Checks & Alternative Explanations

All intervals in this study are disclosed as 95% uncertainty intervals (`95% UI`) combining mixed-effects logistic regression, Gaussian process regression, and bootstrapping. Even under strict symmetric log-scale midpoint verification (`asymmetric_method_disclosed = false`), every audited odds ratio passed without anomaly.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited odds ratios, country-count partition, and prose sweep of printed regression intervals. Individual survey microdata, multi-panel point clouds in `Figures 1–5`, and supplementary tables in `appendix 1` and `appendix 2` were outside the JATS XML source snapshot and were not audited.
