# Computational Audit of Almohamad et al. (2026), Nutrients (PMC13764828)

## Target Work & Canonical Source Anchors

- Title: Medical Debt and Hunger-Coping Economic Tradeoffs Among Charitable Food Assistance Clients
- Authors: Maha Almohamad, Crystal Cartwright, Fred P. Brooks, Craig Gundersen, and Daphne C. Hernandez
- Journal and Publication Year: Nutrients (ISSN 2072-6643), published online 2026-10-22 (Vol. 18, Issue 21, Article 3475)
- Canonical Identifiers: DOI `10.3390/nu18213475`, PMCID `PMC13764828`, PMID `43030104`, OpenAlex `W7223251413`
- Canonical Audited Files: NCBI PMC E-utilities JATS XML (`PMC13764828.1.xml`), PMC Open Data S3 PDF (`PMC13764828.1.pdf`), and OpenAlex companion metadata (`10.1016/j.appet.2024.107733`)

![Comparison of Table 1 continuous bivariate t-test verification on Age and Household Members in PMC13764828](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

This empirical cross-sectional study analyzes survey data collected in 2022 from 999 complete-case adult clients across 10 food pantries in Atlanta and 10 in Houston (selected from 1,435 total respondents after excluding 436 incomplete records). Table 1 summarizes sample demographics and hunger-coping economic tradeoffs overall (`N = 999`) and across Medical Debt (`n = 405`) versus No Medical Debt (`n = 594`). Table 2 reports five pantry-clustered multivariable logistic regressions linking medical debt to food tradeoffs involving childcare, utilities, rent or mortgage, transportation, and education.

- Methods Section 2.3 (Par. 10): "T-tests were used to test for differences among continuous variables, and chi-squared tests were used for categorical variables."
- Table 1 Row 11 (JATS XML): "Age, years 55.41 14.30" (overall `19` to `92`), "55.68 13.57" (Medical Debt `21` to `92`), "55.22 14.78" (No Medical Debt `19` to `85`), "p < 0.001". The identical values appear on Page 5 of `PMC13764828.1.pdf`.
- Table 1 Row 42 (JATS XML): "# of Household Members 3.69 1.89" (overall), "3.92 1.94" (Medical Debt), "3.54 1.84" (No Medical Debt), "p < 0.01".
- Results Section 3.1 (Par. 13): "Compared to participants without medical debt, those with medical debt were more likely to be Black or White participants, have more than a high school education, have private insurance, reside in Atlanta, and have more household members. Participants without medical debt were more likely to be Hispanic, speak Spanish, have less than a high school education, and report annual household incomes of $10,000 or less."
- Table 2 Row 1 (Transportation vs. Food): "2.81" (AOR), "[2.05, 3.84]" (95% CI, printed with three significance stars for `p < 0.001`).

## Deterministic Forensic Verification

Deterministic checks across `PMC13764828` confirm one decision-flipping test-statistic contradiction in Table 1 (`Age, years`) alongside ten passing arithmetic, contingency, regression, editorial, and citation checks.

1. Primary Discrepancy in Table 1 (`Age, years`, `nhst` kernel): Using the printed group sample sizes and summary moments for Medical Debt (`n1 = 405`, mean `55.68`, SD `13.57`) and No Medical Debt (`n2 = 594`, mean `55.22`, SD `14.78`), the pooled sample standard deviation is `14.3016` and the standard error of the mean difference is `0.9216` years. The mean difference of `0.46` years yields Student `t = 0.4991` at `df = 997`, which corresponds to an exact two-sided `p = 0.617811` (one-sided `p = 0.308905`). Printing `p < 0.001` in both JATS XML Table 1 and PDF Page 5 reverses the statistical significance decision across `alpha = 0.05` and `alpha = 0.001` by `0.6168`.
2. Clean Control Checks Across Table 1: Table 1's second continuous variable (`# of Household Members`) reports `3.92` (`SD 1.94`, `n = 405`) vs. `3.54` (`SD 1.84`, `n = 594`), giving Student `t = 3.1347` (`df = 997`, two-sided `p = 0.001771`), which confirms printed `p < 0.01`. Across all 31 binary and categorical indicator rows in Table 1, subgroup counts sum cleanly (`n1 + n2 = N_total`), percentages match to within `0.005` percentage points, and Pearson or Yates chi-squared p-values match printed thresholds, verified on `Transportation vs. Food` (`230 / 405` vs. `189 / 594`, total `419 / 999`, `chi2 = 61.6694`, `p < 0.0001`).
3. Clean Table 2, Editorial, and Citation Checks: In Table 2, `log_ratio_ci_midpoint` confirms all printed `AOR [95% CI]` intervals match log-scale symmetry, exemplified by `Medical Debt -> Transportation vs. Food` (`AOR = 2.81`, `95% CI [2.05, 3.84]`, log midpoint `2.806`, asymmetry `z = 0.0095`, implied Wald `p = 1.098e-10`). Editorial metadata checks confirm a 34-day review timeline (`2026-09-15` received, `2026-10-16` revised, `2026-10-19` accepted, `2026-10-22` published) and `0 / 22` references citing Academic Editors Pawel Bryla or Norman Temple. Full-text scanning found zero conversational LLM residue, and OpenAlex verification confirms companion `Appetite` cohort paper Ref. 9 (`10.1016/j.appet.2024.107733`) is unretracted (`is_retracted = false`) with exact author and title agreement (`Jaccard = 1.0`).

## Counterfactual Mechanism & Sensitivity Analysis

Under unequal variances, Welch's t-test yields `t = 0.5072` (`df = 913.09`, two-sided `p = 0.612124`). Testing extreme two-decimal rounding perturbations across all four summary moments (`mean1 <= 55.685`, `mean2 >= 55.215`, `SD1 >= 13.565`, `SD2 >= 14.775`) yields a maximum possible pooled `|t|` of `0.5101` (`p >= 0.610066`) and Welch `p >= 0.604309`. Thus no rounding boundary can bring `Age, years` below `p = 0.60`, let alone `p < 0.001`.

The `subgroup_weighted_mean_conservation` kernel and `GRIMMER` test confirm that the printed age statistics cannot be explained by a mean or SD typo in one cell. Combining `(405, 55.68, 13.57)` and `(594, 55.22, 14.78)` reproduces the pooled mean (`55.406` vs. `55.41`) and pooled SD (`feasible interval [14.2916, 14.3017]` vs. `14.30`), and `405` integers summing to `22,549` yield exact SD `13.5651` matching `13.57`. By contrast, the accompanying narrative in Section 3.1 (`Par. 13`) lists every truly significant sociodemographic covariate from Table 1 (Black, White, Hispanic, education above and below high school, income `<= $10,000`, private insurance, Spanish language, Atlanta location, and household size) and omits age completely. That omission confirms the analytical output showed no statistically significant age difference (`p = 0.618`) and that `p < 0.001` in Table 1 Row 11 is an isolated p-column entry error. Notice that Table 2 controls for age as a continuous regression covariate (with borderline `AOR = 0.99`, `95% CI [0.98, 1.00]` for Utilities, `wald_p = 0.0512` consistent within two-decimal rounding), so the Table 1 age p-value mismatch does not alter the multivariable Table 2 odds ratios for medical debt.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested and ruled out against the manuscript and canonical XML/PDF records:

1. Subgroup or Pooled Mean/SD Typo: Ruled out because `Age, years` passes `GRIMMER` and `subgroup_weighted_mean_conservation` to full two-decimal precision (`55.406 -> 55.41` and `14.30`).
2. Survey Weighting or Complex Design Variance Adjustment: Methods (`Par. 10`) specifies standard unweighted t-tests and chi-squared tests (pantry clustering is applied only to Table 2 regression standard errors), all Table 1 counts and percentages match unweighted integer quotients within `0.005%`, and accounting for pantry clustering would increase standard errors and push `p` even higher above `0.618`.
3. Nonparametric Rank Test Discrepancy: Methods (`Par. 10`) states parametric t-tests for all continuous variables, `# of Household Members` reproduces parametric `t = 3.135`, and Section 3.1 text explicitly omits age while naming every other significant sociodemographic variable in Table 1.
4. Abstract vs. Table 2 CI Rounding and Undisclosed Companion Cohort Concerns: Abstract and Par. 14 print Transportation `95% CI 2.05-3.85` vs. Table 2 `[2.05, 3.84]`, which lies within `0.01` rounding tolerance (`exp(ln(2.05) + ...)`, exact upper bound near `3.845`). Meanwhile, Methods (`Par. 5`) discloses that the sample came from a larger 2022 20-pantry study and cites the female-only companion paper as Ref. 9.

## Limitations & Scope of Verdict

This audit inspected the published JATS XML (`PMC13764828.1.xml`), Open Data S3 PDF (`PMC13764828.1.pdf`), published summary tables (`Table 1` and `Table 2`), JATS peer-review metadata, bibliography, and OpenAlex companion records. Because the Data Availability Statement designates individual-level pantry survey data confidential and no ClinicalTrials.gov identifier or supplementary microdata exist, microdata re-execution (`Table 2` pantry-clustered regressions on the 999 analytic cases or attrition checks against the 436 excluded cases) could not be run. Under the `nhst` and supporting forensic kernels, this audit documents the quantitative contradiction between Table 1 printed age summary statistics and printed significance threshold (`p = 0.618` vs. `p < 0.001`).
