# Audit Report: Development of a Chinese College Students' Attitudes Toward Sexual Swear Words Scale

- Work ID: `educ-pmc8385270`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2021.664065`
- PMCID: `PMC8385270`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8385270` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8385270&retmode=xml` (SHA-256: `3e4aea3c3281fd6d70b913ddd8222889d6bfc2cb17a5a371f5334ce923345755`)

The canonical source is the PMC JATS XML record for the 2021 article, retrieved on 2026-12-15 and hashed as listed above. The paper reports a scale development study with four samples. Sample 1 is a familiarity survey with 112 valid responses and was used to select lexical items. Sample 2 has 201 valid responses and was used for item analysis and exploratory factor analysis. Sample 3 has 517 valid responses out of 608 distributed questionnaires and was used for confirmatory factor analysis, validity, and reliability. A criterion-related comparison of 155 students who did or did not use sexual swear words completes the empirical work. The three survey samples sum to the 830 valid questionnaires the text reports: "830 valid questionnaires were obtained".

The item pool was built from 72 generated items plus two instructed items, giving the scale version quoted as "74-item Chinese College Students' Attitude toward Sexual Swear Words Scale was formed". The formal scale has 49 items: 17 in Cognition, 17 in Affection, and 15 in Behavior Tendency. The extraction found nine tables and no figures. The precheck counted one supplementary file, which was not retrieved and is not audited here. The citation-integrity lookup returned HTTP 429 and checked zero references, so the zero retracted-reference count from the precheck carries no evidential weight and no citation check was performed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed sample sizes, the fit indices in Table 5, the factor correlation matrix in Table 6, the criterion-group statistics in Table 9, and the sentences that describe CR, AVE, and item loadings. Each quotation below was extracted from the cached JATS XML with the quote tool. Values are labelled as printed when they appear in the source and as derived when they were computed from printed values.

Sample sizes and the CFA sample:

- "A total of 608 questionnaires were distributed, among which 517 were valid."
- "The participants consisted of 330 females and 197 males."
- "A total of 155 students participated in the survey, including 107 females and 47 males."

Fit indices for the three subscale models (Table 5, printed):

- "Cognition 2.51 0.054 [0.046 0.062] 0.045 0.95 0.96"
- "Affection 2.64 0.056 [0.049 0.064] 0.037 0.94 0.95"
- "Behavior Tendency 2.43 0.053 [0.043 0.062] 0.048 0.93 0.95"
- "Robust maximum-likelihood estimator in Mplus 8.3 was used to perform a CFA."

Construct validity (Tables 6 to 8, printed):

- "The CR of the four factors ranged in the Cognition subscale from 0.78 to 0.92, and the AVE of the four factors ranged from 0.54 to 0.73."
- "F4 0.78 0.54 0.85 0.60 0.54 0.74"
- "the implied correlation coefficients between factors are shown in Tables 6"

Criterion-related validity (Table 9, printed):

- "Cognition -10.00 [-14.00 -7.00] -0.43 [-0.54 -0.29] 1.181e-08"

Loadings and variance statements:

- "The loads of the items were all between 0.50 and 0.95."
- "There are 17 items in the Cognition subscale, which could explain 73.93% variance of the Cognition subscale"

## Deterministic Forensic Verification

Four substantive checks were run. Each returned REPRODUCED_CLEAN.

Checks 1 to 3 use the clinical_psych_algebra kernel in mode sem_cfa_fit_consistency, one per subscale. The inputs are the printed chi2/df ratio, the printed RMSEA, and N = 517 from the Sample 3 text. Neither chi2 nor df is printed. The RMSEA depends only on (chi2 - df)/df and N, so the kernel was run with df = 1 and chi2 equal to the printed ratio, which gives the same output for any df. The recomputed RMSEA with the N-1 denominator is 0.05410 for Cognition, 0.05638 for Affection, and 0.05264 for Behavior Tendency (derived). With the N denominator it is 0.05404, 0.05632, and 0.05259. Each recomputed value rounds to the printed three-decimal value: 0.054, 0.056, and 0.053.

Rounding bounds (derived). The printed ratios are given to two decimals, so each true ratio lies within 0.005 of the printed value. This gives RMSEA ranges of 0.05401 to 0.05419 for Cognition, 0.05629 to 0.05646 for Affection, and 0.05255 to 0.05274 for Behavior Tendency. Each range lies inside the printed three-decimal interval, so each printed RMSEA is consistent with its printed ratio.

Check 4 uses the correlation_matrix_forensics kernel in mode psd_feasibility. The input is the Cognition factor correlation matrix from Table 6 with off-diagonal values F1-F2 0.67, F1-F3 0.68, F1-F4 0.85, F2-F3 0.64, F2-F4 0.60, and F3-F4 0.54. The printed diagonal holds square roots of AVE, which are not correlations, so the diagonal was set to 1. The smallest eigenvalue is 0.1276 (kernel output), and the kernel reports the same value within the plus or minus 0.005 rounding box. The matrix is therefore positive semi-definite for every value the printed table permits. Tables 7 and 8 were not run through this check.

Derived values that were not counted as checks:

- Variance explained. Summing the squared printed loadings in Tables 2 to 4 and dividing by the item count gives 74.12 percent for Cognition (17 items), 69.51 percent for Affection (17 items), and 59.86 percent for Behavior Tendency (15 items). The printed values are 73.93, 69.38, and 59.69 percent. A first and second order bound from the loading rounding is plus or minus 1.38, 1.24, and 1.02 points, so each printed value lies inside its bound. No kernel mode covers this quantity, so it is recorded here and not counted.
- Square roots of AVE. The printed square roots in Tables 6 to 8 agree with the printed AVE values at two decimals. In Table 8 the Factor 2 and Factor 3 values agree only in narrow AVE windows, 0.4950 to 0.4970 and 0.4550 to 0.4556 respectively. This is consistent but leaves little margin.
- Composite reliability and AVE. These cannot be recomputed. The CFA standardized loadings are not printed, and the EFA loadings in Tables 2 to 4 are not the CFA loadings. The sentence "The loads of the items were all between 0.50 and 0.95" is therefore unverified here.
- Cronbach's alpha. Not recomputable, because no inter-item covariances or mean inter-item correlations are printed.
- Mann-Whitney p-values. Not recomputable from the printed summaries, because no item-level data are printed or deposited.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The RMSEA checks pass because each printed RMSEA is a deterministic function of the printed ratio and N. To reproduce the printed 0.054 at three decimals with N = 517, the Cognition ratio would have to lie in [2.4769, 2.5326) (derived, N-1 denominator). The printed 2.51 lies inside that window. The Affection window is [2.5894, 2.6472) against a printed 2.64, and the Behavior Tendency window is [2.4222, 2.4769) against a printed 2.43.

Sensitivity thresholds. The kernel's tolerance for this check flags a row only when the printed RMSEA lies more than 0.015 away from both recomputed values. Under that tolerance a printed Cognition RMSEA would be flagged only above 0.06910 or below 0.03904. The Affection thresholds are above 0.07138 or below 0.04132, and the Behavior Tendency thresholds are above 0.06764 or below 0.03759 (derived). Under the half-unit rule in the audit brief, a row flags only when the derived and printed values differ by more than 2 x 0.0005 = 0.001. Under that rule the printed value would have to fall outside 0.0531 to 0.0551 for Cognition, 0.0554 to 0.0574 for Affection, and 0.0516 to 0.0536 for Behavior Tendency. None of the printed values falls outside its window.

Criterion-group effect sizes (not counted). The Criterion-Related Validity section states that the comparison used a Mann-Whitney U-test with 155 students. If r = Z/sqrt(N) is used with N = 155, the printed p-values imply r values of -0.46, -0.53, and -0.50 for Cognition, Affection, and Behavior Tendency, against printed values of -0.43, -0.49, and -0.46. The p-values imply Z values of 5.70, 6.54, and 6.17 (derived, two-sided normal approximation). Under r = Z/sqrt(N), these Z values imply N values of 175.9, 178.3, and 180.0. Rounding the printed r values to their two-decimal bounds widens these to 171.8 to 180.0, 174.8 to 182.0, and 176.2 to 184.0. No interval includes 155.

Participant-count sums (not counted). The Sample 3 gender split sums to 527 (330 plus 197) against 517 valid responses. Changing the female count to 320 or the male count to 187 would reconcile it, and the education split (327, 155, and 35, summing to 517) supports the total of 517. The criterion-sample gender split sums to 154 (107 plus 47) against 155 (98, 40, and 17 sum to 155; 66 and 89 sum to 155). A single-cell change to 108 or 48 would reconcile it.

## Falsification Checks & Alternative Explanations

For the RMSEA checks, one alternative is that the printed chi2 comes from a robust (scaled) statistic under the MLR estimator. The RMSEA formula is applied to the printed ratio, so the check tests whether the printed ratio and the printed RMSEA agree with each other, not the underlying chi2. A second alternative is that the software used N or N-1 in the RMSEA denominator. Both conventions reproduce the printed values (derived above), so the result does not depend on that choice. A third alternative is that the models were modified after the first fit. The Confirmatory Factor Analysis section describes a covariance between the residuals of items X5 and X9, so the printed ratios are post-modification values. The check tests those printed values as they stand. The RMSEA confidence intervals were not tested, because recomputing them requires the degrees of freedom and a non-central chi-square procedure, and df is not printed.

For the factor correlation matrix, a positive semi-definite result shows only that the printed correlations can be a valid correlation matrix. It does not test whether the correlations, AVE values, or CR values are accurate. The unit diagonal is an assumption about the definition of a correlation matrix, not a printed value.

For the criterion-group effect sizes, the discrepancy could arise from a different N in the test, from a tie-corrected or uncorrected Z in the effect-size calculation, or from a different effect-size formula. The paper does not state its formula, and none of these alternatives was verified against the printed numbers. All three printed p-values are far below 0.001, and the significance decision does not change under any of the N values considered. The item is therefore recorded as a discrepancy and not as a finding.

For the participant-count sums, the simplest reading is a single-cell typo in the gender counts, since the education splits and the totals agree. A different sample composition is also possible but is not stated in the paper. Neither reading was counted.

## Limitations & Scope of Verdict

The verdict covers four recomputations on printed values: three RMSEA checks and one factor correlation PSD check. It does not evaluate the validity of the scale, the appropriateness of the exploratory or confirmatory specification, the choice of the Mann-Whitney test, or the substantive conclusions the authors draw.

No raw data deposit is listed in the source metadata, and the supplementary file was not retrieved. Item-level data and any supplementary tables were therefore not checked. The paper has no figures, so no value was read from a figure image.

The citation-integrity lookup failed with HTTP 429 and checked zero references, so citation integrity was not assessed. The handling-editor metadata and review timeline were taken from the JATS XML and were not independently verified.

The discrepancies described above are reported as observations. They do not contribute to the verdict. The REPRODUCED_CLEAN verdict rests on four substantive checks, all of which matched their printed values within rounding.
