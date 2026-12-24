# Audit Report: Diroximel Fumarate Demonstrates an Improved Gastrointestinal Tolerability Profile Compared with Dimethyl Fumarate in Patients with Relapsing-Remitting Multiple Sclerosis: Results from the Randomized, Double-Blind, Phase III EVOLVE-MS-2 Study.

- Work ID: `clin-pmc7018784`
- Track: `clinical-trials`
- DOI: `10.1007/s40263-020-00700-0`
- PMCID: `PMC7018784`
- Journal: CNS drugs

## Target Work & Canonical Source Anchors

The target is the 2020 CNS Drugs report of the EVOLVE-MS-2 trial, a five-week head-to-head comparison of diroximel fumarate (DRF) with dimethyl fumarate (DMF) on gastrointestinal tolerability. The canonical source is the PMC JATS full text (SHA-256 `969de2fba5ac2557445198ecd86938d8d18f76d4c49a79f5b3735a84618350bb`). Two ClinicalTrials.gov records were read from their cached copies: NCT03093324 (EVOLVE-MS-2, the trial reported here) and NCT02634307 (EVOLVE-MS-1, the open-label rollover study that the paper's Table 2 mentions).

Registry cross-reads were done by hand and are not sealed checks. The NCT03093324 record lists 254 (DRF) and 252 (DMF) started, 253 and 251 in the safety population, and 245 and 233 completed. These match Table 2 and the dosed denominators used in Tables 1, 4 and 5. Its enrollment of 506 equals 254 plus 252. The NCT02634307 rollover groups started 239 and 225 participants, matching the rollover counts in Table 2. The NCT03093324 primary outcome, days with any IGISIS individual symptom intensity score of 2 or more relative to exposure days, matches the primary endpoint stated in the Methods. Table 3 reports a different, non-primary measure.

## Audited Claims & Verbatim Quotes

The paper claims that DRF produced less severe gastrointestinal events lasting fewer days and lower discontinuation for gastrointestinal adverse events than DMF. The tables that carry these claims are Table 2 (disposition), Table 4 (safety summary and footnotes) and Table 5 (treatment-emergent adverse events in at least five percent of patients). Table 1 (baseline) and Table 3 (IGISIS scores) were also read.

The methods sentence used as the population anchor reads: "Gastrointestinal tolerability was assessed in all patients who received at least one dose of the study drug and completed at least one post-baseline GI tolerability assessment." The Table 1 row under test reads "Patients with 0 Gd + lesions, n (%) 180 (71.1) 175 (69.7)", with no footnote marker. The row above it, the mean number of Gd + lesions, carries footnote a, which reads "DRF, n = 251; DMF, n = 251". Table 4 footnote b lists the reasons for discontinuation: for DRF, GI events (n = 2), dermatitis allergic (n = 1) and suicide attempt (n = 1); for DMF, GI events (n = 12), depression (n = 1) and urticaria (n = 1).

## Deterministic Forensic Verification

Nine contingency rows ran and all nine were sealed. All nine reproduce.

| Check | Table | Result |
| --- | --- | --- |
| chk-1 | Table 1, female | Reproduces (70.0, 75.7) |
| chk-2 | Table 1, race | Columns sum to 253 and 251; six percentages reproduce |
| chk-3 | Table 1, prior DMT | Columns sum to 253 and 251; eight percentages reproduce |
| chk-4 | Table 1, 0 Gd + lesions | Reproduces on the column headers, 253 and 251 (71.1, 69.7) |
| chk-5 | Table 2, partition | Completed plus discontinued equals 253 and 251; four percentages reproduce |
| chk-6 | Table 2, reasons | Reasons sum to 8 and 18; six percentages reproduce |
| chk-7 | Table 4, severity | Severity rows sum to 198 and 210; eight percentages reproduce |
| chk-8 | Table 4, footnote b | Reasons sum to 4 and 14; four percentages reproduce |
| chk-9 | Table 5, SOC rows | Seven organ-class rows; fourteen percentages reproduce |

All printed values were taken from the JATS table cells, and the denominators 253 and 251 are the printed group totals. The male and non-DRF counts were not derived, so no derived count enters any check. Sibling-row rule: the Table 1 rows checked in chk-1 to chk-4 are every count row of that table with a printed percentage except the US region row, which I recomputed by hand (135/253 = 53.36 and 143/251 = 56.97, both reproduce) and did not seal. No Table 1 row fails. In Table 2 the sibling rows of the disposition table are all included in chk-5 and chk-6. Near thresholds: the DMF upper abdominal pain entry of 5 (2) reproduces to zero decimals (5/251 = 1.99), but it was not sealed as a check.

Printed values were used throughout. Derived values are the percentages and the sums, which the kernel recomputes. No value was read off a figure image. Four figures were not examined.

Rows that were examined and not sealed, with reasons:

1. Table 3 least-squares means and P values. The standard errors are printed to one decimal place. For nausea (1.0 against 1.3, P = 0.043), the difference is 0.3 with bounds of 0.2 to 0.4, and the standard error of that difference lies between 0.071 and 0.212. The implied z range runs from 0.94 to 5.66, so the implied P value lies between about 0.35 and 0.00000002, which spans the printed P value. No kernel check tests this, and the ANCOVA model cannot be refitted from printed values.
2. Table 3 DMF denominator of 249. The Results text explains it: 502 patients were eligible for the self-assessed gastrointestinal analysis, 253 on DRF and 249 on DMF. This is not a discrepancy.
3. Table 4 DMF preferred-term rows (5, 3, 3, 2, 1, 1 and 1) sum to 16 against 12 GI discontinuations in footnote b. The paper does not declare the rows mutually exclusive, and a patient can appear in more than one row, so the difference is not treated as a finding. The DRF rows sum to 2, which matches.
4. Table 4 footnote c explains that one DMF discontinuation (14 in Table 4 against 15 in Table 2) occurred after the treatment period. This is explained by the paper.
5. The registered primary outcome matches the paper's stated primary endpoint by reading. No registry_diff check was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The row most sensitive to the choice of denominator is Table 1, patients with 0 Gd + lesions. On the column-header group of 253 DRF patients, 180 is 71.146 percent, which prints as 71.1, as published. On 251 patients it would be 71.71 percent and print as 71.7. The DMF value, 175/251 = 69.72, prints as 69.7.

Footnote a gives n = 251 for DRF, but its marker sits on the row above, the mean number of Gd + lesions. It does not mark the 0 Gd + lesions row, so the column header applies and the printed value reproduces.

For the partition checks, a change of one patient in any single count would break the sum. For example, DMF discontinuations are printed as 15, 1 and 2, which add to the printed 18, and 233 completed plus 18 discontinued gives the 251 dosed.

## Falsification Checks & Alternative Explanations

Footnoted denominator for the 0 Gd + lesions row. If footnote a were also meant to cover this row, 180/251 = 71.7 would not match the printed 71.1. The table does not mark the row that way, and the header denominator reproduces the value, so this is not a discrepancy. The paper does not explain how the lesion status of all 253 DRF patients was counted when the mean lesion number uses 251. That is an open reading question, not an arithmetic one.

Percentages of the randomized group. In Table 2 the dosed row uses the randomized totals (253/254 and 251/252, both 99.6), while the later rows use the dosed totals of 253 and 251. Each percentage reproduces on its own base.

The other eight checks were rerun on the printed denominators only. No alternative denominator was needed for them, because each printed percentage reproduces without one.

## Limitations & Scope of Verdict

The verdict covers Tables 1, 2, 4 and 5 for the printed counts and percentages only. The verdict is REPRODUCED_CLEAN. It does not assess the statistical analysis in Table 3, whose adjusted means cannot be refitted from printed values. The four figure images were not examined, and the journal supplement was not retrieved. The registry comparisons are hand reads and are not sealed checks. The primary endpoint result (days with an IGISIS score of 2 or more) was not recomputed. Nothing here addresses whether the trial's conclusions are correct.
