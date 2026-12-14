# Audit Report: The influence of teacher support on student engagement in physical education among college students: The mediating effects of autonomous motivation and self-efficacy

- Work ID: `educ-pmc12445493`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0331876`
- PMCID: `PMC12445493`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

The target is a cross-sectional questionnaire study of 406 undergraduates (after excluding 44 of 450 questionnaires) from four comprehensive colleges in Jiangxi Province, China, fielded on site from 11 to 22 March 2024. The analysis uses confirmatory factor analysis and a structural equation model fitted in AMOS 26.0, with bootstrap mediation tests (5,000 resamples). The canonical source is the PMC JATS XML record for PMC12445493, retrieved from the NCBI efetch endpoint and pinned in the source snapshot with SHA-256 a2ccdadbdf16345c2b54d85539b2e58dc8f247f44a55de34b71df85d06e390d5.

The article contains five tables and three figures. Figures 1 to 3 are the theoretical framework, the conceptual model, and the structural model diagram. No figure was digitized, and no figure pixel was read. All values used below are printed in the JATS tables or text, or were derived by the auditor from printed values. Precheck reported no retraction flags, no registered trial identifiers, and no linked code repositories, and one funding group, which matches the paper's statement that no specific funding was received. Two supplementary files are listed as present. They were not retrieved, so no check depends on them. The paper states that all relevant data are within the manuscript and its Supporting Information.

## Audited Claims & Verbatim Quotes

The primary claims are that teacher autonomy support and relatedness support have significant direct paths to student engagement, that competence support does not, and that autonomous motivation and self-efficacy mediate the support-engagement links. Three Table 4 path rows carry the significance claims that were checked. The verified quotes are "RS → SE 0.131 0.032 2.038 0.042", "AM → SE 0.132 0.035 2.265 0.024", and "GSE → SE 0.292 0.045 3.240 0.001". The measurement-model fit sentence, "χ2/df = 2.077, SRMR = 0.0578, RMSEA = 0.052, CFI = 0.928, IFI = 0.928, TLI = 0.921", was checked for RMSEA. The Methods sentence "Subsequently, Amos 26.0 was employed to conduct confirmatory factor analysis (CFA) and structural equation modelling" is the verified methods anchor.

## Deterministic Forensic Verification

Four checks were run and all four returned REPRODUCED_CLEAN. Three are nhst checks on the printed Wald z statistics of Table 4, and one is an RMSEA check.

The relatedness-to-engagement path has a printed z of 2.038 and a printed p of 0.042. The recomputed two-sided p is 0.04155, which rounds to 0.042. The printed z cannot be rebuilt from the standardized beta and printed S.E. (0.131 divided by 0.032 gives 4.09), so only the z-to-p step was tested. The autonomous motivation-to-engagement path has a printed z of 2.265 and p of 0.024. The recomputed p is 0.02351, which rounds to 0.024. The self-efficacy-to-engagement path has a printed z of 3.240 and p of 0.001. The recomputed p is 0.00120, which rounds to 0.001. In all three cases the decision at 0.05 agrees with the printed value.

The RMSEA check takes the printed chi-square/df ratio of 2.077 and N of 406. The recomputed RMSEA is 0.05157 using N minus 1, or 0.0515 using N, and both round to the printed 0.052. The chi-square (1131.97) and degrees of freedom (545) passed to the verifier are derived by the auditor, not printed. The df is 545: 630 distinct moments from 35 indicators, minus 85 free parameters. The 35 indicators are 11 autonomy, 4 competence, 5 relatedness, 9 self-efficacy, and 3 parcels each for autonomous motivation and student engagement, as printed in Table 1. RMSEA depends only on the ratio and N, so the result does not depend on the df choice.

Auditor computations not sealed as checks: composite reliability and average variance extracted were recomputed from the printed Table 1 loadings for all six constructs. CR gives 0.9216, 0.8501, 0.8719, 0.9279, 0.8175, and 0.8041 for autonomy, competence, relatedness, self-efficacy, autonomous motivation, and engagement. AVE gives 0.5182, 0.5871, 0.5777, 0.5890, 0.6050, and 0.5819. All match the printed values within rounding. The Table 2 diagonal (square root of AVE) matches as well. The Fornell-Larcker condition holds, and the largest printed HTMT is 0.687. Sample percentages check out: 191 of 406 is 47.0 percent, 215 is 53.0 percent, 159 is 39.2 percent, 130 is 32.0 percent, 117 is 28.8 percent, and 406 of 450 is 90.2 percent.

Discrepancies that were observed and not counted:

1. Reconstructed R-squared and betas from the Table 2 correlations. The exogenous-predictor equations were rebuilt from the Table 2 lower-triangle correlations using the rounding-bound OLS reconstruction. Printed R-squared for student engagement is 0.419, and the reconstruction gives 0.4208 (interval 0.4198 to 0.4219). Printed R-squared for self-efficacy is 0.597, and the reconstruction gives 0.5931 (interval 0.5918 to 0.5944). Printed R-squared for autonomous motivation is 0.198, and the reconstruction gives 0.1922 (interval 0.1916 to 0.1928). Within the autonomous motivation equation, the printed beta for competence support (0.139) falls outside the reconstructed interval 0.1357 to 0.1382, and the printed beta for relatedness support (0.117) falls outside 0.1091 to 0.1118. These misses are larger than the 0.2 point threshold in some cases, so they are reported here, but they are not counted. The paper does not say which correlation matrix the structural model used, and no model-implied matrix is printed, so the misses cannot be assigned to the paper rather than to the matrix choice.
2. Table 2 correlations versus Table 3 correlations. Each Table 2 lower-triangle value is 0.007 to 0.062 higher than the corresponding Table 3 observed correlation. The pattern is consistent with latent-variable correlations, but the paper describes both tables as correlation matrices without naming the difference.
3. Indirect effects in Table 5 versus products of Table 4 paths. The autonomy-to-engagement indirect effect through autonomous motivation is printed as 0.024. The product of the printed standardized paths is 0.296 times 0.132, or 0.039. The autonomy-to-engagement indirect effect through self-efficacy is printed as 0.065, and the product is 0.367 times 0.292, or 0.107. The scale of the Table 5 effects is not stated, and the bootstrap is described as an AMOS procedure, so these values may be unstandardized. Not counted.
4. Abstract wording. The Abstract states that competence support "showed no significant correlation" with engagement. Table 3 prints r = 0.326 (p below 0.01) for that pair, while Table 4 gives beta = -0.006 for the direct path after the mediators. The statement refers to the direct path. Not counted.
5. The Results text gives p below 0.05 for the self-efficacy path (beta = 0.292), while Table 4 prints 0.001. The text understates the printed value. Not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow from printed values to derived bounds to the verdict. For each nhst check, the counterfactual is a printed p that would fall outside the rounding interval of the recomputed p. The relatedness path would need a recomputed p outside 0.0415 to 0.0425 to be flagged, and the recomputed value is 0.04155, which sits at the lower edge of that interval but inside it. Rounding the printed z to two decimals moves the p by about 0.0005, which is the same size as the rounding interval, so the check is sensitive at this scale. The autonomous motivation and self-efficacy paths sit well inside their intervals. A decision change would require the recomputed p to lie on the other side of 0.05 from the printed p, and none of the three paths is within rounding distance of 0.05.

For the RMSEA check, a material flag requires the error to exceed both the rounding tolerance and 0.015. The printed 0.052 is 0.00043 from the recomputed value, so no materially distorted fit interpretation is indicated.

The reconstruction misses listed above change how far the printed R-squared and beta values sit from the printed correlations. If the paper's structural model used a different correlation matrix, for example the model-implied matrix, the misses would shrink toward zero. The paper does not print that matrix, so this sensitivity cannot be tested here.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for a p-value mismatch is a different test statistic, such as a likelihood-ratio test or a bias-corrected bootstrap, in place of the Wald z that is printed. The paper reports Wald z values for Table 4, and the recomputed p values match the printed p values, so the Wald interpretation is supported for these three paths.

A second alternative explanation for the RMSEA result is a different sample size in the denominator, such as N minus the number of groups or N itself. Both denominators were run, and both round to 0.052. A third is a different df. RMSEA does not depend on df once the ratio is fixed, so the df derived by counting does not drive the result.

A fourth explanation concerns the reconstructed R-squared and beta misses. The likely cause is that Table 2 was computed from the measurement model while the structural model implies a slightly different set of exogenous correlations. This is an explanation, not a demonstrated fact, so the misses are reported and not counted. The Table 5 scale ambiguity is likewise unresolved, because the paper does not state whether the effects are standardized.

## Limitations & Scope of Verdict

The verdict covers four checks: three Wald z-to-p recomputations on Table 4 and one RMSEA recomputation from the printed chi-square ratio. It also covers auditor recomputations of CR and AVE from Table 1 loadings, which were not sealed as checks. The verdict does not cover the mediation effects in Table 5, the R-squared values, or the beta reconstruction misses, which are recorded above as unresolved. The supplementary files were not retrieved. The study is a single cross-sectional survey of undergraduates at four colleges, with self-report measures and a common-method check that relies on Harman's test and an unmeasured latent method factor. The verdict concerns the internal arithmetic of the printed tables and makes no claim about the validity of the constructs, the measurement, or the causal reading of the path coefficients.
