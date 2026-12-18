# Audit Report: Longitudinal Change of Clinical and Biological Measures in Early Parkinson's Disease

- Work ID: `psyc-pmc6001458`
- Track: `psych-behavior`
- DOI: `10.1002/mds.27361`
- PMCID: `PMC6001458`
- Journal: Movement Disorders (2018)

## Target Work & Canonical Source Anchors

The canonical source is the PMC full-text JATS XML for PMC6001458, recorded in `source_snapshot.json` with its SHA-256 hash. The article is an open-access report by Simuni and colleagues on five-year change in MDS-UPDRS scores and DaTSCAN specific binding ratios in 423 untreated early Parkinson's disease participants enrolled in the Parkinson's Progression Markers Initiative. The precheck found four printed tables, one figure, and one supplement file. The supplement file was not examined. The precheck found no editorial metadata, no registered trial identifiers, and no retracted references among the references it could look up. The reference lookup returned HTTP 429 and checked zero references, so reference status was not verified. No prior scrutiny notice was flagged.

## Audited Claims & Verbatim Quotes

The Results section states the baseline sample with the sentence "Baseline demographics and disease characteristics for the 423 PD participants are presented in Table 1". Table 1 prints counts and percentages for age category, gender, education, ethnicity, race, family history of PD, side most affected, tremor-dominant versus non-tremor-dominant classification, and Hoehn and Yahr stage. Table 3 prints Hoehn and Yahr stage counts and percentages at months 12, 24, 36, 48 and 60. These printed counts and percentages are the claims compared against each other in this audit.

The Results section also states that "59% of the PPMI cohort started any PD medications by year 1 and 42% started DT". The Discussion states a "60% rate of initiation of any PD medication by year 1". The two statements are compared in the falsification section below.

The Results section gives the annual change in MDS-UPDRS total score as "7.45 (SD = 11.6)" for year 1 and gives DAT binding percent reductions for the striatum as "11.2 (15.1)/17.0 (16.6)//27.4 (17.3)" at years 1, 2 and 4. These values depend on individual-level data that the article does not print, so they were compared only with the printed group means where a direct comparison is possible.

## Deterministic Forensic Verification

Seven contingency checks were run with the repository contingency kernel (`verify_contingency`). They cover the Table 1 categorical blocks whose printed denominator is the printed N of 423: age, gender, education, ethnicity, race, side most affected, and baseline Hoehn and Yahr stage. Each check tests whether every printed percentage reproduces from its printed count and the printed denominator at two decimals. Rows sealed: 7. Rows released: 0. Two further Table 1 blocks (family history and TD/non-TD classification) and the five Table 3 Hoehn and Yahr visit blocks were reproduced descriptively but not sealed, because their denominators are a derived 422 or a sum of printed stage counts that cannot be bound to a printed token. All seven descriptive blocks reproduce, covering 24 percentages, and none failed.

Printed values are the counts and percentages as they appear in the source tables. Derived values are the exact percentages (count divided by denominator, times 100) and the denominators. For Table 1 the denominator is the printed N of 423, or 422 for the family history and TD/non-TD blocks, which each print one missing value. For Table 3 no total is printed at any visit, so the denominator used is the sum of the printed stage counts: 333 at month 12, 283 at month 24, 255 at month 36, 249 at month 48 and 163 at month 60. The month 36, 48 and 60 sums equal the visit counts in Table 2. The month 12 and month 24 sums are one more than the Table 2 completed counts of 334 and 282 respectively.

Across all 45 printed percentages checked, sealed and descriptive together, the largest gap between the exact derived value and the printed value is 0.00498 points, at the White race row of Table 1 (391 of 423, exact 92.43498, printed 92.43). Every gap is inside the 0.005 half-unit bound for two decimals. The rows that sit nearest that bound are: race White 92.43 (gap 0.00498), Hoehn and Yahr baseline stage 1 43.74 (gap 0.0048, exact 43.7352), race Other 4.26 (gap 0.0047), and gender male 65.48 and female 34.52 (gap 0.0046 each).

Discrepancies seen but not counted, as the audit rules require, are listed here:

1. The Results give 59% for any PD medication started by year 1, and the Discussion gives 60% for the same rate. The Results' own split is 42% on dopaminergic therapy plus 17% on non-dopaminergic therapy, which totals 59%, with 41% untreated. The one-point difference is a prose inconsistency and was not counted.
2. The Results cite Figure 1C for the 59% and 42% figures. The Discussion cites Figure 1D for the 60% figure, and the Results cite Figure 1D for DaTSCAN. The figure was not read, so these citations were not counted.
3. The Table 3 month 12 and month 24 Hoehn and Yahr sums (333 and 283) differ by one from the Table 2 completed counts (334 and 282). No Hoehn and Yahr total is printed, so the difference was not counted.
4. The Table 4 Spearman p-values cannot be reproduced from the printed coefficients without the sample size for each correlation, which the article does not print. A t-approximation with the DaTSCAN counts from Table 3 (419, 369, 345 and 235) does not reproduce most printed p-values. Under the same approximation, the explicit baseline cells for mean caudate (p = .0004 and .0002) reproduce at n of about 419, the explicit year-1 cells reproduce at n of about 313 across rows, and the explicit year-4 cells reproduce at n of about 171 across rows. The year-2 cells do not reproduce at one n. The test procedure and n are not stated, so no Table 4 p-value was counted.
5. The Abstract states that 358 participants remain in the study at year 5. At month 60, Table 2 prints 218 OFF-state participants seen, 163 completed OFF-state total scores, and 204 completed ON-state total scores. The retention count is not defined in the tables, so the two figures were not reconciled.
6. The text gives striatum percent reductions of 11.2, 17.0 and 27.4 at years 1, 2 and 4. The percent change of the printed group means in Table 3 is 12.06, 17.73 and 28.37 percent. The article states that the reductions are means of individual percent changes, which cannot be recomputed from printed group means, so this was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in these tables is a ratio. Each printed percentage is a printed count divided by a denominator and multiplied by 100, then rounded to two decimals. The diagram shows this path for one block.

The repository kernel flags a row only when the derived and printed values differ by more than twice the half-unit of the printed precision. At two decimals that threshold is 0.01 points. None of the 45 rows exceeds 0.00498 points, so none would be flagged under that rule. This is a statement about the computed gaps, not an assertion about any alternative analysis.

The denominators were tested against alternatives, and the printed values select the denominators used. With 423 as the denominator, the family history percentage for 103 would be 24.35 rather than the printed 24.41, and the TD classification percentage for 299 would be 70.69 rather than 70.85. With 422 both reproduce. With the Table 2 completed count of 334 as the month 12 denominator, the printed 29.73 for 99 would be 29.64. With 282 as the month 24 denominator, the printed 25.09 for 71 would be 25.18. These alternatives fail, so the printed percentages use the denominators stated above.

The Hoehn and Yahr percentages match round-to-nearest at two decimals, not truncation. For example 185 of 423 is 43.7352 and is printed as 43.74, while truncation would give 43.73.

The article prints no test statistics for the Table 1 and Table 3 blocks, so no sensitivity analysis on significance decisions was possible for these checks.

## Falsification Checks & Alternative Explanations

Each of the seven sealed checks carries the methods sentence "Summary statistics for baseline demographics and PD characteristics were reported for all PD patients." This sentence describes the summary statistics, but it does not define the percentage formula or the denominators. For that reason the reproduction rests on the printed counts and the printed or derived denominators, not on a stated formula.

The first alternative explanation is that the percentages use a different denominator from the printed N or from the stage sum. The alternatives tested above fail for the family history, TD/non-TD, and Table 3 month 12 and month 24 blocks, so the printed denominators are the explanation that fits. The second alternative is that the percentages were truncated rather than rounded. The round-to-nearest rule fits every one of the 45 printed values, and the truncation rule does not fit the baseline stage 1 value. The third alternative is that the Table 3 stage counts cover a subset of participants. The stage sums equal the printed Table 2 counts at months 36, 48 and 60, which supports the full-visit interpretation for those visits.

The discrepancies listed in the verification section were reviewed and are not counted. The Table 4 correlation p-values are the largest unresolved item. They could reflect a different sample size per correlation, an exact Spearman procedure, or a different missing-data rule, and the article does not state which applies. This audit does not treat that uncertainty as a confirmed defect.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the internal consistency of seven printed Table 1 categorical blocks, with the descriptive checks on the other Table 1 and Table 3 blocks recorded but not sealed. It means that the printed percentages reproduce from the printed counts and denominators at two decimals. It does not assess the mixed-model estimates, the annual change values, the paired comparisons, the OFF and ON differences, the Table 4 correlations, or the biological interpretation, because the printed text lacks the sample sizes, standard deviations for paired changes, and test procedures needed for a deterministic recomputation.

The supplement file was not examined. The citation lookup checked no references. Figure 1 was not read, and no value was read off an image. The Table 3 denominators are derived from the printed stage sums, because the article does not print a total for each visit.
