# Audit Report: RobustPDx: A Structured Web-Based Parkinson's Assessment Dataset and Benchmark for AI Robustness to Device Type and Handedness.

- Work ID: `ml-pmc13817001`
- Track: `ml-compbio`
- DOI: `10.1038/s41597-026-08118-x`
- PMCID: `PMC13817001`
- Journal: Scientific data

## Target Work & Canonical Source Anchors

- `pmc_pmc13817001` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13817001&retmode=xml` (SHA-256: `9458c071ca93a8bc8814cb31d0e74f528b0407ac346e14d9c898923f8a17003e`)

The target is a 2026 Scientific Data Data Descriptor (DOI `10.1038/s41597-026-08118-x`) that releases RobustPDx, a web-based set of mouse tracing, keyboard tapping and visuospatial memory tasks completed by participants on their own desktop or laptop computers. The canonical source is the PMC full-text JATS XML listed above, cached by the desk. The text reports a raw cohort of 261 participants (73 self-reported PD, 33 suspected PD, 155 non-PD) and an analytic subset of 251 participants after 10 records were excluded during feature engineering.

The source contains four tables. Table 1 (`Tab1`, "Demographic Distribution of the Full Cohort (N = 261)") is the only table with printed counts and percentages. Tables 2 to 4 describe the tasks, list the raw-record fields and show an example feature record, and carry no recomputable statistic. Table 1 was the sole basis for the deterministic checks. The study design is observational with no intervention; the audit did not evaluate the machine-learning results, which the text reports as fold-level ranges and which appear only in figures.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and column percentages in the four blocks of Table 1 (sex, device type, dominant hand and race), together with the row totals and the group totals of 73, 33 and 155 that the table prints in each block. The table caption and the first block are quoted verbatim from the source: "Table 1 Demographic Distribution of the Full Cohort (N = 261). PD Suspected PD Non-PD Total Sex Male 55 (75.3%) 32 (97.0%) 135 (87.1%) 222 (85.1%)".

The methods text reports the subset arithmetic that links the 261-person table to the 251-person analysis: "feature engineering introduced null values in some records, and removing those yielded a final analytic subset of 251 participants collected from 212 male and 39 female participants. Among these individuals, 152 participants" (the methods quote used as a falsification field for each check). The same exclusion appears in the introduction as "excluding 10 participants whose records contained missing values after feature engineering, an analytic subset of 251 participants comprising 73 with a self-reported PD diagnosis, 26 reporting suspected PD, and 152 non-PD".

The text also prints "Medication timing was intentionally missing in 75.9% of sessions (198/261)" and "all 18,825 cells (251 × 75)". These were recomputed in the arithmetic below but were not run as kernel checks.

## Deterministic Forensic Verification

Four `contingency` checks were run, one per Table 1 block, and all four were sealed as REPRODUCED_CLEAN. Each block was entered as its rows by the three group columns (PD, suspected PD, non-PD), with the printed row totals and the printed column totals (73, 33, 155). Each printed percentage was entered with its count, its denominator and its printed value at one decimal. The denominators are the group totals for the three group columns and 261 for the total column. The kernel reported no margin anomaly and no percentage mismatch in any block.

Rows run: 4. Rows sealed: 4. Across the four blocks the kernel tested 56 printed percentages (8 in sex, 16 in device type, 8 in dominant hand and 24 in race) and found all 56 to reproduce at one decimal. The derived values are the recomputed percentages and the recomputed row and column sums, which equal the printed totals in every block.

Sibling reconciliation was run on every variable that the text allows to be checked against the analytic subset. Subtracting the analytic counts from the Table 1 counts gives the excluded counts: male 222 minus 212 gives 10 and female 39 minus 39 gives 0; right-handed 185 minus 176 gives 9 and left-handed 76 minus 75 gives 1; the group losses are 0 PD, 7 suspected PD and 3 non-PD. In each variable the excluded counts total 10, matching the declared exclusion. The device split gives Windows 207 minus 201 equals 6 and Mac 42 minus 41 equals 1, leaving 3 Linux or Other records removed, so the printed 201 and 41 are consistent with the 10 exclusions. The race categories printed in the analytic text (185, 39, 20 and 4) sum to 248 of 251; the 3 unlisted records are consistent with the Asian (2) and prefer-not-to-specify (1) categories, which the analytic text does not print. These reconciliations were not counted as separate checks.

Arithmetic checks on printed text values also reproduced: 198 divided by 261 is 75.86, which rounds to the printed 75.9; 251 times 75 is 18,825; 16.6 plus 14.2 is 30.8, matching the printed combined PCA variance; and 212 plus 39, 176 plus 75 and 73 plus 26 plus 152 each equal 251.

Near-threshold rows: the following printed percentages sit within 0.01 percentage points of a rounding boundary. They were all reproduced, and none was counted as a discrepancy. The Windows non-PD cell is the closest: 145 divided by 155 is 93.548, which rounds to 93.5 and lies just below the 93.55 boundary.

- device: Mac, PD column, 28/73 = 38.356 (printed 38.4; rounding boundary 38.35)
- device: Windows, non-PD column, 145/155 = 93.548 (printed 93.5; rounding boundary 93.55)
- hand: Left, PD column, 18/73 = 24.658 (printed 24.7; rounding boundary 24.65)
- hand: Right, PD column, 55/73 = 75.342 (printed 75.3; rounding boundary 75.35)
- race: Asian, non-PD column, 1/155 = 0.645 (printed 0.6; rounding boundary 0.65)
- race: Black or African American, PD column, 25/73 = 34.247 (printed 34.2; rounding boundary 34.25)
- race: Black or African American, suspected PD column, 15/33 = 45.455 (printed 45.5; rounding boundary 45.45)
- race: White, PD column, 35/73 = 47.945 (printed 47.9; rounding boundary 47.95)
- sex: Female, PD column, 18/73 = 24.658 (printed 24.7; rounding boundary 24.65)
- sex: Female, total column, 39/261 = 14.943 (printed 14.9; rounding boundary 14.95)
- sex: Male, PD column, 55/73 = 75.342 (printed 75.3; rounding boundary 75.35)
- sex: Male, total column, 222/261 = 85.057 (printed 85.1; rounding boundary 85.05)

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a reconciliation between counts and printed percentages. Each printed percentage is a count divided by its group total, rounded to one decimal. Under the kernel tolerance the derived and printed values must differ by no more than the half-unit rounding interval; a row flags only when the derived and printed values differ by more than 2 times the half-unit, which is 0.10 percentage points at one decimal.

For sensitivity, a single-count change in any Table 1 cell moves its percentage by a fixed step: 1.37 points in the PD column (denominator 73), 3.03 points in the suspected PD column (33), 0.645 points in the non-PD column (155) and 0.383 points in the total column (261). Each step exceeds the 0.10 threshold, so a one-count error in any printed cell would have produced a flag. Each printed count reproduces its printed percentage without adjustment.

The percentages are column percentages, so the denominators differ by column. The audit does not infer a different denominator, since every printed percentage reproduces against the full-group denominator the table itself prints.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for a table of this kind is a different denominator, such as the analytic subset of 251 instead of the 261 cohort. The printed percentages reproduce against the 261-person and group totals, so the alternative would have required the percentages to be computed on a different base than the one the table prints. No such mismatch was found.

A second alternative is that the subset exclusion was not applied to the Table 1 counts. The sibling reconciliation above shows that the Table 1 counts minus the analytic counts yield 10 excluded records in every variable that the text prints, so the exclusion is consistent across variables.

The device-type distribution is strongly associated with diagnostic group in this table: Windows accounts for 93.5 percent of the non-PD column against 58.9 percent of the PD column. This is a printed descriptive pattern and was not counted as an error; the audit does not assess its cause.

Discrepancies seen but not counted: the text reports 79 engineered features and the analytic matrix is described as 251 by 75 numeric cells (18,825 cells); the difference of four is not explained in the text, but the four non-numeric demographic fields would account for it, so no arithmetic error is asserted. Table 4 is labelled N = 251 and Table 3 is labelled N = 261, consistent with the stated exclusion. The Table 1 age row prints means and standard deviations by group but no total column, so no weighted mean could be tested; a GRIM test on the age means was not run because the paper does not state that age was recorded in whole years. The intraclass correlation (0.84) and the Cronbach alphas (0.88 and 0.79) cannot be recomputed from printed values alone, and the machine-learning metrics are reported as fold ranges or in figures that were not read numerically.

## Limitations & Scope of Verdict

The verdict covers only the four Table 1 blocks and the printed text arithmetic listed above. It does not assess the machine-learning results (accuracy 89.64 to 91.63 percent, F1 86.77 to 89.32 percent, AUROC above 93 percent), the Mann-Whitney results, the PCA and t-SNE figures, the reliability statistics, or any supplementary table, since the supplementary tables were not in the cached source. No figure value was read numerically; figure-derived values are not used anywhere in this bundle.

The REPRODUCED_CLEAN verdict means that the printed Table 1 counts and percentages reproduce exactly from the printed counts under the kernel's rounding rules. It does not establish that the data or the classifications are accurate, and it does not evaluate the study's sampling or self-reported diagnoses. The paper states that the models were run with default hyperparameters and no independent test set; that design choice was noted and was not scored.
