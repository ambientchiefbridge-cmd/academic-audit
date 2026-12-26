# Audit Report: Tirzepatide on obstructive sleep apnea-related cardiometabolic risk: secondary outcomes of the SURMOUNT-OSA randomized trial.


- Work ID: `clin-pmc12920140`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-04071-1`
- PMCID: `PMC12920140`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is a prespecified secondary analysis of the SURMOUNT-OSA program, two 52-week randomized, double-blind, placebo-controlled phase 3 studies registered as NCT05412004. The canonical source is the PMC JATS XML record `pmc_pmc12920140` (retrieved as recorded in the source snapshot; the SHA-256 hash is in `source_snapshot.json`). The text reports 469 randomized participants: study 1 with tirzepatide n = 114 and placebo n = 120 (234 in total), and study 2 with tirzepatide n = 120 and placebo n = 115 (235 in total). The audit covers the baseline table (Table 1) and the treatment-change table (Table 2). The ClinicalTrials.gov record and the supplementary material were not downloaded and were not compared.

## Audited Claims & Verbatim Quotes

Table 1 prints, for each study arm and each study total, counts with percentages for the binary rows (female sex, hypertension, prediabetes), counts with percentages for the sleep apnea severity categories, and means with standard deviations for age, body mass index, apnea-hypopnea index, systolic and diastolic blood pressure, and HbA1c. A representative printed passage from the table is "Female, n (%) 36 (31.6) 41 (34.2) 77 (32.9) 33 (27.5) 32 (27.8) 65 (27.7)". The audited claims are the printed counts, percentages, arm means and standard deviations, and the printed study totals. The Table 2 values were audited for internal consistency only, as described below. The text states that "the ETD between tirzepatide and placebo for percent change in hsCRP ... was significant both in study 1 (−28.9% ± 8.2%; P = 0.003)", and this matches the table value.

## Deterministic Forensic Verification

Fourteen checks were sealed and each reproduced: two contingency checks and twelve weighted-mean checks. The two contingency checks cover the female, hypertension and prediabetes rows in each study, which is twelve printed percentage cells. Each printed percentage equals the printed count divided by the printed arm n, rounded half-up to one decimal. The twelve weighted-mean checks cover six variables in each study (age, body mass index, apnea-hypopnea index, systolic and diastolic blood pressure, and HbA1c). For each, the arm means weighted by the printed arm n's were compared with the printed study total mean, and the pooled standard deviation (within-group and between-group sums of squares, sample denominator) was compared with the printed total SD. All twelve pass within the half-unit rounding bounds of every printed value.

Rows run but not sealed: the 21 sleep apnea severity percentage cells, the 16 Table 2 percent-change cells, and the systolic and diastolic estimate pairs in Table 2. The severity percentages reproduce on block sums that are not printed anywhere in the paper, so their denominators cannot be bound to printed tokens. The Table 2 items are discussed below.

Printed values are the counts, percentages, means, standard deviations and n's. Derived values are the percentages recomputed from counts, the weighted means and the pooled standard deviations. No value was read from a figure image.

Two rows sit near a threshold. The study 1 HbA1c weighted mean is 5.649 against a printed 5.7, a gap of 0.051 against a permitted two half-units of 0.10. The study 2 DBP pooled SD is 8.440 nominal, with a rounding range of 8.386 to 8.493, against a printed 8.5; the overlap with the printed interval 8.45 to 8.55 is narrow but present.

Table 2 was checked by hand. The systolic and diastolic estimated treatment differences equal the difference of the printed arm values exactly (for example −9.6 − (−1.7) = −7.9 mmHg). The percentage-change estimated treatment differences do not equal the difference of the printed arm values (study 1 hsCRP: −22.8 by difference, against a printed −28.9). They do match the ratio of the arm values, (1 + arm1/100) / (1 + arm2/100) − 1, within the half-unit rounding bounds in all 16 study-by-outcome cells. The paper does not state the scale on which these values are estimated, so these comparisons were not sealed. The printed study 1 hsCRP p-value of 0.003 is reproduced on the log-ratio scale (z = 2.96, p = 0.0031) and not on the naive estimate divided by the standard error (z = 3.52, p = 0.0004).

Precheck flagged three count-and-percentage leads in study 2 placebo (female, hypertension, prediabetes), which fit a denominator of 114. They fit the printed arm n of 115 (32/115 = 27.8%, 91/115 = 79.1%, 64/115 = 55.7%), so they are resolved and are included in the sealed binary checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that drives the sealed checks is the reconciliation of each printed percentage with its printed count and its own denominator, followed by the reconciliation of pooled means and standard deviations with the arm values. The sensitivity of the severity checks to the denominator is direct. With the printed study 1 placebo arm n of 120, the moderate count 43 gives 35.8%, against a printed 36.1%; with the block sum of 119 it gives 36.1%. With the printed study 2 tirzepatide arm n of 120, the severe count 84 gives 70.0%, against a printed 70.6%; with the block sum of 119 it gives 70.6%. The printed percentages therefore reproduce on the block sums and not on the printed arm n's.

The sensitivity of the mean checks to the SD convention is also direct. Using a population SD (denominator N) instead of a sample SD (denominator N − 1) for the pooled total would move five of the twelve printed total SDs outside their rounding bounds (study 1 age 11.435 against printed 11.5; study 1 AHI 30.916 against 31.0; study 1 SBP 11.349 against 11.4; study 2 DBP 8.422 against 8.5; study 2 AHI 26.623 against 26.7). The sample convention is the one that reproduces the printed values.

## Falsification Checks & Alternative Explanations

The alternative denominators for the severity categories were tested in the order the audit method prescribes: the printed arm n, then the block sum, then the overall N. The block sum reproduces every printed severity percentage in the sealed checks. The printed arm n's do not, and they are not used.

The shortfalls in the severity block are the principal item not sealed. Study 1 placebo sums to 119 against a printed n of 120; study 2 tirzepatide sums to 119 against 120; study 2 placebo sums to 114 against 115; the study 1 total sums to 233 against 234; and the study 2 total sums to 233 against 235. The paper does not print a missing-category count for this block and does not state that the data are complete, and the column headers print randomized n's rather than a block total. The shortfall is therefore reported as an unanswered-item possibility and not sealed as a defect. Because the block sums are not printed, the severity percentages could not be bound to printed tokens, which is a second reason they are not in the sealed set. A reviewer may reasonably treat the printed column-header n as the block total; if so, these shortfalls would be counts that do not reconcile and would need sealing as tier 3 items, and the percentages would then need a separate denominator binding.

The Table 2 percentage-change estimates were tested against two alternative scales. On the difference scale all 16 cells miss the printed value by more than the rounding bound, and on the ratio scale all 16 match. The paper does not state the scale, so no check was sealed on either basis.

The study 2 systolic blood pressure p-value (printed 0.007) sits at the edge of the range implied by the rounding of its confidence limits (0.0045 to 0.0072) under a normal reference distribution. The test and its degrees of freedom are not stated, so this value was not sealed.

## Limitations & Scope of Verdict

The verdict covers Table 1 only, for the sealed checks, and the Table 2 consistency reading described above. The mediation analyses in Figure 2 are bootstrap estimates whose inputs are not printed, so they cannot be recomputed from the publication. Figure 1 (participant disposition) was not used for any check. The paper's statistical model, including its covariates and degrees of freedom, is described in the text only in general terms, so p-values in Table 2 were not sealed as recomputed tests. The source is the published record; any later correction was not examined. The verdict REPRODUCED_CLEAN means that no sealed check failed. It does not assert that the unanswered severity shortfalls or the scale of the Table 2 estimates are reconciled by the authors.
