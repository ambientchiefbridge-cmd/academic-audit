# Audit Report: Burden of disease scenarios for 204 countries and territories, 2022–2050: a forecasting analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11121021`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)00685-8`
- PMCID: `PMC11121021`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the Global Burden of Disease Study (GBD) 2021 forecasting analysis by Vollset and colleagues in The Lancet (DOI `10.1016/s0140-6736(24)00685-8`, PMCID `PMC11121021`, published 2024). The canonical source anchor is the JATS XML full text (`pmc_pmc11121021`), recorded with its SHA-256 hash in `source_snapshot.json`. No clinical trial registry identifiers appear because this is a global epidemiological forecasting study rather than an interventional trial.

In the JATS file, Table 1 reports life expectancy and healthy life expectancy (HALE) at birth for 2022, 2030, and 2050 across 204 countries and territories, and Table 2 reports global cause-specific disability-adjusted life-year (DALY) counts and age-standardised rates in 2022 and 2050 across five scenarios. Values in this report use standard decimal points when summarizing recomputed values, whereas printed Lancet text uses middle dots (`·`) and space thousands separators.

## Audited Claims & Verbatim Quotes

The audited claims are the hierarchical Level 0 and Level 1 global all-age DALY sums in Table 2 across the 2022 Reference scenario, the 2050 Reference scenario, and the 2050 Combined scenario, together with the Level 2 and Level 3 cause sums under Respiratory infections and tuberculosis in 2050. In Table 2, the All causes row prints `2 667 784·0` thousand DALYs for Reference 2022, `3 148 764·4` thousand for Reference 2050, and `2 664 356·0` thousand for Combined 2050. The three mutually exclusive Level 1 categories are Communicable, maternal, neonatal, and nutritional diseases (`707 296·6`, `448 240·9`, and `398 112·7`), Non-communicable diseases (`1 713 594·1`, `2 442 221·9`, and `1 990 529·7`), and Injuries (`246 893·3`, `258 301·6`, and `275 713·6`).

For Respiratory infections and tuberculosis, Table 2 prints parent totals of `119 966·9` thousand in Reference 2050 and `102 503·9` thousand in Combined 2050, with five child causes: Tuberculosis, Lower respiratory infections, Upper respiratory infections, Otitis media, and COVID-19. The Methods explain that YLDs were added to YLLs to obtain DALYs and that global counts were aggregated from location-, age-, and sex-specific forecasts.

## Deterministic Forensic Verification

Four deterministic checks were executed against the Table 2 JATS counts (scaled by 10 to integer hundreds of DALYs to preserve the printed tenth-of-a-thousand precision):

1. `chk-t2-daly-hierarchy-ref2022` (`supplement_conservation`, mode `denominator_conservation`). Level 1 sums `7,072,966 + 17,135,941 + 2,468,933 = 26,677,840`, matching All causes `2,667,784.0` thousand exactly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-daly-hierarchy-ref2050` (`supplement_conservation`, mode `denominator_conservation`). Level 1 sums `4,482,409 + 24,422,219 + 2,583,016 = 31,487,644`, matching All causes `3,148,764.4` thousand exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-daly-hierarchy-comb2050` (`supplement_conservation`, mode `denominator_conservation`). Level 1 sums `3,981,127 + 19,905,297 + 2,757,136 = 26,643,560`, matching All causes `2,664,356.0` thousand exactly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-resp-tb-children-2050` (`contingency`). The five child causes under Respiratory infections and tuberculosis sum to `1,199,669` (`248,266 + 858,796 + 57,897 + 34,465 + 245`) in Reference 2050 and `1,025,039` (`264,419 + 665,262 + 59,859 + 35,249 + 250`) in Combined 2050, matching the parent rows `119,966.9` and `102,503.9` thousand exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 2 reports DALY counts in thousands to one decimal place, scaling by 10 tests conservation at the exact resolution of the printed table without rounding loss. In addition, the Abstract states that the Combined scenario produces a `15·4%` decrease in global DALYs in 2050 relative to the Reference scenario; recomputing `(3,148,764.4 - 2,664,356.0) / 3,148,764.4 = 15.384%` reproduces `15.4%` at one decimal place. In the Safer Environment 2050 column, the Level 1 sum `396,758.2 + 2,435,156.2 + 259,100.7 = 3,091,015.1` differs from printed `3,091,015.0` by `0.1` thousand (`0.000003%`), which is consistent with independent 1-decimal rounding of the four means across 500 draws.

## Falsification Checks & Alternative Explanations

All intervals printed in Tables 1 and 2 are 95% uncertainty intervals (`95% UI`) derived from the 2.5th and 97.5th percentiles of 500 Monte Carlo draws propagated through the multi-stage forecasting pipeline, rather than frequentist Wald confidence intervals. Accordingly, asymmetric uncertainty intervals are expected by design and were not tested for log-scale midpoint symmetry. The primary alternative explanation for the exact conservation observed in Reference 2022, Reference 2050, and Combined 2050 is that parent rows in Table 2 were aggregated directly from unrounded draw means prior to or consistently with 1-decimal display rounding.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers hierarchical DALY aggregation in Table 2 across the audited scenarios and cause groups. It does not re-execute the Python 3.10 forecasting pipeline, MR-BRT ensembles, ARIMA residual models, or SSP climate projections, and it does not inspect the external appendix tables or GBD Foresight database. Reference-level DOI checks were not completed because the precheck lookup returned HTTP 429.
