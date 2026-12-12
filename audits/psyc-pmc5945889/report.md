# Audit Report: The Aerobic and Cognitive Exercise Study (ACES) for Community-Dwelling Older Adults With or At-Risk for Mild Cognitive Impairment (MCI): Neuropsychological, Neurobiological and Neuroimaging Outcomes of a Randomized Clinical Trial.

- Work ID: `psyc-pmc5945889`
- Track: `psych-behavior`
- DOI: `10.3389/fnagi.2018.00076`
- PMCID: `PMC5945889`
- Journal: Frontiers in aging neuroscience

## Target Work & Canonical Source Anchors

The target is a randomized trial comparing two combined physical and cognitive exercise conditions (exer-tour, low mental challenge, and exer-score, high mental challenge) in older adults with mild cognitive impairment, published in Frontiers in Aging Neuroscience in 2018 as the Aerobic and Cognitive Exercise Study. Canonical sources are the PMC JATS XML record (`pmc_pmc5945889`, SHA-256 `4d292fd1b68ab718eba313deec7f0887f2d7e405d6cd046dcbcebcdaefe1b363`) and two ClinicalTrials.gov records from the bundle snapshot: NCT02237560 (`ctgov_nct02237560`, SHA-256 `c05067dc59240542030bdf0a96b805a451df8b34ed9f3ef3f1f8c2bd40b21543`) and NCT03313895 (`ctgov_nct03313895`, SHA-256 `3c1040631f4df581f4ccf2df1f9dca55c94d255cc9224a5a7f314f48a5fd1a64`). NCT03313895 is a separate trial registration and was not used in any check.

The text reports randomized groups of 46 (exer-tour), 45 (exer-score) and 20 (game-only), a total of 111, which matches the actual enrollment in NCT02237560. The primary analysis is limited to 14 adherent sMCI participants (7 per exercise arm), with 54 non-adherent sMCI participants used as a comparison in Table 1. Biomarker analyses are stated to use data from a maximum of 16 completers, and neuroimaging analyses a maximum of 8.

## Audited Claims & Verbatim Quotes

The audit recomputed the printed p-values for the omnibus F test and one paired t-test, and compared the degrees of freedom of the partial correlations in Table 4 and Table 5 with the stated maximum sample sizes. Only the first two items are counted checks. Locators were generated with `desk.py quote`. The sample-size statements are "data from completers was available from a maximum of n = 16 for analysis" (biomarkers) and "data from completers was available from a maximum of n = 8 for analysis" (neuroimaging). The omnibus test is reported as "F (3, 7) = 0.85, p = 0.51". The paired t-test is reported in the sentence beginning "Paired t-tests were conducted to examine the change within groups". The partial-correlation method is "Partial correlations, controlling for age and sex".

## Deterministic Forensic Verification

Two checks were run through the kernel, and both returned REPRODUCED_CLEAN.

- chk-3 (nhst, F test): F (3, 7) = 0.85 gives p = 0.5092, which rounds to the printed 0.51. The partial eta-squared implied by the printed F and df is 0.85 × 3 / (0.85 × 3 + 7) = 0.267, consistent with the printed 0.27.
- chk-4 (nhst, paired t-test, Stroop A/C in exer-score): t = −5.5 with df = 6 gives a two-sided p of 0.00151. The printed value is 0.001. Allowing for the rounding of the printed t (5.45 to 5.55), the recomputed p spans about 0.00145 to 0.00159, and the lower end rounds to the printed 0.001. Its degrees of freedom are consistent with the seven exer-score completers in Table 2.

The exer-tour paired test reported as t = −2.6 with df = 5 gives a two-sided p of 0.0483, which rounds to 0.048 at three decimals and is printed as 0.049. Allowing for the rounding of the printed t, this is within tolerance. Its degrees of freedom are consistent with the six exer-tour completers in Table 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the partial-correlation degrees-of-freedom comparison described below, which is reported as an uncounted observation. For a partial correlation with two covariates, the counterfactual sample size is df + 4. For the biomarker table the printed df of 15 and 16 correspond to N of 19 and 20. For the neuroimaging table the printed df values of 5, 6, 7 and 8 correspond to N of 9, 10, 11 and 12. Under the zero-order convention (N − 2), df = 15 implies 17 and df = 8 implies 10. The stated completer maxima are 16 and 8. The printed p-values agree with the printed df: r = 0.50 with df = 15 gives p = 0.041 (printed 0.04), while df = 12 would give 0.069; r = −0.80 with df = 7 gives 0.0096 (printed 0.01), while df = 4 would give 0.056.

For the counted checks, the recomputed p-values sit well inside the printed rounding for the F test and at the rounding edge for the exer-score paired test, as described above.

The printed statistics are the inputs. The implied sample sizes and the recomputed p-values are derived. No value was read off a figure.

## Falsification Checks & Alternative Explanations

The methods anchors for the counted checks are the repeated-measures ANOVA sentence (for the F test) and the paired t-test sentence (for chk-4). Both checks confirm the arithmetic between printed statistics and printed p-values only.

The partial-correlation degrees of freedom in Table 4 and Table 5 imply more participants than the stated completer maxima of 16 and 8, and the printed p-values are consistent with the printed df rather than with the stated maxima. This was not counted as a defect. The text says that data from completers were available from a maximum of 16 and 8, but it does not state which participants entered each correlation, so the correlations may have drawn on a different analysis set (for example participants with baseline-to-3-month change scores who did not complete 6 months). That alternative cannot be excluded from the printed material, and the full-text search found no exclusion count specific to the correlation analyses.

Several other printed values were seen and are not counted. The text gives r = 0.80 and p = 0.003 for the prefrontal cortex and exercise dose, while Table 5 prints r = 0.89 with p = 0.003. The degrees of freedom of 6 give p = 0.017 for r = 0.80 and p = 0.003 for r = 0.89, so the table value agrees with the printed p. The Table 1 retirement row prints 86% for the non-adherent column without a denominator. With n = 54, no integer count yields 86%, since 46 of 54 is 85.2% and 47 of 54 is 87.0%. A different denominator for that row is possible, so the value was not counted.

## Limitations & Scope of Verdict

The verdict covers two recomputed p-values: the omnibus F test and the exer-score paired t-test. Patient-level data were not available, so the correlations, the group-by-time models, and the biomarker and imaging values were not recomputed. The ClinicalTrials.gov records were not used for any check in this bundle, and NCT03313895 was not compared with the paper. Figures were not used. The degrees-of-freedom discrepancy in Tables 4 and 5 and the text-versus-table correlation difference are reported as unresolved observations and do not enter the verdict.
