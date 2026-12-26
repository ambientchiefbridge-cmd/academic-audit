# Audit Report: Deep-coverage whole genome sequences and blood lipids among 16,324 individuals.

- Work ID: `nutr-pmc6107638`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-018-05747-8`
- PMCID: `PMC6107638`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6107638` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6107638&retmode=xml` (SHA-256: `12b66476043fd544a7d01144910981e6e070c36ff49dfafc7949d445526271b7`)

The target is a 2018 cohort study of whole-genome sequences from four ancestry groups, with four plasma lipid traits. The parsed JATS XML contains two tables and three figures. Table 1 reports odds ratios for extremely high and extremely low LDL-C by monogenic carrier status and by a polygenic score, separately for European American (EA) and African American (AA) participants. Table 2 reports linear-regression betas, standard errors and p-values for LDL-C in the same groups. The abstract and Results state a sample of 16,324 participants; the Discussion states 16,342. Supplementary files were listed in the source but not retrieved, so no supplementary count is used in any check below.

## Audited Claims & Verbatim Quotes

The checks cover the eight odds ratios in Table 1 and three count or percentage statements in the text that describe the same quantity as a Table 1 count or another text statement. Quotes were taken with the repository quote tool, so each is verbatim in the cached source.

- Table 1, EA high block: "EA 5910 284 5 64 10.92 (3.71, 32.14)" and "7.65 (5.56, 10.52)".
- Table 1, AA high block: "7.43 (3.01, 18.35)" and "3.2 (2.1, 4.89)".
- Table 1, EA low block: "21.73 (6.2, 76.15)" and "10.38 (7.69, 14.02)".
- Table 1, AA low block: "13.83 (6.25, 30.62)" and "3.7 (2.46, 5.58)".
- Abstract: "We perform WGS in 16,324 participants".
- Discussion: "We performed WGS in 16,342 ethnically diverse individuals".
- Results: "Of the 287 EA participants with extremely high LDL-C, 2% carried a monogenic mutation and 23% had a high polygenic score".
- Discussion: "For example, in EA individuals, both high polygenic score and a monogenic mutation confer similar effects (~30 mg/dl higher LDL-C) but a high polygenic score is present in 20% of participants with extremely high LDL-C".

## Deterministic Forensic Verification

Eleven checks were run and all eleven were sealed: eight `log_ratio_ci_midpoint` checks on Table 1 odds ratios (all REPRODUCED_CLEAN) and three `claim_consistency` matched checks (all FINDING_CONFIRMED). The eight odds-ratio checks test whether each printed odds ratio equals the geometric midpoint of its printed interval, at the printed precision. The three matched checks compare two printed values for the same quantity.

Derived values for the odds ratios (computed by hand from the printed interval using the normal approximation, SE = (ln upper minus ln lower) / 3.92). The geometric midpoints are: EA high monogenic 10.920; EA high polygenic score 7.648; AA high monogenic 7.432; AA high polygenic score 3.205; EA low monogenic 21.729; EA low polygenic score 10.383; AA low monogenic 13.834; AA low polygenic score 3.705. All eight agree with the printed odds ratio at the printed decimals. Interval-derived p-values were compared with the printed p-values over the rounding bounds of the printed odds ratio and interval limits. For example, EA high monogenic derives to 1.42 x 10-5 (rounding range 1.40 to 1.45 x 10-5) against 1.4 x 10-5 printed, and AA low polygenic score derives to 3.8 x 10-10 (range 2.2 to 6.6 x 10-10) against 3.9 x 10-10 printed. These p-values were not bound to the kernel, because the printed p cells carry spaced exponent notation.

Table 2 was checked by hand. Derived t = beta / SE, with two-sided p at df = N minus 6 (5,904 for EA; 4,374 for AA), counting the sex, age, age-squared, carrier and score terms. For the eight rows, the printed p lies inside the rounding bounds of the printed beta and SE. The EA high monogenic row derives to 2.05 x 10-4 (range 2.03 to 2.07 x 10-4) against 2.1 x 10-4 printed, which is at the edge of the rounding range. These rows were not sealed, because beta and SE alone do not test a result under the substantive-check rule and no CI or t value is printed.

Table 1 PAF columns were recomputed by hand. The paper states no formula, but the share of extreme cases that are exposed times (OR minus 1) / OR reproduces all eight printed values: 1.60, 19.6, 2.79 and 9.2 in the high block, and 2.00, 25.9, 4.68 and 10.7 in the low block. For example, 64/284 x (1 - 1/7.65) = 19.6. With 287 in place of 284 the same row gives 19.4, so the printed PAF also fits 284. No kernel mode covers this formula, so these rows were not sealed.

The ARIC-EA replication estimate, 42.8 mg/dl (95% CI 40.0 to 47.5), lies inside its interval but not at its midpoint of 43.75. The interval method is not stated and no standard error is printed, so this was not sealed.

Counts in Table 2 for monogenic carriers differ between blocks with the same N total: EA 18 (high block) and 12 (low block); AA 25 and 28. The regression sample for each block is not stated, so this was left unsealed. The Table 1 carrier counts for extreme groups (5, 6; 7, 11) are smaller than the Table 2 carrier totals for their ancestry in every case, and no control-group counts are printed, so the odds ratios cannot be rebuilt from 2 by 2 tables.

Three findings were sealed. First, the sample size is printed as 16,324 in the abstract and as 16,342 in the Discussion, a gap of 18 with final digits transposed. Second, the Results print 287 EA participants with extremely high LDL-C, while Table 1 prints N extreme 284 for the same row; the printed 2% and 23% reproduce with 284 (5 and 64 carriers) and not with 287. Third, the Discussion gives 20% of EA extremely-high participants with a high polygenic score, while the Results and the abstract give 23%. Table 1 gives 64 of 284 (22.5%), so 23% agrees with the table and 20% does not; 20% would correspond to 56 or 57 of 284.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The three findings are count-level changes. For the sample size, a 16,342 total would require 18 more participants than the abstract and Results state; no sample-flow figure is printed in the cached text. For the EA count, the printed 2% and 23% reproduce with N = 284: 5 / 284 = 1.8% and 64 / 284 = 22.5%. With N = 287 the same 64 carriers give 22.3%, which would print as 22%, so 287 cannot reproduce the 23% printed in the same sentence without a change in the carrier count. For the discussion percentage, 20% of 284 is 56.8 individuals, which would correspond to 56 or 57 carriers rather than the printed 64.

The kernel tolerance for a whole-number count is one unit (half a unit on each side), so every gap above one unit is flagged. Each of the three findings exceeds that tolerance. The odds-ratio checks have a midpoint tolerance of 0.005 for two-decimal printed values, and every printed odds ratio lies within it.

## Falsification Checks & Alternative Explanations

For the odds-ratio checks, the methods sentence used is "In a multivariable model, we associated likelihood of membership within the extreme tail of a trait with monogenic mutation carrier status, high (top 5th percentile) or low (bottom 5th percentile) polygenic score, age, age 2 , and". The log-scale midpoint is the expected estimator for a logistic-regression odds ratio with a symmetric Wald interval, so an asymmetric or multiplicative explanation would show up as a midpoint mismatch. None appeared.

For the sample-size finding, the alternative is a different sample for the Discussion, such as the count before quality control. The Results sentence states that 16,324 participants with lipid data were included, and no sentence in the cached text gives 16,342 as a separate count, so the alternative is not supported by the printed text.

For the EA count, a benign alternative is that three individuals with missing covariates were dropped from Table 1 but retained in the text. Table 1 prints N total and N extreme with no footnote about dropped individuals, and the 23% figure is consistent only with 284, so this alternative is not supported by the printed text. It cannot be excluded without the Supplementary Table 2 flow data, which was not retrieved.

For the 20% statement, the alternative is that a different denominator was used. The sentence names the same group as the Results sentence, and no footnote states another denominator, so the two printed percentages are treated as the same quantity.

Three items were left unsealed for the reasons stated above: the Table 1 PAF columns (reproduced by hand, no kernel mode), the off-center ARIC-EA interval, and the Table 2 monogenic carrier counts (no regression sample stated).

## Limitations & Scope of Verdict

The audit covers the cached JATS XML, which includes Tables 1 and 2 and the text. Supplementary Tables 1, 2 and 13, the supplementary figures and the replication results reported for ARIC were not retrieved, so they are not checked. The odds ratios were not reproduced from 2 by 2 counts, because the control-group counts are not printed. The p-values for Table 2 were computed under a normal-theory df assumption (N minus 6), and the stated df was not printed.

The findings are discrepancies between printed counts and percentages. None of the three changes a reported odds ratio, regression estimate or significance decision, so each is recorded as not affecting the headline claim. The overall verdict is limited to the eleven sealed checks and the unsealed items listed above. A textual typo, "3.71(32.14)" in the Results with the separator missing, was noted and is not counted as a numerical discrepancy because the printed numbers agree with Table 1.
