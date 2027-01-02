# Effects of danicamtiv, a novel cardiac myosin activator, in heart failure with reduced ejection fraction

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

This audit covers the phase 2a study of danicamtiv in heart failure with reduced ejection fraction, published in the European Journal of Heart Failure (2020), PMC7689751. The canonical source is the full-text XML cached for this article. The main text contains four tables: Table 1 (patient characteristics and guideline therapy), Table 2 (placebo-corrected echocardiographic changes by plasma concentration group), Table 3 (treatment-emergent adverse events) and Table 4 (serum troponin). The multiple-dose trial enrolled 40 patients, 10 on placebo and 30 on danicamtiv. The supplementary tables and figures were referenced but not retrieved, so nothing in them is checked here. The registry record for NCT03447990 was cached but was not compared with the paper.

## Audited Claims & Verbatim Quotes

The checked claims are the printed counts and percentages in Table 1 and Table 3, and the cohort and group sums they imply. Table 1 prints, for example, "Women, n (%) 1 (10) 9 (30) 10 (25)" and "ACE inhibitor, ARB or sacubitril/valsartan | 10 (100) | 29 (96) | 39 (98)". Table 3 prints, for example, "Any TEAE 4 (40.0) 7 (77.8) 6 (40.0) 4 (66.7) 17 (56.7)". The Methods state that the adverse events and echocardiographic variables "were analysed using descriptive statistics." The Results state that "TEAEs were reported in 17 patients (57%) assigned to danicamtiv and 4 patients (40%) assigned to placebo", which agrees with Table 3 at the printed precision. Each quoted string was taken from the cached XML with its locator recorded in proof.json.

## Deterministic Forensic Verification

Precheck found four tables and no nhst candidates, and flagged one Table 1 percentage as a lead. The lead is confirmed: the Table 1 cell for 29 patients on an ACE inhibitor, ARB or sacubitril/valsartan in the total danicamtiv column (n = 30) is printed as 96. The exact value is 29/30 = 96.67 percent, which rounds to 97 at the printed precision. No whole-number denominator gives a value that rounds to 96 from a count of 29, so the cell fails the kernel's percentage check (CONTINGENCY_MARGIN_IMPOSSIBILITY), and the check is sealed as a discrepancy.

All other printed percentages were recomputed. The Table 1 check covers 28 percentage cells across the placebo (n = 10), total danicamtiv (n = 30) and total (n = 40) columns; all reproduce. The Table 3 check covers 53 percentage cells across the placebo (n = 10), cohort B (n = 9), cohort A + C (n = 15), cohort D (n = 6) and total danicamtiv (n = 30) columns; all reproduce. Both checks were run through the contingency kernel and passed as REPRODUCED_CLEAN. The count sums were also reconciled: in Table 1, each placebo count plus danicamtiv count equals the total column, for example 4 + 15 = 19 with ischaemic heart disease, and in Table 3 the cohort columns B, A + C and D sum to the total danicamtiv column in every row (for example 7 + 6 + 4 = 17 for any TEAE). The NYHA rows sum to 10 in the placebo column, 27 in the danicamtiv column (30 less the three missing values the footnote records) and 37 in the total column (40 less the same three). Those sums compare counts only and are not sealed as separate checks.

Table 2 prints placebo-corrected mean changes with significance stars. The Methods state that "No formal statistical hypothesis testing was performed", and the stars have no stated test, so they are recorded as inconclusive and not sealed. The group sizes 30, 26 and 13 match the footnote counts of contributing patients (4 + 13 + 13 = 30; 13 + 13 = 26; 13 = 13). Table 4 gives medians and ranges only, with no counts or tests, and is untested.

## Counterfactual Mechanism & Sensitivity Analysis

If the printed 96 is replaced by the recalculated value 97, the only changed quantity is one baseline-therapy percentage in Table 1. The column total, the count 29 and the denominator 30 are unchanged. The Table 1 percentages for the placebo and total columns, the Table 3 adverse-event percentages and the other Table 1 rows are unaffected, because they were recomputed independently. The one cell is a baseline characteristic. No adverse-event rate, dose-group result or concentration result depends on it. The classification of the paper therefore depends only on this cell.

## Falsification Checks & Alternative Explanations

A denominator other than 30 was tested. The only whole-number denominator that would round 29 to 96 does not exist, since 29/30 = 96.67 and 29/31 = 93.55. A different count was tested: 27 of 28 gives 96.43, which would round to 96, but the printed count is 29 and the column has 30 patients. The table footnotes were checked: footnote a gives the NYHA missing count for three patients, and footnote b gives that 33 percent of all patients received sacubitril/valsartan. Neither footnote explains the cell. The same table rounds 39 of 40 (97.5 percent) to 98, so the table rounds half up. Cutting off the decimals would turn 96.67 into 96, but it would also turn 97.5 into 97, and the table prints 98.

## Limitations & Scope of Verdict

The verdict covers the four tables and the text statements checked against them. The supplementary tables were not retrieved. Table 2 significance markers cannot be checked because no test is stated, and the Methods say no formal hypothesis testing was performed. The PK/PD analysis reports 489 echocardiograms without a per-group count, so it was not reconciled. The registration record NCT03447990 was not compared with the paper, so registration timing and outcome comparisons are not part of this verdict. The overall verdict is FINDING_CONFIRMED on the basis of one mis-rounded percentage. It does not address the clinical conclusions of the study.
