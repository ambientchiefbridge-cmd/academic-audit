# Audit Report: Orthorexia nervosa vs. healthy orthorexia: relationships with disordered eating, eating behavior, and healthy lifestyle choices.

- Work ID: `psyc-pmc8286169`
- Track: `psych-behavior`
- DOI: `10.1007/s40519-021-01263-9`
- PMCID: `PMC8286169`
- Journal: Eating and weight disorders : EWD

## Target Work & Canonical Source Anchors

The target is a 2022 cross-sectional study in Eating and Weight Disorders that validates the English Teruel Orthorexia Scale (TOS) in two samples: 453 US adults recruited on Amazon Mechanical Turk after exclusions, and a separate yoga-practitioner sample. The canonical source is the PMC full-text XML (`pmc_pmc8286169`, jats_xml), cached for this pass. The Methods give the exclusion arithmetic (502 recruited, 25 failed validity checks, 24 incomplete, final N = 453), and Table 2 uses denominators of 450 for smoking and vaping and 453 for the other demographic rows. Table 3 reports regression models with 449 residual degrees of freedom. The paper reports no trial registration, and the registry field is set to not applicable.

## Audited Claims & Verbatim Quotes

The audited claims are the statistics that a reader can check from the printed values. Table 2 reports Welch and Student t tests and one-way ANOVAs for smoking, vaping, education, gender and income. Table 3 reports unstandardized coefficients, standard errors, standardized betas and p-values for the TOS subscales and the EDE-Q in five continuous models and two logistic models. The Results text states that TOS-OrNe and TOS-HeOr are independently related to clinical impairment, diet quality, fruit and vegetable proportion, discretionary proportion and BMI, and that only OrNe relates to problematic alcohol use and smoking status.

The Table 2 vaping row prints "t (151.59) = 2.24, d = 0.30 p = .01" for the TOS-HeOr column. The Table 2 gender row prints "F (2452) = 11.55, η2 = 0.05**" for TOS-OrNe and "F (2452) = 2.27, η2 = 0.01, p = 0.10" for TOS-HeOr, with group counts 185, 245 and 23 beside it. The Table 3 BMI row prints "-0.19 0.08 -0.17 .006" for TOS-OrNe. The Methods sentence on the multiple-regression family is "Because of the large number of regression analyses (10 dependent variables) and coefficients being interpreted in study hypotheses (three coefficients × 10 = 30)".

The verbatim passages used in the nhst and regression checks were taken verbatim from the canonical source text and are stored in proof.json, where each check carries its own locator and the anchored numbers that appear in it.

## Deterministic Forensic Verification

Seven checks were run with the repository kernels. Two fail and five reproduce. Each failing check is sealed as a discrepancy with its kernel verdict.

- `chk-reg-t3-bmi-orne` (regression_consistency, REGRESSION_CI_STAT_IMPOSSIBILITY): B = -0.19, SE = 0.08, df 449. The kernel's range for the two-tailed p is 0.0096 to 0.030. The printed p = .006 lies outside it.
- `chk-nhst-t2-vape-heor` (nhst t, MINOR_NHST_DRIFT): t = 2.24 at df 151.59 gives p = 0.0265 (interval 0.0262 to 0.0269). The printed p = .01 is off by 0.017.

The five clean checks are the smoking TOS-HeOr t test (t = 2.02 at df 448, p = .04), the AUDIT EDE-Q coefficient (B = 0.54, SE = 0.20, p = .006), the education TOS-HeOr t(451) = 4.43, and the Welch t tests for smoking and vaping on the TOS-OrNe column (t = 4.97 at df 176.9 and t = 5.20 at df 125.77). Each reproduces within printed rounding.

The TOS-HeOr gender F test shares the OrNe test's denominator problem but could not be bound to a verbatim locator, so it is listed as inconclusive. Checks not run by the kernels are listed in the inventory as untested or inconclusive with reasons: the Table 1 loadings and ESEM fit, the Table 2 effect sizes d, the overall-model F for the BMI row, the partial correlations in the text (which were recomputed by hand and reproduce), and the demographic percentages (also recomputed by hand and reproduce).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the discrepancies and the values each would need to take to match the printed statistic. For the BMI coefficient, the printed p = .006 would require either a t-statistic of about 2.75 (B of about -0.22 at the printed SE) or a standard error of about 0.07 at the printed B, both outside rounding for the printed values. For the vaping t test, the printed p = .01 corresponds to t of about 2.58 at 151.59 df. The printed means and SEs in that row give a Welch t near 2.5 to 2.6, which is closer to that value than to the printed t of 2.24, so the t-statistic itself may be mis-transcribed. For the gender F tests, the denominator that would reproduce a N = 453 sample is 450, and the printed 452 implies a sample of 455, which conflicts with the group counts.

None of these changes the decision the paper draws. The BMI coefficient is above the paper's corrected threshold of p < .002 at either value, and the text says so. The vaping difference remains significant at p < .05 at either p-value. The gender tests keep their printed result at either denominator (significant for TOS-OrNe, not for TOS-HeOr). The paper's headline claims about OrNe and HeOr differing in their associations with disordered eating and eating behaviour do not depend on these values.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the BMI discrepancy is a rounding artefact. The kernel's range uses the printed B and SE at their stated precision, and the printed p is outside that range, so rounding does not account for it. A second explanation is that the model adjusts for a different set of covariates than the one printed, which would change the SE. The table footnote gives no other model, so that explanation cannot be tested here. A one-tailed p would fit .006, but the same table prints .006 for the AUDIT EDE-Q coefficient, which fits only a two-tailed test. The Methods leave 18 participants out of the BMI analyses; about 431 residual df instead of 449 gives the same range.

For the vaping row, the alternative is that the Welch test was computed but the Student df was printed. The kernel treated the df as given, with a two-tailed test. Student df for these groups would be 448, not 151.59, so this does not explain the gap. A one-tailed p (0.013) would print as .01, but the paper mentions no one-tailed test, and the smoking row above it (t(448) = 2.02, p = .04) matches only the two-tailed value.

For the gender F test, the alternative is that one group is excluded from the ANOVA, but that would lower the denominator df, not raise it. The printed 452 equals the total df, N - 1, so the total may have been printed in place of the within-group value of 450.

The text-versus-table conflict on HeOr (Table 3 prints significant negative HeOr coefficients for BMI and sedentary time, while the prose says HeOr is uncorrelated with other healthy-lifestyle indicators) is not a kernel claim. It is recorded as inconclusive. An alternative is that the prose refers only to zero-order associations, which Table 2 supports. The Results text does not say that, so the conflict is reported as written.

The income rows of Table 2 also point in opposite directions. The correlation between income and TOS-HeOr is printed as 0.13, but the lower-income group has the higher TOS-HeOr mean (13.24 against 11.29). No kernel compares these, so the conflict is listed as inconclusive.

Effect sizes d in Table 2 for the smoking and education rows do not match the printed means and t values, and no effect-size kernel exists. Two readings are possible: d was computed from a different SD, or the printed value is a transcription error. Neither reading can be confirmed from the printed numbers.

## Limitations & Scope of Verdict

The verdict is limited to the numerical content of the PMC full text. The Supplementary material, the full Appendix, the yoga-sample descriptive tables, and the sensitivity analyses described as available on request were not retrieved, so statements that depend on them are untested. Abstract wording was not scored separately from the Results. No raw data were available, so no check tests whether the analyses were run as described; the checks test only whether the printed statistics are internally consistent.

The verdict does not judge the psychometric conclusions, the choice of the two-factor solution, or the decision to retain the original item loadings. The ESEM fit statistics and Table 1 loadings were read, not recomputed, because the repository has no kernel for them.

The kernel outputs are sealed as printed, and the seal records which values were checked. The headline impact is recorded as does_not_affect_headline. Severity is tier two, table arithmetic. No claim in this report asserts misconduct. The two discrepancies are consistent with transcription or rounding errors, and the reader can check each one against the printed value in the source table.
