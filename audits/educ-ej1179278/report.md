# Audit Report: Professional Counselor Licensure Portability: An Examination of State License Applications

- Work ID: `educ-ej1179278`
- Track: `education-policy`
- Journal: The Professional Counselor, Volume 8, Issue 1, pages 88-103 (2018)
- Verdict: FINDING_CONFIRMED (provisional), severity `tier2_table_arithmetic`, headline impact `does_not_affect_headline`

## Target Work & Canonical Source Anchors

The source is `pdf_educ-ej1179278` (`oa_pdf`), retrieved from https://files.eric.ed.gov/fulltext/EJ1179278.pdf with SHA-256 `5c3a71d764b3740e5a7a4b44eaa35bec9d680ad1689504ffeaddec3a8adfc155`. The PDF has 16 pages. The design is a descriptive review of counseling license applications from 49 states and the District of Columbia (50 first-tier licenses), plus 10 second-tier licenses in 10 states. Ohio was omitted because its application required an account. Table 1 (PDF page 6, printed page 93) gives counts and percentages for Tier 1 (n = 50) and Tier 2 (n = 10). The authors describe the frequency coding on PDF page 4 (printed page 91) and state a two-reviewer agreement of 95 percent.

Every count in Table 1 and every count quoted in the text on PDF pages 7 and 8 was re-derived from its printed denominator. The audit covers arithmetic consistency of printed values only. The state application forms themselves were not retrieved.

## Audited Claims & Verbatim Quotes

Table 1, exam rows (PDF page 6): "Only NCE required 28 56% 0 0% Only NCMHCE required 10 20% 10 100% Both NCE and NCMHCE required 10 20% 0 0% Either NCE or NCMHCE required 3 6% 0 0%".

Text on examinations (PDF page 7): "All states required some version of examination." and "Overall, the NCE was identified by a majority of the states (n = 41), with 23 states identifying the NCMHCE." and "Some states (n = 10) gave the applicant a choice of completing either the NCE or the NCMHCE, while three states (Arkansas, Utah, Vermont) required the applicant to complete both examinations."

Fees (PDF pages 6 and 7): "A large majority of states required an application fee (92%, n = 46), but the amount varied. Fees ranging between $101-$199 were most frequent (34%, n = 17), followed by $100 and under (30%, n = 15), and $200 and over (28%, n = 14)." Tier 2 fee rows: "Application fee: $200+ 14 28% 1 10%".

Criminal history (PDF pages 6 and 8): "Criminal background check required 14 28% 1 10%" and "Moreover, 72% (n = 36) did not require a background check."

Credit hours (PDF page 7): "A little more than half (54%, n = 27) of the first-tier licenses required a minimum of 60 semester credit hours, while 46% (n = 23) required a minimum of 48 semester hours."

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 6 (chk-1 through chk-6). Each row is a `claim_consistency` flow check: exhaustive disjoint counts in one unit against a printed total. Printed percentages were recomputed from each count over its printed denominator at one decimal.

- chk-1, Tier 1 exam rows, counts 28, 10, 10, 3 against n = 50. Counts sum to 51. Result: CLAIM_CONSISTENCY_MISMATCH, one state above the total. The printed percentages 56, 20, 20 and 6 reproduce from these counts over 50, and the four printed percentages sum to 102.0.
- chk-2, Tier 2 exam rows, counts 0, 10, 0, 0 against n = 10. Sum 10. Clean. The printed 100 percent reproduces.
- chk-3, Tier 1 fee rows, counts 15, 17, 14 against the text's n = 46. Sum 46. Clean. The printed 30, 34 and 28 percent reproduce, and 46/50 = 92.0 percent matches the text.
- chk-4, Tier 2 fee rows, counts 6, 3, 1 against n = 10. Sum 10. Clean. The printed 60, 30 and 10 percent reproduce.
- chk-5, Tier 1 criminal-history background check: 14 states (table) and 36 states (text, 72 percent) against n = 50. Sum 50. Clean.
- chk-6, Tier 1 credit-hour requirement: 27 states (54 percent) and 23 states (46 percent) against n = 50. Sum 50. Clean.

Sibling rule: every partition block in Table 1 was tested, including the exam block and the fee block at both tiers. The only failing block is the Tier 1 exam block (chk-1). Multi-select rows such as courses and attestation items are not partitions and were not tested for conservation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The text gives 41 states naming the NCE and 23 naming the NCMHCE. Both figures are printed values. A state that allows a choice between the two exams names both, and so does a state that requires both. The text places 10 states in the choice group and 3 in the both group. Table 1 places 3 in the choice row and 10 in the both row. The labels disagree, but the total of states naming both exams is 13 under either labeling. Those 13 states are counted once in the NCE total and once in the NCMHCE total. The number of states naming at least one exam is therefore 41 + 23 - 13 = 51. The four exclusive rows give the same figure: 28 + 10 + 10 + 3 = 51. The text also states that all states required some examination, so the union should equal 50.

Sensitivity. The printed percentages fix the denominator at 50: 28/50 = 56.0 percent, while 28/51 = 54.9 percent and would not print as 56. Rounding cannot absorb the difference. Each printed percentage is an integer count over 50 to one decimal, so the four counts are fixed by their percentages. The sum of the four printed percentages is 102.0.

Counterfactual. A one-cell change does not reconcile the block. To bring the sum to 50, one row must drop by one. Each such change alters that row's printed percentage: 27 gives 54.0 instead of 56.0 for the NCE-only row, 9 gives 18.0 instead of 20.0 for either the NCMHCE-only or both row, and 2 gives 4.0 instead of 6.0 for the choice row. No single-cell correction matches all four printed percentages.

Figure reading. The mechanism diagram was drawn from these printed counts. It was not read from a figure image.

## Falsification Checks & Alternative Explanations

Alternative 1, label swap. Exchanging the Both and Either labels between the text and Table 1 leaves the sum at 51, because the sum does not depend on which of the two rows holds 10 and which holds 3.

Alternative 2, denominator. Removing Ohio is already reflected in n = 50. A denominator of 49 would make the excess larger, and the printed percentages do not fit 49 (28/49 = 57.1 percent).

Alternative 3, overlapping categories. The rows are labeled "Only", "Both" and "Either", and the text describes the choice group and the both group as separate. Under that wording the rows are exclusive, and the sum check applies.

Alternative 4, source-level misprint outside the table. The text gives the same 41, 23 and 10 counts as the table, so the text does not offer a different denominator that would clear the sum.

Discrepancies observed but excluded from the check list. These were not sealed because they are text-level, depend on unstated coding, or fall inside the brief's listed non-finding categories.

- D1. Label swap: text gives Both = 3 and Either = 10; Table 1 gives Both = 10 and Either = 3. Both labelings yield the same 51 total (see chk-1).
- D2. PDF page 5 (printed page 92): "Twenty-two percent (n = 11) of the applications required two or fewer of the eight CACREP-related core standard courses and 36 percent (n = 18) did not specifically note any." Under the literal reading, "two or fewer" includes zero, so the 18 states with no core standard would be a subset of the 11 states, which cannot hold. The printed figures reproduce only if "two or fewer" means one or two.
- D3. PDF page 10 (printed page 97): "approximately 20% (n = 2.65) of the possible 13 supplemental items" and "On average, 24% (n = 3.12)". The value 2.65 times 50 licenses is 132.5, and 3.12 times 10 licenses is 31.2; neither is an integer total. The values match percentages of 13 items instead (2.65/13 = 0.204; 0.24 x 13 = 3.12). The value 2.65 is also reproduced by 130/49 = 2.653, which uses 49 licenses rather than the 50 the text states.
- D4. PDF page 7 (printed page 94): "Close to 75% (n = 37)". The count 37 of 50 is 74.0 percent. This is a rounded description, not a printed percentage, so it was not tested.

## Limitations & Scope of Verdict

This audit tested arithmetic consistency of printed counts, percentages and totals in Table 1 and in the text quotations listed above. It did not retrieve or read the 50 state application forms, so it cannot say whether the printed counts match the forms. The verdict of FINDING_CONFIRMED rests on one row set (the Tier 1 exam block) that sums to 51 for n = 50 with printed percentages that reproduce. It is provisional. The headline impact is judged as not affected: the paper's main conclusion, that requirements vary across states and that CACREP coursework is not uniformly required, is supported by rows that reconcile, and a one-state overcount in one exam block does not alter those comparisons. The Tier 2 section reconciles in every partition tested. The precheck record shows no retraction or correction notice. The discrepancies D1 through D4 are reported above and were not sealed as checks.
