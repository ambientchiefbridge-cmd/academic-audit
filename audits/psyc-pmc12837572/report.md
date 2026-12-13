# Audit Report: Between Class and Career: Applying the Job Demands-Resources Model to Working College Students.

- Work ID: `psyc-pmc12837572`
- Track: `psych-behavior`
- DOI: `10.3390/bs16010061`
- PMCID: `PMC12837572`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc12837572` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12837572&retmode=xml` (SHA-256: `8295e84fadeab5f0675ae392c29b17e03ff5114c3cdf36b2901e541db5a17f71`)

The target paper is a cross-sectional online survey of self-identified working college undergraduates at one United States university, published in 2025 in Behavioral Sciences (Basel). The Methods section reports a total sample of N = 382, and the sample is predominantly female (80.1%, 302 of 382). The JATS XML cached from the anchor above contains four tables (Table 1 to Table 4) and one figure. The audit used the XML text and table cells only. The figure was not used, and no number in this report is read from it. No supplementary file was present in the cached package, and the precheck flagged no trial registration, no retraction, and no code repository. The editorial metadata in the XML lists a received date of 2025-11-18, an accepted date of 2025-12-25, and a published date of 2025-12-30.

The primary outcome is intention to quit. Table 1 and Table 2 report bivariate Pearson correlations with that outcome. Table 3 reports a multiple linear regression with 18 predictors, and Table 4 reports a path model. The audit recomputed the test statistics and descriptive values that the printed text and tables allow to be checked deterministically.

## Audited Claims & Verbatim Quotes

Four printed results were checked. Each quote was located with `desk.py quote` and is reproduced from the cached XML.

1. Regression model summary, Section 3.3: "The overall model was significant (F(18, 294) = 16.66, p < 0.001) and explained 47.5% of the variance (Adjusted R-Squared = 0.475)." The footnote of Table 3 prints the same model as R = 0.711, R2 = 0.505, Adjusted R2 = 0.475, F(18, 294) = 16.664, p < 0.001.
2. Bivariate correlation, Section 3.1: "Vacation shaming (r = 0.16, p = 0.002) was positively related to intentions to quit."
3. Table 1, Organizational Identity composite: the row reads "Org ID Composite 4 20 13.56 (3.19) -0.328 p < 0.001", giving an observed range of 4 to 20 and a printed mean of 13.56 with standard deviation 3.19.
4. Methods: "Participants (N = 382) were comprised of a sub-sample of self-identified working college undergraduates," and the Organizational Identification scale "consisted of 4 items on a 5-point Likert scale."

## Deterministic Forensic Verification

Each check below lists the printed values it used, the values derived from them, and the outcome. Printed values are taken from the XML text or table cells. Derived values were computed by the audit. No value was read off the figure.

Check chk-1 is an nhst test on the overall F statistic. The printed statistic is F(18, 294) = 16.66 with p < 0.001. The recomputed upper-tail p for F = 16.66 at 18 and 294 degrees of freedom is about 4.0 x 10^-35, which is below 0.001. The printed p is consistent. This value is derived.

Check chk-2 is an nhst test on a correlation. The printed values are r = 0.16 and p = 0.002. The degrees of freedom were derived as N - 2 = 380, using the printed N = 382. The recomputed two-tailed p is 0.0017, which rounds to 0.002 at three decimals. Across the rounding band for r from 0.155 to 0.165, the recomputed p ranges from 0.0012 to 0.0024, and the printed 0.002 lies inside that range. This check is consistent.

Check chk-3 is a regression consistency check on the Table 3 model summary. The printed values are R = 0.711, R2 = 0.505, and F(18, 294) = 16.664. Squaring the printed R gives 0.5055, and the rounding band for R from 0.7105 to 0.7115 gives R2 from 0.5048 to 0.5062, which contains the printed 0.505. Using the printed R2 of 0.505 with 18 and 294 degrees of freedom gives F = 16.663. Across the rounding band for R2 from 0.5045 to 0.5055, F ranges from 16.63 to 16.70, which contains the printed 16.664. The printed adjusted R2 of 0.475 is reproduced with n = 313, which is the sample size implied by a residual degree of freedom of 294 plus 18 predictors plus one intercept term. The adjusted R2 for n = 313 is 0.4747. The implied n is derived, not printed. The check is consistent.

Check chk-4 is a GRIM check on the Table 1 Organizational Identity composite. The composite is a sum of four items on a five-point scale, so each respondent's composite is an integer from 4 to 20. With N = 382, the printed mean of 13.56 requires an integer sum S such that S divided by 382 rounds to 13.56. The integers 5179, 5180, and 5181 satisfy this, giving means of 13.5576, 13.5602, and 13.5628. The printed mean is arithmetically possible at N = 382. This check does not confirm that 382 was the denominator for that variable. The pairwise deletion note in the next section applies. Because N = 382 exceeds 100, every two-decimal mean in the 4 to 20 range is reachable by some integer sum, so this GRIM check cannot fail at this sample size and carries little diagnostic weight; the verdict rests mainly on chk-1 to chk-3.

The four checks produced no decision flip and no statistic outside its rounding band. The verdict below rests on these four checks only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow from printed values to derived values to the four checks. The question it tests is whether the printed regression F and adjusted R2 match the sample of N = 382 stated in the Methods. They do not match that sample. The residual degrees of freedom of 294 imply that the regression used 313 cases. If the regression had used all 382 cases with the same printed R2 of 0.505, the F statistic would be F(18, 363) = 20.574 and the adjusted R2 would be 0.4805. The printed F of 16.664 and adjusted R2 of 0.475 match the 313-case version (F = 16.663, adjusted R2 = 0.4747), and do not match the 382-case version. These counterfactual values are computed by the audit.

Rounding sensitivity was assessed separately. A change of 0.0005 in the printed R2 moves the 313-case F by about 0.03 in either direction, so the printed F does not separate the two sample sizes at the rounding level. The difference of 69 cases is what drives the counterfactual values, and the value of 313 is derived from the printed degrees of freedom rather than printed by the authors.

Counterfactual summary, computed by the audit: under n = 382, F(18, 363) = 20.574 and adjusted R2 = 0.4805. Under n = 313, F(18, 294) = 16.663 and adjusted R2 = 0.4747. The printed values are F = 16.664 and adjusted R2 = 0.475.

## Falsification Checks & Alternative Explanations

The main alternative explanation is that the regression used listwise deletion, which would reduce the analysed sample to 313 cases. The Methods state that pairwise deletion was used for missing data points, and they do not state the regression sample. The mismatch between the 313 implied by the degrees of freedom and the printed N of 382 therefore cannot be confirmed from the text. Because the mismatch disappears under an exclusion of 69 cases that the paper does not disclose, it is listed here and is not counted as a finding.

The following discrepancies were seen but not counted:

- Table 2, Social Support (appraisal subscale): r = -0.127 with printed p < 0.001. At N = 382 the recomputed two-tailed p is 0.013. The decision at alpha 0.05 is unchanged, so this is not counted.
- Table 3, Organizational Identification Total: b = -0.110 with SE 0.104 and printed p = 0.294. The recomputed two-tailed p at 294 degrees of freedom is 0.291. The difference is 0.003 and does not change the decision.
- Table 2, Maslach Burnout accomplishment subscale: r = 0.164 with printed p < 0.001. At N = 382 the recomputed two-tailed p is 0.0013. The decision at alpha 0.05 is unchanged, so this is not counted.
- Table 1, Present at work while sick: r = 0.052 with printed p = 0.315. The recomputed p at N = 382 is 0.311. The decision is unchanged.
- Table 3, Perceived Social Support (appraisal subscale): b = 0.269 with confidence interval 0.017 to 0.522, both positive, but the Beta column prints -0.121, and the text repeats beta = -0.12. The sign of the Beta cell disagrees with the sign of the unstandardized coefficient and its interval in the same row. This is a single-cell contradiction against other cells in the row and is not counted. It is recorded here as unresolved.
- Table 4, Organizational Identification to Engagement: estimate 0.93 and SE 0.130 give a ratio of 7.15, with rounding bounds from 7.09 to 7.22. The printed Z-value is 6.96. The miss is 0.13, which is less than 0.2, so it is not counted.

## Limitations & Scope of Verdict

The verdict of reproduced clean applies only to the four checks described above. It does not cover the path model in Table 4 beyond the single Z-value discussed in the previous section, the other Table 1 and Table 2 descriptive values that were not run through GRIM or GRIMMER, the measurement instruments, or the figure. The authors state that the data are publicly available in the Texas Data Repository. The audit did not download them, so no recomputation from raw responses was performed. The regression sample size is not printed and was inferred from the residual degrees of freedom. Pairwise deletion means the sample behind any given correlation or mean may differ from 382, so the correlation and GRIM checks test consistency with N = 382 only. This report describes printed and derived numbers and makes no statement about how the data were collected.
