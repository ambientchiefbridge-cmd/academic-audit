# Audit Report: Idecabtagene vicleucel for relapsed and refractory multiple myeloma: post hoc 18-month follow-up of a phase 1 trial

- Work ID: `clin-pmc10504071`
- Track: clinical
- PMCID: `PMC10504071`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC10504071 (source id `pmc_pmc10504071`). The paper is a post hoc 18-month follow-up of a phase 1 trial of idecabtagene vicleucel (ide-cel) in relapsed and refractory multiple myeloma. The trial enrolled 62 patients across four dose groups of 50, 150, 450 and 800 times 10 to the 6 CAR-positive T cells, with group sizes of 3, 18, 38 and 3 respectively. The precheck found three tables, three figures, five NCT identifiers and two supplement files. The audit used the three tables only: Table 1 (baseline characteristics and prior treatments), Table 2 (adverse events of special interest), and Table 3 (cytokine release syndrome and neurotoxicity). The figures were not read and no figure-derived value is used in this report. The methods paragraph states that categorical variables were described by counts and percentages, and that missing data were not imputed unless otherwise specified.

## Audited Claims & Verbatim Quotes

Three printed blocks were audited. The Table 1 ECOG block reads, verbatim, "ECOG PS 0/1, % b 0 1 (33.3) 5 (27.8) 9 (23.7) 1 (33.3) 16 (25.8) 1 1 (33.3) 13 (72.2) 28 (73.7) 2 (66.7)" (xpath `.//table-wrap[@id='Tab1']`). The Table 3 cytokine release syndrome row reads "Any grade, n (%) 2 (66.7) 7 (38.9) 35 (92.1) 3 (100.0) 47 (75.8)" (xpath `.//table-wrap[@id='Tab3']`). The Table 3 neurotoxicity row reads "Neurotoxicity b Any grade, n (%) 0 3 (16.7) 19 (50.0) 1 (33.3) 23 (37.1)" (same xpath). The methods sentence used as the falsification anchor reads "categorical variables were described by counts and percentages." Footnote b of Table 1 reads "Two patients (1 each at 50 and 450 × 10 6 target cells) had ECOG PS 2." Each quote was produced with `desk.py quote` and matched in the cached JATS XML.

## Deterministic Forensic Verification

Three contingency checks were run. Check chk-1 used the ECOG table with four dose rows and three performance-status columns. The ECOG 2 cells, one at 50 and one at 450 times 10 to the 6, were taken from footnote b. The derived row totals (3, 18, 38, 3) and column totals (16, 44, 2) match the printed totals. All ten printed one-decimal percentages for ECOG 0 and ECOG 1 reproduce from the derived cells. The derived percentage for the ECOG 0 total is 16/62 = 25.806, printed as 25.8.

Check chk-2 used the cytokine release syndrome table with dose rows and a CRS versus no-CRS split. The derived cell counts (2, 1; 7, 11; 35, 3; 3, 0) reproduce the printed row totals and the five printed percentages (66.7, 38.9, 92.1, 100.0 and 75.8). Check chk-3 used the neurotoxicity any-grade row. The derived cells (0, 3; 3, 15; 19, 19; 1, 2) reproduce the printed percentages 16.7, 50.0, 33.3 and 37.1. The 50 times 10 to the 6 group shows a printed count of 0 with no percentage, so no percentage was checked for it.

Each printed one-decimal percentage was compared against its exact value, the half-unit bound being 0.05 percentage points. The derived 35/38 value is 92.105, which lies inside the rounding interval [92.055, 92.155) for the printed 92.1. The derived 2/3 value is 66.667, inside [66.617, 66.717) for the printed 66.7. These bounds were computed directly and are not asserted from the printed text. The grade subtotals in Table 3 also sum to the printed any-grade totals: CRS grades 1 to 4 sum to 26, 17, 4 and 0 for a total of 47, and neurotoxicity grades 1 to 4 sum to 18, 4, 0 and 1 for a total of 23.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism is shown in the figure below. The printed values fix the denominators. For the 450 times 10 to the 6 group, the printed 92.1 percent for CRS is reproduced by 35 of 38 but not by 35 of 37, which gives 94.6 percent. Among integer denominators from 30 to 60, only 38 reproduces 92.1 percent for 35 cases, so the printed denominator of 38 is the one consistent with the printed percentage. For the 150 times 10 to the 6 group, among integer denominators from 10 to 40 only 18 reproduces 38.9 percent for 7 cases. The printed 47 of 62 (75.8 percent), 16 of 62 (25.8 percent), 44 of 62 (71.0 percent) and 23 of 62 (37.1 percent) each reproduce only at 62 among denominators from 50 to 70.

![Mechanism diagram](diagrams/mechanism.svg)

The half-unit bound at one decimal is 0.05 percentage points, and every printed value checked here lies within that bound of its exact derived value. For the derived ECOG 2 cells, the reproduction depends on footnote b. Without those cells the ECOG 0 and ECOG 1 columns sum to 16 and 44, which is 60 rather than the printed 62, so the footnote is needed to reach the printed total.

## Falsification Checks & Alternative Explanations

The principal alternative is that a printed percentage was computed on a different denominator, such as the number of evaluable patients for a given assessment. For the checks reported here, every printed percentage uses the printed group size, so no alternative denominator was needed. With the derived ECOG 2 cells included, the three performance-status columns sum to 62 across the four dose groups, which matches the printed total and is consistent with footnote b.

A discrepancy was observed and is not counted. Table 2 reports 22 patients (35.5 percent) with any-grade neurotoxicity, while Table 3 reports 23 (37.1 percent). Both tables state that events were counted up to 8 weeks after infusion. Table 3's footnote adds that one patient had a grade 1 tremor on day 61, and that patient may or may not be within the 23. The printed material does not settle which count is intended, so no verdict depends on this difference. A second discrepancy was also observed and is not counted: Table 1 footnote a states that data on sex were not collected, while the same table prints male counts (39 of 62, 62.9 percent). The difference is textual and does not involve a recomputable statistic.

A third observation concerns the 50 times 10 to the 6 group in Table 3, where a count of 0 is printed without a percentage. This is consistent with the printed group size of 3 and was not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN with three clean checks. The audit covers only the printed counts and percentages in Tables 1 to 3 and the one methods sentence quoted above. The paper reports time-to-onset and duration medians and ranges, which cannot be recomputed from printed summaries, and these were not checked. The paper contains no printed p-values for the comparisons audited, so no test-statistic check was run. The figures, the supplementary material, and the cited trial registration were not examined. The 22 versus 23 neurotoxicity discrepancy and the sex-data footnote discrepancy are reported as observations only, and neither changes the verdict. The audit does not evaluate the trial's design, safety, efficacy, or the authors' interpretation.
