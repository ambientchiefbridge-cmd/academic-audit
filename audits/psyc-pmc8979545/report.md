# Audit Report: Long-term prognosis and educational determinants of brain network decline in older adult individuals

- Work ID: `psyc-pmc8979545`
- Track: `psych-behavior`
- DOI: `10.1038/s43587-021-00125-4`
- PMCID: `PMC8979545`
- Journal: Nature aging (2021)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for this article, pinned in `source_snapshot.json` with SHA-256 `e94ebc20f9482f6e139b27092c04fd85a50a73a4864714444d420663c74706e8`. The audit uses the two printed tables in that XML. Table 1 reports demographic, health and Alzheimer's-related variables for 265 older adults, split into a below-college group (n = 92) and a college-or-higher group (n = 173). Table 2 reports linear mixed-model interaction statistics (F, P and 95% confidence limits) for time, education group and baseline age on brain system segregation, under several covariate sets.

The table footnotes give the missing-data counts for each group. Where a row has missing values, the group sizes used below are the printed sizes less those footnote counts. Fourteen deterministic checks were sealed in `proof.json`: five categorical percentage checks, one count-sum check, and eight raw-mean conservation checks. Twelve matched within rounding. Two failed, both on the CSF pTau+ total (chk-05 and chk-14). Table 2 was not sealed as a check.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, percentages, means and standard deviations in Table 1, and the printed P values in its last column. The source anchors for every sealed check are stored in `proof.json` and were produced with `desk.py quote`, not typed by hand.

The failing row is the CSF pTau+ (>67 pg/ml) row. Its printed cells are 15 (18.3%) for the below-college group, 46 (29.7%) for the college-or-higher group, and 62 (26.1%) for the total. The footnote gives the CSF pTau missing counts as 10 for the below-college group and 18 for the college-or-higher group. Those counts imply group sizes of 82 and 155, and a total of 237. The Methods give the same split as "pTau+, n = 61; pTau-, n = 176", which also totals 237.

Two footnote-explained denominators were used as printed. The hypercholesterolemia row gives 65 (37.8%) for the college-or-higher group, with a denominator of 172 after one footnote-listed missing value. The cardiovascular row gives 17 (9.9%) with a denominator of 171 after two missing values. Both reproduce and neither is treated as a discrepancy.

## Deterministic Forensic Verification

Ten categorical rows of Table 1 were reconciled by hand. Four of them were sealed as contingency checks: sex, race, hypertension and CDR above zero. For those four, the printed group sizes (92, 173, 265) are printed in the table header, so every denominator could be bound to a printed token. All four reproduced at one decimal place.

The other six categorical rows (hypercholesterolemia, cardiovascular incidents, traumatic brain injury, APOE e4 positive, CSF pTau+ and PiB amyloid positive) have denominators that come from footnote missing counts. The kernel's binding rule accepts only numbers printed in the quoted text, and a difference of two printed numbers can bind only when the result is itself printed. Those denominators therefore could not be bound, and those rows were not sealed as contingency checks, with one exception: the Methods print counts that sum to the CSF pTau total, so that percentage was sealed (chk-14). Recomputation by hand reproduces every group-level and total-level percentage in those rows except one, the CSF total, which prints 26.1% where 62 of 237 gives 26.16%.

One claim-consistency flow check was sealed on the CSF row. The two printed group counts, 15 and 46, sum to 61, while the printed total is 62. The check returned CLAIM_CONSISTENCY_MISMATCH. Its inputs are printed tokens, so every input is bound. The Methods count of 61 agrees with the group sum and not with the Table 1 total. That comparison is reported as corroboration and was not sealed separately, because the matched-value kernel allows a rounding tolerance of one for two whole numbers. One further check was sealed on the same total: the printed 26.1% does not match 62 of 237, which is 26.16% and rounds to 26.2% (chk-14); the denominator is the sum of the two Methods counts, 61 and 176.

Eight raw-mean conservation checks were sealed on the continuous rows of Table 1: age, education in years, CDR-SB, in-scanner motion, BMI, GDS, CSF pTau and PiB amyloid SUVR. Each check combines the group means and standard deviations with the group sizes and tests whether the printed total mean and total SD are feasible under the pooled within and between sums of squares. For the four rows with footnote missing values, the complete-case sizes (printed size less footnote count) sum to the printed total size, and the kernel accepted that combination. All eight reproduced. The kernel-implied total means were 67.012 for age, 15.812 for education, 26.842 for BMI, 1.065 for GDS, 58.677 for CSF pTau and 1.313 for PiB, and each printed total lies within its rounding interval.

Table 2 was not sealed. The F and P values depend on the denominator degrees of freedom of the mixed model, which the paper does not print. The confidence limits come without standard errors or t values, so a regression-consistency test on them would test only interval containment, which is not substantive under this protocol.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram sets out the CSF row. The group counts 15 and 46 are fixed by their own printed percentages and group sizes, and their sum, 61, conflicts with the printed total of 62. The printed total percentage conflicts with the total size of 237 as well.

Each one-digit alternative was computed. Changing the printed total count from 62 to 61 closes the count-sum mismatch. However, 61 of 237 is 25.74%, which prints as 25.7% and does not match the printed 26.1%. Changing the printed total percentage from 26.1 to 26.2 closes the percentage mismatch, but the count sum still differs by one. No single one-digit change closes both printed values.

At the total size of 237, no integer count reproduces 26.1%. The count consistent with the printed percentage lies between 61.74 and 61.98, which contains no integer. The nearest integer is 62, and 62 of 237 prints as 26.2%. Two other denominators reproduce 26.1%: 62 of 238 is 26.05%, and 61 of 234 is 26.07%. Neither is supported by the printed numbers, because 82 and 155 sum to 237 and the footnote counts of 10 and 18 subtract from 265 to give 237. The Methods counts of 61 and 176 also total 237. The group counts, the Methods and the footnote therefore all support 61 of 237, which is 25.7%, and the printed 62 (26.1%) is the cell that does not fit.

The two failures concern one table cell. They are sealed separately because one tests its count and the other tests its percentage.

## Falsification Checks & Alternative Explanations

The CSF count-sum failure was rerun under each benign alternative the paper does not rule out. With a total denominator of 238, the percentage reproduces, but the group counts still sum to 61 against the printed 62, so the count mismatch remains. With a denominator of 234 and a count of 61, the percentage reproduces, but the printed total of 62 is then wrong. A non-partition reading of the flow is refused by the kernel, which requires disjoint and exhaustive parts. The two education groups are disjoint for CSF-positive counts, so the partition reading applies. The group sizes 82 and 155 are pinned by the printed group percentages: 81, 83, 154 and 156 do not reproduce 18.3% or 29.7%.

The printed P value for the CSF row, 0.080, reproduces only under a continuity-corrected chi-square test, which gives 0.0800. The uncorrected test gives 0.0565. The paper says only that chi-square tests were used, so the correction is not stated and the P value was not sealed. The same applies to the other printed categorical P values. All ten match the corrected chi-square to three decimals, but the uncorrected values differ, for example 0.0026 against a printed 0.004 for sex.

For the continuous rows the P values depend on whether a pooled or Welch t-test was used, and the paper does not say which. Age matches the pooled test, giving 0.1757 against a printed 0.176, while the Welch test gives 0.1582. For GDS, the pooled test over the printed rounding bounds gives P between 0.0105 and 0.0150, which contains the printed 0.012. The Welch test gives 0.0164 to 0.0225, which does not. Because the variant is unstated, these P values were not sealed.

Rows close to a rounding boundary are listed here. None fails. The printed total mean for BMI is 26.85, and the kernel-implied mean is 26.842, with rounding bounds of 26.837 to 26.847. The printed total mean for education is 15.82, and the implied mean is 15.812. The printed total SD for in-scanner motion is 0.07, and the feasible range is 0.0716 to 0.0817, so it overlaps the printed rounding interval only at its lower end. The TBI total is printed as 7.5%, from 19 of 255, which gives 7.451%. The race percentage in the college-or-higher group is printed as 90.8%, from 157 of 173, which gives 90.751%.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and the footnote missing counts in the JATS XML. Table 2 was not verified, because its degrees of freedom are not printed and its confidence limits carry no standard errors. The paper's figures were not used, so no value in this report was read from a figure image. The supplementary material and the two linked GitHub repositories were not examined, so no per-participant data were available to recompute any P value directly.

Complete-case sizes for the rows with missing values were inferred as the printed size less the footnote counts. The kernel accepted them only because they sum to the printed totals, so the inference is itself part of what was tested.

The verdict is FINDING_CONFIRMED on the CSF pTau+ total only, through its count sum and its percentage. The defect is classed as tier 2, table arithmetic, and it is recorded as not affecting the headline result, which is the Table 2 interaction. That interaction was not verified. The verdict does not address study design, covariate choice, or the interpretation of the longitudinal analysis.
