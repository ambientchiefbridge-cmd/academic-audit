# Audit Report: Safety, acceptability, and pharmacokinetics of a monoclonal antibody-based vaginal multipurpose prevention film (MB66): A Phase I randomized trial

- Work ID: `clin-pmc7857576`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1003495`
- PMCID: `PMC7857576`
- Journal: PLoS Medicine
- Registry: NCT02579083

## Target Work & Canonical Source Anchors

The target is the Phase I MB66-01 trial, a vaginal film containing two monoclonal antibodies. Segment A was a single-arm study of 9 women who received one film. Segment B was a randomized, single-blind, placebo-controlled study of 29 women (15 Active, 14 Placebo) who used one film daily for 7 days. The paper has three tables and six figures. Table 1 gives baseline characteristics by segment and arm. Table 2 gives adverse-event counts, means and p values. Table 3 gives perceptibility scale means, mean differences, confidence intervals, p values and Hedges g.

The article source is the PMC JATS XML cached for this audit. The registry record NCT02579083 was used for identifiers and dates only. Its first submission (2015-10-09) precedes the start month (2016-01), so it is not a retrospective registration. No historical registry snapshot was retrieved. Precheck found no prior scrutiny. The citation check returned HTTP 429 and checked 0 references.

## Audited Claims & Verbatim Quotes

Three checks were sealed, all on Table 1, Segment A.

1. Segment A ethnicity and age-in-range percentages, recomputed over the arm size of 9. The Segment A header and the Results state 9 enrolled women: "In Segment A, 17 women were screened to enroll 9 participants, 8 of whom completed the study (fully evaluable)." The Table 1 header reads "Active Film ( n = 9)" for Segment A.
2. Segment A age in range (0, 3, 5 and 1) sums to the arm size of 9.
3. Segment A ethnicity (2 Latino/Hispanic and 7 Other) sums to the arm size of 9.

The Table 1 footnote states: "Totals sum to > 100% because more than 1 subcategory was allowed." It applies to the race and contraception rows, which are multi-select.

## Deterministic Forensic Verification

Rows run: 3 kernel checks, all sealed (1 contingency percentage check, 2 claim-consistency flow checks), all REPRODUCED_CLEAN. Rows recomputed by hand and not sealed are listed below with the reason.

chk-1 (percentages over 9): Latino/Hispanic 2/9 = 22.2 (printed 22.2), Other 7/9 = 77.8 (77.8), age 22-30 3/9 = 33.3 (33.3), age 31-40 5/9 = 55.6 (55.6), age 41-45 1/9 = 11.1 (11.1). With an arm of 9, each one-decimal percentage identifies its count exactly, so this is a direct test of the denominator.

chk-2 and chk-3 (partitions): Segment A age in range sums to 9 (0 + 3 + 5 + 1), and Segment A ethnicity sums to 9 (2 + 7). Both match the printed arm size. The Segment B active and placebo age and ethnicity splits also sum to 15 and 14 by hand, and their printed percentages reproduce. These were not sealed.

Recomputed, not sealed. Table 2 Fisher exact p values were recomputed for the participant-count rows with the active (n = 15) and placebo (n = 14) columns, and the nontrivial rows reproduce at two decimals; for example 7/15 versus 4/14 gives 0.45, and the text sentence "[2/15 (13.3%) versus 1/14 (7.1%), p = 1.00]" also reproduces. These rows were not sealed because Table 2 does not print the non-event cells, so each 2x2 table would need derived numbers with no printed source. Zero-count rows give p = 1.00 and were not sealed.

Table 2 mean AE counts per participant were recomputed from the printed counts: 8/9 = 0.89, 3/9 = 0.33, 27/15 = 1.80, 10/15 = 0.67, 18/14 = 1.29, 9/14 = 0.64. All reproduce. The Mann-Whitney p values (0.293 and 0.95 for AE counts; 0.96 and 0.99 for maximum grade) were not recomputed, because a rank test needs participant-level data.

Table 3 Hedges g was recomputed from printed means, standard deviations and group sizes (11 placebo, 13 active) for two rows. APP Leakage: pooled SD 0.534, g = 0.49 after the small-sample correction (printed .49). AMB Hygiene: pooled SD 0.825, g = 0.83 (printed .83). The p values are labeled robust tests with no test statistic printed, so they were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Segment A race rows were run through the same percentage test and do not reproduce over 9. The counts are 5, 4, 1 and 1; the printed percentages are 45.5, 36.4, 9.1 and 9.1; the exact values over 9 would be 55.6, 44.4, 11.1 and 11.1. The printed values reproduce over 11 (5/11 = 45.45, 4/11 = 36.36, 1/11 = 9.09), and 11 is the sum of the four race counts. The printed race percentages sum to 100.1%, which is what a denominator equal to the number of race selections produces. In a multi-select row, nine women with two of them choosing two races yield 11 selections.

Sensitivity: denominators 8, 9, 10 and 12 reproduce none of the four rows, and 11 reproduces all four. No count changes under that denominator. The diagram shows both computations.

Segment B uses the participant denominator for its race rows (active sum 17 over 15 women, 11/15 = 73.3; placebo 10/14 = 71.4). The table therefore applies two denominators to the race rows without saying so. That is a presentation inconsistency, not an arithmetic error, and it does not touch any sealed check or the primary endpoint.

## Falsification Checks & Alternative Explanations

The Segment A race gap was assessed as a candidate finding and rejected. The decisive alternative is the denominator: the printed percentages are exactly the shares of 11 race selections, and the paper's own footnote says more than one race could be chosen. A mismatch that disappears under a plausible alternative denominator does not meet the audit standard for a confirmed finding, so the bundle reports it here and in the examination inventory rather than as a sealed discrepancy. A screened denominator of 17 does not reproduce the values (5/17 = 29.4), and the 11 evaluable Segment B placebo women are a coincidence of number with no support in the paper.

The sealed checks use the stated arm size of 9 directly and needed no alternative denominator.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on three sealed Table 1 checks for Segment A. These are small checks: two partition sums and one percentage test on an arm of 9. They establish that the Segment A age and ethnicity counts and percentages are internally consistent with the stated enrollment. They do not test the safety endpoint, the pharmacokinetic results, or the perceptibility analyses.

Table 2 Fisher p values and two Table 3 effect sizes were recomputed by hand and match, but were not sealed for the reasons above. Supplementary Tables S1 to S6 were referenced in the text, but no supplement files were retrieved. No value was read from a figure image. The registry snapshot is the current record only. The citation check returned HTTP 429 and checked 0 references, so no citation claim was tested. The Segment A race percentage convention is disclosed above; resolving it would need the authors' tabulation.
