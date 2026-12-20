# Audit Report: Distributed Leadership and Teachers' Social and Emotional Learning Practices in Chinese Schools: A Relational Coordination Perspective Using TALIS 2024 Data

- Work ID: `psyc-pmc13113422`
- Track: `psych-behavior`
- DOI: `10.3390/bs16040523`
- PMCID: `PMC13113422`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML for PMC13113422, cached as `pmc_pmc13113422` (`jats_xml`). The analytic sample is 1299 teachers from the China sample of the Teaching and Learning International Survey (TALIS) 2024. The paper states that the original dataset included 4078 teachers and that 1299 valid cases remained after listwise deletion, a retention rate of 31.9%. Recomputing 1299 / 4078 gives 31.85%, which rounds to the printed 31.9%.

The paper reports a four-factor confirmatory factor analysis (CFA) with four constructs (distributed leadership, teacher collaboration, teacher empathy, SEL teaching practices), nested-model comparisons (Table 2), discriminant validity (Table 3), invariance across gender (Table 4), correlations (Table 5), OLS-type regressions with controls for gender, age, employment status and target class size (Table 6), and a sequential mediation model fitted with PROCESS Model 6 and a 5000-sample bootstrap (Table 7). The Table 1 demographics were audited as count reconciliations.

This bundle audits the printed tables and the text values that restate them. No supplement was identified (precheck reported zero supplements), and no raw TALIS data were used.

## Audited Claims & Verbatim Quotes

Sample and denominators (Table 1 and text): "female teachers constituted the majority, with 948 teachers (73.0%), whereas 351 teachers were male (27.0%)". The Table 1 count blocks were checked as partitions of N = 1299.

Model fit (Table 2 and text): the four-factor model is reported with "RMSEA = 0.053, and SRMR = 0.030" and "CFI = 0.974, TLI = 0.970". The one-factor model is reported at RMSEA 0.210.

Regression controls and design (Methods and Table 6): "Gender, age, employment status, and target class size were included as control variables. The regression results are presented in Table 6." The sample statement is "the final analytic sample consisted of 1299 valid cases, representing a retention rate of 31.9%".

Primary effect (Results text): the total effect is reported as "B = 0.411, SE = 0.024, 95% CI [0.364, 0.458]", matching the Table 6 row for distributed leadership in the SEL model 1.

## Deterministic Forensic Verification

Row accounting: 10 kernel checks were sealed as substantive, all with a REPRODUCED_CLEAN claim. These are two RMSEA recomputations (Table 2 baseline and one-factor), four regression rows (Table 6: distributed leadership in the SEL model 1, distributed leadership in the teacher collaboration model, teacher empathy in SEL model 2, teacher collaboration in the teacher empathy model), and four Table 1 partition checks (gender, age, employment, target class size). Each row's methods quote is verified by `desk.py quote`.

Hand recomputation not sealed: the remaining rows were recomputed and are listed here. Table 2 chi2/df values (4.684, 17.948, 32.599, 58.392) and delta chi2 values (2481.065, 5271.355, 10178.788) reproduce exactly. Table 2 degrees of freedom (183, 186, 188, 189) match the constraint counts for the four nested models. Table 3 squared correlations (0.116, 0.136, 0.183, 0.112, 0.116, 0.582) reproduce from the Table 5 correlations to three decimals. All AVE values (0.831, 0.529, 0.791, 0.795) exceed the squared correlations involving that construct. Table 4 RMSEA values (0.041, 0.040, 0.041) and delta CFI values (0.000 and 0.003) reproduce, and the Table 4 delta chi2 values are 30.760 (17 df) and 90.220 (21 df). Table 1 printed percentages reproduce at one decimal for all 13 printed cells.

Regression rows not sealed: Table 6 t values were checked for all 19 remaining coefficients (the four sealed rows are excluded). Each printed t falls inside the range implied by rounding bounds on the printed B and SE. Standardised betas were recomputed as B times SD(x)/SD(y), using the Table 5 standard deviations. Gender SD was taken as sqrt(p(1-p)) from the Table 1 counts, which is 0.444. The distributed leadership betas (0.424, 0.332, 0.289, 0.158) and the teacher empathy beta (0.674) reproduce. The F values reproduce within the rounding range of the printed R-squared, using the stated predictor counts (k = 5, 5, 6, 7) and N = 1299; for example, the SEL model 1 F of 71.772 is reached with an R-squared of 0.2173. The printed adjusted R-squared for the teacher collaboration model (0.139) matches the value implied by the printed F (0.1426), not the value implied by the printed R-squared (0.143, which gives 0.140).

Derived values: RMSEA values are recomputed with N = 1299 in the formula sqrt((chi2 - df)/(df x (N - 1))). Indirect-path products are computed from printed coefficients: DL to TC to SEL = 0.625 x 0.031 = 0.0194; DL to TE to SEL = 0.295 x 0.639 = 0.1885; DL to TC to TE to SEL = 0.625 x 0.125 x 0.639 = 0.0499. Their sum is 0.2578 and the total is 0.153 + 0.258 = 0.411. The percentages reproduce as 37.2, 62.8, 4.9, 45.7 and 12.2 (the printed values are 37.23, 62.77, 4.87, 45.74 and 12.16). No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed total effect of distributed leadership on SEL practices is 0.411. Adding the printed direct effect (0.153) and the printed total indirect effect (0.258) gives 0.411. The indirect total is split across three paths. The path through teacher empathy alone carries 0.188 (printed), which is 45.74% of the total. The three-path sum of products is 0.2578 and reproduces the printed 0.258.

Sensitivity: the printed Table 7 values are all printed to three decimals, so their rounding bounds are at most plus or minus 0.0005 in the path coefficients. For the path DL to TC to SEL, the product of the printed coefficients is 0.0194, which rounds to 0.019. The printed value 0.020 requires that the unrounded coefficients sit near the top of their rounding ranges (the product reaches 0.0195 only when the coefficient d is about 0.0312 or more). This is consistent with rounding but close to the boundary, so it is listed in Section 5 and not counted. For the path DL to TC to TE to SEL, the printed 0.050 matches the product 0.0499. The printed percentage 12.16% for that path, against 12.17% from 0.050 / 0.411, is also within rounding, because the printed path value can lie between 0.0495 and 0.0505.

The mediation claims are not sealed as kernel checks. The indirect effects are bootstrap estimates, and the printed bias-corrected intervals cannot be reproduced without the bootstrap draws. The arithmetic above checks only the coherence of the printed point estimates.

## Falsification Checks & Alternative Explanations

Near-threshold rows, listed for transparency: (1) Table 6 teacher empathy to SEL (model 2) has printed t 34.503 against B/SE 33.632; the printed value sits near the upper rounding bound of 34.57. (2) Table 6 teacher empathy model, gender beta printed -0.133 against a recomputed -0.1324; this is inside the rounding range but near its edge. (3) Table 6 SEL model 2, teacher collaboration beta printed 0.061 against a recomputed 0.0602; this is inside the rounding range. (4) Table 7 path DL to TC to SEL, printed 0.020 against a product of 0.0194, as explained in Section 4.

Discrepancies seen but not counted: none of the rows above fails a rounding bound. The adjusted R-squared of 0.139 for the teacher collaboration model is a rounding difference only when computed from the printed R-squared of 0.143; it reconciles with the printed F. The Table 6 bias-corrected bootstrap intervals for coefficients such as SEL model 2 age (printed 0.004 to 0.041) differ slightly from Wald limits (0.0054 to 0.0406). Bootstrap intervals are not expected to equal Wald limits, so this is not a finding. The Table 1 class-size percentages sum to 99.9 because of rounding. The Table 7 percentage 12.16 versus 12.17 is within rounding.

Benign alternatives: the paper states that PROCESS "cannot incorporate sampling weights", so the regression standard errors are the unweighted OLS values, as the checks assumed. A design-based or clustered variance estimator would change the standard errors and therefore the t values. The checks recompute the printed statistics under the model the paper describes, not under a clustered or weighted alternative. The RMSEA recomputation uses N = 1299. The Table 4 RMSEA values also reproduce with N = 1299 (0.04061, 0.04005 and 0.04065 before rounding), so the single-N assumption is not contradicted.

The Harman single-factor result (46.809% of variance) is quoted in the text. It was not recomputed because the item-level data are not printed. CFI values in Table 2 (0.974, 0.879, 0.773, 0.585) are mutually consistent with one null-model value of chi2 minus df between about 26,112 and 26,156, derived from each model's chi2 minus df and its CFI. The null model is not printed, so CFI was not sealed.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of printed values in the tables and text of this paper. It does not test whether the model specification, the measurement model, or the causal interpretation is appropriate. The TALIS raw data were not used, so means, standard deviations and bootstrap draws were taken from the printed tables. Quantities that require unprinted values, including the TLI and CFI null model, the Table 4 chi2 differences beyond those printed, and the bootstrap indirect-effect intervals, were not verified. Table 5 means and standard deviations were used only as printed inputs to the beta checks. The count of substantive checks sealed is 10; the remaining rows are listed above and are not counted toward the verdict. No figure image values were used.
