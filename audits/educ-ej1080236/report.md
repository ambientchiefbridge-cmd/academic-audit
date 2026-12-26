# The Success of Students' Loans in Financing Higher Education in Tanzania

## Target Work & Canonical Source Anchors

This audit covers Veronica R. Nyahende, "The Success of Students' Loans in Financing Higher Education in Tanzania," Higher Education Studies, Vol. 3, No. 3 (2013), DOI 10.5539/hes.v3n3p47. The source is the open-access PDF cached from the Education Resources Information Center (ERIC) record, with a SHA-256 hash recorded in the source snapshot. Its first page matches the work title and author. The paper is a descriptive cross-sectional study with four printed tables that contain counts and percentages (Tables 2, 3 and 4, and Appendix I), plus a sample-size statement in Section 3.2.1 that gives 1,101 respondents. The original publisher page and the supplementary materials were not retrieved.

![Mechanism of the reported figures](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The paper's central claim is that student loans in Tanzania are successful, shown by three findings: enrolment rose after 2004/2005 (Section 4.1), students are willing to repay (Section 4.2), and the guidelines are satisfactory (Section 4.3). Each rests on a printed table. The audit tested every printed count, percentage and total in those tables and the numbers the text states from them.

The enrolment table (Table 2) gives counts and row percentages for five institutions over four years. The willingness table (Table 3) gives Yes and No counts by institution, with a total column of 944 Yes (83.6%) and 157 No (16.4%) out of 1,101. The guidelines table (Table 4) gives five response categories by institution, with a total column of 52, 151, 583, 253 and 62 out of 1,101. Appendix I gives female and male enrolment counts and shares by year.

Two text figures were compared with the tables. Section 4.1 states that UDOM had 116 enrolled students in 2007/2008, while Table 2 and Appendix I give 1,116. Section 4.2 states that 92.5% of the willing students at UDSM, while Table 3 gives 92.7% for the UDSM Yes row. The quoted passages are stored in the bundle's source locators.

## Deterministic Forensic Verification

The checks were run on printed values only. Eleven checks were sealed: four reproduced and seven returned mismatches. Every percentage was recomputed as its count divided by its printed denominator and rounded to the printed decimals.

Reproduced (4): the enrolment shares in Table 2 reproduce at two decimals for every cell except UDSM 2006/2007, which is sealed separately (the zero and 100 cells agree). The Yes and No shares for each institution in Table 3 reproduce at the printed precision (for example 354 / 382 = 92.67, printed 92.7). The Table 4 shares for the four categories other than Segregative reproduce at two decimals. The Appendix I female and male shares reproduce for all four years (for example 6,487 / 15,637 = 41.4849, printed 41.48).

Mismatched (7): (1) Table 2 UDSM 2006/2007 share: 18,393 / 66,774 = 27.5452, which rounds to 27.55, printed 27.54; the gap of 0.0052 is just beyond the half-unit bound of 0.005. (2) Table 3 total column, Yes: 944 / 1,101 = 85.74, printed 83.6, a gap of 2.1 points. (3) Table 3 total column, No: 157 / 1,101 = 14.26, printed 16.4. (4) Table 4 column totals: the UDSM column sums to 381 (printed 382) and the MZUMBE column to 254 (printed 253); the other three columns and all row totals reproduce. (5) Table 4 Segregative share: 62 / 1,101 = 5.6312, printed 5.64; the gap of 0.0088 is larger than the half-unit bound of 0.005. (6) Text UDOM figure 116 against 1,116 in Table 2. (7) Text UDSM figure 92.5 against 92.7 in Table 3.

Counts run: 11 checks in total (contingency and claim_consistency), with 4 reproduced and 7 mismatched. The verifier reports 4 REPRODUCED_CLEAN and 7 mismatch verdicts, with ok true.

## Counterfactual Mechanism & Sensitivity Analysis

Finding 1 is a rounding-size miss in a single cell: 27.5452 is printed as 27.54. Under half-up and half-even rounding the value is 27.55, so the printed value is outside the rounding bound, and no alternative denominator found in the paper reproduces it.

Findings 2 and 3 are arithmetic defects in the total columns. The paper states no missing or excluded responses for Table 3, so the denominator is 1,101. No printed denominator reproduces 83.6: 944 / 1,101 is 85.74, and 83.6 would need a denominator near 1,129. The unweighted mean of the five printed institution percentages is 83.86, and the mean of the exact institution values is 83.66. Neither prints as 83.6. For the No row the same test gives 16.14 (printed values) and 16.34 (exact values), neither of which is 16.4.

Finding 4 is a count-only mismatch in two columns. Each is off by one in opposite directions, so a single changed cell in each column would close it. The paper states no exclusion, so no denominator change explains it. The row totals and the grand total of 1,101 reproduce.

Finding 5 is a rounding-size mismatch. Under denominator 1,101 the value is 5.63. The only alternative denominator found that prints 5.64 is 1,100, which the paper does not state, so this is not treated as a benign alternative. The printed categories sum to 100.00 with 5.64 in place of 5.63.

Findings 6 and 7 are text-table disagreements about the same quantity. The UDOM figure differs by one dropped digit. The UDSM figure differs by 0.2 points, which is more than the two half-unit roundings combined (0.1). The TUDARCO figure in the same sentence (75%) matches Table 3, since 130 / 174 = 74.71.

Every headline finding in the text does not depend on the mismatched values. Enrolment rises in every institution in Table 2 whether the UDOM figure is 116 or 1,116, and the Yes responses remain the majority in every table cell whether the total is 83.6 or 85.7.

## Falsification Checks & Alternative Explanations

For each mismatch the alternative explanation checked was a different denominator, a different subgroup, or a different count. For Finding 1 (27.54) the same counts and printed denominator give 27.55 under both rounding conventions. Table 3 and Table 4 print only a source line and no note on missing data, so the sample denominator is the printed total. For Finding 5 the only alternative denominator that reproduces the printed value is 1,100, which the paper does not state and which the printed total of 1,101 contradicts. For Findings 6 and 7 the alternative reading is a different quantity; Appendix I gives the UDOM 2007/2008 sex split (328 and 788, summing to 1,116), and Table 3 gives no other UDSM willing figure.

Items read but not sealed, with the reason:

1. Section 4.1 states that enrolment at UDSM "has been increased by 13.49%". The figure equals the percentage-point difference between the printed shares (31.68 - 18.19). The growth in counts from 12,144 to 21,156 is 74.2%. The wording is a labelling issue, not a kernel mismatch, so it is not sealed. The same pattern holds for MZUMBE (13.81), SAUT (39.72) and TUDARCO (32.28).

2. Section 4.1 states a female enrolment increase of "2.44%" from 2005/2006 to 2007/2008. Appendix I prints 37 for the 2007/2008 female share (exact 36.72), so 37 - 34.56 = 2.44 uses the rounded value. From the counts the share difference is 2.16 points. The text quantity is a derived difference that the table does not print, so it is not sealed.

3. Section 4.2 says the willing share at TUDARCO is "more than three quarter". Table 3 prints 75 (exact 74.71). This is a wording question, not a kernel check.

4. Table 1 (institution counts by ownership) sums correctly in every row and column, so it reproduces. It has no percentages and is not counted as a substantive check.

5. Section 1.2 states 11 public and 19 private institutions before the loan scheme, which is not comparable to Table 1 (a 2009 count), so the two were not compared.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached PDF. Table values were read from the PDF text layer, not from the publisher's typeset tables, so a layout error in the text layer could affect a value. The denominators used are the printed totals; the paper does not describe its response process beyond its sample size, so an unstated exclusion cannot be ruled out, and the audit does not assert one. No figure in the paper was read for values. The verdict is FINDING_CONFIRMED and provisional, because the total-column and count mismatches depend on the printed totals being the intended denominators.

The findings do not establish any intent, and they do not bear on the paper's qualitative conclusions, which the audit did not assess beyond the printed numbers.
