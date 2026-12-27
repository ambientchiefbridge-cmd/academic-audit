# Audit Report: Baseline clinical features outperform structural MRI in predicting rapid cognitive and motor decline in Parkinson's disease.

- Work ID: `ml-pmc13820706`
- Track: `ml-compbio`
- DOI: `10.1038/s41531-026-01530-5`
- PMCID: `PMC13820706`
- Journal: NPJ Parkinson's disease

## Target Work & Canonical Source Anchors

- `pmc_pmc13820706` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13820706&retmode=xml` (SHA-256: `e3c4cca2d3050176f0b10c75a1bb20f55f7434e386330cb870fca8c8bce39d6a`)

The study trains classifiers for rapid decline in Parkinson's disease: a MoCA decrease of 5 points or more (Task A) and an MDS-UPDRS3 increase of 10 points or more (Task B) over 3 to 5 years. The PPMI cohort (1602 participants; 568 with complete motor data and 592 with complete cognitive data) is the development set. PDBP (N = 541) is the external validation set. UM pre-DBS patients (N = 157) are an exploratory group. LORIS and OpenNeuro supply healthy-control comparisons for atrophy. Table 1 gives demographics for six columns, Table 2 gives classification metrics, and Table 3 compares stable and declining groups. The cached JATS full text was used. Supplementary 1 was not retrieved.

## Audited Claims & Verbatim Quotes

Table 1 reports counts with percentages for each cohort column. Each printed percentage was tested against the printed count and the printed denominator for that block. The denominators are the printed N for the subset (N = 197 for the PPMI MRI subset, stated in the Discussion as "N = 197; Task A: 6% positive, Task B: 18.1% positive") and the printed N = 157 for the UM cohort ("The UM cohort (N = 157, Stage 1 = 0%, Stage 2 = 50.6%)"). The percentages in the source use decimal points, so each one could be bound to a check.

The Results text also states "Of the total 1602 PD participants, 568 had complete 5-year longitudinal motor data, and 592 had complete 5-year cognitive data," with "54.0% (N = 568)" and "12.5% (N = 592)". Those values were recomputed by hand: 307/568 = 54.05 (derived), which rounds to 54.0, and 74/592 = 12.50 (derived).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Rows run: 79 printed category percentages across the six Table 1 columns, plus six block count sums. Checks sealed: 18, all `contingency`. These are 17 failing percentage rows, each sealed as its own check, and one count margin check for the UM Hoehn & Yahr block. Rows that reproduce on their block sum or printed N, by hand: 62 (derived). None of those 62 were sealed as clean checks, because the failing rows set the verdict.

Failing percentage rows (printed value; exact value over the block N; derived):

- PPMI MRI, age: <65, 109 (56.1 vs 55.33); 65-74, 68 (32.5 vs 34.52); 75 and over, 20 (9.4 vs 10.15). Three checks.
- PPMI MRI, race: White, 178 (90.3 vs 90.36); Black, 6 (3.1 vs 3.05); Asian, 4 (2.4 vs 2.03); Other, 8 (3.8 vs 4.06). Four checks. The White and Black rows miss by 0.055 and 0.054 points, just outside the half-unit tolerance of 0.05.
- UM, age: <65, 58 (36.3 vs 36.94). One check. The 65-74 and 75-and-over rows reproduce (26.1 and 10.2).
- UM, sex: Male, 49 (28.5 vs 31.21); Female, 108 (71.5 vs 68.79). Two checks. The two counts sum to N = 157.
- UM, race: White, 97 (81.5 vs 61.78); Black, 5 (4.2 vs 3.18); Asian, 3 (2.5 vs 1.91); Other, 3 (2.5 vs 1.91). Four checks. The Unknown row (49, 31.2) reproduces.
- UM, Hoehn & Yahr: Stage 2, 83 (50.6 vs 52.87); Stages 3-5, 9 (3.5 vs 5.73); Unknown, 66 (40.2 vs 42.04). Three checks.
- UM, Hoehn & Yahr counts: 0 + 0 + 83 + 9 + 66 = 158 (derived), against the printed N = 157. This margin check (`chk-um-hy-row-total`) is sealed. A change of any one count by one (82, 8 or 65) closes the gap. The printed percentages in this block reproduce on 164 for two of three non-zero rows (derived), not on 157 or 158.

Not sealed, with reasons:

- PPMI MRI, Hoehn & Yahr: the block sums to 424 and its percentages reproduce on 424. The same subset is described as 197 participants, and the text says "197 participants had longitudinal MRI data (N = 424)". The Methods state that 197 patients contributed 424 total time points, so this block counts time points, not patients. The denominator is explained by the text, and the block is not a discrepancy.
- UM, disease duration: 19 + 73 + 54 = 146 (derived), against N = 157. The percentages reproduce on 146. The block has no unknown row, and the paper gives no complete-data statement, so the 11-person shortfall is not sealed.
- PPMI clinical, disease duration: 1388 + 76 + 10 = 1474 (derived), one short of the 1475 implied by the other PPMI clinical blocks. The percentages reproduce on 1475. No unknown row is printed.
- Text percentage "Task B: 18.1% positive" with N = 197. No whole count gives 18.1%: 35/197 = 17.77 and 36/197 = 18.27 (derived). The grim check needs a binding of the percentage to the constant 100, and no passage of the paper prints 100, so the value cannot be bound. Recorded as a by-hand discrepancy, not sealed. "Task A: 6% positive" reproduces (12/197 = 6.09, derived).
- Table 3, updrs4: p = 0.0478 is labelled "ns", but the footnote defines * for p < 0.05. The means are 1.56 and 1.56, so a t-test would give p close to 1, not 0.048, at any realistic sample size (derived). The paper does not name the test for Table 3, and no kernel takes a star label, so this is not sealed.
- Table 2: 93 printed value-with-CI pairs were checked by hand, and every printed value lies inside its own 95% CI. PPV and NPV cannot be recomputed because the test-set prevalence is not printed.
- Results text: AUROC 0.642 with 95% CI 0.514 to 0.766 and "p < 0.0147". The implied standard error is 0.064 (derived), giving z = 2.21 and one-sided p = 0.014 (derived), which is consistent with the printed bound. The test is not named, so not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

For each sealed row the printed percentage was recomputed from the printed count over the printed N. The summary of each check lists the integers from 150 to 450 that reproduce the printed value. Eleven of the 17 rows have at least one such integer (derived), but the integers differ from row to row (for example 209 for 68, 212 or 213 for 20, 172 for 49 and 151 for 108), so no single alternative denominator explains any whole block.

For the PPMI MRI age and race blocks there is a second pattern. The Methods state that the 197 patients contributed 424 total time points. The printed race percentages are the percentages of 383, 13, 10, 16 and 2 time points out of 424 (derived; these five counts sum to 424), and the printed age percentages match 238, 138 and 40 out of 424 (derived; these sum to 416). The percentages can therefore be read as shares of time points printed beside counts of patients. The table does not state this, and the sex block of the same column (132 and 65, printed 67.0 and 33.0) uses 197 patients, so the printed count and percentage pairs still do not agree.

For the UM race block, four rows (97, 5, 3, 3) reproduce on a denominator of 119 (derived: 97/119 = 81.5, 5/119 = 4.2, 3/119 = 2.5). The Unknown row (49, 31.2) does not fit 119 (derived: 41.2), so 119 is not the block denominator and the printed Unknown row argues against it. The printed counts in this block sum to N = 157, so the discrepancy is in the printed percentages.

For the PPMI MRI race block, truncation rather than rounding would reproduce White (90.3) but not Black (3.0 against 3.1), Asian (2.0 against 2.4) or Other (4.0 against 3.8) (derived). No single rounding convention reproduces all printed values in the block.

## Falsification Checks & Alternative Explanations

Benign alternatives tested for each failing row: the block sum, the printed N, and each integer denominator from 150 to 450. The printed N of 197 is the MRI subset size stated in the Discussion. The printed N of 157 is the UM cohort size stated in the text. Half-up and half-even rounding give the same result for each row, because no exact value is a tie. A missing-data explanation was tested as well. The PPMI MRI age and race blocks and the UM sex block each sum to their printed N (197 or 157), so unanswered items cannot account for the gap in those blocks. The UM age block sums to 115, and its printed row 'Unknown: 42' completes 157; with 42 added, the failing row 58 still gives 36.94 against 36.3 (derived). The Methods state that missingness among predictors was low, with a median of 6.0%, which is a predictor statement and does not describe these Table 1 cells.

The UM Hoehn & Yahr margin (158 against N = 157) is a count error of one. It may be a single transcription error. The paper does not show which count is wrong.

## Limitations & Scope of Verdict

The verdict rests only on Table 1 arithmetic: printed percentages against printed counts and printed N, and the count margin in one block. The statistical models in Tables 2 and 3 were not recomputed. Those tables lack the test-set prevalence and group sizes needed for a kernel check. The reading of the PPMI MRI age and race percentages as shares of the 424 time points is an inference from the arithmetic; the paper does not state it. The supplementary material was not retrieved.
