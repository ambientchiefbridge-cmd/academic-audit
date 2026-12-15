# Audit Report: Relationship between employment values and college students' choice intention of slow employment: A moderated mediation model

- Work ID: `educ-pmc9404505`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.940556`
- PMCID: `PMC9404505`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9404505` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9404505&retmode=xml` (SHA-256: `68da07ee7327d83064c9f6a244ef69582a7f48af58ef9536a831ffe682abdfd0`)

The paper is a cross-sectional questionnaire study of 638 college students in Beijing (747 distributed, 85.41 percent valid, as printed and reproduced from the counts). It reports a descriptive and correlation table (Table 2, N = 638), a mediation regression table (Table 3), a moderation table (Table 4), a simple-slope moderated-mediation table (Table 5), and a confirmatory factor table (Table 1). The audit used the JATS full text in the canonical source above. No supplement was available in the cache and no patient-level or item-level data were deposited.

## Audited Claims & Verbatim Quotes

The audited claims are the printed R-squared values and standardized coefficients in the Table 3 mediation models, and the printed RMSEA values in Table 1. Each Table 3 block was rebuilt from the Table 2 correlation matrix. The verbatim cells used as anchors are the Table 2 cost-avoidance rows and the Table 3 cost-avoidance block, quoted with the `desk.py quote` tool.

Table 3, cost-avoidance block (verbatim cell text): "Employment cost avoidance orientation 0.46 13.64 *** 0.13 3.25 *** 0.42 13.17 *** Employment anxiety 0.27 8.33 *** R 2 0.31 0.04 0.38".

Table 2, cost-avoidance row (verbatim cell text): "7. Employment cost avoidance orientation 2.69 ± 1.03 -0.074 * -0.007 -0.256 *** 0.146 *** 0.001 0.220 ***".

The paper states the model specification in the Results: "First, Model 4, provided in the process macro program, was used to control gender, grade, school type, and major category to test the direct and mediation effects." The regression sample size is not printed in Table 3.

## Deterministic Forensic Verification

Rows run: 15 kernel checks, all sealed. Nine were correlation-matrix OLS reconstructions (`correlation_matrix_forensics`, `ols_reconstruction`) covering three Table 3 blocks (long-term, short-term, cost-avoidance) with three models each (choice intention without mediator, employment anxiety, choice intention with mediator). Six were confirmatory factor RMSEA recomputations (`clinical_psych_algebra`, `sem_cfa_fit_consistency`) from the printed chi-square, df and N = 638.

Results of the nine OLS reconstructions. All printed coefficients and R-squared values use two decimals; the correlation matrix is printed to three decimals, and the kernel uses half a unit of the third decimal (0.0005) as the rounding box with a 0.0051 tolerance for the two-decimal outputs.

- Long-term block (verdict REPRODUCED_CLEAN for all three models). Choice intention model: printed R-squared 0.20, feasible interval 0.2004 to 0.2027. Employment anxiety model: printed R-squared 0.03, feasible interval 0.0332 to 0.0340. Choice intention with mediator: printed R-squared 0.28, feasible interval 0.2827 to 0.2857.
- Short-term block (verdict REPRODUCED_CLEAN for all three models). Printed R-squared 0.16, 0.02 and 0.26; feasible intervals 0.1589 to 0.1608, 0.0238 to 0.0244, and 0.2550 to 0.2577.
- Cost-avoidance block (verdict CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY for all three models). Choice intention model: printed R-squared 0.31 against a feasible interval of 0.2687 to 0.2707, and printed cost coefficient 0.46 against a feasible interval of 0.4123 to 0.4142. Employment anxiety model: printed R-squared 0.04 against 0.0567 to 0.0575, and printed cost coefficient 0.13 against 0.1908 to 0.1926. Choice intention with mediator: printed R-squared 0.38 against 0.3294 to 0.3321, and printed cost coefficient 0.42 against 0.3632 to 0.3657.

The six CFA RMSEA rows all reproduce. Recomputed values (derived, N = 638): six-factor 0.04426 (printed 0.044), five-factor 0.05515 (0.055), four-factor 0.05796 (0.058), three-factor 0.06230 (0.062), two-factor 0.08174 (0.082), single-factor 0.09284 (0.093). The chi-square over df ratios also match the printed values at three decimals.

Checks run by hand and not sealed as checks. All 45 printed correlations in Table 2 were tested for two-sided significance at N = 638; every star marking agrees with the recomputed p value. The printed F statistics in Table 3 agree with the printed R-squared values for each block using the stated predictor counts. The sex, grade and major means and standard deviations reproduce from the printed counts (sex 1.53 and 0.50; grade 2.43 and 0.93; major 2.26 and 0.93). The 85.41 percent response rate reproduces (638 of 747).

Sibling-variable coverage. The same reconstruction was run on every predictor block in the table, including the cost block. The cost block is the only block that fails, and all three of its models fail. The long-term and short-term blocks, which share the same matrix and controls, reproduce. Failures are listed here and not omitted.

Rows near a rounding boundary. Long-term employment-anxiety model, sex coefficient: printed -0.04 against a feasible interval of -0.0454 to -0.0439, which straddles -0.045. Short-term choice-intention model, major coefficient: printed 0.13 against 0.1335 to 0.1356, which straddles 0.135. Short-term choice-intention-with-mediator model, anxiety coefficient: printed 0.31 against 0.3135 to 0.3154, which straddles 0.315. Each of these passes the kernel tolerance and none is treated as a finding.

Discrepancies seen and not counted. (1) The Results text reports the long-term by social-support interval as beta = 0.13 (P < 0.1), while Table 4 prints 0.06 with t = 1.77 *. A single printed cell that the text contradicts is not counted. (2) In the short-term block, the sex row of the first model prints t = 2.70 with beta -0.10; the other t values in that block are negative. This is a sign-formatting discrepancy and is not counted. (3) The school-type standard deviation in Table 2 prints 1.23; the recomputed value from the printed counts is 1.2249 when the codes are inferred from the printed mean 2.92, which misses the printed value by less than 0.2 point and is not counted. (4) The paper reports an indirect share of 8.70 percent for the cost-avoidance path. That figure equals 0.04 divided by 0.46 using the rounded bootstrap estimate. From the printed coefficients (0.13 times 0.27, divided by 0.46) the share is 7.6 percent. This is a dependent quantity of the cost-avoidance block and is reported here, not counted separately.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconstruction path: the Table 2 correlation matrix produces, under rounding, a feasible set of standardized coefficients and R-squared values for each Table 3 block, and the printed Table 3 values are compared with that set. For the long-term and short-term blocks the printed values lie inside the feasible sets. For the cost-avoidance blocks they do not.

The counterfactual value is the one that would reproduce the printed cost-avoidance R-squared of 0.31 for the choice-intention model. Under the printed Table 2 correlations, the feasible R-squared is 0.2687 to 0.2707 (derived from the 45 rounded correlations). Reproducing 0.31 would require at least one correlation with the cost variable or the outcome to differ from its printed value by more than the rounding unit. No single-cell change was tested, because the paper does not print the regression inputs and the auditor has no raw data.

The mediation figures are dependent on the cost block. The printed coefficients for that block give a cost-to-anxiety path of 0.13 and an anxiety-to-choice path of 0.27, a product of about 0.035, which the paper reports as 0.04. The reconstructed cost-to-anxiety path from Table 2 is 0.1917, so the mediation figures inherit the cost-block discrepancy.

Sensitivity. The rounding box for the three-decimal correlations is small relative to the gap. The largest R-squared reached anywhere in the box is 0.2707 for the choice-intention model, against a printed 0.31 whose own rounding range starts at 0.305.

## Falsification Checks & Alternative Explanations

Pairwise missingness. Table 2 reports N = 638 for all variables. Table 3 prints no N. If the cost-block regressions used a subset with non-missing cost values, the Table 2 correlations involving cost would still be computed on the full sample, and the cost blocks would not reproduce while the long-term and short-term blocks would. That pattern would fit what was observed, but the printed Table 3 values bound the regression sample. With five predictors, the printed F of 58.04 and R-squared of 0.31 (rounding range 0.305 to 0.315) imply residual degrees of freedom of 631.0 to 661.3, so the cost-avoidance choice-intention model used at least 637 of the 638 valid cases (derived). The with-mediator model's F of 65.15 and R-squared of 0.38 imply at least 632 cases. Dropping at most one or a few cases on bounded 7-point scales cannot move the cost correlation with the outcome from the printed 0.472 to the roughly 0.52 that an R-squared of 0.31 requires, nor the cost correlation with anxiety from 0.211 to the roughly 0.15 that the printed anxiety-model coefficient requires. Table 3 is also internally consistent: R-squared 0.2697 from the Table 2 matrix would give F of about 46.7, not the printed 58.04. A different analysis sample is therefore excluded on the printed values, and the two printed tables cannot both describe the same sample and variables.

Rounding and precision. The correlations are printed to three decimals and the Table 3 outputs to two. The feasible intervals were computed with the stated rounding box and tolerance, and the printed cost-block values fall outside them by more than the tolerance. Rounding does not account for the gap.

Variable definitions. A different definition of the cost-avoidance variable in Table 3 than in Table 2 would explain the difference. The Methods describe one 7-point mean score for each orientation with Cronbach alpha 0.821 for the orientation scales, so the printed Table 2 and Table 3 should use the same score. The paper does not describe a separate scoring for the regressions.

Quotation. The verbatim table cells used as locators were produced by the desk quote tool from the cached JATS full text and were checked against the printed tables. The Table 3 cost-block cells read as printed.

Alternative explanations ruled in or out. The school-type coding was inferred from the printed mean of 2.92. Under that coding the sign of the school correlations in Table 2 agrees with the sign of the school coefficients in Table 3, and the long-term and short-term blocks reproduce under the same coding, so a coding mismatch does not account for the cost-block gap. The cost-row values in the auditor's matrix were checked against the quote-tool output, and the long-term and short-term rows, entered the same way, reproduce.

## Limitations & Scope of Verdict

The audit covers the printed tables and text only. No raw questionnaire data, no item-level data, no regression output files and no supplement were available. The data availability statement says the authors will make the raw data available without undue reservation; no request was made in this audit. The sample size of the Table 3 regressions is not printed, so the reconstruction assumes the Table 2 sample (N = 638) for every block.

The reconstruction intervals come from the kernel's sampled rounding box (corner sign flips, bounded local optimization and a fixed random sample), not from an exhaustive enumeration. The cost-block gap is large relative to the sampled box, so the conclusion does not depend on the sampling resolution, but the interval endpoints are approximate.

The verdict is FINDING_CONFIRMED and is provisional. It states that the printed cost-avoidance R-squared and coefficients cannot be reproduced from the printed correlation matrix under rounding, given N = 638 and the stated control set. It does not establish which table holds the correct values or whether a different variable entered the regressions, and it makes no statement about intent. A different analysis sample is excluded by the F-implied sample bound given under Falsification Checks. The long-term and short-term blocks, the RMSEA values and the printed F statistics reproduce, so the discrepancy is localized to the cost-avoidance blocks within the printed material. The figures were not used as a source of values.
