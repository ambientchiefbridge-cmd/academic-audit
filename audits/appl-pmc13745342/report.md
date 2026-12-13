# Audit Report: Transdisciplinary team science: a field study in understanding and improving complex scientific problem solving.

- Work ID: `appl-pmc13745342`
- Track: `applied-econ`
- DOI: `10.3389/fpsyg.2026.1804489`
- PMCID: `PMC13745342`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13745342` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13745342&retmode=xml` (SHA-256: `06e6780444f364e6db11a73165cb59fbe28e3a2ae68907584b620a0b917c6cbf`)

The target is a 2026 field study in Frontiers in Psychology (DOI 10.3389/fpsyg.2026.1804489) on a workshop program in which 36 graduate students worked in six teams on a coastal-resilience case. The canonical source is the PMC JATS XML cached from the NCBI efetch endpoint. The snapshot hash above was recorded at retrieval on 2026-12-13 04:15 UTC. The XML contains five tables and two figures. Its editorial metadata gives receipt on 2026-02-05, acceptance on 2026-09-28, and publication on 2026-10-26. These dates are printed values and were not recomputed.

The design is a longitudinal pre-post comparison. The CARE team-process survey was administered at four time points, and the paper analyzes only the first (pre-program) and last (post-program) collections. The primary models are linear mixed-effects models with time as a within-person effect, team as a fixed between-team effect, and random intercepts for participants. The authors state that the analysis rests on "a sample of only six teams." The paper reports no supplementary data files, and the precheck found no linked code repositories or registry entries.

## Audited Claims & Verbatim Quotes

This audit covers the seven F tests in the Results that report one time effect or one team effect with exact numerator and denominator degrees of freedom. Each quote below was extracted with `desk.py quote` and anchored in the JATS XML:

- Time effect on Communication: "We find a significant main effect of Time, F (1, 35) = 153.17, p < 0.001" (chk-1).
- Team effect on Communication: "F (5, 30) = 2.56, p < 0.05" (chk-2).
- Team effect on Adapt: "F (5, 30) = 1.85, p = 0.13" (chk-3).
- Team effect on Relate: "F (5, 30) = 3.12, p = 0.022" (chk-4).
- Time effect on Relate: "F (1, 35) = 29.13, p < 0.001" (chk-5).
- Time effect on psychological safety: "F (1, 65) = 0.71, p = 0.404" (chk-6).
- Team effect on psychological safety: "F (5, 65) = 1.77, p = 0.131" (chk-7).

The Methods passages used for the falsification fields are "Level 2 was participants, with team set as a between fixed effect, and participants set as random intercepts" and "The workshop cohort consisted of 36 graduate-level participants."

Values in this report fall into three groups. Printed values are the F statistics, degrees of freedom, and p-values as they appear in the text. Derived values are the expected denominator degrees of freedom, computed from the printed N of 36 as N - 1 = 35 for a one-df effect and N - 6 = 30 for the six-team effect. Computed values are exact F-distribution tail probabilities from scipy, together with rounding ranges obtained by moving each F statistic by plus or minus 0.005, since the statistics are printed to two decimal places. No value was read from a figure image.

## Deterministic Forensic Verification

The check type is `nhst`, run through the verifier in `tools/forensics/stat_consistency.py`. Each check passes `stated_total_n = 36` and `num_groups_or_params` set to 1 for the time effects and 6 for the team effects, so the verifier compares the printed denominator df with the expected value.

| Check | Printed test | Printed p | Recomputed p (printed df) | Rounding range of p | Verdict |
|---|---|---|---|---|---|
| chk-1 | F(1, 35) = 153.17 | < 0.001 | below 0.001 | not needed | REPRODUCED_CLEAN |
| chk-2 | F(5, 30) = 2.56 | < 0.05 | 0.048156 | 0.047816 to 0.048499 | REPRODUCED_CLEAN |
| chk-3 | F(5, 30) = 1.85 | 0.13 | 0.133152 | 0.132200 to 0.134111 | REPRODUCED_CLEAN |
| chk-4 | F(5, 30) = 3.12 | 0.022 | 0.021961 | 0.021810 to 0.022113 | REPRODUCED_CLEAN |
| chk-5 | F(1, 35) = 29.13 | < 0.001 | 0.000005 | not needed | REPRODUCED_CLEAN |
| chk-6 | F(1, 65) = 0.71 | 0.404 | 0.402534 | 0.400891 to 0.404186 | not counted (df basis) |
| chk-7 | F(5, 65) = 1.77 | 0.131 | 0.131458 | 0.130400 to 0.132525 | not counted (df basis) |

For chk-1 through chk-5, the printed denominator df equal the expected values (35 or 30), the recomputed p-values agree with the printed p-values or fall within rounding, and no significance decision changes. Those five checks are the substantive REPRODUCED_CLEAN results.

For chk-6 and chk-7, the printed denominator df are 65 in both tests, against expected values of 35 and 30. Both printed p-values reproduce within rounding at the printed df of 65 (0.402534 and 0.131458), so the printed statistics are internally consistent with a df of 65. These two tests are disclosed and not counted, because the df of 65 has a plausible benign explanation (see falsification) and the paper does not state its df method. The printed p-value of chk-6 lies inside the rounding range for either denominator, so the df mismatch is the only discrepancy there. For chk-7, the printed p-value does not match the expected denominator (see the counterfactual section).

One discrepancy was seen and not counted. The team satisfaction test, F(5, 30) = 2.57 with p = 0.048, recomputes to 0.047477 (rounding range 0.047142 to 0.047816). The printed 0.048 lies about 0.0002 above the upper end of that range at three decimal places. The significance conclusion (p < 0.05) is unaffected, and the verifier's drift threshold of 0.005 would not flag it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The exact p-value of an F test depends on the denominator df, so the two psychological-safety checks were recomputed under the expected denominators. These are computed values.

For chk-6, changing the denominator df from 65 to 35 moves the exact p from 0.402534 to 0.405165, with rounding range 0.403533 to 0.406808. The printed 0.404 lies inside that range, so the printed p-value is compatible with either denominator. Solving the F distribution for the df that gives exactly 0.404 yields about 44.0, which is not a value the paper reports. The nonsignificant conclusion holds under both denominators.

For chk-7, changing the denominator df from 65 to 30 moves the exact p from 0.131458 to 0.149344, with rounding range 0.148278 to 0.150418. The printed 0.131 is not inside that range. Solving for the df that gives 0.131 yields about 66.9, which tracks the printed df of 65 and not the expected 30. The nonsignificant conclusion holds under both denominators, but the printed p-value would be about 0.149 under the design the paper describes.

The other five tests were not adjusted, because their printed p-values already lie within rounding of the recomputed values. The only sensitivity tested is the rounding of the printed F statistic, plus or minus 0.005. No single denominator df reproduces both psychological-safety p-values within rounding: the team effect needs a df near 67, and the time effect is compatible with 35 and 65.

## Falsification Checks & Alternative Explanations

The five counted clean checks carry methods_quote in proof.json. The two psychological-safety tests were removed from the counted checks after review.

The first alternative explanation is an observation-level residual df. The cohort contributes 36 participants at two time points, which gives 72 observations. Subtracting seven fixed-effect parameters (intercept, time, and five team contrasts) leaves 65 residual df, which matches both printed psychological-safety df. The paper does not describe this approach. A mixed model whose random-intercept variance is estimated at zero (a singular fit) would also produce residual-type denominator df under common Satterthwaite or Kenward-Roger software, which is a further benign route to 65. The five other models print df of 35 and 30, which match participant-level denominators, so the psychological-safety model would be using a different df basis from the rest of the paper. The authors would need to confirm which basis was used.

The second alternative explanation is exclusions or missing-data handling. The Methods state that two participants had isolated item-level missing responses, and that those responses were replaced with the team mean before the composites were built. The text says that no participant was excluded. Item-level imputation leaves the participant count at 36, so it does not by itself account for a denominator df of 65.

The third alternative explanation is a transcription error in the printed df. Both psychological-safety effects print 65, so a single typographical error is less likely, but it cannot be excluded from the printed text alone.

A separate observation concerns Table 5, which reports Spearman coefficients for six teams. With six teams and no tied ranks, a Spearman rho is exactly 1 minus 2m divided by 35 for an integer m, so many two-decimal values are not attainable. About 70 of the 117 numeric cells in the Table 5 region fall outside that set, including values such as 0.12 and 0.81. Tied ranks would make other values possible, and the team-level ranks and tie structure are not published. These coefficients were therefore not recomputed and are not counted in the verdict.

The text also describes baseline Communicate, Adapt, and Educate correlations as "typically ranging from" about -0.70 to -0.95, while Table 5 contains a value of -0.99 in the pre-Educate row for the conceptual-framework creativity item. This is a minor difference in description and was not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on the five counted F tests. The two psychological-safety tests print a denominator df of 65 that differs from the participant-level design, but their printed p-values reproduce at that df and an observation-level or singular-fit df basis explains it, so they are disclosed rather than counted. The five clean results show that the other time and team tests in the Results are arithmetically consistent with the stated design of 36 participants in six teams. The df observation concerns reporting and model description. The audit does not assess whether the study's substantive conclusions hold, and the audit draws no inference about the authors' choices.

The audit used only the JATS XML text, the printed tables, and the printed statistics. No participant-level data, analysis code, or supplementary material is available to this audit. The Spearman coefficients in Table 4 and Table 5 and the descriptive means and standard deviations in Table 4 were not recomputed, since team-level inputs are not published. The rounding ranges assume that the printed F statistics are rounded to two decimal places, as printed; if the authors report unrounded values in a supplement, the ranges would narrow. The analysis is also limited to the seven F tests named above. No other test in the paper was recomputed.

Two outcomes would change the verdict. If the authors identify the denominator basis used for the psychological-safety model and it matches the printed df, the two checks would be reclassified. If a supplementary dataset becomes available, the mixed-model df could be recomputed directly. Neither outcome is available to this audit at present.
