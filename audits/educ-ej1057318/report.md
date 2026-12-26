# Audit Report: Turkish Adaptation of the Gratitude Questionnaire

- Work ID: `educ-ej1057318`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Eurasian Journal of Educational Research

## Target Work & Canonical Source Anchors

- Source: `pdf_educ-ej1057318` (`oa_pdf`), `https://files.eric.ed.gov/fulltext/EJ1057318.pdf` (SHA-256: `d64df9d7a0fb0ffd97db7dc9c7d4c073278dd9ed0556f209d5a0f6914382bd32`). The text was read from the cached 17-page PDF. Supplementary files, raw data and the CFA path figure were not retrieved, so Figure 1 was not read.
- Design: a psychometric validation study of a five-item Turkish version of the Gratitude Questionnaire in undergraduates at one faculty (N = 859; age M = 20.23, SD = 1.77; 541 female, 317 male, one student without a reported gender). Analyses are exploratory and confirmatory factor analysis, Pearson correlations with positive affect, negative affect, optimism and satisfaction with life (Table 1), item means and corrected item-total correlations (Table 2), Cronbach's alpha, and a four-week test-retest in a sub-sample of 51.
- The Turkish summary on pages 15 to 17 repeats the same printed values, so each value was compared with both versions.

## Audited Claims & Verbatim Quotes

- Fit indices (page 9): "the five-item GQ with a sample of Turkish undergraduates" is reported with "[GFI=0.97, CFI= .94, AGFI=0.90, SRMR = 0.04, RMSEA=0.10]". The same values appear in the abstract (page 2) and the Turkish summary (page 17), where the chi-square is printed as 76.25 with df = 5.
- Sample (page 5): "A total of 859 undergraduate students (mean age= 20.23, SD= 1.77)".
- Gender split (page 5): "The sample included 541 females (mean age = 20.60, SD = 2.01) and 317 males (mean age = 20.02, SD = 1.57). One student did not report gender."
- Concurrent validity (page 9): "GQ scores was found to be significantly related to PA score (r = .27, p < .01), NA score (r = -.18, p < .01), LOT score (r = .40, p < .01), and SWLS score (r = .39, p < .01)."
- Reliability (page 10): "Cronbach's alpha for the five-item Turkish version of the GQ was .77. The four-week test-retest variability of the GQ, based on a sub-sample (n = 51) of the total sample, was .66 (p < .01)."
- Sample overlap (page 12): "the present study was limited to conducting both confirmatory and exploratory factor analyses of the same sample." This sets the CFA sample equal to the full N = 859 sample.

## Deterministic Forensic Verification

Thirteen kernel checks were run and all 13 were sealed: two failing checks (FINDING_CONFIRMED level) and eleven passing checks.

1. **CFA RMSEA (chk-cfa-rmsea-recompute, PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY).** Printed chi-square 76.25, df 5, N 859, RMSEA printed 0.10. Recomputed RMSEA is 0.1289 with the N-1 denominator and 0.1288 with N. The gap is 0.029, above the kernel tolerance of 0.015 for a two-decimal value.
2. **Age mean and SD against gender groups (chk-age-gender-subgroup-mean-sd, RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY).** The female and male groups (541 and 317) give a weighted mean of 20.386 over 858 students. The printed overall mean is 20.23 over 859. The gap of 0.156 exceeds the two-half-unit allowance of 0.01. The pooled SD implied by the groups lies between 1.874 and 1.885, against the printed 1.77. The kernel flags the n sum (858 against 859), the mean and the SD.
3. **Table 1 correlations (nine checks covering ten cells, all REPRODUCED_CLEAN).** The ten cells are GQ5-PA, GQ5-NA, GQ5-LOT, GQ5-SWLS, PA-NA, PA-LOT, PA-SWLS, NA-LOT, NA-SWLS and LOT-SWLS. NA-LOT (-.50) and LOT-SWLS (.50) share the same magnitude and N (852), so they are tested once (chk-r-na-lot-lot-swls). Each r is tested for two-tailed significance with df = N - 2, using the smaller of the two column N values because the pairwise N is not printed. The printed minus sign sits in a separate glyph, so each r is run on its magnitude; the two-tailed p depends only on |r|. Each printed "**" footnote (p < .01) is consistent with the recomputed p. The smallest computed p is near 1e-7 (r = .18) and the largest near 1e-55 (r = .50).
4. **Test-retest (chk-r-test-retest, REPRODUCED_CLEAN).** r = .66 with n = 51 gives df = 49 and a two-tailed p near 1.4e-7, consistent with the printed p < .01.
5. **Correlation matrix feasibility (chk-table1-correlation-psd, REPRODUCED_CLEAN).** The five-variable matrix from Table 1 (GQ5, PA, NA, LOT, SWLS) is positive semi-definite. Its eigenvalues are 0.398, 0.568, 0.734, 0.866 and 2.435, all positive.

Hand checks that were not sealed:

- Cronbach's alpha. The five printed item SDs (1.67, 1.72, 1.72, 1.74, 1.61) and the GQ5 total SD of 6.12 give alpha = 0.772, consistent with the printed .77. The kernel alpha mode needs a mean inter-item correlation, which the paper does not print, so this is not a sealed check.
- Item means against the total mean. The five printed item means sum to 25.49, against a printed GQ5 mean of 25.47. The 0.02 difference is inside the combined rounding tolerance of 0.03.
- Explained variance. The five printed loadings (.86, .85, .52, .70, .66) give 53.16% of variance, with a range of 52.45% to 53.88% across loading rounding. The printed 53.27% lies inside that range.
- Gender counts. 541 + 317 + 1 = 859, matching the printed total.
- Grade percentages. 27.9 + 28.2 + 23.9 + 20.0 = 100.0. The integer counts 240, 242, 205 and 172 reproduce these four percentages and sum to 859, but the paper prints no grade counts, so this is a consistency observation only.
- Text against tables. The four correlations in the text (.27, -.18, .40, .39), the alpha (.77) and the test-retest (.66) match Table 1 and page 10.

Values that could not be tested from the printed text: Bartlett's chi-square of 1454.08 and KMO of .71 need the six-item correlation matrix, which is not printed. CFI (.94), GFI (.97), AGFI (.90) and SRMR (.04) need the baseline model chi-square and the residual matrix, which are not printed. The item-total correlations in Table 2 and the subscale alphas for PA (.79), NA (.80), LOT (.72) and SWLS (.83) have no printed inputs that would allow recomputation. The test-retest sub-sample has mean age 18.25 (SD .66) against 20.23 for the full sample. The paper does not say how the sub-sample was drawn, so this is not a deterministic conflict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The first failing check asks which RMSEA the printed fit statistics produce. With chi-square 76.25 and df 5, the RMSEA equals 0.10 only when N is about 1,426 under the N-1 denominator. At the printed N of 859 it is 0.129. Across plausible sample sizes from 800 to 859 it ranges from 0.133 to 0.129, so the printed value cannot be recovered by changing the denominator. The statement that the five-item model "fit ... better" therefore depends on a fit index that the printed statistics do not reproduce.

The second failing check asks which overall age mean is consistent with the gender groups. The 858 students with a reported gender sum to 17,490.9 years (541 × 20.60 + 317 × 20.02). The printed overall mean of 20.23 over 859 students implies a total of 17,377.6 years. The difference of 113.4 years would have to be the age of the one student without a reported gender, which is impossible. Exchanging the two group sizes would reconcile both the mean and the SD (see the falsification section). The pooled SD implied by the two groups is 1.874 to 1.885 (N-1 denominator, rounding bounds), against the printed 1.77.

The printed correlations are internally consistent. Each r with df = N - 2 gives a p value well below the printed .01 threshold, so the stars are not affected by the choice of column N.

## Falsification Checks & Alternative Explanations

RMSEA. Three benign alternatives were rerun through the kernel. Using N = 859 gives 0.129. Using N = 858 (students with a reported gender) gives 0.129. Using N = 851 gives 0.129, and N = 800 gives 0.133. The kernel applies both N - G and N denominators, and both give the same rounded result. The df of 5 is the value expected for a one-factor model with five congeneric indicators (15 unique moments minus 10 free parameters), so the printed df is not an unstated adjustment. The one benign alternative that was not rerun is a robust or scaled chi-square: the paper does not name the estimator, and if the printed chi-square were a scaled statistic the RMSEA would differ. This is the main assumption behind the finding.

A second alternative was tested by hand. The paper used LISREL 8.30, which can report one chi-square (minimum fit function) and compute RMSEA from another (normal theory weighted least squares). An RMSEA that rounds to 0.10 needs a chi-square between 43.7 and 52.3. Under maximum likelihood, the second chi-square can be recovered from the GFI: it equals (N - 1)/2 x 5 x (1/GFI - 1) for five items. The printed GFI of 0.97 gives 55.0 to 77.8, and the printed AGFI of 0.90 narrows this to 70.1 to 77.8. Those values give an RMSEA of at least 0.108 from the GFI and 0.123 to 0.130 from the AGFI. The printed GFI and AGFI therefore agree with the printed chi-square of 76.25, not with an RMSEA of 0.10.

Age and SD. The overall n of 859 is printed beside the overall mean and SD. The paper discloses one student without a reported gender. The missing-data flag in the kernel was set to False so that the n-sum mismatch is tested rather than assumed away. Alternative readings were rerun. Using the sample SD denominator gives a pooled SD range of 1.874 to 1.885. Using the population denominator gives 1.875 to 1.886. Using N = 858 gives a weighted mean of 20.386 against the printed 20.23, a gap of 0.156 that remains outside the allowance. No subset the paper describes reproduces 20.23, because the 858 gendered students average 20.39 and the only remaining student would need an age of -113.4 years. One change does reproduce both overall values: exchanging the two groups. With 317 students at 20.60 (SD 2.01) and 541 at 20.02 (SD 1.57), the weighted mean is 20.234 and the pooled SD is 1.767, which round to the printed 20.23 and 1.77. This suggests that the ages or the counts were assigned to the wrong gender. It explains the mismatch but does not remove it, since the sentence as printed is still inconsistent with the overall values. Undisclosed missing ages could also shift the means, but the paper does not report any.

Correlations. Each r-test was run with the smaller column N for its pair. Because the pairwise N is not printed, the p values were also checked across the full range of column N values (852 to 859), and the stars are unchanged in every case. The Table 1 values were checked against the text, and the text values match.

## Limitations & Scope of Verdict

This audit covers the arithmetic that the printed text and Table 1 allow to be recomputed. It does not assess whether the Turkish adaptation is a valid measure, whether the translation procedure was adequate, or whether the sample represents the wider student population. Supplementary files, raw data, the figure of the CFA path model, and the LISREL output were not retrieved. The paper names LISREL 8.30 and does not name the estimator. The verdict is limited to the two failing checks and the eleven passing checks listed above. A correction to the printed RMSEA or the age summary would not by itself change the sample description or the reliability and correlation results, which reproduced. The paper's own reading of "good fit" depends on the RMSEA and on fit indices that this audit could not recompute, so the effect of the RMSEA finding on that reading is left open.
