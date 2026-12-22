# Audit Report: Deconstructing eye contact perception: Measuring perceptual precision and self-referential tendency using an online psychophysical eye contact detection task.

- Work ID: `psyc-pmc7069644`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0230258`
- PMCID: `PMC7069644`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2020 online psychophysics study (PLoS ONE, DOI 10.1371/journal.pone.0230258) of eye contact detection. Phase I recruited an online sample and analysed 299 participants with valid data for the forward-face condition after exclusions (282 analysed) and 297 for the deviated-face condition (269 analysed), as printed in the Methods and Table 1. Phase II re-tested a subset for test-retest reliability, with 110 forward-face and 97 deviated-face participants in Table 3.

The canonical source is the JATS full-text XML for PMC7069644, retrieved from NCBI E-utilities (source id `pmc_pmc7069644`, SHA-256 recorded in `source_snapshot.json`). Every number in this report comes either from the printed text or printed tables of that XML, or from a computation performed in this audit. No figure image was read, and no value in this report was taken from a figure. The supplementary files (S1 to S4 tables and S1 to S2 files) were not retrieved and were not used.

## Audited Claims & Verbatim Quotes

The audited claims are the printed statistics in Table 1 (sample counts), the six ANOVA F-tests in the Results paragraphs on head orientation, sex and age, and the two Model 1 rows of the hierarchical regression in Table 5. Each counted check carries a `source_locator` produced by `desk.py quote`. The Table 1 counts are quoted from the table body, the F-tests from the Results text, and the regression rows from the Table 5 body.

Representative verbatim quotes used as anchors: "F (1, 254) = 42.576, p < .001" (head orientation effect on slope); "F (1, 254) = 620.050, p < .001" (head orientation effect on threshold); "F (1, 254) = 4.884, p = .028" (interaction on slope); "F (1, 254) = .452, p = .502" (sex effect on slope); "F (1, 254) = 1.702, p = .193" (sex effect on threshold); "F (1, 254) = .043, p = .836" (interaction on threshold); "Threshold-Forward .078 -- 23.633 < .001 8.323 (1.712) 4.861 < .001" (Table 5, ER-40 Model 1); and "Slope-Deviated .142 -- 44.252 < .001 .767 (.115) 6.652 < .001" (Table 5, RME Model 1).

## Deterministic Forensic Verification

I ran 10 substantive checks through the kernel and sealed all 10. Two are denominator reconciliations of Table 1 (race/ethnicity partition summing to N = 299, and the male/female split summing to N = 299; both use `supplement_conservation` in `denominator_conservation` mode with zero declared exclusions). The printed Table 1 percentages also reproduce from the counts: all twelve printed percentages (four race rows across the male, female and all columns) match the printed one-decimal values. Six are F-tests recomputed with `nhst` from the printed F, df1 = 1, df2 = 254, and the printed p. Two are Table 5 Model 1 rows recomputed with `regression_consistency` from beta, standard error and t, with df 280 (N = 282) and df 267 (N = 269). The regression rows also meet the substantive requirement because they print a standard error and a t value.

Derived values, not printed: the recomputed F-test p-values were 3.66e-10 (F = 42.576), 4.09e-70 (F = 620.050), 0.0280 (F = 4.884), 0.5020 (F = .452), 0.1932 (F = 1.702) and 0.8359 (F = .043). These agree with the printed p-values at the printed precision. The Table 5 ratios beta/SE are 4.8616 (ER-40 Model 1) and 6.6696 (RME Model 1), against printed t values of 4.861 and 6.652. The printed t values are within the half-unit rounding bounds of the printed beta and standard error: for ER-40 Model 1 the bound is [4.8599, 4.8633], and for RME Model 1 it is [6.636, 6.703].

Rows run: 10 kernel checks, 10 sealed. Rows computed outside the kernel and not counted: the Table 5 remaining rows (ER-40 Models 2, 3a, 3b; RME Models 2, 3a, 3b), the Table 2 sibling weighted-mean reconciliations, and the Table 4 star levels. I checked all 18 printed Table 5 rows against half-unit rounding bounds on beta and standard error: 17 of 18 contain the printed t value. The exception is RME Model 3a threshold-forward (see the discrepancy list below). All 9 Table 2 rows pass the weighted-mean check: the male and female means with their n reproduce the printed All-column mean inside half-unit windows. Those checks were not counted because no kernel mode was run on them. For Table 4, the t and p values I derived from each printed r and n agree with the printed stars for the cells I tested. Cells near a threshold are ER-40 threshold-deviated (r = .129, p = .035, one star), QCAE threshold-forward (r = -.126, p = .035, one star), and ASQ slope-forward (r = -.111, p = .063, no star). None of these is counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows which printed quantities feed each counted check. Where a printed value fails, the mechanism is a single cell or a text value that disagrees with the rest of its own row or table.

Discrepancies seen but not counted. First, Table 5, RME Model 3a, threshold-forward prints t = -7.48 and p = .455. The printed coefficient and standard error give beta/SE = -2.096 / 2.802 = -0.748, and a t of -0.748 with df 265 (N = 269 less four parameters, assumed) gives p = 0.455, matching the printed p. A t of -7.48 would give p near 1e-12. The printed t therefore appears to be a single decimal-place error, and the row's own p and coefficient contradict it. Under the rule for single-cell typos, it is not counted.

Second, the Results text gives the deviated-face slope as M = 2.80 (SD = 2.11), while Table 2 gives 4.8 (2.2) for the same measure, with male and female values of 4.9 and 4.8 in the table and 4.87 and 4.73 in the text. Changing the leading digit of 2.80 to 4.80 closes the gap, and the table cells contradict the text value. Not counted.

Third, the text sex-split forward-face slope means (men 5.42, women 5.84) differ from Table 2 (5.3, 5.9) by 0.12 and 0.06 points, and the deviated female mean differs by 0.07. These differences are under the 0.2-point rounding tolerance. Not counted.

Fourth, the threshold means in the text (forward 0.84, deviated 0.69) round to the Table 2 values (0.8, 0.7). No discrepancy.

## Falsification Checks & Alternative Explanations

The six F-tests share df2 = 254. For a two-group mixed ANOVA on N = 282 forward-face participants the error df would be 280, so 254 implies 256 cases. The paper does not state an exclusion of that size. The printed p-values reproduce at df2 = 254, and the printed partial eta-squared values also reproduce from F/(F + 254): .144, .709, .019, .002, .007 and .000. The consistency of eta-squared with df 254 shows that the analyses used 254 as the denominator df. The mismatch with the reported N would disappear under an undisclosed exclusion, so it is listed here and not counted.

Deviated-face exclusions. The text reports 297 deviated-face participants at Phase I, minus 22 flagged for poor fit and 13 for overfitting, which gives 262, but the analysed N is 269. The 7-person gap closes if 7 participants were flagged by both criteria, and the paper does not say whether the two sets overlap. The forward-face exclusions reconcile exactly (299 - 7 - 10 = 282). Because the deviated split fails without an overlap assumption, I did not count the forward split either, under the sibling rule.

Sample size in correlations. Table 4 gives n = 281 for forward faces, while Table 2 gives 282. This one-participant difference is undisclosed and is not counted.

Alternative explanation for the regression rows. Model 1 has one predictor, so df = N - 2 is the appropriate df. The squared t values match the printed model F values (4.861 squared is 23.63, against 23.633; 6.652 squared is 44.25, against 44.252). The residual df implied by the printed R-squared values, about 280 for R-squared 0.078 (range 277 to 281) and about 267 for R-squared 0.142 (range 266 to 268), are consistent with N = 282 and N = 269 respectively.

## Limitations & Scope of Verdict

This verdict covers only the deterministic recomputations listed above, from the JATS full text of the paper. It does not cover the supplementary tables (S1 to S4), the raw participant data, the test-retest ICC values in Table 3, which cannot be recomputed without the item-level data, or the Table 5 rows beyond the two counted ones. The REPRODUCED_CLEAN verdict is based on 10 checks, 8 of which are F-tests or regression rows and 2 of which are denominator checks, and it does not assert that every printed value in the paper is internally consistent. The discrepancies listed in this report are reported as observed and are not findings under the audit brief, because each one is either a single-cell or text typo contradicted by the rest of its row, or a mismatch that depends on an exclusion or denominator the paper does not state.
