# Audit Report: Multimodal deep learning for Alzheimer's disease dementia assessment.

- Work ID: `ml-pmc9209452`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-022-31037-5`
- PMCID: `PMC9209452`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The paper reports a deep learning framework that classifies participants as normal cognition (NC), mild cognitive impairment (MCI), Alzheimer's disease dementia (AD), or non-AD dementia (nADD), using MRI and non-imaging clinical variables. Table 1 describes eight cohorts (NACC, ADNI, AIBL, FHS, LBDSU, NIFD, OASIS and PPMI). Table 2 reports fusion-model performance as means with standard deviations and bracketed intervals.

The canonical source is the PMC JATS XML, recorded as `pmc_pmc9209452` with SHA-256 `fe3328685e4d62cc329173241325dbbd35546d17c61bfcacb53ffc2ae81a3cd4` in `source_snapshot.json`. The JATS record gives received 2021-08-21, accepted 2022-05-06 and published 2022-06-20. The paper links a code repository (vkola-lab/ncomms2022) and lists four supplementary files, and the six figures are image files. None of these was opened in this pass, so the audit is limited to the JATS text and tables.

## Audited Claims & Verbatim Quotes

The audit covered the gender (male) rows of Table 1 for all eight cohorts, with their printed percentages and chi-square p-values, and the race and ApoE4 columns where the printed values allow a recomputation. The Methods state the test used: "We used one-way ANOVA and χ2 tests for continuous and categorical variables, respectively." The Table 1 footnote states: "The symbol ^ indicates that data was not available for some subjects." The OASIS normal-cognition row prints "164 (38.70%)" with the group size "n = 424". The ADNI normal-cognition row prints the race counts "(436, 36, 8, 1, 0, 3)^" with "n = 481", under the header "Race (White; Black; Asian; Indian; Pacific; Multi-race)".

Table 2 claims were recorded but not tested. For example, the NACC COG accuracy is printed as 0.804 with a standard deviation of 0.011 and a bracketed interval from 0.790 to 0.818.

## Deterministic Forensic Verification

Kernel check used: `contingency`. Twelve checks were run and sealed. Seven returned REPRODUCED_CLEAN, all on gender rows. Five are sealed as confirmed findings: the OASIS gender row (chk-6), the ADNI normal-cognition race counts (chk-9), the ADNI race p-value (chk-10), the AIBL ApoE4 row (chk-11) and the OASIS ApoE4 row (chk-12).

Row counts. Each cohort's male count and group size were bound to the printed cells. The female count was set as group size minus male count, which is a derivation and not a printed value. The row-total check is therefore satisfied by construction. The substantive tests are the printed percentages and the printed chi-square p-values.

Chi-square variant. For the 2 x 2 tables (NIFD and PPMI), the printed p-values match the Yates-corrected chi-square and not the uncorrected one. For the tables with more than two groups, only the uncorrected chi-square applies, and it matches the printed values. The Methods do not state a continuity correction, so the Yates choice is an assumption made from the match and is recorded in the bindings.

| Cohort (gender row) | Printed p | Computed p | Rounding band at printed precision | Status |
|---|---|---|---|---|
| ADNI, 3 groups | 1.364e-3 | 0.00136365 (uncorrected) | 0.0013635 to 0.0013645 | Sealed, chk-1, clean |
| NACC, 4 groups | 1.130e-22 | not kernel-testable (rounds to 0.0 at 8 decimals); scipy uncorrected value 1.130e-22 | not sealed | Percentages sealed as chk-2, clean |
| NIFD, 2 groups | 5.246e-2 | 0.05245545 (Yates) | 0.052455 to 0.052465 | Sealed, chk-3, clean |
| PPMI, 2 groups | 0.1115 | 0.11149259 (Yates) | 0.11145 to 0.11155 | Sealed, chk-4, clean |
| AIBL, 3 groups | 0.1887 | 0.18872476 (uncorrected) | 0.18865 to 0.18875 | Sealed, chk-5, clean |
| OASIS, 4 groups | 3.190e-5 | 3.19e-05 (uncorrected) | 3.185e-5 to 3.195e-5 | Sealed, chk-6, p consistent |
| FHS, 4 groups | 0.1032 | 0.10316434 (uncorrected) | 0.10315 to 0.10325 | Sealed, chk-7, clean |
| LBDSU, 3 groups | 7.863e-3 | 0.00786308 (uncorrected) | 0.0078625 to 0.0078635 | Sealed, chk-8, clean |

Near-threshold rows. The following p-values sit close to a band edge: ADNI (0.00136365 against a lower bound of 0.0013635), NIFD (0.05245545 against a lower bound of 0.052455), and LBDSU (0.00786308 against an upper bound of 0.0078635). Each still lies inside its band. A different rounding or test variant could move these values across the band.

Gender percentages. The kernel found no percentage mismatch in seven of the eight rows. The one exception is the OASIS normal-cognition row, described in the finding section below.

Sibling rows. Every cohort's gender row was run. The only failure among the gender rows is the OASIS normal-cognition cell.

Race rows. The ADNI normal-cognition counts (436, 36, 8, 1, 0, 3) sum to 484 (computed) against a printed group size of 481. The header lists Multi-race as a separate category, and the caret footnote covers missing data, which can lower the sum but not raise it. Every other race row sums to its group size or less. The uncorrected chi-square on the three ADNI race rows gives p = 0.12135 (computed), against a printed 1.132e-1 (band 0.11315 to 0.11325). The same test reproduces the printed race p-value in the other five cohorts that print one: NACC 0.05349, NIFD 0.65315, PPMI 0.29102, OASIS 0.80980 and FHS 0.93797 (computed; not sealed).

ApoE4 rows. The three AIBL cells carry no caret. Two reproduce (12/480 = 2.50 percent, 14/79 = 17.72 percent). The third, 12/102 = 11.7647 percent, prints as 11.76 at two decimals, against a printed 11.77. The four OASIS cells also carry no caret, and none reproduces from the printed group size:

| OASIS group | Printed | Recomputed from printed n | Denominator that fits the printed percentage |
|---|---|---|---|
| NC | 121 (29.88%) | 121/424 = 28.54% | 405 |
| MCI | 9 (36.00%) | 9/27 = 33.33% | 25 |
| AD | 102 (56.98%) | 102/193 = 52.85% | 179 |
| nADD | 8 (47.06%) | 8/22 = 36.36% | 17 |

The OASIS ApoE4 p-value is printed as 1.689e-9. The chi-square gives 1.9e-7 with the printed group sizes and 1.6e-8 with the fitted denominators (both computed). The ADNI, NACC and FHS ApoE4 cells carry the caret (except one FHS cell with a count of 0), so their denominators are not printed. With the denominators implied by the percentages, the ADNI value reproduces (3.117e-22) and so does the FHS value (0.05704). The NACC value does not: the implied denominators 2000, 833, 663 and 131 give 6.78e-25 (computed) against a printed 8.026e-49. The kernel rounds p-values to eight decimals and cannot test values this small, so the NACC value is recorded here and in the examination inventory without a kernel verdict.

Not tested. The one-way ANOVA p-values for age, education, MMSE, CDR and MoCA cannot be recomputed, because no kernel mode takes printed means, SDs and group sizes and no F value is printed. Table 2 cannot be recomputed: its interval method is not stated, the printed intervals do not follow a single formula, and no per-subject predictions are printed. The abstract restates performance values that also cannot be recomputed.

Counts. Twelve `contingency` checks were run and sealed. Seven are REPRODUCED_CLEAN. Five are confirmed findings. One further p-value (NACC gender) was computed by hand and not sealed because the kernel rounds p-values to eight decimals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

OASIS gender. The first finding is in the OASIS normal-cognition gender cell. The printed count is 164 and the printed group size is 424 (both printed). The recomputed percentage is 164/424 = 38.6792 percent (computed), which prints as 38.68 at two decimals. The printed value is 38.70 (printed). The difference is 0.0208 percentage points, and the half-unit tolerance at two decimals is 0.005, so the difference lies outside the tolerance.

Counterfactual denominators. For the printed 38.70 to arise from count 164, the denominator would have to be about 423.8 (computed), which is not an integer. Checking the integer range 400 to 450 (computed) found no denominator that gives 38.70 for count 164. Checking counts 150 to 180 with denominator 424 (computed) found no count that gives 38.70.

Counterfactual counts. Counts of 163 and 165 (computed) give 38.44 and 38.92 percent respectively with denominator 424. Neither matches the printed value.

Implied count. The printed percentage implies a count of 164.09 (computed from 0.3870 times 424), which rounds to the printed count of 164. The printed p-value of 3.190e-5 is reproduced by the same 164 of 424 table (uncorrected chi-square), so the count and group size agree with the p-value. The disagreement is confined to the printed percentage.

ADNI race. Changing one cell reconciles both ADNI race findings. With 432 in place of 436, the row sums to 480, which fits within 481, and the chi-square p-value is 0.11316, which prints as 0.1132. With 431 or 433 the p-value is 0.11115 or 0.11518 (all computed). The paper does not print 432, so this is a candidate explanation and not a correction.

AIBL and OASIS ApoE4. For AIBL, a printed 11.76 would match the count and the group size, and the printed p-value of 8.951e-9 is reproduced by the same counts and group sizes. For OASIS, no single changed digit reconciles the row, because all four cells differ.

## Falsification Checks & Alternative Explanations

Missing data in the race and ApoE4 columns. Missing data cannot explain a race sum above the group size. For the OASIS ApoE4 row, smaller denominators of 405, 25, 179 and 17 would explain the percentages, and missing genotypes are a plausible reason. The table marks missing data with a caret elsewhere and does not mark these cells, and the smaller denominators do not reproduce the printed p-value either, so the row stays sealed. For AIBL, the denominators that print 11.77 for a count of 12 would lie between 101.91 and 102.00 (computed), which excludes 102 and contains no other integer.

Alternative denominator from missing data, OASIS gender. The caret footnote marks cells where data were unavailable, but the OASIS gender cell carries no caret. A smaller denominator would also change the percentage: 164/423 gives 38.77 percent and 164/425 gives 38.59 percent (both computed). Neither gives 38.70.

Alternative rounding convention. Truncation of 38.6792 gives 38.67 and ceiling rounding gives 38.68 (both computed). Neither gives 38.70.

Alternative test variant. The percentage does not depend on the chi-square variant, so the test choice cannot explain the mismatch.

Alternative count. A transcription of 163 or 165 would also fail (see above), and the printed p-value agrees with 164, which argues against a count typo.

Methods statement used for all checks: "We used one-way ANOVA and χ2 tests for continuous and categorical variables, respectively."

## Limitations & Scope of Verdict

The verdict covers the gender, race and ApoE4 columns of Table 1 only. It does not assess Table 2, the ANOVA p-values, the abstract, the six figures, the four supplementary files, or the linked code repository. Those items are recorded in the examination inventory as untested or unavailable.

The findings are descriptive Table 1 entries. The OASIS gender percentage and the AIBL ApoE4 percentage are tier 3 (minor rounding). The ADNI race counts, the ADNI race p-value and the OASIS ApoE4 row are tier 2 (table arithmetic). All are recorded as not affecting the headline classification results, because none is an input to the reported model performance. The report makes no statement about intent.

The Yates assumption for the two 2 x 2 tables, the uncorrected chi-square for the larger tables, and the treatment of the female counts as derived are stated above and apply to every sealed chi-square check.

Rows run: 12 `contingency` checks. Rows sealed: 12. Verdicts: 7 REPRODUCED_CLEAN and 5 confirmed findings (2 tier 3, 3 tier 2).
