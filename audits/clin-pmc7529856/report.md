# Audit Report: Safety and immunogenicity of two heterologous HIV vaccine regimens in healthy, HIV-uninfected adults (TRAVERSE): a randomised, parallel-group, placebo-controlled, double-blind, phase 1/2a study.

- Work ID: `clin-pmc7529856`
- Track: `clinical-trials`
- DOI: `10.1016/s2352-3018(20)30229-0`
- PMCID: `PMC7529856`
- Journal: The lancet. HIV

## Target Work & Canonical Source Anchors

The target is the 2020 TRAVERSE phase 1/2a trial comparing a tetravalent and a trivalent Ad26 mosaic HIV-1 vaccine regimen against placebo. The canonical source is the PMC JATS full text (`pmc_pmc7529856`, SHA-256 `614991807dd50d934d58452e870902a7c80258218460a2b6db4d8225a5c2da28`). Three ClinicalTrials.gov records were retrieved as supporting sources (NCT02788045, NCT03060629 and NCT03964415). The study enrolled 201 participants, and 198 received at least one injection: 110 tetravalent, 55 trivalent and 33 placebo. The published tables are Table 1 (baseline characteristics and study completion) and Table 2 (safety). The audit tests the printed counts and percentages in those tables, the safety and antibody sentences in the results text, and the sample-size statements. The supplementary appendix was not retrieved.

## Audited Claims & Verbatim Quotes

Table 1 prints, for each group, counts with percentages against the group size. The tetravalent, trivalent and placebo columns carry the printed denominators 110, 55 and 33, which the table footnote identifies as the participants who received a vaccine. The discontinuation block sums to 16, 10 and 5, which equals the group size minus the completers (110 - 94, 55 - 45, 33 - 28), so those denominators are internally consistent. Table 2 prints the serious, solicited, unsolicited and vital-sign events with the same denominators.

The quoted rows that carry findings are: Table 1, race, trivalent Black or African American, printed as 18 (32%); Table 1, completed study, tetravalent, all visits to week 72, printed as 94 (86%); Table 1, discontinuation, tetravalent, withdrawal by participant, printed as 6 (6%); Table 2, serious adverse events, any, tetravalent, printed as 6 (6%). In the results text the unsolicited infections are printed as 16 (49%) of 33 for the placebo group, and the trivalent grade 3 unsolicited events as three (6%) of 55. The text also states that five (5%) of 110 tetravalent participants had grade 3 unsolicited events, while Table 2 prints 2 (2%) for that row.

## Deterministic Forensic Verification

The kernel ran 8 contingency checks. Two are passing checks covering the rows of Table 1 and Table 2 that reproduce, and six are failing checks, one per discrepant row or sentence. Across the passing and failing checks, 83 count-and-percentage cells were tested against their printed denominators. Six cells fail and the rest reproduce. Each failing check uses the printed count and the printed group denominator, and the kernel reports the cell that misses its half-unit rounding interval. The derived value for every failing cell is computed by hand from the printed count and denominator, and the kernel outcome agrees with that hand calculation.

Separately, the text percentages were recomputed by hand from their printed counts and group sizes. Of 34 percentages printed in the results text, 32 reproduce at their printed precision, and the two that do not (infections in the placebo group and trivalent grade 3 unsolicited events) are sealed as failing checks above. The sample-size statements were recomputed as one-sided exact bounds: 2.69 percent for 0 events in 110 participants and 1.80 percent for 0 events in 165 participants. Both reproduce the printed 2.7 and 1.8 percent, and these two are derived values, not kernel outputs. The geometric mean titres were recomputed as log-scale midpoints of their printed 95 percent intervals, which give 10,412.95 and 5,493.72 (derived) against the printed 10,413 and 5,494. The ratio 10,413 / 5,494 = 1.895 (derived) is described as two-fold, which is a qualitative match; the ratio's own interval is not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing cell the count that the printed percentage would require was derived. Table 1 tetravalent all visits to week 72 would need a count of 95 to print 86 percent at a base of 110, but the text states 167 completers overall (94 + 45 + 28 = 167), which fixes the count at 94. Table 1 tetravalent withdrawal would need a count of 7 to print 6 percent, but the column sums to 16, which fixes the count at 6. Table 2 tetravalent serious adverse events would need 7 participants for 6 percent, but the text states six participants, which fixes the count at 6. The trivalent race cell would need a base of 56 or 57 for 32 percent, but the other trivalent race cells fix the base at 55 (24 of 55 = 43.6, printed 44). The placebo infection sentence has no integer base that gives 49 percent for 16 participants. The trivalent grade 3 sentence would reproduce 6 percent only at a base of 47 to 54, which conflicts with 35 (64 percent) of 55 printed in the same paragraph.

The largest miss is 0.73 percentage points (trivalent race, 32.7 against 32). Every miss is within one percentage point of its derived value, and none changes a printed count. No sensitivity range was needed to decide a verdict.

## Falsification Checks & Alternative Explanations

The main alternative explanation is a different denominator. For each failing cell the smaller bases that reproduce the printed percentage were tested against the other cells of the same row, column and paragraph, as listed above. The remaining candidate bases are ruled out by printed counts in the same table, so the printed group sizes stand.

A second explanation is that the two Table 1 completion rows use different definitions. The footnote for the received-three row states that it includes participants who missed the third vaccination but received the fourth. The text reports 180 participants as completing three vaccinations per protocol, while the table row sums to 182. The footnote accounts for a difference of this size, so this gap is reported as explained and is not sealed.

A third explanation concerns the tetravalent grade 3 unsolicited count. The text sentence describes the unsolicited events as occurring over the study duration, while Table 2 heads the same block as occurring within 28 days of any dose. Both sources use the same printed counts for all unsolicited events (74, 35 and 23), so the blocks share people, but the time point stated for the grade 3 sentence differs from the table heading. Because the paper's labels do not establish the same time point, the text-against-table difference of 5 versus 2 is reported as inconclusive and is not sealed. The two Table 2 rows and the trivalent text sentence were tested separately.

A fourth explanation is rounding of the source text. Printed values were compared at their printed precision. A percentage is counted as discrepant only when the exact value from the printed count lies outside the half-unit interval of the printed value. The exact values lie between 0.52 and 0.73 percentage points from the printed values, which is beyond the 0.50 point rounding allowance. Five of the six exceed it by less than 0.05 points (85.45, 5.45 three times, and 48.48), so they look like rounding up from just below the half. They are sealed as minor rounding discrepancies. The same paper prints 48% for 16 of 33 in its headache sentence, which is the correctly rounded value.

Responder rates for the ELISPOT, intracellular cytokine, IgG3 and functional assays are printed in the text without a per-group denominator. Without the appendix these rates cannot be tested, and they are listed as untested in the examination inventory.

## Limitations & Scope of Verdict

This verdict covers the printed tables and text of the PMC full text. The supplementary appendix was not retrieved, so the responder rates, assay breadth and per-group denominators in the appendix are outside the scope. The ClinicalTrials.gov records were retrieved but their registered outcomes and timing were not compared with the report. The ratio of geometric mean titres is not printed with its own interval, so it was not tested beyond the recomputation of the two midpoints. The verdict is a finding of arithmetic discrepancies in six printed percentages and one unresolved text-against-table gap. None of the six affects the printed counts, the comparisons of group results, or the safety conclusions, which rest on counts that reproduce. The one unsealed difference (tetravalent grade 3 unsolicited events) could change a safety count if the time point stated in the text is the one intended, and that depends on information outside the printed paper.
