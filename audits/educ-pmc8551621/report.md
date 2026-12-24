# Audit Report: Optimism, Social Identity, Mental Health: Findings Form Tibetan College Students in China

- Work ID: `educ-pmc8551621`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2021.747515`
- PMCID: `PMC8551621`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8551621` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8551621&retmode=xml` (SHA-256: `ae4b0a4c84d96477625dce2acc1f4176a54892b95911dfdccb19425867686ed5`)

The article is a cross-sectional questionnaire study of 659 Tibetan college students in China. The Methods text states the sample size as 659. The article prints three tables and one figure. Table 1 gives means, standard deviations and a Pearson correlation matrix for 11 variables. Table 2 gives three multiple regressions with life satisfaction as the dependent variable and, in each model, one optimism dimension, positive emotions, depression and anxiety as predictors. Table 3 gives fit indices for three structural models. Figure 1 is a path diagram with standardized coefficients. No coefficient was read from the figure image. The article lists no supplementary files and no registered data deposit.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 2 regression estimates, their significance stars, and their R-squared values, checked against the Table 1 correlations and against the printed F, t and p values. Quotes below were extracted with `desk.py quote` from the cached JATS source.

- Table 2, model 1: "Optimistic tendency 0.200 63.506 0.091 5.742 ***"
- Table 2, model 2: "Pessimistic tendency 0.185 49.830 -0.103 -2.173 **"
- Table 2, model 3: "Self-efficacy optimism 0.233 77.242 0.078 5.492 ***"
- Table 2 footnote: "* p<0.05 ; ** p<0.01 ; *** p<0.001 ."
- Results text: "F (4, 654)=77.242, p <0.001"
- Methods text: "To test the influence of optimism on the mental health of Tibetan college students in China, the study conducted regression analysis by using every dimension of optimism as an independent variable"

## Deterministic Forensic Verification

Rows run: 15 `nhst` rows (12 Table 2 coefficient t-tests and 3 F-tests, each with df 654 or 4 and 654) and 3 `correlation_matrix_forensics` `ols_reconstruction` rows (one per model in Table 2). Sealed: 7 checks, all FINDING_CONFIRMED. Besides these rows, all Table 1 stars attached to correlations below 0.10 were recomputed at N = 659, and the SS / df = MS identity was run on the three models. Released: none. Overall verdict: FINDING_CONFIRMED.

Results of the `nhst` rows: 12 reproduced their printed level (`REPRODUCED_CLEAN`). Three did not reproduce their printed star level (`MINOR_NHST_DRIFT`): model 2 pessimistic tendency (sealed), model 1 anxiety and model 3 depression (not sealed, see the falsification section). The F-tests reproduce their printed p below 0.001 (`REPRODUCED_CLEAN`).

Results of the three `ols_reconstruction` rows: all three return `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`. The reconstruction uses the 4 predictors and the life satisfaction column of Table 1, with n = 659 and three-decimal rounding bounds. The printed betas and R-squared lie outside the feasible intervals in every model:

| Model | Printed betas | Derived standardized betas | Printed R2 | Derived R2 (feasible interval) |
|---|---|---|---|---|
| 1 Optimistic tendency | 0.091, 0.241, -0.341, -0.170 | 0.173, 0.366, -0.112, -0.033 | 0.200 | 0.233 (0.2326 to 0.2343) |
| 2 Pessimistic tendency | -0.103, -0.126, 0.147, 0.182 | 0.044, 0.429, -0.127, -0.077 | 0.185 | 0.210 (0.2095 to 0.2111) |
| 3 Self-efficacy optimism | 0.078, 0.326, -0.107, -0.137 | 0.159, 0.354, -0.102, -0.068 | 0.233 | 0.229 (0.2280 to 0.2296) |

The printed betas and R-squared are printed values. The derived betas and R-squared are computed from the printed Table 1 correlations. A raw-scale reading, which scales the standardized betas by the Table 1 standard deviations, also fails in all three models (model 1 raw-scale betas 0.354, 0.687, -0.225, -0.065).

The `nhst` p-value for the sealed check was derived from the printed t with df 654. The t-to-p step used the printed statistic and the rounding interval of the statistic (t between -2.1735 and -2.1725), which gives p between 0.0301 and 0.0302.

Sealed checks: `chk-t2-m2-pessimistic-star` (nhst, `MINOR_NHST_DRIFT`), `chk-t2-m1-optimistic-ols-vs-table1`, `chk-t2-m2-pessimistic-ols-vs-table1` and `chk-t2-m3-selfefficacy-ols-vs-table1` (`correlation_matrix_forensics`, `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`), `chk-t1-pess-emotional-star` and `chk-t1-pess-lifesat-star` (`nhst`, `DECISION_P_MISMATCH`) and `chk-t2-m2-ss-ms` (`claim_consistency`). In Table 1, r = -0.049 and r = -0.061 each carry *. At N = 659 the two-sided p values are 0.209 and 0.118, and the one-sided values are 0.105 and 0.059. Severity tier 2 (table arithmetic). Headline impact: unclear.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed star check, the printed footnote gives ** as p below 0.01. A two-sided test with df 654 reaches p below 0.01 only when |t| is at least 2.583. The printed |t| is 2.173. The two-sided p is 0.0301, and the one-sided p is 0.0151. Under either tailedness the printed ** is not reproduced. The alpha 0.05 decision is unchanged, because the printed * level (p below 0.05) is reproduced.

For the regression checks, the printed R-squared that would match the Table 1 matrix is 0.233 in model 1, 0.210 in model 2 and 0.229 in model 3. Each printed value differs from the matrix value by more than the three-decimal rounding bound. The matrix-based betas that would match the printed betas are not available from the matrix, so no printed value is shown to be the correct one.

## Falsification Checks & Alternative Explanations

Tailedness. The article does not state whether the tests are one- or two-sided. Two rows depend on this. Model 1 anxiety (t = -3.266, printed ***) has a two-sided p of 0.0011 and a one-sided p of 0.00057. Its *** level is reproduced only under a one-sided test. Model 3 depression (t = -2.408, printed **) has a two-sided p of 0.0163 and a one-sided p of 0.0082. Its ** level is reproduced only under a one-sided test. Because the article does not state the test, these two rows were not sealed. The model 2 pessimistic tendency row is not affected, since its one-sided p of 0.0151 still exceeds 0.01.

Standardized versus raw betas. The article labels the coefficients β without stating whether they are standardized. The raw-scale reading also fails in all three models, so this ambiguity does not explain the mismatch.

Model direction. The signs in Table 2 would also suit a model in which the optimism dimension is the outcome and life satisfaction is a predictor. That reversed model was fitted from Table 1. Its raw-scale betas are 0.088, 0.241, -0.011 and -0.184 with R-squared 0.197 for the optimistic tendency row (printed 0.091, 0.241, -0.341, -0.170 and 0.200), and R-squared is 0.140 and 0.227 for the other two rows (printed 0.185 and 0.233). Some cells come close, but no model reproduces, so this reading does not clear the checks.

Pairwise deletion. Table 1 prints no sample size for each correlation. If pairwise deletion were used, the correlations would come from different subsets than the regression. The article contains no missing-data statement. This alternative cannot be rerun from the printed text, so the sealed rows carry the caveat in `pairwise_missingness_checked`.

Rounding. Table 1 is printed to three decimals and the check used a half-unit bound of 0.0005. The feasible intervals at the widened bounds still exclude the printed Table 2 values.

Sample identity. The Methods text gives 659 students. The Table 2 F-tests have df2 = 654, which is consistent with N = 659 and four predictors. This supports the assumption that Tables 1 and 2 describe the same sample, though the article does not state it directly.

Table 2 sums of squares. Model 1 and model 3 satisfy SS divided by df1 (4) equal to the printed MS: 68.113 / 4 = 17.028, and 65.428 / 4 = 16.357. Model 2 does not: 43.516 / 4 = 10.879, while the printed MS is 12.379. This is sealed as `chk-t2-m2-ss-ms`. The printed MS would follow from an SS of 49.516 with the same df. That reading is a possibility derived from the arithmetic, not a finding about the source.

R-squared against F. Using the printed SS and F of model 1, the implied R-squared is 0.280 (68.113 / (68.113 + 0.268 × 654)), against a printed 0.200. Using only the printed F and df, the implied R-squared is 0.234 for model 2 (printed 0.185) and 0.321 for model 3 (printed 0.233). No kernel mode tests R-squared against F without the full correlation matrix, so these rows were not sealed. The matrix-based rows already sealed show the same R-squared mismatch.

Table 1 significance stars. Two starred correlations fail under either tailedness and are sealed (r = -0.049 and r = -0.061). A smaller sample for a pair would only raise p, so the missing per-pair counts do not matter. Three more depend on tailedness and were not sealed: r = -0.092 carries ** (two-sided p = 0.018, one-sided 0.009), r = -0.072 carries * (0.065 and 0.032), and r = -0.064 carries * (0.101 and 0.050, on the threshold once r is unrounded).

Table 1 duplicate row. Variables 6 and 7 print identical means (5.946) and standard deviations (1.364). Whether this is a transcription duplication cannot be determined from the printed text, so the row was not sealed.

Scrutiny. The precheck found no retraction, expression of concern, or public scrutiny record. No `prior_scrutiny` object was added.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the JATS text: Table 1, Table 2, the printed footnote, and the Methods and Results sentences quoted above. Raw data, analysis code, the path coefficients in Figure 1, and the fit indices in Table 3 were not available or not checked. Table 3 values are printed only; no kernel mode recomputes CFI, TLI, RMSEA or the chi-square ratio.

Seven checks are sealed. The three matrix-based rows depend on the Table 1 correlations being the inputs to the Table 2 regressions. That link is supported by the sample size and degrees of freedom but is not stated in the article. The verdict does not identify which printed value is correct, and it does not determine why the printed values differ from the matrix. The headline impact is recorded as unclear for that reason. The Table 2 regression estimates bear on the optimism claims, but the cause of the mismatch is not determined from the printed text.

Rows not sealed are listed above with their reasons: tailedness-dependent star rows in Tables 1 and 2, the R-squared against F identity, and the duplicated Table 1 means and standard deviations.
