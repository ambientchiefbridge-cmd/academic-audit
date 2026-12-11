# Forensic Audit Report: appl-pmc7985928

## Target Work & Canonical Source Anchors

This report audits Haeder (2021), "Joining the herd? U.S. public opinion and vaccination requirements across educational settings during the COVID-19 pandemic," published online March 23, 2021 and in print April 22, 2021 in Vaccine (DOI: 10.1016/j.vaccine.2021.03.055, PMCID: PMC7985928, OpenAlex: https://openalex.org/W3138763261). Canonical verification relies on the NCBI PMC JATS XML payload (`pmc_pmc7985928`, 159,174 bytes, SHA-256 `2c5615c99f324608e8355d5eaa68ee011efcce62c04aa2cc2eb528a488bdfcdf`) and the immutable OpenAlex snapshot (`openalex_appl_pmc7985928`, SHA-256 `762da68bcaac8d9909feef945cfcb590878dff18c599e941cf3b6b988672509e`). Crossref records zero retraction or correction notices (`update-to: None`, `updated-by: None`), and OpenAlex reports zero retractions across 63 citations.

Single contributor `Simon F. Haeder` (ORCID `0000-0003-0077-6047`, Pennsylvania State University) carries `contrib-type="author"`, with zero handling editors listed in JATS XML (`editors: []`). Editorial dates record receipt on December 21, 2020, revision on March 15, 2021, acceptance on March 16, 2021, and online publication on March 23, 2021 (85 days from submission to acceptance). No public microdata or code deposit URLs appear in JATS metadata (`data_deposit_urls: []`). The priority profile (`priority_score = 17.91`, tag `cluster:author(1)`) lists zero `confirmed_links` and one catalog peer by the same author (`appl-pmc13044914`, Health Affairs Scholar 2026, unrelated to vaccination attitudes).

## Audited Claims & Verbatim Quotes

Five deterministic checks anchor to exact JATS XML XPaths and verbatim passages in `PMC7985928`:

1. Table A2 general daycare vaccination support (`//back/sec/p/table-wrap[2]`): "Table A2 Descriptive statistics. N Mean SD Minimum Maximum Support General Requirement Daycares 2,393 3.90 1.20 1 5"
2. Table A2 political knowledge scale (`//back/sec/p/table-wrap[2]`): "Political Knowledge 2,404 4.77 2.29 0 8"
3. Table A2 household income scale (`//back/sec/p/table-wrap[2]`): "Household Income 2,310 10.01 7.59 1 24"
4. Table A1 weighted and unweighted party shares (`//back/sec/p/table-wrap[1]`): "Democrat 38 38 34% ANES (Wgt.) Republican 35 36 28% ANES (Wgt.) Independent 27 26 32% ANES (Wgt.)"
5. Main OLS regression suite (`//body/sec[3]/sec[1]/p[1]`): "We first assessed the overall predictors of public opinion for the three types of mandates across the three types of educational settings ( Table 1 ). To do so, we estimated 9 OLS models and included all independent variables described above."

## Deterministic Forensic Verification

All base-branch quantitative verifiers pass with `REPRODUCED_CLEAN`. Using HiGHS integer linear programming (`sprite_milp`), exact bounded-distribution histograms exist for general daycare support (`N = 2,393`, scale `[1, 5]`, mean `3.90`, SD `1.20`), political knowledge (`N = 2,404`, `[0, 8]`, mean `4.77`, SD `2.29`), household income (`N = 2,310`, `[1, 24]`, mean `10.01`, SD `7.59`), and every other bounded continuous or ordinal variable in Table A2 (14 of 14 items match `EXACT_MILP_WITNESS_FOUND`). Across all 16 binary `[0, 1]` indicators in Table A2, reported sample standard deviations agree with `sqrt(p*(1 - p)*N/(N - 1))` within at most `0.010`.

In `chk-contingency-table-a1-party`, party identification percentages sum exactly to 100% in both the raw sample (`38 + 35 + 27 = 100`) and the weighted sample (`38 + 36 + 26 = 100`). Across Tables 1, 4, and A3, sandboxed re-execution (`repro.py`) evaluates 336 regression cells. Excluding 12 `Age Squared` cells whose printed robust standard errors round to `(0.000)` at three decimals, all 324 non-zero-SE `(beta, SE)` pairs match their printed `p < 0.10`, `p < 0.05`, and `p < 0.01` star tiers (`324 / 324`, fraction `1.000000`). In Results prose (`//body/sec[3]/sec[1]/p[2]`), all eight predicted marginal means sit at the midpoints of their symmetric 95% confidence intervals within `0.01`, and the six Table 2 general-versus-COVID mean gaps (`0.22` to `0.37`) match the stated text range exactly. Section 5 reports no competing financial interests, consistent with empty Crossref and JATS funding groups.

![Multi-table forensic check summary and documented table defects for PMC7985928](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Side-by-side table extraction in `repro.py` identifies two non-kernel production defects in the published *Vaccine* XML that merit documentation alongside the clean quantitative pass:

1. In Table 4 (`//body/sec[3]/sec[2]/p[3]/table-wrap`), which models the respondent-level difference `COVID mandate support - General mandate support`, every slope matches the corresponding Table 1 coefficient difference `beta(COVID) - beta(General)` within `-0.044` to `+0.018` across slightly varying listwise samples (`N = 2,270` to `2,271` vs `2,273` to `2,282`). By contrast, the `Constant` row across all three columns reads `-0.017 (0.101)`, `-0.026 (0.126)`, and `0.037 (0.103)`, which is a verbatim duplicate of all six coefficient and SE values in the `Democrat` row rather than the approximate intercept difference (`+0.031`, `+0.664`, `+0.149`) implied by Table 1 constants (`1.435 - 1.404`, `1.449 - 0.785`, `1.789 - 1.640`).
2. In the upper panel of Table 5 (`//body/sec[3]/sec[3]/p[1]/table-wrap`), the `K-12` stratum label and the entire `K-12 | Democrats` Wald p-value row are omitted between `Daycare | Republicans` and `University | Democrats`, leaving two consecutive `Republicans` rows (`0.065, 0.298, 0.267` and `0.017, 0.131, 0.154`), even though Section 3.3 prose attributes the `0.017` test to Republican partisanship in K-12 schools.

## Falsification Checks & Alternative Explanations

Several apparent cross-table differences between Table A1 and Table A2 were falsified as legitimate coding definitions rather than arithmetic errors. Table A1 lists raw shares `38%` Democrat, `35%` Republican, and `27%` Independent, whereas Table A2 lists `0.45` Democrats and `0.42` Republicans (`0.13` residual). Methods (`//body/sec[2]/sec[2]/sec[2]/p`) explicitly defines the regression partisanship indicators by folding independent-leaning respondents (`Independent Democrat`, `Independent Republican`, and `Other - leaning`) from Lucid's 10-point scale into the two party categories while leaving pure non-partisans (`13%`) as the reference group. Similarly, in Table A2 `White` (`0.72`), `Black` (`0.12`), `Hispanic` (`0.11`), and `Asian` (`0.06`) sum to `1.01`, matching separate binary indicators where Hispanic identity overlaps race (`White` non-Hispanic raw `68%` in Table A1), and Table 3's single `0.07` rounded difference (`3.91 - 3.84`) against prose `0.06` lies within +-0.01 two-decimal rounding bounds of an underlying difference near `0.06`.

## Limitations & Scope of Verdict

Because neither raw Qualtrics/Lucid survey microdata nor analysis code were deposited (`data_deposit_urls: []`), this audit cannot re-run the weighted survey regressions from individual respondents, recover the overwritten OLS intercepts in Table 4, supply the omitted `K-12 | Democrats` Wald p-values in Table 5, or reconcile why Table A1 reports `26%` raw `College degree` while Table A2 reports `0.47` `College Graduate`. Similarly, exact paired t-test statistics and covariance terms for Tables 2 and 3 cannot be recomputed without individual-level differences. Within those boundaries, all kernel-verifiable summary moments (`Table A2`), benchmark party margins (`Table A1`), and 324 OLS coefficient/SE/star tuples (`Tables 1, 4, and A3`) reproduce cleanly.

## License & AI-Assistance Disclosure

Audit records (`proof.json`, `source_snapshot.json`, `report.md`), extracted CSV summaries (`data/*.csv`), and vector diagrams (`diagrams/mechanism.svg`) are dedicated under CC0-1.0. Reproduction and verification scripts (`repro.py`) are licensed under Apache-2.0. This verification bundle was prepared with AI assistance (`antigravity-hourly`) and validated via deterministic local statistical kernels.
