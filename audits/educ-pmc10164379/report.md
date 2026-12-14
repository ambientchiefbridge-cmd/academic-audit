# Audit Report: The Effect of Academic Adaptability on Learning Burnout Among College Students: The Mediating Effect of Self-Esteem and the Moderating Effect of Self-Efficacy

- Work ID: `educ-pmc10164379`
- Track: `education-policy`
- DOI: `10.2147/prbm.s408591`
- PMCID: `PMC10164379`
- Journal: Psychology Research and Behavior Management (2023)

## Target Work & Canonical Source Anchors

The audited article is a 2023 cross-sectional questionnaire study of Chinese college students. Its canonical source is the PMC JATS full-text XML for PMC ID 10164379, retrieved from the NCBI efetch endpoint (the snapshot records SHA-256 fc51a299646bbc72aaef2893336f6eecc35bd598b54ac9509bf984b269dcec6c). Every quotation in this report and in `proof.json` was extracted with the repository quote tool from that file.

The Method section reports 2,145 students selected by convenience sampling, 2,110 valid questionnaires, and a valid return rate of 98.36%. Four constructs are measured: self-esteem, academic adaptability (learning adjustment), learning burnout and self-efficacy. Analyses use SPSS 26.0, Pearson correlation, PROCESS Model 4 for a simple mediation with bias-corrected percentile bootstrap, and PROCESS Model 14 for a moderated mediation in which self-efficacy moderates the second half of the indirect path. The article has six tables: Table 1 (sample description), Table 2 (correlations), Table 3 (mediation regressions), Table 4 (total, direct and mediated effects), Table 5 (moderated mediation regressions) and Table 6 (conditional indirect effects). Figures 1 to 3 are not used as sources of values. Every number in this report is either printed in the article text or tables, or derived by the auditor from printed values.

## Audited Claims & Verbatim Quotes

The audit tested the printed sample counts in Table 1, the regression statistics for the two Table 3 models (learning burnout on academic adaptability, and self-esteem on academic adaptability), and the Table 3 and Table 4 effect decomposition. Table 5 and Table 6 values were compared with each other and with the text as derived consistency checks.

The Table 3 header reads "Regression Equation (N=1061)", while the Method section and the Limitations section both give 2,110 valid participants. The regression statistics in Table 3 are consistent with the 2,110 figure and not with 1,061, as set out below.

## Deterministic Forensic Verification

Five substantive checks were run through the kernel. All five reproduce within rounding.

1. Table 1 gender counts (1,080 and 1,030) sum to 2,110, and the printed shares 51.18% and 48.82% reproduce (derived 51.1848% and 48.8152%).
2. Table 1 only-child counts (677 and 1,433) sum to 2,110, and the printed shares 32.09% and 67.91% reproduce (derived 32.0853% and 67.9147%).
3. Table 1 major counts (769, 738, 486 and 117) sum to 2,110, and the printed one-decimal shares 36.4, 35.0, 23.0 and 5.5 reproduce (derived 36.4455, 34.9763, 23.0332 and 5.5450 percent).
4. Table 3 learning-burnout model: t = -41.023 with R-squared 0.444. At N = 2,110 (df 2,108) the implied R-squared is 0.44393, and the |t| expected from R-squared 0.444 is 41.029, with a rounding range of 40.987 to 41.070 that contains the printed 41.023.
5. Table 3 self-esteem model: t = 13.142 with R-squared 0.076. At N = 2,110 the implied R-squared is 0.07573, and the |t| expected from R-squared 0.076 is 13.168, with a rounding range of 13.121 to 13.214 that contains the printed 13.142.

Derived values that were not counted as checks, because the kernel has no matching mode, but which reproduce within rounding:

- Table 3 learning-burnout coefficient -0.795 is the raw-scale B. The Table 2 correlation of -0.666 multiplied by the ratio of the reported SDs (0.501 over 0.419) gives -0.796, and the rounding range of the inputs (-0.7941 to -0.7987) contains -0.795. The same relation gives 0.382 for the self-esteem path (range 0.3805 to 0.3834), matching the printed 0.382.
- Table 5 learning-burnout model F of 442.412 with R-squared 0.457, four predictors and N = 2,110: the derived F is 442.90, with a rounding range of 442.01 to 443.80 that contains the printed value.
- Table 4 arithmetic: the direct effect (-0.765) plus the mediated effect (-0.030) equals the total effect (-0.795) exactly. The mediated share is 3.77% (printed 3.8%) and the direct share is 96.23% (printed 96.2%). The CI midpoints of the total (-0.795) and direct (-0.765) effects equal the printed point estimates.
- Table 6 conditional indirect effects can be recomputed as a times (b3 + b4 times W), using the Table 5 values a = 0.382, b3 = 0.125 and b4 = -0.054 at the three self-efficacy levels 2.647, 3.292 and 3.937. The derived values are -0.00685, -0.02016 and -0.03346. Bounds from the rounded inputs are -0.00756 to -0.00615 (printed -0.007), -0.02100 to -0.01931 (printed -0.021) and -0.03445 to -0.03248 (printed -0.034). All three printed values fall inside these bounds.

Discrepancies seen but not counted:

- Table 1 place of origin lists Town 1,255 and Rural 885. These sum to 2,140, not 2,110. The printed 58.06% matches 1,225 out of 2,110, and 2,110 minus the rural count is 1,225. This is a single-cell discrepancy contradicted by the other cells and the printed percentage, so it is reported here and not counted.
- The Table 3 and Table 5 headers state N = 1,061, while the Method section states 2,110 valid questionnaires. The regression statistics reproduce at 2,110 and do not reproduce at 1,061: at 1,061 the printed t of -41.023 would imply R-squared 0.614, and the printed t of 13.142 would imply R-squared 0.140. The N label is therefore reported as a mismatch that disappears under the stated valid denominator, and it is not counted.
- The text gives the interaction as "beta = -0.275, t = -7.746, p = 0.000 < 0.05". Table 5 gives the self-esteem by self-efficacy interaction as -0.054 with t = -4.005. The implied standard errors differ (0.0355 from the text, 0.0135 from the table). Both values are significant at p below 0.001, so no significance decision changes. The cause cannot be determined from the printed values, so the mismatch is not counted.
- Table 4 gives the mediated effect's bootstrap interval as -0.041 to -0.726. The upper limit cannot be correct: the point estimate is -0.030 and the lower limit is -0.041, so an upper limit near -0.02 would be expected. This is a single-cell discrepancy and is not counted.
- The valid return rate is printed as 98.36%. The derived value is 2,110 divided by 2,145, which is 98.37%. The gap is 0.008 percentage points, below the 0.2-point threshold, so it is not counted.

Whole-row duplication was checked across Tables 1 through 6. No two rows are identical.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows only printed values. Academic adaptability has a total effect of -0.795 on learning burnout. Its direct effect is -0.765, and its mediated effect through self-esteem is -0.030, which is 3.8% of the total. The moderated part of the model is the second half of the indirect path: Table 6 reports conditional indirect effects of -0.007 at low self-efficacy (2.647), -0.021 at the mean (3.292) and -0.034 at high self-efficacy (3.937). The Table 6 CI for the low level includes zero, and the CIs for the mean and high levels exclude zero.

Sensitivity to rounding is small for the checks that were counted. For the Table 3 learning-burnout model, a change of 0.0005 in the printed R-squared moves the expected |t| between 40.987 and 41.070, so the printed t of 41.023 is inside the range. For the self-esteem model the corresponding range is 13.121 to 13.214 around the printed 13.142. The sample-size sensitivity is much larger than rounding: at N = 1,061 the same printed statistics would be inconsistent, so the sample size used for the regressions matters for every verdict that depends on those t and R-squared values. This is why the checks use N = 2,110, the valid N stated in the Method section.

No value in the moderated-mediation part (Tables 5 and 6) was used as a counted check. The kernel has no mode for conditional indirect effects, and the reproduction above is a derived consistency check only.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for the Table 3 header N = 1,061 is a labelling error in the table, with the analysis run on the full valid sample. The printed statistics support this reading, because the t values, F values and R-squared values all agree with N = 2,110 and none agree with N = 1,061. A second alternative is that the regressions were run on a subsample of 1,061 with different variance, but a subsample of that size would produce different t and R-squared values than those printed, and the article does not describe any such subsample.

For the text-versus-table interaction mismatch, one alternative is that the text reports a standardized coefficient and the table an unstandardized one. The article states that all variables were standardized before the moderation analysis, which would make the two scales equal, so this explanation does not account for the different t values. A second alternative is that the text reports a different model. The article does not identify one, so the mismatch is reported and not counted.

For the Table 1 place-of-origin discrepancy, the printed percentage (58.06%) matches 1,225 out of 2,110, which suggests the printed count of 1,255 is the single cell in error. The other printed shares in the same table reconcile to 2,110, so this is treated as a single-cell discrepancy.

The contingency checks used the methods statement that 2,110 valid questionnaires were obtained after elimination of invalid ones. The regression checks used the methods statement that PROCESS Model 4 was used for the simple mediation, with the same valid sample. No exclusion was needed beyond those stated in the article. The t and R-squared relation used in the regression checks is exact for a single-predictor regression, so the check does not depend on the bootstrap method.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the five checks listed above, which rely on printed counts in Table 1 and printed regression statistics in Table 3. The raw questionnaire data, the regression outputs and any supplement were not available; the precheck found no supplement files. Bootstrap confidence intervals in Tables 4 and 6 cannot be recomputed from printed values and were not checked beyond the derived consistency noted above. The Harman single-factor test and the Cronbach alpha values were not recomputed.

The verdict does not assess the causal interpretation, the cross-sectional design, the convenience sampling, or the choice of moderators. The Table 3 sample-size label is reported as a discrepancy, and it is not counted in the verdict. The Table 1 place-of-origin count, the Table 4 bootstrap upper limit, the text-versus-table interaction values and the 98.36% return rate are likewise disclosed for the reader and are not counted.
