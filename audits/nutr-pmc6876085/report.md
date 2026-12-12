# Audit Report: Growth faltering is associated with altered brain functional connectivity and cognitive outcomes in urban Bangladeshi children exposed to early adversity.

- Work ID: `nutr-pmc6876085`
- Track: `nutrition-epi`
- DOI: `10.1186/s12916-019-1431-5`
- PMCID: `PMC6876085`
- Journal: BMC medicine

## Target Work & Canonical Source Anchors

The target is a BMC Medicine research article (DOI 10.1186/s12916-019-1431-5) that relates height-for-age z-scores (HAZ) to whole-brain functional connectivity (FC) measured with high-density EEG, and both to cognitive scores, in children from an urban low-income neighborhood in Dhaka, Bangladesh. The canonical source is the PMC JATS XML record, retrieved as `pmc_pmc6876085` and pinned by the SHA-256 digest recorded in the bundle source snapshot. No second source was retrieved for this audit.

Printed design values from the Methods are as follows. The infant cohort has 92 infants, with EEG at 6 months and Mullen Scales of Early Learning at 27 months. The toddler cohort has 118 children, with EEG at 36 months and IQ at 48 months. The Methods state that 50 participants were excluded from the final samples, 34 for missing growth or EEG data and 16 for fewer than 60 seconds of clean EEG out of 120 seconds. The two exclusion counts sum to the printed total of 50 (derived). The XML carries five figures and no table elements (precheck reported tables=0 and figures=5). The bundle metadata holds no received, accepted, or published dates for this article.

## Audited Claims & Verbatim Quotes

Two claims about the toddler-cohort path model are audited. The first concerns the theta-band model, where the text reads that the model "showed acceptable model fit" with "χ 2 (1) = .277, p = .599". The verbatim source locator is stored in `proof.json` under check `chk-1`.

The second concerns the beta-band model, which the text describes as having "poorer model fit", with "χ 2 (1) = 2.918, p = .088". The verbatim source locator is stored under check `chk-2`.

The fit criterion is stated in the Methods: "Model fit was evaluated based on a non-significant X 2 ( p > 0.05), CFI > 0.95, SRMR < 0.08, and RMSEA < 0.06." The statistics above are printed values and are the only inputs to the recomputation.

## Deterministic Forensic Verification

Check `chk-1` (kernel `nhst`, test type chi-square, statistic 0.277, one degree of freedom, printed p .599). The printed statistic and degrees of freedom were entered as parameters. The recomputed upper-tail p-value is 0.598674 (derived). That value rounds to 0.599 at three decimals, matching the printed p. Verdict: REPRODUCED_CLEAN.

Rounding bounds for chk-1 are derived, not printed. The printed statistic lies in the interval [0.2765, 0.2775], which maps to recomputed p in [0.598345, 0.599004]. The printed p of .599 is reproduced to three decimals for statistic values in the window (0.27575, 0.27726]. The printed statistic 0.277 lies inside this window.

Check `chk-2` (kernel `nhst`, chi-square, statistic 2.918, one degree of freedom, printed p .088). The recomputed upper-tail p-value is 0.087596 (derived), which rounds to 0.088. Verdict: REPRODUCED_CLEAN. Across the printed statistic interval [2.9175, 2.9185], the recomputed p lies in [0.087569, 0.087624], and every value in that range rounds to 0.088 (derived). The printed p is reproduced for statistic values in (2.90145, 2.91978]. The printed statistic 2.918 lies inside this window.

Two verified clean checks meet the minimum for REPRODUCED_CLEAN. No other statistic in the text could be recomputed with the available kernel checks. The regression coefficients (for example beta = -.267 with p = .014) print no standard errors or t values, and the indirect-effect confidence intervals depend on resampled data that are not in the bundle. The path model's sample size is not printed in the text read, so the RMSEA and CFI values were not recomputed. No value in this report was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism shown in the diagram is the only computational path used here. A printed chi-square statistic and its degrees of freedom are converted to an upper-tail p-value, which is then compared with the printed p at three decimals.

Sensitivity differs by band. A change of 0.001 in the theta statistic moves the recomputed p by 0.000659 (derived), and a change of 0.001 in the beta statistic moves it by 0.000054 (derived), because the beta statistic is larger and the chi-square density is flatter there. The printed three-decimal p values therefore constrain the statistics tightly, within the windows given above.

As a counterfactual, a theta statistic of 0.30 would give p = 0.583882 (derived), which would not match the printed .599. A beta statistic of 2.95 would give p = 0.085878 (derived), which would not match the printed .088. These are illustrative values chosen by the auditor and do not appear in the paper.

## Falsification Checks & Alternative Explanations

Rounding. The printed p values are consistent with the printed statistics after rounding, as shown above. A mismatch would have appeared if the printed p had been computed from a different statistic.

Degrees of freedom. The printed "(1)" was used. With two degrees of freedom the theta statistic would give p = 0.870663 (derived) and the beta statistic would give p = 0.232469 (derived). Neither matches the printed value, so the printed p values are consistent with one degree of freedom and not with two.

Estimator. The Methods state that models used full-information maximum likelihood with robust standard errors. A robust or scaled chi-square would be computed differently from the unscaled statistic. This audit tests internal agreement between the printed statistic, the printed degrees of freedom, and the printed p. It does not identify which estimator produced the statistic.

Tail. The chi-square test is evaluated in the upper tail only, which is the standard reference for model fit. No two-sided alternative applies.

Benign alternatives. A printed statistic that matches its p-value is compatible with correct reporting and with a reported statistic taken directly from software output. Neither explanation can be distinguished from the text alone, and neither bears on the substantive regression results.

## Limitations & Scope of Verdict

The scope of this verdict is two printed chi-square model-fit tests in the Results of the toddler-cohort path model. The audit read the cached JATS XML text only. The figures, the supplementary Additional file 1, and the raw EEG and anthropometric data were not examined, and the paper's regression, mediation, and EEG processing results were not recomputed.

The verdict REPRODUCED_CLEAN means only that the two printed p-values agree with their printed statistics and degrees of freedom under the stated rounding. It does not assess model specification, causal interpretation, sample selection, or the choice of frequency bands. The verdict is a statement about internal consistency of the printed numbers and makes no claim about the underlying data.
