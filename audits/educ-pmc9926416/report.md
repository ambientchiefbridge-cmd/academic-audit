# Audit Report: The influence of educational and emotional support on e-learning acceptance: An integration of social support theory and TAM

- Work ID: `educ-pmc9926416`
- Track: `education-policy`
- DOI: `10.1007/s10639-023-11648-1`
- PMCID: `PMC9926416`
- Journal: Education and Information Technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc9926416` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9926416&retmode=xml` (SHA-256: `920c4cf03e7ced9271a70b57799a2bb8d1c9855f0913d4453d7b6b5919606f54`)

The target is a cross-sectional survey of Chinese university students taken during the first wave of the COVID-19 pandemic (June to August 2020). The paper reports 613 recruited respondents and 512 complete, valid responses. It tests eight structural hypotheses in an SEM with six latent constructs and 20 indicators, estimated in AMOS 26. The paper has six table elements (five printed tables plus an item appendix) and two figure images. The figure images were not downloaded or read in this audit. The precheck found no supplement files, no registration numbers, and no linked code repositories. The source is the cached JATS XML retrieved on 2026-12-13.

Each number in this report is printed, derived, or read off a figure image. No value was read off a figure. Printed values are copied from the paper's tables or text. Derived values were computed in this audit from printed values with numpy and Python arithmetic.

## Audited Claims & Verbatim Quotes

The audit covered the following claims. The sample sentence reads: "a total of 613 respondents were recruited and the survey yielded a total of 512 complete, valid responses (response rate 84%)". Table 2 is captioned "Bold figures are the square root of AVEs." The fit table prints "RMSEA 0.079 ≤ 0.08" and "χ2/df 4.202 ≤ 5". The Results state that "the proposed TAM model explained 71.9% and 77.9% of the variance of the attitude and the continuance intention respectively". Table 5 prints the indirect effect "PEmS -> CI 0.184", and the text gives "0.217 and 0.183" for PEmS on attitude and continuance intention.

## Deterministic Forensic Verification

Three sealed checks were run, and all three returned REPRODUCED_CLEAN. Check chk-1 tests whether the six-construct matrix in Table 2 is positive semi-definite. The matrix has diagonal 1 and the 15 printed off-diagonal correlations. The minimum eigenvalue is 0.0939 (derived). Check chk-2 tests the response rate. 512 out of 613 is 83.52% (derived), which rounds to the printed 84%. Check chk-3 tests RMSEA. The printed ratio χ2/df = 4.202 and N = 512 give RMSEA = 0.0792 (derived, using N - 1 in the denominator). The printed value is 0.079. The model degrees of freedom are not printed. The value 161 used in the params is derived from the stated model (20 indicators, 6 factors, 8 structural paths, the PEdS and PEmS covariance, no correlated residuals). Because RMSEA depends only on the printed ratio and N, the verdict does not depend on the df assumption.

Further recomputations were run outside the sealed check set, because no check type covers them. Composite reliability and average variance extracted were recomputed for all six constructs from the Table 1 loadings. AVE values are 0.8425, 0.7892, 0.8392, 0.7397, 0.6629, and 0.7262 (derived), matching printed 0.843, 0.789, 0.839, 0.740, 0.663, and 0.726. CR values are 0.9413, 0.9181, 0.9399, 0.8949, 0.8858, and 0.9133 (derived), matching printed 0.941, 0.918, 0.940, 0.895, 0.886, and 0.913. The square roots of AVE, 0.918, 0.888, 0.916, 0.860, 0.814, and 0.852 (derived), match the Table 2 diagonal. The Table 5 indirect effects were recomputed from the Table 4 path coefficients: PEdS to ATT 0.3634, PEmS to ATT 0.2169, PEdS to CI 0.3082, PEmS to CI 0.1839, PEdS to PU 0.1580, and PEmS to PU 0.1114 (all derived). These match the printed 0.363, 0.217, 0.308, 0.184, 0.158, and 0.111. The totals also match, with PEmS to PU 0.2064 and PEdS to PU 0.378 (derived). Cronbach's alpha cannot be recomputed from printed values.

Discrepancies that were seen but not counted are listed here. First, the R2 sentence assigns 71.9% to attitude and 77.9% to continuance intention. Under H1, continuance intention has a single predictor, so its R2 equals the squared standardized coefficient, 0.848 squared = 0.7191 (derived). That is the printed 71.9%. Attitude is predicted by PU (0.656) and PEOU (0.312). Using the Table 2 correlations of 0.840 and 0.723, the implied R2 is 0.7766 (derived; bounds 0.7754 to 0.7779). The printed 77.9% is 0.11 point above that upper bound. The two printed values match the two model-implied values with the labels swapped. This is a judgment call, because the rules' category for single-cell typos does not cover text labels. Second, Table 2 prints 0.859 for the PEdS and PEmS correlation. That value exceeds both square roots of AVE (0.814 and 0.852, derived), so the text's statement that discriminant validity criteria are met is not supported by this cell. Under the single-cell rule it is listed here and not counted. It does not affect the PSD result, since the matrix remains positive semi-definite. Third, the text gives 0.183 for PEmS to CI, while Table 5 prints 0.184 and the derived value is 0.1839. The difference is below 0.2 point and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how printed Table 1, Table 2, Table 4, and Table 5 values enter the recomputations, and which outputs were sealed. The sensitivity of the RMSEA check is small. The printed 4.202 has a rounding interval of 4.2015 to 4.2025 (derived). Over that interval, RMSEA stays at 0.0792 (derived), and the printed 0.079 remains consistent with it. Any df value gives the same RMSEA, because the ratio and N determine it. The PSD check was run on the printed three-decimal values. Changing the 0.859 cell to 0.659 would also leave the matrix positive semi-definite (minimum eigenvalue 0.0943, derived), so the PSD result does not depend on that cell. The R2 discrepancy depends on the label reading only. Under the swapped reading, the printed 71.9% matches the continuance-intention value exactly, and the printed 77.9% is 0.11 point above the derived attitude upper bound of 77.79%.

## Falsification Checks & Alternative Explanations

The PSD and response-rate checks each have a clear alternative reading. For the response rate, the printed 84% could be an item-level or a different denominator. The 512 and 613 counts are the only ones printed, and the printed percentage matches them at integer precision, so no alternative denominator is needed. For RMSEA, the df is not printed, and a different model specification would change df but not the RMSEA result. Using N instead of N - 1 in the denominator gives 0.07908 (derived), and using N - 1 gives 0.07916 (derived). Both round to the printed 0.079.

The R2 label concern has two readings. In the first, the labels are swapped in the sentence. In the second, the continuance-intention equation contains predictors beyond ATT. Hypotheses H1 to H8 and Table 4 list only ATT as a predictor of CI, so the second reading is not supported by the printed model. The 0.859 cell has two readings. One is a typo, and the other is a correct value in which discriminant validity fails. The text supports the typo reading, but this audit cannot confirm it.

Other printed statistics could not be checked. Table 3 prints no chi-square value, so only the ratio can be used. Table 4 prints standardized coefficients without standard errors or p-values, so the significance claims for H5 (p < 0.05), H6, H7, and H8 cannot be recomputed. The significance stars in Figure 2 were not read, because the figure image was not downloaded. The H7 rejection at beta = 0.095 depends on a p-value that is not printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers three sealed checks: the PSD test on the Table 2 matrix, the response-rate percentage, and the RMSEA from the printed ratio. Composite reliability, AVE, and the Table 5 indirect effects were also recomputed and agree, but they are reported as derived values and not as sealed checks. The verdict does not cover the survey instrument, the sampling design, the cross-sectional inference, the measurement invariance across groups, or the claims about students' attitudes. The raw survey data are not in the cached source and were not downloaded. The figure images were not downloaded either, so no value was read off them. The discrepancies listed above are reported and are not findings.
