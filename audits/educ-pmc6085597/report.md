# Audit Report: Utrecht-Management of Identity Commitments Scale: Validation in Spanish University Students

- Work ID: `educ-pmc6085597`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2018.01364`
- PMCID: `PMC6085597`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6085597` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6085597&retmode=xml` (SHA-256: `7bd3d25b13ef024fc7e9d4e4429c9b39a01e83aa572591859752458c4d7e15e3`)

The target study is a psychometric validation of the 13-item Utrecht-Management of Identity Commitments Scale (U-MICS) in Spanish. The authors administered the instrument to 378 students at one faculty of education, a convenience sample of 279 women (73.81 percent) and 99 men (26.19 percent) with a mean age of 20.96 years (SD 3.46). The paper reports Cronbach's alpha, item descriptives, a four-model confirmatory factor analysis (CFA) estimated by maximum likelihood, composite reliability (CR), average variance extracted (AVE), and Pearson correlations between dimensions. The publication year is 2018.

The canonical source is the PMC JATS XML cached for this audit. The three tables were read from their table markup. The one figure (Figure 1, the structural path diagram) was not used for any value. Every number in this report is one of three kinds: printed in the paper (chi-square, degrees of freedom, RMSEA, sample size, correlation coefficients), derived by the audit from printed values, or not used.

## Audited Claims & Verbatim Quotes

The audit covers the fit statistics in Table 2 and the sample size stated in the abstract and Participants section. The verbatim passages that anchor the checks are:

- Sample size, abstract: "applied to a sample of 378 students of the Faculty of Education at the University of Cordoba."
- Estimation and indices, Methods: "the root mean squared error of approximation (RMSEA)" is listed among the adjustment indexes, with maximum likelihood estimation.
- Table 2, one-factor school model: "1003.347 65 15.43 0.53 0.44 0.70 0.16 0.19", giving chi-square, df, chi-square/df, CFI, NNFI, GFI, SRMR and RMSEA in that order.
- Table 2, three-factor model with three correlated errors (school domain): "170.230 59 2.88 0.94 0.93 0.93 0.06 0.07".

The paper states that the three-factor model with three correlated errors gives high scores on all indexes analyzed in both domains. The eight RMSEA values in Table 2 are the statistics this audit tested. The Results also state the Pearson correlations "r = 0.294, p < 0.01" and "r = 0.529, p < 0.01" and "r = -0.264, p < 0.01". These were read and compared to a recomputed p-value, but they are not counted as checks, for the reason given below.

## Deterministic Forensic Verification

The printed inputs are the chi-square and df for each Table 2 row and the sample size N = 378. The derived quantity is RMSEA, computed as the square root of (chi-square minus df) divided by (df times (N minus 1)), with the variant using N in the denominator as a second computation. Eight Table 2 rows were checked with the sem_cfa_fit_consistency mode of the clinical_psych_algebra kernel at two printed decimals. All eight returned REPRODUCED_CLEAN. The derived values (N minus 1 denominator) against the printed values are:

- School domain, one factor: 0.19568 derived, 0.19 printed.
- School domain, two factors: 0.14884 derived, 0.15 printed.
- School domain, three factors: 0.09918 derived, 0.10 printed.
- School domain, three factors with three correlated errors: 0.07072 derived, 0.07 printed.
- Relational domain, one factor: 0.19084 derived, 0.19 printed.
- Relational domain, two factors: 0.17384 derived, 0.17 printed.
- Relational domain, three factors: 0.09476 derived, 0.09 printed.
- Relational domain, three factors with three correlated errors: 0.08187 derived, 0.08 printed.

The chi-square/df column was also recomputed from the printed chi-square and df. The derived values are 15.4361, 9.3518, 4.7083, 2.8853, 14.7298, 12.3929, 4.3853 and 3.5272, against printed values of 15.43, 9.35, 4.70, 2.88, 14.72, 12.39, 4.38 and 3.52. Each printed value equals the derived value truncated to two decimals. Six of the eight differ from the rounded value by 0.01. This pattern is recorded below and is not counted.

Two further arithmetic consistencies were derived but are not sealed as checks, because no kernel mode covers them. The printed counts 279 women and 99 men sum to 378, and their printed percentages 73.81 and 26.19 reproduce to two decimals (279 divided by 378 is 73.81 percent). The printed statement that 92.1 percent of the sample is aged 18 to 24 corresponds to an integer count of 348, since 348 divided by 378 is 92.06 percent.

The following statistics were not recomputed: CFI, NNFI, GFI and SRMR, which need the null-model chi-square or the residual matrix, neither of which is printed; CR and AVE, which need the standardized loadings, which are not printed; and Cronbach's alpha, which needs the item covariance matrix.

Discrepancies seen but not counted:

1. The chi-square/df column is printed by truncation, not rounding, in all eight rows. This is a printed-truncation pattern and is excluded from the findings.
2. The school-domain one-factor RMSEA derives to 0.19568, which lies 0.00068 above the 0.195 upper rounding bound for a printed 0.19. That miss is 0.068 of a printed hundredth, below the 0.2-point threshold, so it is not a finding.
3. The Results use "educational" and "social" for the two domains, while Tables 1 and 2 use "School domains" and "Relational domains/Best friend." The sentence on r = -0.264 pairs "commitments" with "reconsideration of commitments," which appears to be a label slip.
4. The text says CR for commitments "exceeded 0.80" and AVE "exceeded 0.50." In Table 3, the school-domain commitment CR and AVE are printed as exactly 0.80 and 0.50, which equal the stated thresholds rather than exceed them.
5. The text gives an overall alpha of 0.80 for each domain. Table 1 gives only dimension-level alphas, so the overall value cannot be checked.
6. The Ethics Statement is written in the future tense ("will be requested and obtained"). No approval number is printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from the printed chi-square, df and N to the derived RMSEA and then to the printed value. The sensitivity analysis asks what would have changed a row's outcome, not what the paper should have reported.

The kernel flags a row only when the derived and printed RMSEA differ by more than 0.015. The rounding tolerance at two printed decimals is 0.0075, so the 0.015 floor governs. For the school one-factor row, the printed value would have to fall below 0.181 or above 0.211 to be flagged. The largest observed gap is 0.00568 (0.19568 minus 0.19), well inside that boundary.

Denominator sensitivity is small. Using N rather than N minus 1 in the denominator moves the largest derived value, the school one-factor row, from 0.19568 to 0.19542, a change of 0.00026. Neither version changes any row's outcome.

Sample-size sensitivity is the one place the paper's own number matters. The printed 0.19 for the school one-factor row reproduces under rounding only for a sample between 381 and 422. The stated N of 378 places that row 0.00068 above the rounding bound. Under the 378 stated in the paper, the row still falls well short of any flag threshold, and it does not change which side of the 0.08 and 0.10 reference values the row sits on.

If the chi-square/df column had been rounded rather than truncated, the printed entries would differ from the paper's by 0.01 in six of eight rows. The effect on the fit conclusions is nil, because those values are not used to judge the models.

## Falsification Checks & Alternative Explanations

Alternative explanation one is that the domain analyses used different sample sizes. The paper prints one N of 378 and no per-domain N. All eight rows reproduce at 378. The audit did not test other N values, because the paper does not print one.

Alternative explanation two is that the software used N rather than N minus 1 in the RMSEA denominator, as EQS may. Both denominators reproduce all eight printed RMSEA values within the kernel threshold, so the reproduction does not depend on which convention the software used.

Alternative explanation three is that the chi-square/df column reflects a display convention, such as truncation in the software output. This is the most plausible reading of the pattern, and it does not affect any model comparison in the paper.

The correlation p-values were examined and not counted. The printed statements are inequalities (p < 0.01). Recomputed p-values at 376 degrees of freedom are about 1e-8, 7e-7, under 1e-6 and 2e-7 for r = 0.294, 0.252, 0.529 and -0.264, so all four statements hold for any sample size the paper could plausibly have used. A check that passes for every plausible value would not discriminate, so it was left out of the checks.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the eight RMSEA values in Table 2, recomputed at the printed sample size of 378. It does not cover the CFI, NNFI, GFI and SRMR values, the Cronbach's alpha values, the CR and AVE values in Table 3, the Figure 1 path diagram, or the correlation p-values, for the reasons given above. The supplementary file the paper links to is not in the cached source; only the JATS XML and the media and S3 manifests are available to this audit.

The verdict concerns the arithmetic consistency of the printed values. It does not assess whether the translation is faithful, whether the convenience sample supports generalization beyond one faculty, or whether the ethics approval described in the future tense was obtained. The discrepancies listed above are reported for transparency and are not counted as findings.
