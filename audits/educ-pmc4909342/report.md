# Audit Report: Early Engagement in Course-Based Research Increases Graduation Rates and Completion of Science, Engineering, and Mathematics Degrees

- Work ID: `educ-pmc4909342`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-03-0117`
- PMCID: `PMC4909342`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4909342` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4909342&retmode=xml` (SHA-256: `1872cfafeef517866badc54b482854f218e684bd741080e186096416217a88ce`)

Rodenbusch, Hernandez, Simmons, and Dolan (2016) evaluate the Freshman Research Initiative (FRI) at the University of Texas at Austin using propensity score matching across students enrolling between 2006 and 2013 (`N = 75,767` total enrollees; `N = 52,619` eligible after omitting students with incomplete propensity covariates or automatic-admission honors programs). Matching 2,648 FRI participants against 49,971 non-FRI peers produced an analytical cohort of `N = 4,898` (`n = 2,449` FRI; `n = 2,449` matched control, representing 92.5% of eligible FRI students, reported as 93%). The study compares graduation with a STEM degree, six-year graduation with any degree (restricted to pre-2010 entrants), and cumulative GPA at graduation, using junior-year midpoint GPA as a covariate in step 3 of the GPA model.

## Audited Claims & Verbatim Quotes

Table 1 (`xpath: .//table-wrap[@id='T1']`) partitions the 2,449 FRI students across three mutually exclusive participation levels:

> "Course 1 only c 416 17 0 0 Courses 1 and 2 c 882 36 0 0 Courses 1, 2, and 3 c 1151 47 0 0 Midpoint GPA 2188 3.28 0.55 2086 3.20 0.56"

Table 1 further lists outcome sample sizes for STEM degree (`1482` FRI, `81%`; `1377` control, `68%`), six-year graduation (`1082` FRI, `79%`; `1104` control, `75%`), and cumulative GPA (`1482` FRI, `M = 3.39`, `SD = 0.45`; `1374` control, `M = 3.34`, `SD = 0.43`).

Table 2 (`xpath: .//table-wrap[@id='T2']`) reports bivariate correlations among the seven variables:

> "Summary of bivariate correlations among outcomes and key predictors Variable 1 2 3 4 5 6 7 1 STEM degree 1 0.13** 0.08** -0.09** 0.01 0.21** 0.10** 2 6-yr graduation 1 0.09** -0.10** -0.01 0.14** 0.45**"

> "graduation 1 0.09** -0.10** -0.01 0.14** 0.45** 3 Cumulative GPA 1 -0.09** -0.01 0.12** 0.98** 4 Course 1 only 1 -0.14** -0.17** -0.11** 5 Courses 1 and 2 1 -0.26** -0.01 6 Courses 1, 2, and 3 1 0.15**"

Table 3 (`xpath: .//table-wrap[@id='T3']`) reports hierarchical logistic and OLS regressions using a Bonferroni-corrected alpha of `0.05/3 = 0.017` and a table significance threshold of `***p <= 0.001`:

> "1. Controls a 1653.38 0.183 217.79 (24)*** 1012.38 0.113 77.37 (21)*** 0.216 0.216 17.00 (24)*** 2. FRI courses 1545.68 0.266 107.70 (3)*** 990.18 0.143 22.20 (3)*** 0.228 0.013 8.02 (3)*** 3. Midpoint GPA 0.951 0.723 21,705.91 (1)***"

In the text, completing all three FRI courses yields `O.R.Courses123 = 6.08, 98.3% CI [3.66, 10.12]` for STEM graduation and `O.R.Courses123 = 2.43, 98.3% CI [1.34, 4.43]` for six-year graduation.

## Deterministic Forensic Verification

Ten deterministic kernel checks in `proof.json` pass with zero errors:

1. `chk-1` through `chk-4` (`nhst`, Table 3 logistic models): Recomputing chi-square tail probabilities confirms every model step falls well below `p <= 0.001`. For STEM degree (`n = 1,624`), `chi2(24) = 217.79` yields `p = 3.62e-33` (`chk-1`), and `chi2(3) = 107.70` yields `p = 3.43e-23` (`chk-2`), matching the `-2LL` reduction `1653.38 - 1545.68 = 107.70`. For six-year graduation (`n = 990`), `chi2(21) = 77.37` yields `p = 2.21e-08` (`chk-3`), and `chi2(3) = 22.20` yields `p = 5.93e-05` (`chk-4`), matching `1012.38 - 990.18 = 22.20`.
2. `chk-5` through `chk-7` (`nhst`, Table 3 OLS GPA model, `n = 1,510`): Exact F-tests give `F(24, 1485) = 17.00` (`p = 4.02e-62`, `chk-5`), `F(3, 1482) = 8.02` (`p = 2.66e-05`, `chk-6`), and `F(1, 1481) = 21,705.91` (`p < 1e-300`, `chk-7`), all satisfying `p <= 0.001`.
3. `chk-8` (`contingency`, Table 1): FRI course subgroups sum identically (`416 + 882 + 1151 = 2449`) and match the reported integer percentages (`16.99% -> 17%`, `36.01% -> 36%`, `47.00% -> 47%`).
4. `chk-9` and `chk-10` (`correlation_matrix_forensics`, Table 2): Excluding either six-year graduation (`chk-9`, variables 1, 3, 4, 5, 6, 7) or cumulative GPA (`chk-10`, variables 1, 2, 4, 5, 6, 7) yields strictly positive-definite 6x6 correlation matrices (`min_eigenvalue_raw = 0.019309` and `0.547263`), with zero infeasible triples.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent algebraic cross-checks confirm internal consistency across the regression tables and reported confidence bounds. In Table 3, baseline `-2LL` values implied by `Step 1 -2LL + Step 1 chi2` (`1871.17` for STEM degree and `1089.75` for six-year graduation) reproduce the reported Nagelkerke pseudo-R2 values (`0.1835` and `0.2655` vs reported `0.183` and `0.266`; `0.1126` and `0.1434` vs reported `0.113` and `0.143`). In the OLS model, `F = 17.00` corresponds to unrounded `R2 = 0.21553` (rounded to `0.216`), `F = 8.02` at `R2 = 0.22806` gives `delta R2 = 0.01253` (rounded to `0.013`), and `F = 21,705.91` gives `R2 = 0.95069` (rounded to `0.951`) and `delta R2 = 0.72263` (rounded to `0.723`). On the log-odds scale (`z_0.983 = 2.3867`), the reported `O.R. = 6.08 [3.66, 10.12]` yields symmetric standard errors (`0.2127` lower, `0.2135` upper) and `O.R. = 2.43 [1.34, 4.43]` yields symmetric standard errors (`0.2494` lower, `0.2516` upper). Between mutually exclusive FRI course dummies in `N = 4,898`, exact phi correlations (`-0.1428`, `-0.1689`, `-0.2597`) match Table 2 (`-0.14`, `-0.17`, `-0.26`).

## Falsification Checks & Alternative Explanations

An automated precheck parser initially flagged Table 2 because its upper-triangular layout (with empty lower-triangle cells) caused off-diagonal `1.0` entries to be misread. Re-parsing the canonical JATS XML table removes all parser artifacts, leaving one genuine negative determinant in the 7x7 matrix: the triple `(2, 3, 7)` (`6-yr graduation`, `Cumulative GPA`, `Midpoint GPA`) with `r = (0.09, 0.45, 0.98)` and `det = -0.091620` (`lambda_min = -0.046686`). Falsification testing against Methods and Table 1 confirms this stems from documented pairwise deletion across non-nested, differently censored subsamples rather than a data error. Six-year graduation (`N = 2,186`) includes only cohorts entering on or before 2009 (including non-graduates), whereas cumulative GPA (`N = 2,856`) is observed solely for graduates by Summer 2015, and midpoint GPA (`N = 4,274`) spans all cohorts reaching junior year. Because non-graduates have lower midpoint GPAs and zero six-year graduation, `r(2, 7) = 0.45` exceeds `r(2, 3) = 0.09` (computed among graduates only). Removing either censored variable makes the remaining 6x6 matrix strictly positive definite (`chk-9`, `chk-10`).

## Limitations & Scope of Verdict

This audit verifies internal arithmetic, statistical reporting, subgroup conservation, and positive semi-definiteness of the published tables and text in `PMC4909342`. Two items lie outside full verification: first, Methods reports `43.0%` missing cumulative GPA at graduation, whereas Table 1 reports `1,482 + 1,374 = 2,856` non-missing cases out of `4,898` (`41.69%` missing), a `1.31` percentage-point difference in narrative missingness summary that does not affect the regression sample sizes or Table 1 counts. Second, raw student-level registrar data and the external supplementary PDF (`supp_15.2.ar20_CombinedSupMats.pdf`) containing full propensity-score diagnostics and covariate parameter tables (Supplemental Tables S1-S6) were not re-executed. Within the audited canonical JATS XML record, all verified quantitative claims reproduce cleanly.
