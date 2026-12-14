# Audit Report: From belief to identity: teacher resilience as a mediating mechanism between growth mindset and professional identity among EFL student teachers

- Work ID: `educ-pmc13260180`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1830864`
- PMCID: `PMC13260180`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13260180` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13260180&retmode=xml` (SHA-256: `41195693b4bf19a6c735774bbfb1a1b0e5ab4b94a832003813305064f58e9b36`)

The target is a cross-sectional survey article that tests whether teacher resilience mediates the association between growth mindset and professional identity among EFL student teachers. Every quote and every table value in this audit comes from the cached JATS XML at the anchor above. The study uses two convenience samples: a psychometric sample of 586 students for instrument validation and a main sample of 706 students for the structural model. The cached editorial metadata lists receipt on 2026-03-15, acceptance on 2026-04-30 and publication on 2026-05-29. The receipt-to-acceptance interval of 46 days is the printed-date difference and matches the cached turnaround value. The article carries five tables and one figure. The figure is a path diagram hosted as an S3 JPEG, and no number in this report was read from it.

## Audited Claims & Verbatim Quotes

The Methods define the two samples in these words: "used to evaluate the factorial validity and reliability of the adapted instruments, while a main sample ( N = 706) was used to test the hypothesized structural model." The mediation procedure is stated as: "The hypothesized mediation model was tested using Hayes' PROCESS macro (Model 4) with 5,000 bootstrap samples and 95% bias-corrected confidence intervals."

The Results report the zero-order correlations as: "Growth Mindset demonstrated a significant positive correlation with Teacher Resilience ( r = 0.652, p < 0.01) and Professional Identity ( r = 0.764, p < 0.01)". The indirect effect is described as "accounting for 28.55% of the total effect."

The audited table rows are the Table 1 denominators for both samples, the three path rows of Table 4 (for example "GMS → VITRS 0.684 ** 1.637 0.066 24.87 < 0.001 [1.508, 1.767]") and the total, direct and indirect rows of Table 5. The claims tested are that the printed counts sum to the printed sample sizes, that each printed t statistic and confidence interval is consistent with the printed coefficient and standard error, and that the total effect decomposes into the direct and indirect effects.

## Deterministic Forensic Verification

Six checks were run. All six reproduce within rounding bounds and carry the verdict REPRODUCED_CLEAN.

1. Table 1, psychometric sample, age categories (`supplement_conservation`, denominator_conservation): 130 + 154 + 165 + 137 = 586, equal to the printed N. The derived percentages 22.18, 26.28, 28.16 and 23.38 each fall within half a unit of the printed 22.2, 26.3, 28.2 and 23.4.
2. Table 1, main sample, age categories (`supplement_conservation`, denominator_conservation): 191 + 168 + 169 + 178 = 706, equal to the printed N. The derived percentages 27.05, 23.80, 23.94 and 25.21 are compatible with the printed 27.1, 23.8, 23.9 and 25.2.
3. Table 4, GMS to VITRS (`regression_consistency`): the printed t of 24.87 lies inside the derived bounds [24.61, 25.00] built from half-unit rounding of beta (1.637) and SE (0.066). The printed CI [1.508, 1.767] contains beta.
4. Table 4, direct path GMS to TPIS (`regression_consistency`): printed t 18.41 lies inside the derived bounds [18.17, 18.47] (point value 18.32). The CI half-width 0.123 matches 1.96 times the SE of 0.063, which is 0.1235.
5. Table 4, VITRS to TPIS (`regression_consistency`): printed t 10.75 lies inside the derived bounds [10.62, 11.08] (point value 10.85).
6. Table 5, total effect GMS to TPIS (`regression_consistency`): printed t 32.74 lies inside the derived bounds [32.62, 33.31] (point value 32.96). The printed direct and indirect effects sum to the total at printed precision (1.154 + 0.461 = 1.615).

Derived from the printed Table 5 values, the direct share of the total is 71.455% (bounds [71.41, 71.50]) and the indirect share is 28.545% (bounds [28.505, 28.585]). The printed 71.45% and 28.55% both fall inside these bounds, so the text figures are not counted as a discrepancy.

Derived from the printed Table 2 standard deviations (growth mindset 5.30, teacher resilience 12.70, professional identity 11.02), the standardized coefficients implied by the unstandardized ones are 0.683 for GMS to VITRS, 0.555 for GMS to TPIS, 0.325 for VITRS to TPIS and 0.777 for the total effect. These conversions assume the Table 2 standard deviations describe the Table 4 and Table 5 sample, which the paper does not state. They are reported as an observation and are not one of the six counted checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed standardized coefficients: 0.684 for GMS to VITRS, 0.324 for VITRS to TPIS, 0.556 for the direct path, and 0.777 for the total. The indirect product 0.684 x 0.324 = 0.222 (derived) plus the direct 0.556 gives 0.778 (derived), which sits within rounding of the printed total 0.777.

Several discrepancies were seen but are not counted. First, Table 3 reports r = 0.652 for GMS and TR and r = 0.764 for GMS and PI. In a model with one predictor the standardized coefficient equals the correlation. The single-predictor coefficients printed in Tables 4 and 5 are 0.684 and 0.777. The printed R-squared for teacher resilience, 0.468, equals 0.684 squared (0.4679, derived), which agrees with the Table 4 coefficient and not with the Table 3 correlation (0.652 squared is 0.425). Second, the printed R-squared for professional identity, 0.660, is not reproduced from the printed standardized coefficients and the Table 3 correlations. Using the identity R-squared equals the sum of each standardized coefficient times its zero-order correlation gives 0.556 x 0.764 + 0.324 x 0.673 = 0.643 (derived). Using the total-effect coefficient 0.777 as the GMS correlation gives 0.650 (derived). The printed 0.660 does reproduce from Tables 4 and 5 alone: taking the GMS-TR correlation as 0.684 and the GMS-PI correlation as the total-effect 0.777, the printed TR path of 0.324 implies a TR-PI correlation of 0.704 (derived), a GMS direct path of 0.555 (derived, printed 0.556) and R-squared of 0.6596 (derived), which rounds to 0.660. Tables 4 and 5 are therefore internally consistent with each other and with both printed R-squared values; the gap is between them and the Table 3 correlations (0.652, 0.764 and 0.673). The text does not state which sample produced Tables 2 and 3, and the raw data are not available here, so the gap cannot be resolved. These items are recorded as discrepancies only and do not support a finding.

No counterfactual is needed for the six counted checks, all of which reproduce within rounding bounds.

## Falsification Checks & Alternative Explanations

Each counted check was tested against the rounding alternatives. Using half-unit bounds on every printed input, all six printed values remain inside their derived intervals, so rounding does not account for any apparent gap. The demographic denominators reconcile for both samples with no declared exclusions, so no alternative denominator is needed to explain Table 1.

The bootstrap intervals are asymmetric in places. For example, the indirect CI [0.368, 0.562] has a midpoint of 0.465 against the printed indirect effect of 0.461. A bias-corrected bootstrap produces this kind of asymmetry, so it is not treated as a defect. The indirect effect has no printed standard error, so no t test was run on it. The text also cites Table 3 for "detailed path statistics," but the path statistics appear in Table 4. This is a cross-reference slip and is not counted.

The Table 3 gaps described above have one plausible benign explanation: the correlations in Table 3 may come from a different sample than the N = 706 structural model. The paper does not label the Table 3 sample, so this explanation is neither confirmed nor excluded here.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of six printed statistics: two Table 1 denominator reconciliations and four Table 4 and Table 5 coefficient checks. It does not cover the raw data, the bootstrap procedure, the confirmatory factor models, the measurement invariance claims or the grade-level ANOVA reported in the text. The figure image was not used for any value.

Rounding bounds assume each printed value is rounded to the decimals shown. The Table 2 standard deviations were used only for the standardized conversions, and that use assumes they describe the same sample as Table 4. The sample behind Tables 2 and 3 is not labelled, so the gaps between the Table 3 correlations and the Table 4 and 5 coefficients remain unresolved and are not counted. Both printed R-squared values reproduce from the Table 4 and 5 coefficients alone. The indirect effect has no printed standard error or p value, and its significance rests on the printed bootstrap interval alone.
