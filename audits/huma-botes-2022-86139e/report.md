# Audit Report: Taking stock: A meta-analysis of the effects of foreign language enjoyment

- Work ID: `huma-botes-2022-86139e`
- Track: `humanities`
- DOI: `10.14746/ssllt.2022.12.2.3`
- PMCID: none (open-access PDF source)
- Journal: Studies in Second Language Learning and Teaching

## Target Work & Canonical Source Anchors

- `pdf_huma-botes-2022-86139e` (`oa_pdf`): `https://pressto.amu.edu.pl/index.php/ssllt/article/download/34235/29666` (SHA-256: `bb7880af4a0e1dc5b407acc456e795bab3daae57664064ec13eddd8e3f4209b8`)

The target is a random-effects meta-analysis by Botes, Dewaele and Greiff (2022). It reports 56 studies contributing k = 96 effect sizes and a stated total of N = 28,166 participants. Four relationships with foreign language enjoyment (FLE) are pooled: anxiety (FLA, k = 46), willingness to communicate (WTC, k = 13), academic achievement (k = 28), and self-perceived achievement (k = 9). The audit used the cached open-access PDF, which runs 28 pages. Page numbers below refer to PDF pages. Table 3 appears on page 16.

## Audited Claims & Verbatim Quotes

The following printed statements were selected for recomputation. Each quote was extracted with the desk quote tool.

1. FLE and FLA (page 10): "The results were statistically significant ( Z = -12.26, p < .001)."
2. Moderator, average age and self-perceived achievement (page 14): "Average age was shown to moderate the relationship between FLE and self-perceived achievement (Slope = -.026, Z = -3.74, p < .001)."
3. FLE and academic achievement (page 12): "academic achievement resulted in a moderate positive correlation of r = .30 (k = 28, N = 8,899) with a 95% confidence interval of r = .24 to r = .37 (see Figure 5)."
4. Method (page 9): "a random effects model with maximum likelihood estimation was used, with heterogeneity assumed across studies."
5. Moderator method (page 10): "a random-effects meta-regression with a restricted maximum likelihood estimator."

## Deterministic Forensic Verification

Three checks are sealed in proof.json.

- chk-1 (`nhst`, z test): printed Z = -12.26 with reported p < .001. The recomputed two-sided p is 1.5 x 10^-34 (derived). Reproduced.
- chk-2 (`nhst`, z test): printed Z = -3.74 for the age moderator with reported p < .001. The recomputed two-sided p is 1.84 x 10^-4 (derived). Reproduced.
- chk-3 (`regression_consistency`): printed point estimate r = .30 with 95% CI [.24, .37]. The estimate lies inside the interval and the interval is consistent with the stated level. Reproduced. No t statistic was passed to this check; the check tests only that the printed estimate and interval are mutually consistent at the stated level.

Values in this report are of three kinds. Printed values are the r, CI, Z, p, Q, I2, tau2, k and N values taken from the text, tables and forest-plot labels. Derived values are the two-sided p values, the rounding-bound ranges, the CI-derived standard errors, the WTC study-level pooling and the I2 values recomputed from Q. Figure-read values are none; no value was estimated from a figure image. The study rows of Figure 4 (WTC) appear in the PDF text layer. The study rows of Figures 3, 5 and 6 are image-only, so they were not used.

The printed pooled intervals and the Figure 4 study intervals are symmetric about their point estimates to within two-decimal rounding (for example .48 [.38, .58] and 0.74 [0.57, 0.92]). The analysis is therefore taken to have been run on the scale printed in the plots, with no back-transformation of the interval. Rounding-bound ranges were computed for each printed pooled Z, assuming the printed estimate and CI bounds are rounded to two decimals and that Z = estimate / SE with SE = (upper - lower) / 3.92. The FLA range is |Z| in [10.87, 13.72], which contains 12.26. The WTC range is [8.87, 10.01], which contains 9.30. The academic achievement range is [8.26, 9.96], which contains 9.02. The self-perceived achievement range is [5.19, 5.99], which contains 5.67.

Forest-plot recomputation for WTC used the 13 study rows in Figure 4, each standard error taken as (upper - lower) / 3.92 on the printed scale. Cochran Q is 254.03 with df = 12; a sampled rounding range (20,000 draws, each printed value shifted within plus or minus 0.005) runs from 223.1 to 289.8 and contains the printed 252.12. The maximum-likelihood tau2, matching the stated estimator, is 0.0309 (printed .031). The resulting random-effects estimate is 0.482 with CI [0.381, 0.584] and Z = 9.29 (printed .48 [.38, .58], Z = 9.30). The Higgins-Thompson I2 from that tau2 is 92.2% (printed 92.11%). The WTC pooled result and its heterogeneity statistics therefore reproduce from the printed study rows. An earlier pass that applied atanh to the printed values gave Q = 111.22 and an apparent Z mismatch; that transform is not supported by the symmetric printed intervals and is not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for each pooled effect. The printed estimate and CI give a standard error on the printed scale. That standard error gives a recomputed Z, which is compared with the printed Z and its p value.

The scale choice matters. If the printed values are treated as correlations and passed through atanh before pooling, the WTC Q falls to 111.22 and the WTC Z range excludes 9.30. Taken on the printed scale, all four pooled Z values and the WTC heterogeneity statistics reproduce. The paper labels the pooled values as r but does not state whether the plots show raw correlations or untransformed Fisher z values; the audit makes no claim on that point, and the reproduction above does not depend on it.

Sensitivity to rounding does not change any decision. The FLA and academic achievement Z values stay far above the .001 threshold across their full rounding ranges. The two-sided p values for the FLA and moderator tests are 1.5 x 10^-34 and 1.84 x 10^-4, so the reported significance decisions hold under any plausible rounding. A one-tailed reading would make both p values smaller, so it does not change these decisions either.

## Falsification Checks & Alternative Explanations

Discrepancies recorded but not counted as findings:

- I2 against Q for the other three analyses. Under the Q-based formula (Q - df) / Q, the values are 90.67% for FLA (printed 91.54%), 86.94% for academic achievement (printed 87.50%) and 84.84% for self-perceived achievement (printed 83.25%). For WTC the tau2-based Higgins-Thompson I2 reproduces the printed value (above), so the printed I2 values are consistent with that formula rather than the Q-based one. Testing it for the other three analyses requires per-study variances that are image-only.
- WTC sample size. Section 4.3 and Table 1 give N = 5,466. The Discussion and Table 3 give N = 4,556.
- Self-perceived achievement sample size. Section 4.5 gives N = 4,556. Table 3 gives N = 4,810.
- Mean participants per study. The text reports M = 512.11 with N = 28,166 across 56 studies. The printed mean equals 28,166 / 55, while 28,166 / 56 = 502.96. The mismatch disappears under a 55-study denominator that the paper does not disclose.
- Gender totals. The text gives 16,360 female and 10,960 male participants, which sum to 27,320 against the stated 28,166. The gap of 846 is not explained in the text.
- Learning-context totals. The text reports 11,978 school pupils, 9,100 university learners and 991 independent-school learners, which sum to 22,069. The text describes the remaining participants as these two groups, so the gap of 6,097 is not explained.
- Study flow and grey literature. The flow counts (762 - 96 = 666; 666 - 469 = 197; 53 + 3 = 56) and the 7 of 56 (12.5%) grey-literature share reconcile.
- Typesetting. The WTC heterogeneity is printed as "Q(12) = 252,12", with a comma in place of the decimal point.

Alternative explanations considered. The WTC sample-size mismatch could be a transcription slip (5,466 and 4,556 share the same digits), and the self-perceived achievement figure of 4,556 in Section 4.5 may repeat that slip. The gender and context gaps could reflect unreported participant characteristics or a different subset, but the paper does not state either. The sample-size differences could reflect different analysis subsets, but none is disclosed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the three sealed checks only. Those checks test printed z statistics against their p values and one printed correlation against its CI. The WTC forest-plot recomputation is reported as supporting context, not as a sealed check. The verdict does not endorse the sample sizes or the descriptive counts listed above. The OSF data folder linked in the paper was not retrieved. Without the per-study data for Figures 3, 5 and 6, the heterogeneity statistics for FLA, academic achievement and self-perceived achievement cannot be recomputed. The WTC forest plot was the only study-level set available in the text layer. This report makes no assertion about how the discrepancies arose. It records only printed values, deterministic recomputations from those values, and the discrepancies noted above.
