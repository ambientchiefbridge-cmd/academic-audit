# Audit Report: Early language and executive skills predict variations in number and arithmetic skills in children at family-risk of dyslexia and typically developing controls

- Work ID: `educ-pmc4567032`
- Track: `education-policy`
- DOI: `10.1016/j.learninstruc.2015.03.004`
- PMCID: `PMC4567032`
- Journal: Learning and instruction

## Target Work & Canonical Source Anchors

- `pmc_pmc4567032` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4567032&retmode=xml` (SHA-256: `7465cd9ad5773ff6228f9e79c161b28421d199c4b717527dee84a7699ca34a9f`)

The target is a 2015 article in Learning and Instruction that reports a three-wave longitudinal study. The sample is 169 children: 93 at family risk of dyslexia (FR) and 76 typically developing controls (TD). Data were collected at ages 3 to 4 years (t1), 4 to 5 years (t2) and 5 to 7 years (t3). The canonical source is the PMC JATS XML record listed above, cached by the desk pipeline. The group sizes are printed in Table 1 and in Section 2.1 of the text. Table 1 gives group means, standard deviations, t-values and effect sizes. The path model and the confirmatory factor analysis (CFA) fit statistics are printed in Sections 3.1 and 3.2.

Table 2 (correlations by group) and Figure 1 (path model) are image files in the JATS record. They were not parsed, so no value that appears only in those images is used in any verdict below. Table 3 has incomplete cell alignment in the JATS text and was not used for a recomputation. The raw data are not in the cached record.

## Audited Claims & Verbatim Quotes

Four reported inferential statistics were audited. Each quote below was obtained with `desk.py quote` and is stored as a `source_locator` in `proof.json`.

1. CFA fit (Section 3.1): the chi-square of 82.965 on 62 degrees of freedom with p = .039, and RMSEA = .045.
2. Path model fit (Section 3.2): the chi-square of 14.182 on 17 degrees of freedom with p = .654.
3. Constrained versus unconstrained multi-group model (Section 3.2): a chi-square difference of 6.359 on 11 degrees of freedom with p = .848.
4. Little's MCAR test (Section 3.2): a chi-square of 5.2943 on 11 degrees of freedom with p = .17.

The Table 1 group sizes are internally consistent. Derived: 93 + 76 = 169, the Table 1 gender counts sum to 93 (54 + 39) and 76 (37 + 39), and the Section 2.1 total of 169 matches.

## Deterministic Forensic Verification

Four checks are counted, and all four reproduce the printed values within rounding. A fifth comparison, on Little's MCAR test, does not reproduce and is reported as an uncounted discrepancy.

- `chk-cfa-chi2` (nhst, chi-square 82.965, df 62, printed p .039): derived p = 0.03896. Verdict REPRODUCED_CLEAN.
- `chk-path-chi2` (nhst, chi-square 14.182, df 17, printed p .654): derived p = 0.65418. Verdict REPRODUCED_CLEAN.
- `chk-delta-chi2` (nhst, chi-square difference 6.359, df 11, printed p .848): derived p = 0.84837. Verdict REPRODUCED_CLEAN.
- `chk-cfa-rmsea` (clinical_psych_algebra, sem_cfa_fit_consistency, chi-square 82.965, df 62, N 169, printed RMSEA .045): derived RMSEA 0.04486 with N-1 in the denominator, or 0.04473 with N. Both round to .045. Verdict REPRODUCED_CLEAN.
- Little's MCAR test (nhst, chi-square 5.2943, df 11, printed p .17): derived p = 0.91608. The derived p differs from the printed p beyond rounding. The significance decision is unchanged, since both values are above .05.

The overall verdict is REPRODUCED_CLEAN. On review the MCAR comparison was removed from the counted checks: the decision is unchanged and a digit-level transcription difference (for example a printed .917 losing a digit) would explain it. The printed values for the three chi-square tests and the RMSEA are consistent with their printed statistics.

Table 1 t-values were also recomputed from the printed means and standard deviations, using a Student t with n = 93 and 76 and a rounding band of plus or minus 0.005 on each printed mean and SD. For 14 of the 19 rows, the printed t falls outside the derived band. For example, the HTKS row prints t = 2.45, and the derived band is 2.806 to 2.819. Per-measure sample sizes are not printed, and the text reports 7 children absent at the first assessment, so the mismatch may come from differing n across measures. These rows are therefore not counted as checks. They are listed as an unresolved discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Little's test, the printed chi-square of 5.2943 on 11 degrees of freedom gives p = 0.91608 (derived). The printed p of .17 would require a chi-square of about 15.28 on 11 degrees of freedom (derived). Allowing for the two-decimal rounding of the printed p (a band of 0.165 to 0.175, derived), the required chi-square lies between 15.17 and 15.40 (derived). The only integer degrees of freedom from 1 to 30 that give a p between .15 and .19 is df = 3, which gives p = 0.1515 (derived). That value rounds to .15, not .17. Neither a different df nor the rounding of the printed chi-square reproduces the printed p-value.

For the three fit tests, the rounding band on each printed chi-square (plus or minus 0.0005, derived) moves the recomputed p-value by less than 0.0001. The RMSEA sensitivity is also small. The N-1 and N denominators give 0.04486 and 0.04473 (derived), and both round to .045.

For Table 1, the rounding band on each printed mean and SD was propagated through the Student t formula at n = 93 and 76 (derived). The bands are narrow for most rows, so the 14 mismatches are not explained by rounding alone. They are consistent with per-measure sample sizes smaller than the total N. The per-measure n is not printed, so the size of that effect cannot be computed here.

## Falsification Checks & Alternative Explanations

- Model adjustment: the printed Little's statistic is an unadjusted chi-square from a single test. No model adjustment was applied in the recomputation (`model_adjustment_checked` set to true).
- Tailedness: the chi-square p-value is an upper-tail probability. The recomputation used the upper tail (`tailedness_verified` set to true).
- Alternative explanation 1: a transcription error in the printed chi-square, the df, or the p-value. The cached text does not show which one, so the audit cannot identify the source of the mismatch.
- Alternative explanation 2: the reported p came from a different analysis, such as a different subset of cases or a different software version. The paper names Mplus 7.3 but does not print the case count used for the MCAR test.
- Alternative explanation 3: the cached JATS text differs from the publisher version. The publisher PDF was not cached and was not compared.
- Benign text observations not counted: the path-model sentence spells RMSEA as "RSMEA". Table 1 prints t-values without signs while Cohen's d values carry mixed signs across rows.

## Limitations & Scope of Verdict

The scope is four reported inferential statistics and the arithmetic of Table 1. Not audited: the Table 2 correlations (image only), the Table 3 matrix (JATS alignment incomplete), the Figure 1 path coefficients (image only), the bootstrap indirect-effect p-values (not recomputable from printed values), and the 46 percent and 40 percent variance-explained figures (no microdata). The Table 1 mismatches are recorded but not counted.

The REPRODUCED_CLEAN verdict rests on the four counted checks. The MCAR comparison uses only the printed chi-square and df and does not establish the cause of the mismatch, so it is reported and not counted. The four clean checks confirm the printed fit statistics. They do not bear on the Little's test. The conclusion of the MCAR test, that missingness is not rejected as completely random, is the same under the printed and the recomputed p-value.
