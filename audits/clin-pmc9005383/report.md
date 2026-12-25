# Gastrointestinal symptoms and fecal shedding of SARS-CoV-2 RNA suggest prolonged gastrointestinal infection

![Mechanism diagram: participant count and Table 1 percentage check](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is a Peg-interferon lambda-1a trial cohort report on fecal SARS-CoV-2 RNA shedding and gastrointestinal symptoms, published in Med (New York, N.Y.) in 2022, PMCID PMC9005383, linked trial NCT04331899. The canonical source is the PMC JATS full text (source_id pmc_pmc9005383). Source anchors used: the Results sample-collection paragraph (xpath .//sec[@id='sec2']), the Table 1 cohort demographics table (table-wrap tbl1), and the abstract. The statistical-analysis paragraph (sec5) was used as the methods quote for Table 1. Supplementary Figure S7, Data S1 and the Zenodo deposit were not retrieved. Figures were not used as numerical sources. Printed values were read from the JATS text. Derived values are recomputed from printed values in this bundle.

## Audited Claims & Verbatim Quotes

Failing claim: the Results state that "Of these, 113 participants collected at least one stool sample", and the next paragraph describes "the participants who returned at least one stool sample" with "46 (41%) were female, and 72 (65%) were Hispanic (Figure 1B and Table 1)". Table 1 prints "Overall ... n 111 54 57".

Failing cell: Table 1, shortness of breath row, which prints "17.0 (32%)" in the GI symptoms yes column, with 54 in that column's header.

Claims that agree: the GI-symptom subgroup "n = 54, 49%" reproduces with 111 (54/111 = 48.6 percent). The Table 1 female, Hispanic, White, Asian, Unknown, symptom and laboratory-percentage rows reproduce (see below). The Results statement that 40 percent of participants shed on day 14 (n = 86) reproduces with an integer count of 34 (34/86 = 39.5 percent, printed 40).

## Deterministic Forensic Verification

Rows run: 25 Table 1 count-and-percentage rows (75 cells). Of these, 24 rows (72 cells) reproduce at integer precision with column n values of 111 (overall), 54 (GI symptoms yes) and 57 (no). They are sealed together as chk-1 (contingency, REPRODUCED_CLEAN). The shortness-of-breath row (3 cells) is sealed separately as chk-2 (contingency, CONTINGENCY_MARGIN_IMPOSSIBILITY) because its yes-column cell fails: 17/54 = 31.48 percent, printed 32. The overall (28/111 = 25.2, printed 25) and no (11/57 = 19.3, printed 19) cells in that row reproduce.

Participant-count comparison: the Results count of 113 and Table 1 overall n of 111 describe the same group in the text, which cites Table 1 for that group. Sealed as chk-3 (claim_consistency, matched, CLAIM_CONSISTENCY_MISMATCH). Rows run: 2 count comparisons (Results 113 against Table 1 n 111; text percentage 72 (65%) against Table 1 and against 113).

Rows near a rounding boundary, all reproducing: overall vomiting 5/111 = 4.50 percent (printed 5); no-group rash 2/57 = 3.51 percent (printed 4); overall unknown race 6/111 = 5.41 percent (printed 5); yes-group Asian 3/54 = 5.56 percent (printed 6).

Not sealed, with reasons:
- Race block (Hispanic, White, Asian, Unknown): the overall counts sum to 110 and the no-column counts to 56, against printed totals of 111 and 57. The paper does not state that these categories are exhaustive or mutually exclusive, so the shortfall is not a conservation finding. The percentages in the block reproduce with the printed n.
- Standardized differences: the formula, the reference group and the sign convention are not stated. Printed signs are negative for female (-0.27) and Hispanic (-0.22) under the no-minus-yes reading, but the magnitudes were not reproduced for every row, so no row was sealed.
- Medians and IQRs: cannot be recomputed from printed summaries.
- Text rate of 11.0 percent (6 to 20 percent, n = 83) on day 28: no integer count out of 83 prints as 11.0 percent (9/83 = 10.8 percent, 10/83 = 12.0 percent). The count is not printed, so the value cannot be bound. Recorded as unsealed.
- Abstract rates 49.2 percent, 12.7 percent and 3.8 percent with confidence intervals: single-rate intervals have no kernel mode, and the denominators of these rates are not printed. The 49.2 percent first-week rate cannot be tied to a printed count.

## Counterfactual Mechanism & Sensitivity Analysis

Printed values: 113 participants (Results) and 111 (Table 1 overall n). Derived: a gap of 2 participants, which is 1.8 percent of 113. The integer-count tolerance is 1.0, so the gap exceeds it by 1.

Under 113 as the denominator, the printed Table 1 and text percentages would change: 72/113 = 63.7 percent (printed 65), and 54/113 = 47.8 percent (printed 49). Under 111 they reproduce. The percentages therefore use 111. The paper's Results text is the only place the 113 figure appears in connection with Table 1.

Shortness of breath, GI-symptoms yes column: 17/54 = 31.48 percent rounds to 31, while the printed value is 32, a miss of 0.52 percentage points against a half-unit tolerance of 0.5. The implied denominator is 53, since 17/53 = 32.08 percent. The paper prints 54 for the column and states no missing symptom data, so the implied denominator is not supported and the check is not cleared.

## Falsification Checks & Alternative Explanations

For chk-3, the alternatives considered were a complete-symptom-survey subset (Table 1 is headed GI symptoms at enrollment) and a different time point. The paper states neither an exclusion count nor a missing-data count for the 113 group, so neither is supported by the text. For chk-2, the alternatives considered were a denominator of 53 and a rounding-convention difference. Neither clears the check: the denominator is not printed, and the miss is outside the half-unit tolerance under both half-up and half-even rounding. For chk-1, no alternative is needed because every cell reproduces.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on two sealed defects: a participant count that differs between the Results and Table 1 for the same group, and a single percentage cell that misses by 0.52 points. Both are sealed. The headline impact of the participant count is recorded as unclear, because the abstract's rates have no printed denominators and the paper does not say which count governs them. The race block, standardized differences, medians and abstract rates were not sealed for the reasons given above. The supplementary figure and data files were not retrieved, so statements that depend on them are not tested.
