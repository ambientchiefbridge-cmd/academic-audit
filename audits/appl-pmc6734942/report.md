# Computational Audit: Sanderson et al. (2019), International Journal of Epidemiology

## Target Work & Canonical Source Anchors

This audit examines Eleanor C. M. Sanderson, George Davey Smith, Frank A. G. Windmeijer, and Jack Bowden, "An examination of multivariable Mendelian randomization in the single-sample and two-sample summary data settings," published in International Journal of Epidemiology (2019; 48: 713-727; DOI 10.1093/ije/dyy262; OpenAlex W2949275660; PMCID PMC6734942). The canonical source record is the PubMed Central JATS XML file retrieved from NCBI E-utilities (SHA-256: `958b817ab12223b0ed35115e75c56c7556649594d18893d6a932b757b4c034f2`), paired with two immutable OpenAlex metadata snapshots for cited references 1 and 2 (`13b4f1912fee9b786881e9928294526b6c57d5aa43a3fd3a0390bd9b8e1b824e` and `aea39b9362a08ac91d10f0e913f4326a27428f74103b12d902fabb95549cc946`). The JATS XML lists an acceptance date of 2018-11-13 and an electronic publication date of 2018-12-10, with no receipt date or handling editor recorded.

Cross-audit catalog linkages from the repository priority profile connect this work to prior audited records through shared authors and institutions. Eleanor C. M. Sanderson and George Davey Smith co-authored `appl-pmc8159796` (confirmed contingency and regression interval discrepancies), George Davey Smith also co-authored `appl-pmc8546498` (confirmed regression interval discrepancy) and `appl-pmc4995441` (reproduced clean), and University of Bristol appears in `nutr-pmc2020496` (confirmed contingency discrepancy) and `ml-pmc8005925` (reproduced clean). These catalog links inform audit prioritization only and play no role in evaluating the internal mathematics of PMC6734942.

## Audited Claims & Verbatim Quotes

Section 5 of PMC6734942 illustrates single-variable and multivariable Mendelian randomization (MVMR) in UK Biobank (N = 74,309) with log(BMI) as the outcome and age completed education plus standardized cognitive ability score as exposures. Table 3 (`id="dyy262-T3"`, XPath `/pmc-articleset/article/body/sec[5]/sec[2]/table-wrap`) reports four regression specifications (single-variable OLS, multivariable OLS, single-variable MR, and multivariable MR) across both exposures:

```text
Standardized cognitive ability score Effect –0.006 0.0001 0.048 Std. error (0.0007) (0.0007) 0.008 0.025 95% CI [–0.0078, –0.0051] [–0.0013, 0.0014] [–0.0380, –0.0082] [–0.001, –0.098]
```

In the multivariable MR column for standardized cognitive ability score, Table 3 prints a positive point estimate of 0.048, a standard error of 0.025, and a 95% confidence interval of [-0.001, -0.098]. As a primary control row in the same table, age completed education reports:

```text
Age completed education Effect –0.008 –0.008 –0.028 –0.044 Std. error (0.0003) (0.0003) 0.005 0.013 95% CI [–0.0095, –0.0074] [–0.0085, –0.0074] [–0.0391, –0.0179] [–0.0704, –0.0187]
```

In Section 5.6 (`/pmc-articleset/article/body/sec[5]/sec[6]/p`), the paper reports the two-sample MVMR pleiotropy test statistic:

```text
The value of Q A for this regression is 129.5. The critical value for a χ 2 distribution with 87 degrees of freedom is 109.77. Therefore, the null hypothesis that there is no heterogeneity is rejected for this value of Q A .
```

In the bibliography, reference 1 cites Bowden, Smith, and Burgess (2015; DOI 10.1093/ije/dyv080) and reference 2 cites Burgess, Dudbridge, and Thompson (2015; DOI 10.1093/aje/kwv017). All 33 bibliography entries carrying DOIs in PMC6734942 were also screened against OpenAlex during pre-audit probing with zero author or title mismatches.

## Deterministic Forensic Verification

Seven deterministic kernel checks were executed against the canonical JATS XML and SHA-256-pinned OpenAlex snapshots. One check confirmed an algebraic impossibility in Table 3, and six control checks reproduced cleanly.

1. Table 3 cognitive ability multivariable MR (`chk_t3_cog_mvmr_ci`, `regression_consistency`): Testing `beta = 0.048`, `se = 0.025`, `ci_low = -0.001`, `ci_high = -0.098`, and `df_resid = 74293` at the default tolerance (`ci_tol = 0.03`) yields two simultaneous failures. First, the point estimate 0.048 lies strictly outside the printed interval [-0.001, -0.098], whose lower bound (-0.001) also exceeds its upper bound (-0.098). Second, the Wald 95% confidence interval `0.048 +/- 1.9600 * 0.025` is `[-0.0010, +0.0970]`, which differs from the printed upper bound `-0.098` by 0.195 (7.8 standard errors). Reordering the printed bounds to `[-0.098, -0.001]` leaves both failures intact and converts a null-crossing interval into an all-negative range.
2. Table 3 education multivariable MR control (`chk_t3_edu_mvmr_ci`, `regression_consistency`): `beta = -0.044`, `se = 0.013`, and reported 95% CI `[-0.0704, -0.0187]` align with the expected Wald interval `[-0.0695, -0.0185]`.
3. Table 3 education multivariable OLS control (`chk_t3_edu_ols_multi_ci`, `regression_consistency`): `beta = -0.008`, `se = 0.0003`, and reported 95% CI `[-0.0085, -0.0074]` align with `[-0.0086, -0.0074]`.
4. Table 3 cognitive ability multivariable OLS control (`chk_t3_cog_ols_multi_ci`, `regression_consistency`): `beta = 0.0001`, `se = 0.0007`, and reported 95% CI `[-0.0013, 0.0014]` align with `[-0.0013, 0.0015]`.
5. Two-sample pleiotropy test control (`chk_sec5_qa_chi2`, `nhst`): `Q_A = 129.5` on `df = 87` yields an exact upper-tail p-value of `0.002129`, matching the stated rejection against the 5% chi-square(87) critical value of `109.77` (exact `109.7733`).
6. Bibliography DOI controls (`chk_ref1_doi_bowden2015` and `chk_ref2_doi_burgess2015`, `citation_forensics`): Both DOIs resolve in OpenAlex with 100% surname overlap (3/3 each) and title Jaccard similarity of 1.0.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The numerical pattern in Table 3 points to a straightforward sign inversion on the upper confidence limit during table assembly or typesetting. With unrounded point estimate near `+0.0485` and standard error near `0.0252`, the exact 95% Wald interval is `0.0485 - 1.9600 * 0.0252 = -0.0009` (rounding to `-0.001`) and `0.0485 + 1.9600 * 0.0252 = +0.0979` (rounding to `+0.098`). Printing an extraneous minus sign before `0.098` produces `[–0.001, –0.098]`, creating an inverted interval entirely below zero that contradicts both the positive point estimate (`0.048`) and the prose in Section 5.2 and Discussion, which describe the MVMR cognitive ability estimate as potentially positive or minimal.

Two additional formatting anomalies appear in Table 3 of the canonical PMC XML and were inspected without being elevated to separate impossibility claims. In the single-variable MR column for standardized cognitive ability, the Effect cell is blank (`<td rowspan="1" colspan="1"/>`) even though SE `0.008` and 95% CI `[-0.0380, -0.0082]` (implying midpoint `-0.0231`) are printed. In the single-variable OLS column for age completed education, `Effect = -0.008` and `SE = 0.0003` appear with 95% CI `[-0.0095, -0.0074]`, whose lower limit is `0.0010` wider than the adjacent multivariable OLS interval `[-0.0085, -0.0074]` despite identical reported point estimates and standard errors. Table 2 simulation summaries and Section 5.5 weak-instrument critical values (`chi2(99, 0.95) = 123.2252` reported as `123.2`; `chi2(88, 0.95) = 110.898` reported as `110.9`) reproduced cleanly.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested before confirming the discrepancy. First, all four footnotes of Table 3 (`tblfn4` through `tblfn7`) were inspected; they confirm that the dependent variable is `log(BMI)`, that covariates comprise age, gender, income, and 10 genetic principal components, that regressions use an 80% up-weighting for individuals leaving school at age 15, and that `N = 74,309`. None of these design features can produce a valid confidence interval whose lower endpoint (`-0.001`) exceeds its upper endpoint (`-0.098`) or excludes a positive point estimate (`+0.048`). Second, checking non-Wald interval constructions (such as bootstrap, Fieller, or exponentiated intervals) still fails because every valid 95% interval on a real scalar must satisfy `ci_low <= ci_high` and cannot place `+0.048` outside an all-negative range `[-0.098, -0.001]`. Third, every other complete parameter tuple in Table 3 follows symmetric Wald bounds `beta +/- 1.96 * SE`, confirming the table uses standard linear Wald intervals. Fourth, public literature records show that International Journal of Epidemiology issued a corrigendum in June 2020 (DOI 10.1093/ije/dyaa101, PMCID PMC7394940), but that notice corrected only a duplicated caption for Figure 1 and left Table 3 unamended in the canonical XML record.

## Limitations & Scope of Verdict

This audit evaluates internal mathematical consistency and bibliography DOI resolution from the published canonical JATS XML record of PMC6734942. It does not re-execute the UK Biobank individual-level regressions (application 8786 data are restricted-access) or verify supplementary tables hosted outside the PMC XML body. The confirmed discrepancy is localized to the printed Table 3 confidence interval for multivariable MR cognitive ability and does not invalidate the theoretical derivations, the Sanderson-Windmeijer conditional F-statistic framework, or the modified Cochran Q statistics developed in Sections 2 through 4.

## License & AI-Assistance Disclosure

The narrative prose and SVG diagram in this audit bundle are dedicated to the public domain under CC0-1.0, and the verification tooling and structured proof metadata are licensed under Apache-2.0. This audit was drafted and verified using AI-assisted forensic tooling (`antigravity-top10`) executing deterministic base-branch verification kernels against SHA-256-pinned public sources.
