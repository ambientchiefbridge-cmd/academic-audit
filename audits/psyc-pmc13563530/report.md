# Audit Report: Biphasic acclimation for simultaneous wide-field fluorescent Ca2+ imaging and fMRI of awake mice.

- Work ID: `psyc-pmc13563530`
- Track: `psych-behavior`
- DOI: `10.1162/imag.a.1357`
- PMCID: `PMC13563530`
- Journal: Imaging neuroscience (Cambridge, Mass.)

## Target Work & Canonical Source Anchors

The audited source is the PMC full-text JATS XML for PMC13563530 (`pmc_pmc13563530`, SHA-256 `884044c76cb65158220e5d2b8140cd1d88027aaec3f25226293b6bcd89357629`). The paper reports a longitudinal protocol in which mice were imaged with simultaneous wide-field Ca2+ imaging (WF-Ca2+) and fMRI, first under isoflurane anesthesia at 4 and 6 months and then awake at 9 and 12 months. Supplementary tables and figures were not retrieved; the checks below use the main text, Table 1 and the printed statistics in the Results.

The sample flow is stated in the text and reconciles on the printed counts. Eleven pups received the viral vector; two were excluded for hydrocephalus at 4 months, two died between 6 and 9 months and one was euthanized before 9 months, which leaves six mice (five awake and one anesthetized) at 9 months. The final multimodal datasets are 4 months, N = 9 (n = 27 runs); 6 months, N = 8 (n = 24); 9 months awake, N = 4 (n = 9); and 12 months awake, N = 4 (n = 12). The MRI-only anesthetized cohorts are N = 6 (n = 18) at 9 months and N = 4 (n = 12) at 12 months. Each of these sums matches the printed run counts (three runs per mouse, with the stated exclusions). These count reconciliations are consistent. They are count-only sums and do not serve as substantive checks.

## Audited Claims & Verbatim Quotes

The Results report 34 F statistics from linear mixed-effects models (fitlme). Each one prints its numerator and denominator df as subscripts, for example: "network × hemisphere (F 3,264 = 3.57, p = 0.015)". Each of the 34 rows was recomputed from its printed F, df and p. The sealed checks quote the sentence in which the statistic is printed. The methods quote used for every sealed check is the methods sentence stating that "edge-wise connectivity values were analyzed using linear mixed-effects models ( fitlme , MATLAB R2021b)".

Table 1 lists brain regions by comparison category and prints no counts, percentages or test statistics, so it supplies no check. The abstract prints no numeric statistic. The text gives "83%" for the share of high-quality awake 12-month WF-Ca2+ runs; 10 of 12 runs gives 83.3 percent, which rounds to the printed value (derived). The phrase "> 81%" for fMRI runs has no printed denominator and is not testable.

## Deterministic Forensic Verification

The F-test rows were checked with the `nhst` kernel and, separately, by hand from the printed values.

Rows run: 34 printed F statistics (test type F, df printed, p printed). Sealed: 10 passing `nhst` checks, one per row, all reproducing their printed p to the printed precision. Passing by hand but not sealed: 10 further rows, which are left unsealed under the limit of ten passing rows per check type. Not testable at printed precision: 12 rows with printed p below 1e-12. Not reproduced at printed precision: 2 rows (listed below). Sealed checks total 10 substantive checks.

Sealed rows (kernel `nhst`, printed F and df, printed p, half-unit tolerance on p and on F): WF-Ca2+ 9 m network × hemisphere, F(3,264) = 3.57, p = 0.015; WF-Ca2+ 9 m state × hemisphere, F(1,264) = 15.62, p = 9.9326e-05; WF-Ca2+ 12 m state, F(1,288) = 5.36, p = 0.02; WF-Ca2+ 12 m network × hemisphere, F(3,288) = 4.29, p = 0.006; WF-Ca2+ 12 m three-way, F(3,288) = 4.12, p = 0.007; fMRI 9 m network × hemisphere, F(3,264) = 5.47, p = 0.0011681; fMRI 12 m network × hemisphere, F(3,288) = 6.97, p = 0.00015271; fMRI 12 m three-way, F(3,288) = 3.67, p = 0.012761; 9 m vs 4 m hemisphere, F(1,462) = 15.36, p = 0.0001; 4 m vs 12 m hemisphere, F(1,504) = 22.00, p = 3.5142e-06.

Passing by hand, not sealed: WF-Ca2+ 12 m state × hemisphere, F(1,288) = 26.71, p = 4.4275e-07; fMRI 9 m network main effect, F(3,264) = 14.15, p = 1.4093e-08; fMRI 9 m three-way, F(3,264) = 16.99, p = 4.0364e-10; fMRI 12 m network main effect, F(3,288) = 18.04, p = 9.339e-11; fMRI 12 m state × network, F(3,288) = 10.73, p = 1.0451e-06; 9 m vs 4 m hemisphere × network, F(6,462) = 3.78, p = 0.001; 4 m vs 12 m state, F(1,504) = 35.6, p = 4.5659e-09; 4 m vs 12 m state × hemisphere, F(1,504) = 45.85, p = 3.5613e-11; 4 m vs 12 m hemisphere × network, F(6,504) = 5.41, p = 1.9386e-05; 4 m vs 12 m three-way, F(6,504) = 7.81, p = 4.712e-08.

Rows near or at a threshold: fMRI 9 m network × hemisphere (p printed to 7 decimals) and WF-Ca2+ 9 m network × hemisphere (p = 0.015 against a derived 0.01464) sit inside the printed-precision bounds. The 12 rows with printed p below 1e-12 (for example WF-Ca2+ 9 m network main effect, p = 2.6414e-16; fMRI 9 m hemisphere main effect, p = 4.335e-18; 4 m vs 12 m network main effect, p = 9.3029e-30) cannot be tested at printed precision, because an upper-tail value computed as one minus the cumulative distribution has an absolute error near 1e-16. These rows are therefore left out of the evidence in both directions. The nhst kernel adds an absolute 1e-12 term to its p tolerance, so any verdict it gives for these rows is not relied on.

Rows that do not reproduce at printed precision and are left unsealed: (1) fMRI 9 m state × network, F(3,264) = 16.57, printed p = 6.8875e-10. The printed F and df give 6.7972e-10 (derived), and the F value that reproduces the printed p at df 264 would be 16.559 (derived). A df2 change alone cannot close the gap (it would need df2 = 262.6, derived). A common epsilon of 0.9993, applied to both df (df1 = 2.998, df2 = 263.8, derived), reproduces the printed p at F = 16.57; the epsilon range for the F rounding interval 16.565 to 16.575 is 0.9989 to 0.9996 (derived). The paper states no correction for these models, and the methods mention a Greenhouse-Geisser correction only for body weight, but the printed p is consistent with a sphericity-type rescaling, so the row is not sealed as a finding. (2) fMRI 12 m state, F(1,288) = 53.64, printed p = 2.4163e-12. The printed p differs from the derived 2.4256e-12 at F = 53.64 with df 288 by about 0.4 percent. It is reproduced only if the denominator df is 288.24 to 288.49 (derived across the F rounding interval), which is a fractional df that rounds to the printed 288. The paper does not state a fractional df, so the row is not sealed.

Other reconciliations: the retained and censored frame means for awake sessions are printed as 214.9 + 120.1 = 335.0 at 9 months and 244.3 + 90.7 = 335.0 at 12 months, with identical SDs (38.2 and 37.3) for each pair. The methods state 334 volumes per run and the Results state "of 334" for anesthetized sessions. Both means sum to 335.0 rather than 334. No kernel check takes two printed means against a total, so this gap is reported and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row, the printed F (rounded to two decimals) gives an F interval of plus or minus 0.005, and that interval maps to an upper-tail p range through the F distribution with the printed df (derived). The printed p carries its own half unit at its printed decimal place. The sealed rows have printed p values between about 3e-6 and 2e-2, so these half-unit bounds are narrow and the derived ranges overlap the printed values in every case. For WF-Ca2+ 9 m network × hemisphere, the derived p range is 0.014541 to 0.014735, which contains the printed 0.015 once its half unit of 0.0005 is added. For WF-Ca2+ 12 m state, the derived range is 0.021247 to 0.021367, which contains the printed 0.02 with its half unit of 0.005.

Sensitivity to the printed df: each sealed row uses the printed df, and no alternative denominator was needed for any sealed row. The rows that do not reproduce need either a different denominator df (for the 12-month state row, a fractional df between 288.24 and 288.49) or an epsilon rescaling of both df (for the state × network row, epsilon near 0.9993). Neither mechanism is stated in the paper, so both rows remain unsealed.

## Falsification Checks & Alternative Explanations

The methods describe linear mixed-effects models (fitlme, MATLAB R2021b) with Mouse as a random effect, and the printed F statistics are the fixed-effect tests. The paper states a Greenhouse-Geisser correction only for the body-weight repeated-measures ANOVA and Bonferroni or Benjamini-Hochberg adjustments for other families. It does not state that the fixed-effect F tests were corrected or left uncorrected.

Alternative explanations were tested as follows. (a) Unstated fractional denominator df: this explains the 12-month fMRI state row (df2 288.24 to 288.49) and does not explain the 9-month state × network row, which needs df2 of 262.6 with df1 fixed at 3. (b) Epsilon rescaling: this explains the 9-month state × network row (epsilon 0.9993) and is not stated in the paper. (c) Multiplicity correction: a Bonferroni or Benjamini-Hochberg adjustment would raise the printed p, but the printed p is only 1.3 percent above the uncorrected value for the state × network row, and no integer multiplier reproduces that ratio. (d) Rounding of F to two decimals: this does not close either gap, because the needed F values fall outside the 16.565 to 16.575 and 53.635 to 53.645 intervals. (e) Model df printed as integers: all sealed rows use printed integer df, which reproduce the printed p.

The sealed checks use only the methods sentence on the linear mixed-effects model as the falsification quote, as required for a REPRODUCED_CLEAN verdict.

## Limitations & Scope of Verdict

The verdict covers the ten sealed F-test checks against their printed F, df and p. It does not certify the paper. Untested items include: the 12 rows with printed p below 1e-12; the 10 passing rows left unsealed under the per-check-type limit; the t-tests on connectivity edges (printed only as value maps); the Kruskal-Wallis, Levene and Kolmogorov-Smirnov results, whose statistics are not printed; the permutation p values; the Benjamini-Hochberg adjusted p values; and the 83 percent and "> 81 percent" run shares, beyond the one derived check. Supplementary Tables S1 and S2 and the supplementary figures were not retrieved, so statements that rely on them are not checked. The two rows that do not reproduce at printed precision and the frame-count gap of 335.0 against 334 are reported here and are not sealed as findings, because the rules for sealing them require a stated correction or a kernel check that does not exist for sums of means. Two discrepancies that are deterministic at printed precision therefore remain open for review.
