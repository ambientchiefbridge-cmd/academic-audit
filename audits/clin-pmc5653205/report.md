# Audit Report: A novel electronic algorithm using host biomarker point-of-care tests for the management of febrile illnesses in Tanzanian children (e-POCT): A randomized, controlled non-inferiority trial.

- Work ID: `clin-pmc5653205`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002411`
- PMCID: `PMC5653205`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The canonical sources are the PMC JATS XML for PMC5653205 (`pmc_pmc5653205`, SHA-256 `2700c6bf13d5eab5f98c5c0b3e7ee29cbb05a84238b59c9ae030855bc3e6ab7b`) and the ClinicalTrials.gov record for NCT02225769 (`ctgov_nct02225769`, SHA-256 `3f5ab574dff4723cee78a69c80ada36f152f1986d582a365c80df27d4186d7a2`). The trial randomized 3,192 febrile children aged 2 to 59 months, with 1,596 in the e-POCT arm and 1,596 in the ALMANACH arm, and a routine-care cohort of 547 children (Table 3). The per-protocol analysis includes 1,586 e-POCT and 1,583 ALMANACH children (Table 4) and 544 routine-care children (Table 7).

The registry record lists the primary outcome as "Proportion of clinical failure by day 7 compared among the 3 study arms", with an actual enrollment of 3,192 and a first submission date of 2014-08-22. The printed analyses are per-protocol and report pairwise comparisons, so the registry comparison was described but not run as a formal `registry_diff` check.

## Audited Claims & Verbatim Quotes

The abstract states the primary result as "risk difference of clinical failure -1.7, 95% CI -3.0, -0.5", and Table 4 reports the same arm counts (2.3% of 1,586 and 4.1% of 1,583 with clinical failure by day 7). The four comparisons audited as contingency checks are the following printed rows:

- Table 4, primary outcome: "Clinical failure by day 7 2.3 (37/1,586) 4.1 (65/1,583) -1.7 (-3.0, -0.5) 0.57 (0.38, 0.85) 0.005".
- Table 7, primary outcome against routine care: "Clinical failure by day 7 2.3 (37/1,586) 4.6 (25/544) -2.3 (-4.2, -0.4) 0.51 (0.31, 0.84) 0.007".
- Table 4, severe adverse events by day 30: "Severe adverse events by day 30 0.6 (10/1,586) 1.5 (24/1,583) -0.9 (-1.6, -0.2) 0.42 (0.20, 0.87) 0.02".
- Table 4, antibiotic prescription at day 0: "Antibiotic prescription at day 0 11.5 (182/1,586) 29.7 (470/1,583) -18.2 (-21.0, -15.5) 0.39 (0.33, 0.45) <0.001".

The Methods state that associations were "checked using the chi-squared test", and the Table 4 and Table 7 footnotes label the p-values as from a chi-squared test.

## Deterministic Forensic Verification

Four `contingency` checks were run on the printed counts, and all returned REPRODUCED_CLEAN. The p-values were recomputed with the uncorrected Pearson chi-square, which matches the printed values. The Yates-corrected values differ at the printed precision for the primary outcome (0.00639 against a printed 0.005), so the printed p-values appear to use the uncorrected statistic.

Derived values, computed from the printed counts and not printed in the source:

- Primary outcome, Table 4: chi-square 7.9968, p 0.00469, Fisher exact p 0.00478.
- Primary outcome, Table 7: chi-square 7.3381, p 0.00675.
- Severe adverse events, Table 4: chi-square 5.8541, p 0.01554.
- Antibiotic prescription, Table 4: chi-square 160.86.

Table 5 was reconciled to Table 4 by addition. The day 0 to 3 and day 4 to 7 clinical-failure rows sum to 37 for e-POCT (17 and 20) and 65 for ALMANACH (44 and 21), matching Table 4. Secondary admissions sum to 7 and 19, and deaths sum to 3 and 6. These sums are arithmetic checks by this audit and are not registered checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each counted check recomputes the chi-square p-value from the printed counts and compares it with the printed p at the printed number of decimals. The sensitivity of the outcome to the test choice is shown by computing the Yates-corrected p as well. For the primary outcome the Yates value would print as 0.006, so the printed 0.005 identifies the uncorrected convention. For the severe adverse event row both conventions print as 0.02, so this row does not discriminate between them.

Risk differences were recomputed from the printed counts. Four printed values differ from the recomputed value by about 0.1 percentage point, and these were not counted as defects because the printed risk differences may come from a model or a denominator that is not printed. The printed risk difference for the primary outcome in Table 4 is -1.7; the recomputed value from 37/1,586 and 65/1,583 is -1.77, which rounds to -1.8. The Table 4 referral difference is printed as 3.6; the recomputed value from 104/1,586 and 46/1,583 is 3.65, which rounds to 3.7. The Table 7 referral difference is printed as 6.1; the recomputed value from 104/1,586 and 2/544 is 6.19, which rounds to 6.2. The Table 7 antibiotic difference is printed as -83.3; the recomputed value from 182/1,586 and 516/544 is -83.38, which rounds to -83.4. The Table 7 referral risk ratio is printed as 17.83; the recomputed value is 17.84. The Wald 95% intervals computed from the printed counts are close to the printed intervals; for the primary outcome the recomputed interval is -3.00 to -0.55 against a printed -3.0 to -0.5.

The risk ratios in Table 4 and the primary risk ratio in Table 7 match the recomputed values at the printed precision, so the discrepancy is confined to the risk-difference column in the four rows named above.

## Falsification Checks & Alternative Explanations

Each check used the methods quote from the Methods section, which states that associations were checked with the chi-squared test. The alternative explanation that the printed p-values were produced by the Yates correction is ruled out for the primary outcome by the 0.006 versus 0.005 comparison. The alternative explanation that the printed risk differences come from a different denominator, a model-based estimate or a per-protocol subset with different counts cannot be tested without the trial data or the analysis code, and is recorded as the reason the four risk-difference values were not counted.

The printed counts reconcile with each other, which argues against transcription errors in the counts themselves. The only discrepancy found is at the risk-difference level, where a small offset is consistent with a different estimator or denominator rather than a change in the counts.

## Limitations & Scope of Verdict

The audit covers the printed counts in Tables 3, 4, 5 and 7, the abstract statement of the primary result, the cached JATS source, and the ClinicalTrials.gov record. It does not cover individual participant data, which were not available. The 12 supplementary files counted by precheck and the 17 S3 figure hits were not reviewed. The six figures were not analysed. The registry comparison was described but not run as a formal `registry_diff` check, so the agreement between the registered primary outcome and the reported analysis is not a verified result of this audit.

The REPRODUCED_CLEAN verdict is limited to the four recomputed contingency checks. It does not assess whether the non-inferiority conclusion is supported, the choice of non-inferiority margin, the handling of missing data, or the per-protocol population. The four risk-difference discrepancies are reported as observations and are not counted against the verdict.
