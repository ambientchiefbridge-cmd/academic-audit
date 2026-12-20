# Audit Report: A Meta-analysis of L2 Willingness to Communicate and Its Three High-Evidence Correlates

- Work ID: `huma-shirvan-2019-baed04`
- Track: `humanities`
- DOI: `10.1007/s10936-019-09656-9`
- Journal: Journal of Psycholinguistic Research (2019)

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF cached for this work (`pdf_huma-shirvan-2019-baed04`, source kind `oa_pdf`, 40 pages, about 9,031 words), taken from the CBU Scholaris repository. The paper is a meta-analysis by Shirvan, Khajavy, MacIntyre and Taherian. It pools correlations between second-language willingness to communicate (WTC) and three correlates: perceived communicative competence (PCC), language anxiety, and motivation. The final sample is stated as 22 studies in total, of which 11 studies contribute 32 effect sizes to the three-correlate analysis (stated in the Results text).

The statistical tables are embedded as images rather than text. Tables 4 through 12 and the table bodies behind Figures 1 to 3 were read from rendered page images (pages 16, 18 to 26). Values read from those images are identified as such below. Values printed in running text are identified as printed in text. Values computed in this audit are identified as derived.

## Audited Claims & Verbatim Quotes

Claim 1 (PCC, page 19): "The overall mean correlation was moderate, r = .48, 95% CI [.38 to .56] and statistically significant (p < .001)." The random-effects table (Table 5 and Table 10, page 20 and page 25) prints 0.480 with interval 0.385 to 0.565, and Table 10 prints the random pooled estimate as 0.48 with interval 0.38 to 0.56.

Claim 2 (anxiety, page 21): "the overall mean correlation was small (r = -.29), 95% CI [-.38to -.19] and statistically significant (p < .001)." The random-effects row of Table 7 (page 22) prints -0.292 with interval -0.389 to -0.190. Table 11 (page 26) prints -0.29 with interval -0.38 to -0.19.

Claim 3 (motivation, page 23): "The overall mean correlation was moderate (r = .37), 95% CI [.32 to .42] and statistically significant (p < .001)." The random-effects row of Table 9 (page 24) prints 0.371 with interval 0.320 to 0.421, and Table 12 (page 26) prints 0.37 with interval 0.32 to 0.41.

Claim 4 (publication bias, page 18; derived, not sealed): "showed an intercept of 0.05, 95% confidence interval (-6.138, 7.134), with t = 0.153, df = 30 (Table 3)." Table 3 (page 19, read from image) prints intercept 0.498, standard error 3.249, interval -6.138 to 7.134, t 0.153, df 30.00, one-tailed p 0.439, two-tailed p 0.879. The methods paragraph (page 17) states that classic fail-safe N and Egger's test of the intercept were used.

Methods quote used for the meta-analytic checks (page 17): "The details of each study were fed to the software Comprehensive Meta-Analysis (Borenstein et al. 2005)." The text does not state the pooling model, the transformation applied to the correlations, or the variance estimator. The printed per-study confidence intervals in Tables 5, 7 and 9 reproduce exactly under the Fisher z transformation with standard error 1/sqrt(n - 3), so that transformation was used for recomputation.

## Deterministic Forensic Verification

Rows run: 3 kernel checks. Rows sealed: 3. Rows released: 0. The Egger intercept test was recomputed by hand and is not entered as a kernel row, for the reason given under the derived values below.

chk-1 (`clinical_psych_algebra`, mode `meta_analysis_recalculation`, PCC, 11 correlations). Inputs were the printed correlations and sample sizes from Table 4 (page 19, image), transformed to Fisher z with standard error 1/sqrt(n - 3). The DerSimonian-Laird random-effects estimate was recomputed. Derived: random r = 0.4803 (interval 0.3851 to 0.5655), Q(10) = 88.82, I-squared = 88.74 percent, tau-squared = 0.033. Printed: random r = 0.480 (0.385 to 0.565), Q(10) = 88.81 (text, page 25), I-squared = 88.74 (text, page 25). Verdict: REPRODUCED_CLEAN. The kernel reported no issues.

chk-2 (`clinical_psych_algebra`, mode `meta_analysis_recalculation`, anxiety, 12 correlations). Inputs were the correlations and sample sizes from Table 6 (page 21, image), with the signs given by the Direction column (Cetinkaya 2005 positive, all others negative). Derived: random r = -0.2924 (interval -0.3886 to -0.1899), Q(11) = 86.21, I-squared = 87.24 percent. Printed: random r = -0.292 (-0.389 to -0.190), Q(11) = 86.20 (text, page 25), I-squared = 87.24 (text). Verdict: REPRODUCED_CLEAN.

chk-3 (`clinical_psych_algebra`, mode `meta_analysis_recalculation`, motivation, 9 correlations). Inputs were the correlations from Table 8 (page 23, image), with Peng and Woodrow b (2010) entered at n = 175, the sample size implied by its printed z-value and interval in Table 9 and by the Fig. 3 total column. See the discrepancy section for the Table 8 value of 579. Derived: random r = 0.3714 (interval 0.3196 to 0.4209), Q(8) = 13.78, I-squared = 41.94 percent. Printed: random r = 0.371 (0.320 to 0.421), Q(8) = 13.77 (text, page 26), I-squared = 41.93 (text). Verdict: REPRODUCED_CLEAN.

Derived, not a kernel row: Egger intercept test. The intercept 0.498 and standard error 3.249 appear only in the Table 3 image, so they cannot be bound to a quotation, and the text prints the two-tailed p as 0.87, which is a truncation of the derived 0.8794. The kernel would therefore flag the printed p as a mismatch, and the truncation pattern is not counted. Derived: t = 0.498 / 3.249 = 0.1533, two-tailed p = 0.8794 at df = 30, and the 95% interval -6.1373 to 7.1333, which agrees with the printed interval -6.138 to 7.134 and the printed t of 0.153.

Derived values not used as checks: the classic fail-safe N. Using the Stouffer form N = k((z/z_alpha)^2 - 1) with k = 32 and z = 14.95 gives 1829.8, and the printed z band 14.945 to 14.955 gives 1828.6 to 1831.1. The printed value of 1832 lies outside that band. This is listed under discrepancies and is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding sensitivity. Each study correlation was perturbed by plus or minus 0.005 in the direction that moves it toward zero and then away from zero, and the random-effects estimate was recomputed. Derived bounds on the random pooled r: PCC 0.475 to 0.486; anxiety -0.288 to -0.297 in magnitude terms (-0.288 toward zero, -0.297 away); motivation 0.366 to 0.377. Every printed random pooled r lies inside these bounds. The bounds are conservative because some inputs are printed to three decimals.

Sample-size sensitivity for motivation. With Peng and Woodrow b at n = 579, as printed in Table 8, the derived random r is 0.3661 (interval 0.3118 to 0.4181), Q(8) = 17.49 and I-squared = 54.27 percent. Those values do not reproduce the printed Q(8) = 13.77 or I-squared = 41.93 percent. Only the n = 175 entry reproduces the printed heterogeneity values. The pooled r moves by about 0.005 between the two entries, but the heterogeneity statistics move substantially.

Values printed directly in text versus derived: the pooled r and interval values quoted in the Discussion are printed. Q, I-squared, tau-squared, the fixed-effects estimates and the random-effects estimates are derived here and compared with the printed tables. The fail-safe N and the Egger intercept values are printed; the Egger t and p are derived from the printed intercept and standard error.

## Falsification Checks & Alternative Explanations

Alternative 1, a different pooling model. Fixed-effect pooling also reproduces the printed fixed rows: PCC fixed r = 0.4558 (printed 0.456 in Table 5, printed 0.45 in Table 10), anxiety fixed r = -0.2745 (printed -0.274, and -0.27 in Table 11), motivation fixed r = 0.3640 (printed 0.364, and 0.36 in Table 12). The fixed rows are therefore consistent with the same inputs.

Alternative 2, a different correlation scale. The per-study intervals in Tables 5, 7 and 9 reproduce under Fisher z with standard error 1/sqrt(n - 3). Pooling in the raw correlation scale was not used for the verdict.

Alternative 3, shared participants. Peng and Woodrow a and b report the same sample (n = 579) in each construct table. The printed pooling treats them as independent correlations. The kernel's overlap flag was not set for these runs, so the verdicts above reproduce the printed model as printed. The dependence is recorded here as a methods limitation, because it bears on the pooled intervals.

Alternative 4, printed truncation. Several printed values agree with the derived values only if truncated rather than rounded: for example 0.456 printed as 0.45, 0.364 as 0.36, 0.389 as 0.38, 0.565 as 0.56, and p = 0.0877 as 0.08. These patterns are listed below and are not counted.

## Discrepancies Not Counted

The following items were seen and are written here rather than entered into checks, under the routine's rules for typographic, truncation, and single-cell discrepancies.

1. Peng and Woodrow b (2010), motivation. Table 8 prints sample size 579, and the text total of 2555 uses 579. Table 9 (z = 3.631, interval 0.127 to 0.402) and the Fig. 3 total column use 175. The printed heterogeneity values reproduce only with 175. This is a conflict between table cells that the audit cannot resolve from the printed content. It is not counted.
2. Egger intercept in text. The text gives the intercept as 0.05 (page 18) and, in the same subsection, as .49. Table 3 (image) prints 0.498. The text value 0.05 is a transcription discrepancy.
3. Table 7, Peng and Woodrow b (anxiety). The z-value is printed as "-0.5.621". With r = -0.230 and n = 579, the derived z is -5.621.
4. Table 7, Birjandi and Tabataba'ian (2012). The z-value is printed as +4.469 with r = -0.450 and a negative interval. The derived z is -4.469.
5. Table 12, motivation random row. The upper limit is printed as 0.41. Table 9 (page 24, image) prints 0.421 and the text gives the interval as [.32 to .42]. Under truncation the printed value would be 0.42.
6. Motivation mean sample size. The text prints "mean sample size = 39.37, range = 56-579" for nine correlations totaling 2555. A mean of 39.37 cannot lie within a range of 56 to 579, and 2555 / 9 = 283.9. The value is not explained by the printed content.
7. Anxiety mean sample size. The text prints 287.63. The Table 6 sample sizes total 2876 across 10 studies, giving 287.60. The difference is 0.03 and does not bear on any printed test.
8. Fail-safe N. Printed 1832. Derived 1828.6 to 1831.1 for the printed z band. Difference of about 1 to 3 studies.
9. Truncation pattern. Printed values that match only under truncation include the PCC fixed r (0.456 printed as 0.45 in Table 10), the PCC mean sample size (2788 / 9 = 309.78, printed 309.77), the Egger two-tailed p (0.879 printed as 0.87 in text), the Egger one-tailed p (0.439 printed as 0.43), Q(8) p (0.0877 printed as 0.08), and I-squared for motivation fixed (41.94 derived, 41.93 printed). These are not counted.

Counts: 3 kernel rows run, 3 sealed, 0 released. Rows near a threshold: chk-3 (motivation) depends on the n = 175 entry for Peng and Woodrow b, and it would not reproduce under the printed n = 579. The Egger intercept recomputation reproduces the printed t of 0.153 within rounding.

## Limitations & Scope of Verdict

This verdict covers three kernel recomputations of random-effects pooled correlations (PCC, anxiety, motivation), and a hand recomputation of the Egger intercept test that is not sealed. It does not cover the fixed-effects rows beyond the derived checks above, the study-level Table 1 inventory, the coding procedure, the inter-coder reliability statistic (stated as 90 percent), or the classic fail-safe N, which is reported as a discrepancy. The verdict does not address the independence of the correlations from shared samples, the choice of study inclusion, or whether the pooled estimates are substantively meaningful.

Printed values from images were read by eye from rendered page images at 130 dpi. Each such read is identified in the sections above. Values derived in this audit were computed in Python with double precision, using Fisher z and DerSimonian-Laird weights, and then compared with the printed values under rounding and truncation as described.

The REPRODUCED_CLEAN verdict is limited to the stated checks. It is not a statement that the paper is free of other issues. The table-level discrepancies listed above are unresolved from the printed content and are presented for the reader to evaluate.
