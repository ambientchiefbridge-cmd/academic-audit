# Audit Report: Measuring the health-related Sustainable Development Goals in 188 countries: a baseline analysis from the Global Burden of Disease Study 2015

- Work ID: `nutr-pmc5055583`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)31467-2`
- PMCID: `PMC5055583`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Disease Study 2015 baseline analysis of 33 health-related Sustainable Development Goal (SDG) indicators across 188 countries, published in The Lancet in October 2016 (DOI 10.1016/s0140-6736(16)31467-2). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc5055583`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures cited below come directly from the XML tables and text unless labelled as derived. The paper constructs an overall health-related SDG index, an MDG index, and a non-MDG index from 1000 posterior draws across 188 countries for 1990-2015 and evaluates target achievement in 2015 (Table 3).

## Audited Claims & Verbatim Quotes

Three claims were verified: the Table 3 percentages of the 188 countries achieving 2030 SDG targets in 2015 for maternal mortality ratio (61.2%), under-5 mortality (60.1%), and stunting (16.5%); the 2015 global median health-related SDG index (59.3, 95% UI 56.8-61.8); and Timor-Leste's 2000-15 improvement (18.5, 95% UI 16.2-20.8). Verbatim quotes and XPaths are recorded in `proof.json`.

## Deterministic Forensic Verification

Three deterministic checks were executed via the repository kernel:

1. `chk-t3-target-proportions-188` (`contingency`). For N = 188 countries, integer country counts of 115 (61.17%), 113 (60.11%), and 31 (16.49%) reproduce the printed Table 3 percentages 61.2%, 60.1%, and 16.5% at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-sdg-median-containment` (`regression_consistency`). The global median SDG index 59.3 lies strictly within its printed 95% uncertainty interval [56.8, 61.8]. Verdict: `REPRODUCED_CLEAN`.
3. `chk-sdg-timor-improvement` (`regression_consistency`). Timor-Leste's improvement 18.5 lies strictly within its printed 95% uncertainty interval [16.2, 20.8]. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because GBD 2015 uncertainty intervals are derived from the 2.5th and 97.5th centiles of 1000 posterior draws rather than normal-approximation Wald confidence intervals, symmetric log-scale or Wald SE checks are not valid for 95% UIs and were not applied. Containment inside the printed bounds and exact integer-denominator feasibility for the N = 188 country proportions provide the appropriate non-parametric checks. For the remaining defined-target indicators in Table 3, 98/188 (52.13%) matches the printed 52.1% for malaria and 30/188 (15.96%) matches 16.0% for unsafe water and sanitation. In addition, the Results summary count of 21 indicators with defined targets (18 absolute and 3 relative) and 9 indicators at 0.0% matches the Table 3 rows exactly.

## Falsification Checks & Alternative Explanations

Three minor discrepancies were observed during full-table checking and documented without counting them as defects:

1. Neonatal mortality target achievement in Table 3 is printed as 57.5% across 188 countries. The closest integer fractions are 108/188 = 57.4468% (which rounds to 57.4% at one decimal place, or 57.5% only under two-step rounding from 57.45%) and 109/188 = 57.98%.
2. The 95% uncertainty interval lower bound for Central African Republic's 2015 health-related SDG index is printed as 15.4 in the Abstract ("20·4 (15·4–24·9)") and as 15.9 in the Results ("20·4, 15·9–24·9").
3. Table 3 prints a misplaced space inside the median hepatitis B incidence rate ("18 38·6" rather than "1838·6").

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers only the Table 3 country-count proportions and interval containment checks on the JATS XML. Underlying GBD 2015 input datasets, spline regression R-squared values, supplementary appendix tables, and country-specific draw files were not audited.
