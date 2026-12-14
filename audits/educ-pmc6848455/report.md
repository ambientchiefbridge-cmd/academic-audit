# Audit Report: The Impact of School Climate on Well-Being Experience and School Engagement: A Study With High-School Students

- Work ID: `educ-pmc6848455`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.02482`
- PMCID: `PMC6848455`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6848455` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6848455&retmode=xml` (SHA-256: `3bb8e192c0190b7c14fd2b6f33133d0485e995550e7280bb647a95235a134718`)

The target is a 2019 study of 10th-grade students at three high schools in northern Italy. It relates literacy measures, personality traits, a school-climate scale, a well-being scale and three engagement scales (affective, behavioral, cognitive). The paper reports descriptive statistics in Tables 1 and 2, three backward-selected multiple regressions in Tables 3 to 5, and two path models in Table 6. The canonical source is the PMC JATS full text listed above. Every value in this audit was read from the printed tables or the Results text. No figure image was read and no value was taken from a figure.

The sample is described as 159 students. The Results apply an inclusion rule and then state a smaller analysed group: "The participants showing a SPM score above the 25th percentile was 153 ( M = 15.6 years, SD = 6.5 months, Male = 67, 44%)." The regression tables are reported with residual degrees of freedom that correspond to 143 cases, as explained in the falsification section below.

## Audited Claims & Verbatim Quotes

The Affective engagement model is reported as "explanation of about 50% of the variance of the Affective engagement score ( R = 0.71; R 2 = 0.51; F 8 , 134 = 17.44, p < 0.001)". The Behavioral engagement model is reported as "explanation of about 50% of the variance in Behavioral engagement score ( R = 0.72; R 2 = 0.52; F 6 , 136 = 24.85, p < 0.001)". Both sentences are the source locators for checks chk-1 and chk-2.

The method is described as "three multiple linear regression analyses (with backward method) were carried out on each of engagement dimensions". Table 3 reports the coefficient row "BFI conscientiousness 0.223 3.034 0.003", which is the source locator for chk-3. Table 4 reports "CIT relationships -0.249 -3.189 0.002" (chk-4) and "School climate 0.222 2.738 0.007" (chk-5). Table 6 reports the second model as "2 81.06 33 2.45 0.904 0.869 0.099 [0.072-0.126] 0.066", which is cited in the discrepancy list below and is not a check.

## Deterministic Forensic Verification

Five nhst checks were run with the kernel. The two F tests use the printed numerator and denominator degrees of freedom. The three t tests use residual degrees of freedom of 136 or 134, derived from the printed F denominators (F 8,134 and F 6,136), because the t tables do not print df. Both ways of deriving df are shown in the falsification section.

For chk-1, the printed F of 17.44 with df 8 and 134 gives a recomputed p of 1.31 x 10^-17, which is below the printed bound of 0.001. The F range consistent with the printed two-decimal value is 17.435 to 17.445. For chk-2, the printed F of 24.85 with df 6 and 136 gives p of 9.38 x 10^-20, also below 0.001. For chk-3, t = 3.034 with df 134 gives a recomputed two-tailed p of 0.00290 (rounding bound of t: 3.0335 to 3.0345, p range 0.00289 to 0.00290), which prints as 0.003. For chk-4, t = 3.189 with df 136 gives p of 0.00177 (t bounds 3.1885 to 3.1895, p range 0.00177 to 0.00178), which prints as 0.002. For chk-5, t = 2.738 with df 136 gives p of 0.00701 (t bounds 2.7375 to 2.7385, p range 0.00700 to 0.00702), which prints as 0.007.

All five values are derived by the kernel from the printed statistic and degrees of freedom. The reported p-values, t values and F values are printed. The degrees of freedom for the t tests are derived, and the recomputed p-values are derived. The R-squared values are printed, and the F values were also checked against them. An R-squared of 0.51 with 8 predictors and df 134 gives F of 17.43, which is within the printed F rounding range. An R-squared of 0.52 with 6 predictors and df 136 gives F of 24.56, and the printed F of 24.85 requires R-squared between 0.5229 and 0.5230, which rounds to the printed 0.52. Both models are therefore internally consistent at printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the link between the printed model fit and the printed coefficient tests. The F tests fix the residual df at 134 and 136. Those residual df correspond to 143 cases with the stated number of predictors. If the analysed sample were the 153 students stated in the Results, the residual df would be 144 for the eight-predictor model and 146 for the six-predictor model. With R-squared held at the printed 0.51, the F for the affective model would be 18.74 with df 8 and 144, not the printed 17.44. The printed F therefore reproduces only under the 143-case reading. The t p-values are insensitive to this change: with df 144 the chk-3 t of 3.034 gives p of 0.00286 instead of 0.00290, and both round to 0.003.

The sensitivity bounds for the printed p-values are the rounding bounds listed above. A p-value would be flagged only if the recomputed value differed from the printed value by more than the half-unit at the printed precision, and no recomputed p-value in these five checks falls outside its printed rounding interval. The smallest margin is chk-4, where the recomputed p of 0.00177 sits 0.00023 from the printed 0.002 against a half-unit of 0.0005.

## Falsification Checks & Alternative Explanations

Each nhst check cites the methods sentence on the backward regression procedure as its methods quote, which is the only falsification field required for a REPRODUCED_CLEAN verdict. The principal alternative explanation for the N discrepancy is that a set of 10 cases was dropped from the regression models, by listwise deletion or by a missing-data rule. The paper does not state a missing-data rule or a deletion count, so this explanation is not confirmed. A second alternative is that the 153 figure is the analysed sample and the df were reported from a different calculation. Neither explanation changes the five reproduced values, so neither is counted as a finding.

Several discrepancies were seen and were not counted. First, the chi-square-to-df ratio for Model 2 in Table 6 is printed as 2.45. The printed chi-square of 81.06 over df 33 gives 2.4564, with a rounding range of 2.4562 to 2.4565. The printed value equals the truncation of 2.4564 to two decimals, which is a printed-truncation pattern and is excluded. Second, the RMSEA values in Table 6 do not reproduce from the printed chi-square and df for any single sample size stated in the paper. With N minus 1 set to 152 the Model 1 RMSEA is 0.1165 (printed 0.117), and with N minus 1 set to 142 it is 0.1205. The path-model sample size is not printed, so this is not counted. Third, the constant term in Table 3 prints p as 0.016, while t of -2.428 with df 134 gives p between 0.01649 and 0.01653. This does not change the significance decision and is excluded. Fourth, the z-score means and SDs in Table 1 cannot be recomputed, because the norming sample for the z-scores is not described. Fifth, CFI, TLI and SRMR in Table 6 need a baseline model that is not reported, so they were not recomputed.

## Limitations & Scope of Verdict

The verdict covers five nhst checks: two model F tests and three coefficient t tests in Tables 3 and 4. It does not cover the path models in Table 6 beyond the discrepancies listed above, the Table 5 model and coefficients (printed as F 3,139, which also corresponds to 143 cases, and not checked), the Table 1 z-scores, or the correlation matrix in Supplementary Table S1, which was not analysed. The raw data are not available, so the sample handling could not be checked directly. The verdict REPRODUCED_CLEAN means that the five checked statistics are internally consistent with their printed p-values and degrees of freedom at printed precision. It does not assess study design, measurement validity or the causal reading of the regression coefficients. The 143-versus-153 case count is reported as an open reporting question for the authors.
