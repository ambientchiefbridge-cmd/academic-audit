# Audit Report: Organizational health factors: multidimensional insights into occupational stress in higher education

- Work ID: `educ-pmc12867872`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1715167`
- PMCID: `PMC12867872`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12867872` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12867872&retmode=xml` (SHA-256: `5a21a37385df574928089958cea912976f890652a75aedb71d2ee0e26d0d72e3`)

The target is a cross-sectional online survey of 401 Portuguese higher-education teachers, with data collected between November 2022 and May 2023. The paper reports four tables and eight figures. The audit used the four tables and the Results text. No figure image was read, and the supplement was not reviewed. The sample size of 401 is printed in the Methods. The three work-modality groups in Table 1 have printed sizes of 71 (on-site), 83 (mixed) and 245 (telework), which sum to 399. The one-way ANOVA degrees of freedom printed in the Results, F(2, 396), are consistent with a 399-participant grouping. The regression degrees of freedom, such as F(1, 399), are consistent with N = 401. The JATS-derived timeline lists a published date of 2026-01-21, while the scaffold metadata lists 2025-01-01. This is a metadata difference in the bundle and was not counted as a finding.

## Audited Claims & Verbatim Quotes

The Results report one-way ANOVA tests on the work-modality groups. The quoted statistics are short numeric fragments taken with the locator tool. Quantitative demands: "F (2, 396) = 3.189, p ≤ 0.05". Work-family conflict: "F (2, 396) = 5.243, p ≤ 0.01". The Results also report single-predictor regressions. Development possibilities: "F (1, 399) = 4.006 p ≤ 0.05, R 2 = 0.010". Self-efficacy: "F (1, 399) = 20.783 p ≤ 0.01, R 2 = 0.050". The Methods state the ANOVA procedure with the phrase "One-way ANOVA analyses were also performed to compare more than two groups". The Methods describe the K10 items with the phrase "Responses are obtained using a Likert scale ranging from 1 to 5". Table 1 and Table 3 print group means, standard deviations and group sizes. Table 3 includes the Mixed modality row with n = 83 and mean 20.48, and the Telework row with n = 245 and mean 19.84. The On-site row of Table 3 has n = 71 and mean 17.01 for Distress.

## Deterministic Forensic Verification

Eight checks were run and all returned the REPRODUCED_CLEAN verdict. Four checks used the nhst kernel on printed F statistics with their degrees of freedom and printed p bounds. The F(2, 396) = 3.189 check tested a bound of p ≤ 0.05, and the F(2, 396) = 5.243 check tested a bound of p ≤ 0.01. The F(1, 399) = 4.006 check tested a bound of p ≤ 0.05, and the F(1, 399) = 20.783 check tested a bound of p ≤ 0.01. The exact two-sided p values computed from these F statistics are 0.0423, 0.0057, 0.0460 and 0.00001, respectively. Each computed p falls on the side of the printed bound that the paper reports.

One regression_consistency check tested F(1, 399) = 4.006 against R-squared = 0.010 and N = 401. The R-squared implied by F = 4.006 is 0.00994, which lies within the printed rounding interval [0.0095, 0.0105). The F values implied by R-squared bounds of 0.0095 to 0.0105 span 3.827 to 4.234, which contains 4.006.

Three grim checks tested the printed means of Distress (K10 total, 10 items scored 1 to 5, so integer totals from 10 to 50). The checks used n = 71 with mean 17.01, n = 83 with mean 20.48, and n = 245 with mean 19.84. Each mean is arithmetically achievable as an integer sum divided by n, rounded to two decimals.

Derived values, which were computed in this audit and are not printed in the paper, are as follows. A one-way ANOVA was recomputed from the printed Table 1 and Table 3 means, standard deviations and group sizes, with the means and SDs perturbed over a three-level grid spanning plus and minus 0.005. The recomputed F ranges are: quantitative demands [2.894, 3.468] around a point value of 3.171, against a printed 3.189; job insecurity [4.537, 4.950] around 4.740, against 4.727; work-family conflict [4.943, 5.577] around 5.251, against 5.243; Distress [4.737, 4.810] around 4.773, against 4.771; Burnout [3.742, 4.253] around 3.992, against 4.016; Stress [4.971, 5.602] around 5.280, against 5.333; and Depressive symptoms [4.561, 5.156] around 4.853, against 4.765. Every printed F falls inside its computed range. The grid is three-level, so the range is an approximation of the full rounding box and not a proof of its extremes.

A significance-marker check was run on all 224 correlation cells of Table 2, using a two-sided t test on r with N = 401. Every cell marked with one asterisk falls at p ≤ 0.05 and every cell marked with two asterisks falls at p ≤ 0.01, with zero mismatches. No unmarked cell reached p ≤ 0.05. This check is derived and was not counted as a check in the proof.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that would produce a different result is a change in the printed inputs. For the one-way ANOVA results, a printed mean or SD would need to move outside its rounding interval for the recomputed F to leave the printed value's range. For the single-predictor regression F(1, 399) = 4.006, the bivariate correlation implied by the printed R-squared is r = 0.0997 (derived from R-squared = 0.00994). The printed Table 2 value for this relationship is r = 0.100, and the rounding interval for that printed value covers F values from 3.990 to 4.070, so the printed F is reproduced. No value of the inputs was needed to reproduce a printed figure that the audit could not otherwise reproduce.

## Falsification Checks & Alternative Explanations

The falsification check for each nhst and grim check is the methods quote listed in the proof bundle. For the ANOVA checks, the alternative explanation is a different denominator or df convention. The printed df2 of 396 is consistent with 399 grouped participants minus three groups, so no alternative df is needed to reproduce the printed F values. A Welch or Brown-Forsythe correction was not recomputed, and the paper does not state using one, so the reproduction here uses the standard one-way model the paper names.

For the single-predictor regressions, the alternative explanation is that the models were fitted within the stepwise procedure and the printed F reflects a model with other terms. The paper states that single-variable models were run separately for each variable, and the F(1, 399) values equal the bivariate F implied by R-squared. The reproduction therefore matches the stated separate-model procedure.

For the Distress means, the alternative explanation is a non-integer item score or a weighted mean. The Methods state a 1-to-5 Likert scale for K10 items, which yields integer totals, so the GRIM test applies at items_per_score = 1. No discrepancy was found.

## Limitations & Scope of Verdict

The verdict covers eight checks on printed statistics and derived recomputations from printed summary values. The raw data, the analysis syntax and the supplement were unavailable to this audit. Figures 1 to 8 were not read, so no value was taken from a figure image. The regression coefficients in Table 4 and the regression equations in the Results were not recomputed, because the required predictor-level correlation matrix is not printed in full. A correlation_matrix_forensics check was therefore not run. The citation integrity check returned an HTTP 429 response during precheck, so the reference list was not checked against external records. The REPRODUCED_CLEAN verdict reflects only the checks listed in the proof bundle. It does not address the design, sampling frame or measurement validity of the study, and it does not state any view on those matters.
