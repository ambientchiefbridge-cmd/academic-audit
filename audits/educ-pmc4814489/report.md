# Audit Report: Academic Goals, Student Homework Engagement, and Academic Achievement in Elementary School

- Work ID: `educ-pmc4814489`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2016.00463`
- PMCID: `PMC4814489`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc4814489` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4814489&retmode=xml` (SHA-256: `5045b15c49fbcf027854f5ae6876f7d84aeda16f795f49ee062c8b8a14bbee0e`)

The target is a cross-sectional path analysis published in Frontiers in Psychology (DOI 10.3389/fpsyg.2016.00463). The authors fit a structural model in AMOS 18 to 535 Spanish students aged 9 to 13 drawn from four public schools, covering the last three years of elementary education. The model links learning goals to the approach to homework, homework time management, time spent on homework, the amount of homework completed, and academic achievement. The canonical source is the PMC JATS XML cached for this audit, which contains three tables and two figures.

The precheck found no registered trial identifiers, no supplement files, no linked code repositories, and no retracted references among the entries it could check. The reference-integrity lookup returned an HTTP 429 response, so no citation-level check was completed for this paper. The editorial metadata records a receipt date of 2015-11-01, an acceptance date of 2016-03-15, and a publication date of 2016-03-31. These dates are context only and were not used as checks.

## Audited Claims & Verbatim Quotes

The model-fit statistics are quoted from the results section: "with an adequate fit to the empirical data: χ2 = 12.03, df = 6, p = 0.061, GFI = 0.993, AGFI = 0.974, TLI = 0.975, CFI = 0.990, RMSEA = 0.043, 90% CI (0.000, 0.079)."

The sample is described as "The study enrolled 535 students, aged between 9 and 13," and the grade breakdown is given as "40.4% ( n = 216) were enrolled in the 4th grade, 35.1% ( n = 188) in the 5th grade, and 24.5% ( n = 131) in the 6th grade."

Two rows of Table 2 were used as checks: "Time spent on homework → Amount of homework 0.067 0.104 0.024 2.768 0.006", "Approach to homework → Amount of homework 0.082 0.090 0.042 1.974 0.048", and the methods statement "we used the maximum likelihood method to fit the model and estimate the values of the parameters." Two further Table 2 rows, "Amount of homework → Academic achievement 0.310 0.201 0.065 4.763 0.004" and "Learning goals → Academic achievement 0.521 0.343 0.064 8.128 0.202", are discussed under discrepancies below. The text states "academic achievement (b = 0.34, p < 0.001)" for the learning-goals path.

## Deterministic Forensic Verification

Four checks were run. All four printed values are reproduced within rounding.

1. Model-fit chi-square (chk-1, nhst, chi2). With df = 6, the upper-tail probability for 12.03 is 0.0613. Across the printed-rounding interval 12.025 to 12.035 the probability runs from 0.0612 to 0.0614. Both round to 0.061, matching the printed p = 0.061.
2. Time spent to amount of homework (chk-2, nhst, z). The printed critical ratio 2.768 gives a two-sided normal p of 0.00564 (0.00563 to 0.00565 across 2.7675 to 2.7685). This rounds to the printed 0.006. The critical-ratio column is treated as a Wald z statistic, which is my reading of the AMOS output and not a printed label.
3. Approach to amount of homework (chk-3, nhst, z). The printed critical ratio 1.974 gives a two-sided p of 0.04838 (0.04832 to 0.04844), which rounds to the printed 0.048.
4. Grade-group denominators (chk-4, supplement_conservation). The three grade subgroups total 216 + 188 + 131 = 535, equal to the enrolled count. Recomputed shares are 216/535 = 40.37 percent (printed 40.4), 188/535 = 35.14 percent (printed 35.1), and 131/535 = 24.49 percent (printed 24.5). Each share reproduces.

Printed values are the table entries and the text statistics quoted above. Derived values are the p-values, rounding intervals, shares, and R-squared figures. No value was read from a figure image.

Derived checks on printed numbers that were not counted as checks: the explained variance for time management is 0.270 from the printed standardized coefficients 0.297 and 0.303 and the Table 1 correlation of 0.50 between learning goals and approach to homework (rounding range 0.268 to 0.272), which contains the printed 26.9 percent. The total effect of learning goals on academic achievement is 0.343 direct plus 0.0844 indirect, a central sum of 0.4274. Across the printed-rounding bounds the sum runs from 0.4264 to 0.4284, which contains the printed total of 0.428.

Discrepancies seen but not counted:

- Learning goals to academic achievement (Table 2): the critical ratio 8.128 implies a two-sided p of about 4.4 x 10^-16, and the printed b/SE ratio 0.521/0.064 = 8.14 agrees with it. The printed p is 0.202. The text states p < 0.001 for this path. The printed p contradicts the adjacent statistic and the text, so it is treated as a single-cell typo and not counted.
- Amount of homework to academic achievement (Table 2): the critical ratio 4.763 implies a two-sided p of about 1.9 x 10^-6. The printed p is 0.004 and the text states p < 0.001. Both values are significant at 0.05, so the significance decision is unchanged and the mismatch is not counted.
- The elimination of cases with missing values is reported as "(2.1%)" without a stated denominator, so the pre-exclusion sample size cannot be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the three stages of this audit: the source anchor, the four checks, and the verdict. For the printed p of 0.202 to agree with the printed critical ratio of 8.128, the critical ratio would have to be about 1.28, since a two-sided p of 0.202 corresponds to z = 1.276. The printed coefficient and its standard error (0.521 and 0.064) agree with a ratio near 8.1, so the discrepancy sits in the p cell. For the printed p of 0.004 to agree with the critical ratio of 4.763, the ratio would have to be about 2.88. The printed 0.310 and 0.065 again agree with 4.77, so the discrepancy sits in the p cell.

Rounding sensitivity: the chi-square check and both z checks stay at their printed rounded values across the full printed-rounding intervals reported above. Under an alternative df of 5 the chi-square probability is 0.0344, and under df of 7 it is 0.0996, so the printed df of 6 is the only one of these three values that reproduces the printed p of 0.061. The verdict does not depend on the rounding intervals.

## Falsification Checks & Alternative Explanations

The methods statement that the model was estimated by maximum likelihood supports reading the chi-square and the critical ratios as standard ML outputs. No alternative estimator is stated, and no bootstrap or robust correction is reported that would change the p-values.

The critical-ratio column could in principle be something other than a z statistic. Under the z reading the two checked rows reproduce their printed p-values. The two Table 2 rows whose p-values disagree are discussed under discrepancies, and the z reading does not resolve those disagreements, so they remain uncounted rather than explained away.

The grade-group check could be coincidental if the 535 figure were a pre-exclusion count. In that case the grade subgroups would have to exclude some cases, and the paper does not state which cases were excluded. The subgroups total 535 exactly, so the most direct reading is that 535 is the analyzed count. The paper's 2.1 percent figure refers to eliminated cases, and its denominator is not stated, so it cannot be reconciled with the 535 figure from the text alone.

The two p-cell discrepancies could in principle reflect a different test, a different parameter, or a rounding convention. Neither is supported by the paper. The text gives p < 0.001 for both paths, and the printed statistics for both paths are significant under any of the tests the paper names.

## Limitations & Scope of Verdict

The verdict covers only the four recomputable statistics above: one model-fit chi-square, two critical-ratio z tests, and one grade-group count sum. A structural-equation refit was not possible because no covariance matrix is printed, so the path coefficients were not re-estimated. Path confidence intervals are not printed, so interval containment could not be tested. The Table 1 correlations were not tested as individual significance checks because the pairwise sample sizes are not stated.

No supplementary material was supplied, and the reference-integrity lookup returned HTTP 429, so no citation-level check was completed. The denominator for the 2.1 percent exclusion is not stated. The study is cross-sectional, as the authors note, and the verdict says nothing about causal direction.

The REPRODUCED_CLEAN verdict is limited to the four checks listed. The two Table 2 p-cell discrepancies are reported for the reader and are not findings under this audit's rules.
