# Audit Report: The impact of college students' social anxiety on human-machine trust: the mediating role of perceived intelligence and the moderating role of psychological anthropomorphism

- Work ID: `educ-pmc13219257`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1786901`
- PMCID: `PMC13219257`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13219257` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13219257&retmode=xml` (SHA-256: `6f70734f11c8a71f595cdea1e41381f126c05642e56786826ec2072153831fc2`)

The target is a cross-sectional questionnaire study of Chinese college students. A convenience sample of 596 students yielded 501 valid questionnaires, which form the analysed sample (N = 501). The paper tests a moderated mediation model: social anxiety predicts perceived intelligence, which predicts human-machine trust, with psychological anthropomorphism as a moderator. The analysis uses OLS regression through the PROCESS 4.0 macro, with bootstrap confidence intervals for indirect effects. The cached JATS XML was checked against the SHA-256 recorded above.

The printed material used here is Table 1 (sample gender and major counts), Table 4 (means, standard deviations, and the correlation matrix of the four scales), Table 5 (coefficients, t values, and 95% CIs for the mediation model), and Table 6 (total, direct, and indirect effects with bootstrap intervals). Tables 2, 3, 7, and 8 were read but not used for sealed checks. Precheck reported two figures, which were not read, and no supplement. No figure value appears in this report.

## Audited Claims & Verbatim Quotes

The Method section states: "Among these, 165 were male (32.93%), and 336 were female (67.07%). By major, 222 respondents (44.31%) were in natural sciences, 267 (53.29%) in humanities and social sciences, and 12 participants (2.4%) from other disciplines." These are checked by chk-1 and chk-2.

The Table 1 caption reads "Sample demographic characteristics table." The Results paragraph on the mediation model states: "After including perceived intelligence as a mediator, social anxiety significantly predicted perceived intelligence [β = 0.36, p < 0.001, 95% CI (0.19, 0.52)]." Its companion sentences give social anxiety to human-machine trust as β = 0.08 with 95% CI (0.01, 0.14), and perceived intelligence to human-machine trust as β = 0.49 with 95% CI (0.45, 0.52). These are checked by chk-3 to chk-5.

The text also states: "Social anxiety had a significant total effect on human-machine trust [β = 0.25, p < 0.001, 95% CI (0.15, 0.35)]." The Table 6 row for the total effect prints a different interval, as described below. The Table 6 caption reads "Total, direct, and indirect effects of perceived intelligence."

## Deterministic Forensic Verification

Seven checks were run through the repository kernel and all seven were sealed. Each returned REPRODUCED_CLEAN. All seven are substantive. Printed values are used as given. Derived values are my own arithmetic from printed values.

- chk-1, Table 1 gender count: 165 + 336 = 501, which matches the N stated in the table footnote. Derived 165 / 501 = 32.934%, printed 32.93. Derived 336 / 501 = 67.066%, printed 67.07. Both reproduce.
- chk-2, Table 1 major count: 222 + 267 + 12 = 501. Derived 222 / 501 = 44.311%, printed 44.31. Derived 267 / 501 = 53.293%, printed 53.29. Derived 12 / 501 = 2.395%, printed 2.40. All reproduce at two decimals.
- chk-3, social anxiety to perceived intelligence (Table 5): β = 0.36 and t = 4.19 imply SE = 0.086 (derived). The implied 95% CI is 0.191 to 0.529 (derived, using the t critical value at df 497, 1.965), against a printed 0.19 to 0.52. The difference is within the kernel tolerance of 0.03.
- chk-4, social anxiety to human-machine trust: β = 0.08 and t = 2.36 imply SE = 0.034 (derived). The implied CI is 0.013 to 0.147 (derived, df 496), against printed 0.01 to 0.14. Reproduces within tolerance.
- chk-5, perceived intelligence to human-machine trust: β = 0.49 and t = 28.53 imply SE = 0.017 (derived). The implied CI is 0.456 to 0.524 (derived), against printed 0.45 to 0.52. Reproduces within tolerance.
- chk-6, major to perceived intelligence: β = -5.67 and t = -3.41 imply SE = 1.663 (derived). The implied CI is -8.94 to -2.40 (derived), matching the printed -8.94 to -2.40. Reproduces.
- chk-7, Table 4 correlation matrix (four scales, lower triangle as printed, symmetric fill): the eigenvalues are 0.192, 0.240, 0.918, and 2.650 (derived). All are positive, so the matrix is positive semi-definite. No sign-flip test was needed.

Three further hand checks were computed but not sealed. They compare model F statistics with the R-squared values printed in Table 5 and Table 7, using n = 501 and the stated predictor counts. Across the rounding range of each R-squared, the derived F ranges are 9.64 to 11.52 (printed 10.78), 225.3 to 235.4 (printed 228.35), and 139.6 to 145.4 (printed 140.56). All three printed F values fall inside their ranges. The Table 4 significance markers (**, p < 0.01) are consistent with the printed correlations: r = 0.19 at n = 501 gives t of about 4.3 and p well below 0.01.

The kernel's confidence-interval tolerance for regression checks is an absolute 0.03. For coefficients near 0.1, that tolerance is coarse. Chk-4 (β = 0.08) would pass with an interval error of almost 0.03, so its power is limited.

Discrepancies seen but not counted, because they are single-cell or two-cell transcription errors that the text or the same row contradicts:

- Table 6, total effect: β = 0.25 with BootSE 0.05 is printed with BootLLCI 0.00 and BootULCI 0.15. The printed point estimate lies outside its printed interval. The text gives 0.15 to 0.35, and the printed SE implies about 0.15 to 0.35 (derived). Run directly through the kernel, the printed pair returns point_estimate_outside_ci and ci_se_algebraic_mismatch. With the text interval it reproduces. Treated as a transcription error and not counted. The orchestrator should review this one, because it is the most visible mismatch in the paper.
- Table 6, direct effect: β = 0.08 with BootSE 0.03 is printed with BootLLCI 0.02 and BootULCI 0.01. The lower bound exceeds the upper bound. The SE implies 0.02 to 0.14 (derived), so the 0.01 looks like a dropped digit. Not counted.
- Table 6, ratio column: 30.96% direct and 69.04% indirect. Using the printed 0.08 and 0.25 gives 32% and 68%. Allowing for unrounded values (direct in [0.075, 0.085), total in [0.245, 0.255)), the ratio can range from about 29.4% to 34.7%, so the printed 30.96% is consistent. Not flagged.
- Table 8 header lists "BootULCI" twice. The first column should read BootLLCI. Header only.
- Table 3 and text: the four-factor model is described as fitting well. Its CFI (0.880) and TLI (0.874) fall below the common 0.90 cutoff. This is an interpretive point, not a numeric discrepancy, and it is recorded here only.
- Text: two in-text citations read "?" (Kim et al., 2022; ? and Fan and Chang, 2015; ?). The text also contains "FLI" and "ULCMF" where a fit index and a model name appear to be intended. These are wording or reference-manager artifacts. Not counted.
- Table 2 and text: the paper says only two AVEs exceed 0.5 and all CRs exceed 0.7. Table 2 agrees: AVE 0.68 and 0.79 exceed 0.5, and CR values run 0.80 to 0.92. Consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the kernel's flag rule, a table value is flagged only when a derived value and its printed value differ by more than twice the half-unit. At two decimals that is 0.01 points, and at one decimal it is 0.1 points. Applying that rule to the Table 6 total-effect pair: the printed lower interval bound of 0.00 would have to be 0.15 to reproduce from the printed SE and estimate (derived 0.152). The difference is 0.15, far larger than the flag threshold. The text interval of 0.15 to 0.35 brings the row into agreement with the estimate, the SE, and the text. That is the reason the pair is treated as a transcription error rather than a substantive finding.

For the direct-effect pair, the printed upper bound of 0.01 would have to be about 0.14 to match the SE of 0.03 and the estimate of 0.08 (derived 0.139). That single-digit change restores agreement. The sensitivity of the mediation conclusions to these cells is not assessed here, because the interval values in Table 6 do not feed any of the sealed checks.

Chk-3 to chk-6 sensitivity: the half-unit rounding of a two-decimal β is 0.005, and the kernel tolerance of 0.03 is six times wider. Under that tolerance, the clean verdicts would not change for any β within its rounding interval.

## Falsification Checks & Alternative Explanations

Alternative explanations for the Table 6 total-effect mismatch were tested against the printed numbers. The first alternative is that the printed interval is correct and the point estimate is the error. That is ruled out by the text, which gives the same point estimate (0.25) with a different interval (0.15 to 0.35), and by the printed SE, which implies an interval near 0.15 to 0.35. The second alternative is a bootstrap percentile asymmetry that places the estimate outside its interval. That would require the bootstrap distribution to lie almost entirely on one side of the estimate, which the printed SE of 0.05 does not support: a symmetric interval of 0.25 plus or minus 0.10 is consistent with the SE. The third alternative is a different effect definition or model. The text and the table both label the same total effect, so this is not supported.

For the Table 1 counts, the alternative explanation of a different denominator was considered. The gender and major percentages reproduce on N = 501, the denominator stated in the table footnote. No exclusion is needed, and the text states that 501 valid questionnaires were analysed.

For the regression rows, the alternative explanation of a different degrees-of-freedom convention was tested. The reconstructed intervals use df 496 or 497, which correspond to four or three predictors plus intercept. The printed t values and CIs match those choices within the kernel tolerance. Moving between df 496 and 497 changes the t critical value by less than 0.001, so the verdicts do not depend on that choice.

The correlation matrix was checked for positive semi-definiteness without a sign flip. The eigenvalues are all positive, so no alternative sign convention is needed.

## Limitations & Scope of Verdict

This verdict covers the printed numbers in the body text and in Tables 1, 4, 5, and 6 only. Raw questionnaire data, the scale items, the PROCESS output files, and the two figures were not available or not used. The regression checks use the kernel's absolute 0.03 CI tolerance, which limits their power for coefficients near 0.1. Chk-4 is the weakest of the regression checks for that reason. The seven sealed checks establish that the printed sample counts, t values, confidence intervals, and correlation matrix are internally consistent within tolerance. They do not establish that the model is correctly specified, that the bootstrap was run correctly, or that the cross-sectional design supports the causal language of the mediation claim.

The verdict is REPRODUCED_CLEAN. The two Table 6 interval cells are recorded as transcription errors and are not counted as findings. The orchestrator may wish to review them, because the total-effect row prints an interval that does not contain its estimate. The paper's main conclusions, that perceived intelligence mediates the path from social anxiety to trust and that the moderation applies only to the first path, are not tested here beyond what the printed coefficients support.
