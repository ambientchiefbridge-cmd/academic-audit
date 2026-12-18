# Audit Report: Assessment Policy and Practices: Test Accommodations for Students without Disabilities?

- Work ID: `educ-ej1158703`
- Track: `education-policy`
- DOI: none printed in the source PDF
- Source: open-access PDF `pdf_educ-ej1158703` (9 pages, cached)
- Journal: eJEP: eJournal of Education Policy, Spring 2013

## Target Work & Canonical Source Anchors

The paper is a single-author study of Ontario provincial assessments run by the Education Quality and Accountability Office (EQAO), using Grade 6 records from 2005-2006. Page 3 reports a population of 150,214 students, 145,271 students after excluding those without item data, and a split of the 145,271 into 123,123 typically developing students and 22,148 students identified with a disability. Tables 2, 3 and 4 (pages 4 to 7) report counts and percentages for math, reading and writing. The canonical source is the cached PDF. The paper prints no test statistics, p-values or confidence intervals, so the audit is limited to reconciling printed counts against printed block totals and printed percentages.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited statements are the printed counts and the percentages the text repeats. Page 3 states that the analysed sample is "leaving 145,271 students," split into the two disability groups. Page 6 reports that many non-disabled students did not receive permission, giving "(Math: 43.8%; Reading: 43.9%, Writing: 45%)," which matches the permission rows of Table 3. Table 3 (pages 5 and 6) prints the permission rows as "Permitted 541 56.2% 547 56.1% 496 55%" with totals "962 100% 975 100% 901 100%", the birthplace rows as "Born in Canada 524 54.5% 531 54.5% 472 52.4%" with a "Missing" row of 49, 51 and 48, the school-tenure rows as "444 47.3% 460 48.3% 410 46.7%" with totals of 939, 952 and 878, and the stay-in-Canada rows as "Less than one year 90 23.4%" with totals of 384, 387 and 377.

## Deterministic Forensic Verification

Rows run: 19 printed-count blocks. These are 1 disability split, 12 Table 3 blocks (school tenure, birthplace, stay in Canada and permission, each for math, reading and writing), 3 Table 2 frequency columns and 3 Table 4 cross-tabulations. Rows sealed: 13, which are the 1 disability split and the 12 Table 3 blocks. The Table 2 and Table 4 rows were hand reconciled and not sealed, for the reasons given below.

Sealed checks use `supplement_conservation` in `denominator_conservation` mode. Each confirms that the printed subgroup counts, plus any printed missing row, sum to the block's printed total, and that the printed percentages reproduce at one decimal.

| Check | Printed total | Printed parts | Printed missing row | Sum | Percentages reproduced |
| --- | --- | --- | --- | --- | --- |
| chk-1, disability split (p. 3) | 145,271 | 123,123; 22,148 | none | 145,271 | 84.8%; 15.2% |
| chk-2, permission, math (p. 6) | 962 | 421; 541 | none | 962 | 43.8%; 56.2% |
| chk-3, permission, reading (p. 6) | 975 | 428; 547 | none | 975 | 43.9%; 56.1% |
| chk-4, permission, writing (p. 6) | 901 | 405; 496 | none | 901 | 45.0%; 55.0% |
| chk-5, birthplace, math (p. 5) | 962 | 389; 524 | 49 | 962 | 40.4%; 54.5%; 5.1% |
| chk-6, birthplace, reading (p. 5) | 975 | 393; 531 | 51 | 975 | 40.3%; 54.5%; 5.2% |
| chk-7, birthplace, writing (p. 5) | 901 | 381; 472 | 48 | 901 | 42.3%; 52.4%; 5.3% |
| chk-8, school tenure, math (p. 5) | 939 | 495; 444 | none | 939 | 52.7%; 47.3% |
| chk-9, school tenure, reading (p. 5) | 952 | 492; 460 | none | 952 | 51.7%; 48.3% |
| chk-10, school tenure, writing (p. 5) | 878 | 468; 410 | none | 878 | 53.3%; 46.7% |
| chk-11, stay in Canada, math (p. 5) | 384 | 90; 294 | none | 384 | 23.4%; 76.6% |
| chk-12, stay in Canada, reading (p. 5) | 387 | 90; 297 | none | 387 | 23.3%; 76.7% |
| chk-13, stay in Canada, writing (p. 5) | 377 | 90; 287 | none | 377 | 23.9%; 76.1% |

Printed versus derived values. The counts and percentages are printed in Tables 3 and in the page 3 text. The sums, the derived 4,943 excluded students (150,214 minus 145,271), and all percentage recomputations were computed in Python from those printed counts. Tables 2 to 4 were read from rendered page images and checked against the PDF text layer. No value was read off a figure.

Near thresholds. Three recomputed percentages sit close to a rounding edge but reproduce. 123,123 of 145,271 is 84.7516%, which is 0.002 points above the 84.75 edge. 22,148 of 145,271 is 15.2449%, which is 0.005 points below the 15.25 edge. For the writing permission row, 405 of 901 is 44.9501%, which is 0.0001 points above the 44.95 edge and prints as 45.0%; 496 of 901 is 55.0499%, prints as 55.0%.

Hand reconciled and not sealed (Table 4 cross-tabulations). Math: with permission 44 + 5 + 48 + 83 = 180 (printed 180); without permission 39 + 1 + 133 + 30 = 203 (printed 203); row totals 83 + 6 + 181 + 113 = 383 (printed 383). Reading: 43 + 6 + 46 + 84 = 179; 40 + 1 + 135 + 32 = 208; 83 + 7 + 181 + 116 = 387 (printed 387). Writing: 43 + 6 + 43 + 82 = 174; 39 + 1 + 132 + 30 = 202; 82 + 7 + 175 + 112 = 376 (printed 376). The printed cell percentages reproduce in all three. These tables are not sealed because of the cross-table observation described below.

Hand reconciled and not sealed (Table 2 frequency columns). The rows sum to 1,636 (math), 1,686 (reading) and 1,406 (writing), and the printed percentages reproduce. The text states that some students used several accommodation types, so the rows are not stated to be mutually exclusive. The 1,636 math total also exceeds the 962 non-disabled total in Table 3, so Table 2 is recorded as an observation and not used as a conservation check.

Observations on block bases (recorded, not sealed as findings). The school-tenure block prints a base of 939, 952 and 878, and the stay-in-Canada block prints a base of 384, 387 and 377. Each block reconciles to its own printed total, which is the basis used in chk-8 to chk-13. The permission and birthplace blocks print 962, 975 and 901. The school-tenure bases are 23 students below those totals in each subject, and the stay-in-Canada bases are 4 to 6 students below the birthplace-outside-Canada counts of 389, 393 and 381. No missing row is printed for either variable, and the base population for the stay question is not stated.

Observation on prose and Table 2. Page 4 says "None of students used Braille, large print and colour paper," but Table 2 prints a Large Print row of 8, 8 and 8 students in the three subjects. Only the combined Large Print and Colour Paper row is 0.

Observation on Table 3 and Table 4. Table 3 prints a stay-under-one-year total of 90 in each subject. Table 4 cells sum to 89 in math (83 + 6) and 89 in writing (82 + 7), with totals of 383 and 376 against Table 3's 384 and 377. The reading tables agree (90 and 297). Table 4's printed percentages (21.7% for 83, 1.6% for 6) reproduce on a denominator of 383, while Table 3's printed 23.4% reproduces only on 90 of 384.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows each reconciliation as printed parts summed against a printed total, with the percentages recomputed as a second test. For the sealed checks that use the 962, 975 and 901 bases, the rounding interval of each printed percentage pins the count to a single integer. The bands below are half-unit intervals at one decimal. For 541 of 962 at 56.2%, the band is 540.16 to 541.12, which contains only 541. For 421 of 962 at 43.8%, the band is 420.88 to 421.84, which contains only 421. For 547 of 975 at 56.1%, the band is 546.49 to 547.46, which contains only 547. For 428 of 975 at 43.9%, the band is 427.54 to 428.51, which contains only 428. For 496 of 901 at 55.0%, the band is 495.10 to 496.00, which contains only 496. For 405 of 901 at 45.0%, the band is 405.00 to 405.90, which contains only 405. For 524 of 962 at 54.5%, the band is 523.81 to 524.77, which contains only 524. For 389 of 962 at 40.4%, the band is 388.17 to 389.13, which contains only 389. For 49 of 962 at 5.1%, the band is 48.58 to 49.54, which contains only 49. For 531 of 975 at 54.5%, the band is 530.89 to 531.86, which contains only 531. For 472 of 901 at 52.4%, the band is 471.67 to 472.57, which contains only 472.

The disability percentage is the weaker test. 84.8% of 145,271 admits every count from 123,118 to 123,262, so the printed count of 123,123 is the quantity actually tested, and the percentage only confirms that it lies in that band.

Counterfactual values for the block bases. If the school-tenure block bases of 939, 952 and 878 are the true denominators, the printed percentages reproduce exactly (939 gives 52.7% and 47.3%; 952 gives 51.7% and 48.3%; 878 gives 53.3% and 46.7%). On the permission and birthplace totals of 962, 975 and 901 they do not. For the Table 3 and Table 4 pair, 90 of 384 is 23.4% (band 89.66 to 90.05, so only 90), while 89 of 383 is 23.2%. No single count reproduces Table 3 and Table 4 at once: Table 4's printed 83 and 6 fix the denominator at 383, while Table 3 fixes it at 384.

## Falsification Checks & Alternative Explanations

For each sealed check the falsification fields are as follows. The supplement footnote check is true: the paper has no supplementary count table, and the only Table 2 note concerns scribing. The missing-data rule check is true: the birthplace blocks print explicit missing rows, and the other blocks sum to their own printed totals with no missing row printed. The methods quotes are "In this study, participants were Grade 6 students (N = 150,214)" from page 3, and "The background information for students with accommodations was also reported" from page 4. For chk-8 to chk-13, the block's own printed total is the base, as recorded in the falsification field base_assumption.

Alternative explanations considered for the block-base observations:
1. School tenure. The subtotals 939, 952 and 878 reproduce the printed percentages, so an undisclosed exclusion of 23 students per subject from this variable would explain the difference from 962, 975 and 901. The paper does not state the base, so the difference is recorded as an observation and the checks use the block's own total.
2. Stay in Canada. The base may be the birthplace-outside-Canada group (389, 393 and 381), with 4 to 6 students missing from this item. The paper does not state the base, so the difference is recorded as an observation.
3. Table 4 one-unit difference. A single case missing from one cell of the math and writing cross-tabulations would account for it. The printed Table 4 percentages fit 383 and 376 exactly, so the difference is a one-unit cross-table observation.
4. Table 2 totals. The rows may count accommodation uses rather than students, which would explain why the math total (1,636) exceeds the non-disabled total in Table 3 (962).
5. Prose on large print. The sentence may refer only to the combined Large Print and Colour Paper row, which is 0 in all three subjects.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, based on thirteen sealed conservation checks. It covers only the arithmetic reconciliation of printed counts and printed percentages against block totals. The paper prints no inferential statistics, so no test statistic, p-value or confidence interval was recomputed. The verdict does not evaluate the policy analysis, the variable definitions, the sampling of the EQAO records, or whether the accommodation categories were coded correctly. The supplementary appendix is not in the cache. Table values were read from rendered page images and checked against the text layer; a misreading would appear as a mismatch, and none of the sealed checks fails. The base differences across Table 3 blocks, the Table 3 and Table 4 one-unit difference, and the Table 2 totals are recorded as observations and are not part of the verdict.
