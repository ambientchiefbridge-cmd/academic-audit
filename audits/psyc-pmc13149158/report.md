# Audit Report: Maternal emotion socialization in Chinese, Indian, and European American families: socialization goals as a culturally embedded factor.

- Work ID: `psyc-pmc13149158`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2026.1772882`
- PMCID: `PMC13149158`
- Journal: Frontiers in Psychology (2026)

## Target Work & Canonical Source Anchors

The target is a 2026 Original Research article by Chan, Kathuria, Friedlmeier, Feng and Kapadia. It integrates two cross-cultural studies of mothers and children aged roughly 1.5 to 6 years in four groups: Hong Kong Chinese, Beijing Chinese, urban Indian, and European American (EA) families. The canonical source is the PMC JATS XML record, pinned by the SHA-256 hash in `source_snapshot.json`. The article reports descriptive MANCOVA and ANCOVA results for five standardized emotion socialization (ES) practices and two emotion competence (EC) goals, a saturated path model linking the goals to the practices, and a series of multi-group path models that test moderation by cultural group.

The article states a total sample of 193 children, a Midwest U.S. subsample of 80 mothers (31 in Ohio and 51 in Michigan), 62 Chinese mothers, and 50 Indian mothers. The Table 1 group headers print the same subgroup sizes as 31, 51, 32, 30 and 50. These sum to 194, and the Midwest sizes sum to 82, not 80. The audit treats the printed headers as printed values and reports the difference as a discrepancy.

## Audited Claims & Verbatim Quotes

Four statistics were selected for recomputation because each has a printed test statistic, degrees of freedom and p-value. The first two are the chi-square difference tests in Table 4, quoted as "2 vs. 3 10 23.04 0.01" and "2 vs. 4 20 40.46 0.004". The second two are the ANCOVA F-tests for the two EC goals, quoted as "F (3,140) = 6.43, p < 0.001" and "F (3,140) = 7.13, p < 0.001" in the Results sentence that reports the individualistic and relational goal tests.

The article describes the Table 4 comparisons as tests of whether the more restricted models fit worse, and it describes the Model 2 comparison as a non-significant reduction in fit. The Methods sentence defining the test is quoted as "A significant chi-squared difference test (p < 0.05) would signify that the more restricted model fitted worse". The ANCOVA procedure is described as "Univariate ANCOVA and post-hoc Tukey tests were used to identify the specific practices/goals".

Two further printed values were used as context. The partial eta-squared values for the two ANCOVA tests are printed as 0.12 and 0.13. The Table 1 male counts (15, 26, 16, 19 and 28) and the total of 91 females are used to check the participant counts described in the discrepancy section below.

## Deterministic Forensic Verification

Four `nhst` checks were run, each recomputing an exact p-value from the printed statistic and degrees of freedom. The chi-square checks use the chi-square survival function with the printed difference in degrees of freedom. The F checks use the F survival function with 3 and 140 degrees of freedom.

The Table 4 Model 2 versus Model 3 comparison gives a chi-square difference of 23.04 with 10 degrees of freedom. The survival probability is 0.0106, which lies in the interval 0.005 to 0.015 implied by the printed p of 0.01. The Model 2 versus Model 4 comparison gives 40.46 with 20 degrees of freedom. The survival probability is 0.00437, which lies in the interval 0.0035 to 0.0045 implied by the printed p of 0.004. The rounding intervals were computed by evaluating the survival function at the printed statistic plus and minus 0.005.

The F statistic of 6.43 with 3 and 140 degrees of freedom gives p = 0.00041, consistent with the printed p < 0.001. The F statistic of 7.13 gives p = 0.00017, also consistent with p < 0.001. The partial eta-squared values were computed as eta_p^2 = df1 x F / (df1 x F + df2). For F = 6.43 the value is 0.121, matching the printed 0.12 for individualistic goals. For F = 7.13 the value is 0.1325, matching the printed 0.13 for relational goals.

The standardized descriptive values in Table 2 were also checked for internal consistency. Weighting the printed group means by the printed group sizes gives weighted means between -0.008 and 0.004 for all five standardized variables under both totals, and pooled standard deviations between about 1.002 and 1.006. Both results are consistent with variables standardized across the full sample, but they hold under both the 194-child and the 192-child totals and therefore do not discriminate between them. They were not counted as checks.

Classification of the numbers in this section: the test statistics, degrees of freedom, printed p-values, partial eta-squared values and Table 2 means are printed in the article. The survival probabilities, rounding intervals, critical values, implied eta-squared values and weighted means are derived by the audit.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path structure that the multi-group model estimates: emotion competence goals predict the ES practices, and the associations are allowed to differ across cultural groups. The diagram is a schematic of the article's model. It does not contain any number, and no value in it was read from the figure image.

For sensitivity, the audit computed the statistic at which each test would cross the 0.05 level at its printed degrees of freedom. For the Model 2 versus Model 3 comparison (10 df), the threshold is a chi-square difference of 18.31, against a printed 23.04. For the Model 2 versus Model 4 comparison (20 df), it is 31.41, against a printed 40.46. For the F tests (3 and 140 df), the statistic that yields p = 0.001 is 5.73, against printed values of 6.43 and 7.13. These comparisons show that the statistics have margin relative to their stated thresholds, so the reported decisions do not depend on rounding of the statistics.

The first Table 4 comparison (Model 1 versus Model 2, 10 df, printed chi-square 10.98) is not included as a check. The printed p of 0.34 does not reproduce: the survival probability at 10.98 with 10 df is 0.359, and a p of 0.34 would require a chi-square difference of about 11.23. This is reported in the discrepancy section. The decision it supports, that Model 2 does not fit significantly worse, is the same under either value.

## Falsification Checks & Alternative Explanations

A first alternative for the Table 4 mismatch is that the difference tests were computed with a scaled or robust chi-square difference correction, so the printed chi-square values are not the ones used to compute the printed p-values. The Methods do not name the estimator, and the audit could not confirm the estimator from the article text. This explanation is a plausible benign cause and was not treated as a defect.

A second alternative concerns the ANCOVA F tests. Both reproduce at 3 and 140 degrees of freedom, and the implied eta-squared values match the printed values. The printed degrees of freedom are therefore consistent with the adjusted models described in the Methods, and no alternative degree-of-freedom convention was needed to explain the printed values.

A third alternative concerns the participant counts. Several printed counts do not reconcile with one another, as listed below. Possible benign causes include missing data on the child-sex item, a different denominator for the sex percentages, or a site-level exclusion that the text does not describe. None of these was tested against the underlying data, which were not available to the audit.

Discrepancies seen but not counted as defects:

1. Table 4, Model 1 versus Model 2: printed chi-square difference 10.98 with 10 df gives p = 0.359 in the audit recomputation, against a printed 0.34. The benign explanation above applies.
2. Table 1 group headers print 31 (Ohio EA), 51 (Michigan EA), 32 (Hong Kong), 30 (Beijing) and 50 (India). These sum to 194, while the text states 193 children. The text also states 80 Midwest U.S. mothers, while the Ohio and Michigan headers sum to 82.
3. Table 1 male counts sum to 104 (15 + 26 + 16 + 19 + 28). The text states 91 females out of 193 children, which implies 102 males, or 103 if the total is 194.
4. The Hong Kong male count of 16 is printed as 48.5%, which corresponds to a denominator of 33 (16 / 33 = 48.5%), not the printed group size of 32. The Beijing male count of 19 is printed as 57.6%, which corresponds to a denominator of 33 (19 / 33 = 57.6%), not the printed group size of 30.
5. The printed overall mean child age of 3.37 years does not match the Table 1 group means weighted by the printed group sizes. The weighted mean is 3.382. Rounding the printed group means to two decimals gives a range of about 3.377 to 3.387, which does not include 3.37.
6. In the Results text for Model 1, the Hong Kong problem-focused association is reported as a finding with beta = 0.53 and p = 0.15, within a sentence that describes the group-specific associations as significant. Table 3 states that bolded estimates are significant at p < 0.05, and a p of 0.15 is not significant at that level. This is a wording and significance-language mismatch, not a recomputation failure.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and applies only to the four recomputed inferential statistics listed above, two chi-square difference tests and two ANCOVA F tests. Each of them reproduces within its printed rounding. The audit did not re-estimate the MANCOVA or the path models, did not check the Wilks' lambda approximations, and did not recompute the standardized path coefficients or their p-values, because those require standard errors that are not printed in the main text. The Table 3 path coefficients were used only to confirm that values quoted in the Results text match the table.

The audit did not access the supplementary tables (Supplementary Table 1A to 1C and S2), the vignette coding data, or any raw data, so it cannot determine which of the discrepancies above reflect the underlying samples. The multi-group chi-square checks were run on the printed difference statistics, not on the model fit output. The results describe the printed article only, and they make no claim about the substantive conclusions regarding culture and socialization goals.

Discrepancies 1 through 6 are reported for reviewer attention. They are not counted as defects in this verdict.
