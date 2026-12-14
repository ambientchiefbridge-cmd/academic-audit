# Audit Report: Exploring Students' Descriptions of Mutation from a Cognitive Perspective Suggests How to Modify Instructional Approaches

- Work ID: `educ-pmc6755322`
- Track: `education-policy`
- DOI: `10.1187/cbe.18-11-0225`
- PMCID: `PMC6755322`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The target is a 2019 education study in which 64 students (N = 64) answered one free-response question about how mutations originate, with lizard or bacterial populations assigned by version. The canonical source is the PMC JATS XML record for PMC6755322 (source `pmc_pmc6755322`), recorded in the source snapshot with its SHA-256 hash. The audit uses the article body text and its seven tables. The source contains no raw response data, so every count below is a printed number from the tables or the Results text.

Values in this report are labelled as follows. Printed means the number appears in the source text or a table cell. Derived means the number was computed here from printed counts. Figure-read means the value appears only in Figure 1 and was not recomputed from any printed count.

## Audited Claims & Verbatim Quotes

Quotes are copied from the source-locator output of the verification tool. The sample is printed as "Sixty-four students ( N = 64; 90% of whom were freshmen)". The Phase 1 count is printed as "Out of 64 student responses, 48 mentioned a cause for mutation", and the Phase 2 counts are printed in Table 5 as "Entity-Focused only 55 86", "Process-Focused only 2 3.1" and "Dual-Focused 7 10.9". The Results text prints "out of 55 Entity-Focused responses, 39 student responses named a causal activity". The organism split is printed as "Thirty students responded to the question on lizards. Thirty-four responded to the question on bacteria."

Figure 1 prints proportions of 83% and 17% for the Cause category and 21% and 79% for Propagation. These four percentages are figure-read. The Results text also prints "Seven out of 64 responses included both phrases" and "Eighty-six percent of (55) students treated mutation only as an entity".

## Deterministic Forensic Verification

Four count partitions were checked with the denominator-conservation mode of the supplement conservation kernel. Each check confirms that printed subgroup counts sum to a printed total.

1. Table 5 treatment categories: 2 + 55 + 7 = 64, equal to the printed N. The printed percentages reproduce from the counts: 2/64 = 3.125 (printed 3.1, bound [3.05, 3.15)); 55/64 = 85.94 (printed 86, bound [85.5, 86.5)); 7/64 = 10.94 (printed 10.9, bound [10.85, 10.95)). The three printed percentages sum to 100.0.
2. Organism split: 30 + 34 = 64, equal to the printed N. Both subgroup sizes are printed in the Data Analysis text.
3. Entity-Focused category: 39 + 16 = 55, equal to the printed 55. The 39 and the 16 are printed in the Results text and are consistent with the Table 6 row labels.
4. Cause-mentioning responses: 39 + 2 + 7 = 48, equal to the printed Cause total in Table 6. The derived 75.0% (48/64) matches the printed 75%, and the derived 25.0% (16/64) matches the printed 25%.

Two further printed totals reproduce from Table 6 cell counts. The Description total 32 gives 50.0% of 64 (printed 50%), and the Propagation total 33 gives 51.56% (printed 52%, bound [51.5, 52.5)). The Table 6 phrase totals (48 + 32 + 33 = 113) divided by 64 give 1.77, bound [1.75, 1.85), which matches the printed mean of 1.8. The printed "1.8" is described in the text as topic categories and in Table 6 as topic phrases.

All four partitions pass. Table 7 idea-cell counts (Confound Mechanism 6, Determinism 6, Incorrect Cause 19; total 31) are derived from the cell layout and are not checked against a printed total.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the partition used in check 4: the 48 Cause-mentioning responses split into 39 Entity-Focused definitions and 9 Process-containing responses (2 Process-Focused only and 7 Dual-Focused). Derived from these counts, the Cause split is 81.25% Entity-Focused and 18.75% Process-containing. The Figure 1 bar prints 83% and 17%, which are figure-read values. The derived values fall outside the printed-value rounding bounds by 1.25 points. The printed values do reproduce if the denominator is 47 (39/47 = 82.98% and 8/47 = 17.02%), but the paper does not state a denominator of 47 or an exclusion of one response, so this is recorded as a discrepancy and not as a verified match. No value in this report was adjusted to fit a printed figure.

The rounding bounds used are [p - 0.5, p + 0.5) for an integer printed percentage p and [p - 0.05, p + 0.05) for a one-decimal printed value. The Propagation bar (21% and 79%) is consistent with 7 and 26 of 33 responses (derived 21.21% and 78.79%, both inside their bounds), but no table prints that split, so the split is not verified.

## Falsification Checks & Alternative Explanations

The following items are discrepancies that were seen but not counted as findings.

- Figure 1 Cause bar (83% and 17%): derived from Table 6 counts it is 81.25% and 18.75%. The printed values reproduce only at a denominator of 47, which the paper does not state.
- Freshman share: the text prints 90% of N = 64. The achievable counts give 57/64 = 89.06% (miss of 0.44 point) and 58/64 = 90.63% (miss of 0.125 point). The 58 case misses by less than 0.2 point and is not counted.
- Noncanonical students: the text prints "19 out of 28" students with a noncanonical idea. Table 7 prints idea-cell counts totalling 31, which permits responses to contribute more than one idea. A student-to-idea mapping is not printed, so 28 cannot be recomputed.
- Propagation coding: derived from the Table 6 cell layout, Propagation phrases appear in 30 Entity-Focused and 3 Dual-Focused responses, and none in Process-Focused-only responses. The Figure 1 bar reports 26 of 33 Propagation responses as Process-Focused. The text says Propagation phrases were recoded with the Table 3 scheme, but no table prints the recoded split. I am unsure how the two statements relate and did not count this.

Alternative explanations for the Cause discrepancy include a response excluded during Phase 2 coding or a Figure 1 denominator other than 48. The paper does not disclose either. Both are recorded as unverified.

## Limitations & Scope of Verdict

The clean verdict covers the four count partitions listed above and the printed percentages that reproduce from Tables 5 and 6 and the Results text. It does not cover the figures' underlying values, the Appendix materials, or Supplemental Table A, which the text references and which was not available to this audit. The paper reports Cohen's kappa values (0.82 to 0.94) and a between-organism comparison without a printed test statistic. These values cannot be recomputed without the coded responses. The verdict applies only to the checked partitions and does not assess the study's instructional conclusions.
