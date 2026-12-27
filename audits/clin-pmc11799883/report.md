# Audit Report: ECG-based risk factors for adverse cardiopulmonary events and treatment outcomes in COPD.

- Work ID: `clin-pmc11799883`
- Track: `clinical-trials`
- DOI: `10.1183/13993003.00171-2024`
- PMCID: `PMC11799883`
- Journal: The European respiratory journal

## Target Work & Canonical Source Anchors

The paper is a post hoc analysis of the IMPACT trial of inhaled COPD therapy. It examines two ECG markers, the Cardiac Infarction Injury Score (CIIS) and P pulmonale, against adverse cardiopulmonary events over 52 weeks. The canonical source is the PMC JATS XML record (`pmc_pmc11799883`, `jats_xml`, SHA-256 `6781e2552ae8920d55c3acc9a63033551e098de96d927bd316c062152ebb7887`). The cached ClinicalTrials.gov records for the two registration numbers named in the paper were not used for any numerical check. No supplementary file was retrieved, and the odds-ratio figures were not read. Every number below is printed in Table 1, Table 2, the text, or is computed from those printed values.

## Audited Claims & Verbatim Quotes

Sample size, Results: "We included 9448 patients."

Table 1 denominators: "Participants, n 7815 1633 744 8704 10 355", with the columns CIIS <20, CIIS >=20, P pulmonale yes, P pulmonale no, and overall.

Table 1, race, CIIS >=20 column: "White 5995 (<77) 1332 (81) 478 (<65) 6849 (<79) 8083 (78)".

Table 1, cardiovascular block: "Congestive heart failure 318 (4) 152 (9) 22 (3) 488 (5) 539 (5)".

Table 1, smoking: "Current 2715 (35) 586 (36) 324 (44) 2977 (34) 3587 (35)".

Table 1 footnote: "Data were available for n=9448 patients for both CIIS score and presence or absence of P pulmonale."

Results, patient population: "post-bronchodilator FEV1 % predicted mean±sd: 46.1±14.86% versus 42.9±14.56%" and "46.3±14.71% versus 36.8±13.66%".

## Deterministic Forensic Verification

Table 1 has 33 categorical rows across five columns. For the 141 integer percentages in those rows, each printed value was recomputed as count divided by the column n (7815, 1633, 744, 8704 or 10355) and compared at the printed precision. 139 reproduce. Two do not, and both are sealed. Twenty-two cells are printed as upper bounds ("<19" and similar); each exact value lies below its bound. Two zero cells carry no percentage. The continuous rows (age, BMI, eosinophils, FEV1) cannot be recomputed from printed summaries.

Five checks are sealed. Two fail:

1. White, CIIS >=20: 1332 of 1633 is 81.57 percent, which rounds to 82. The printed value is 81. The miss is 0.57 points, just beyond the half-unit tolerance. Sealed as a tier 3 rounding miss. The same cell gives 81.62 percent over 1632, which also rounds to 82.
2. Congestive heart failure, P pulmonale absent: 488 of 8704 is 5.61 percent, which rounds to 6. The printed value is 5. The same row does not close across the two ECG splits: CIIS <20 plus CIIS >=20 is 318 + 152 = 470, while P pulmonale yes plus no is 22 + 488 = 510, a difference of 40. Replacing 488 with 448 would close the partition (22 + 448 = 470) and give 448 / 8704 = 5.15 percent, which rounds to 5 and matches the printed percentage. A single changed digit would therefore account for both the percentage and the partition. Sealed as a tier 2 table-arithmetic defect.

Three checks pass and are sealed: the CIIS >=20 American Indian (22, printed 1) and Black (63, printed 4) cells; the congestive heart failure cells for CIIS <20 (4), CIIS >=20 (9) and P pulmonale yes (3); and the four current-smoking cells (35, 36, 44, 34).

Table 2 was recomputed without sealing. The five mean differences lie within 0.01 of the differences of printed means (for example 14.12 minus 11.20 is 2.92 against a printed 2.93). Each CI reproduces to 0.01 from the printed means, SDs and n with a pooled-variance t interval. The five group-size pairs each sum to 9448. Each p below 0.001 agrees with the z implied by its CI, which runs from 3.4 to 6.7.

Text against table: the FEV1 values in Results match Table 1 exactly. The 9448 sample agrees with the Table 1 denominators. The randomised arms (3786 + 3771 + 1891) sum to 9448. The overall N of 10 355 matches Table 1.

The precheck leads flagged nine overall-column rows as not fitting their own block sums. Each fits the overall n of 10355 (for example 6870 / 10355 = 66.3 percent), so these are not findings. Rows run: 141 integer percentages, 22 upper bounds, 5 contingency checks sealed, and 1 Table 1 partition sum checked for every row.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the race cell, the rounding range for the printed value is 80.5 to 81.5 percent, which requires a denominator between about 1634 and 1655. The printed column n is 1633 (and 1632 in the # footnote), so no denominator from the table reproduces the printed 81. For the heart-failure cell, the printed 5 requires a denominator between about 8873 and 10844. The column n of 8704 falls outside that range, and so does the 8702 footnote value. The partition check implies 448 as the count that closes both the percentage and the ECG split, and 448 over 8704 gives 5.15 percent, which matches the printed 5.

Neither defect is a regression estimate. The printed odds ratios and hazard ratios depend on event counts that are not printed in any table, so no printed odds ratio is changed by these cell-level defects.

## Falsification Checks & Alternative Explanations

The race-cell defect was tested against the alternative that the race percentages use a different denominator. The race rows of the CIIS >=20 column sum to 1633, which equals the column n, and the # footnote n of 1632 does not change the result. The paper prints no missing-race count, so the alternative of a larger unanswered group is not supported.

The heart-failure defect was tested against the alternative that the # footnote n values apply to this row. Those values (7814 for CIIS <20, 8702 for P pulmonale absent) do not change the conclusion: 488 over 8702 is 5.61 percent, still rounding to 6, and the partition still fails by 40.

The race block sums to 7814 for CIIS <20, 8703 for P pulmonale absent and 10354 overall, one or two short of the column n values. Race is an item a participant can leave unanswered, and no missing count is printed, so these one-participant shortfalls are not sealed.

The abstract labels the combined-model estimates (3.38, 1.61, 1.89 and 1.25) as odds ratios, while the Results call the same numbers adjusted hazard ratios and rate ratios. This is a difference of label with equal values, which no numeric check tests, so it is not sealed. For the hospitalisation-or-death estimate of 1.61 (1.14 to 2.22), the geometric midpoint of the interval is 1.591 (derived; rounding bounds 1.586 to 1.596), just outside the rounding of 1.61. It is not sealed because the gap of 0.019 is inside the tolerance of the ratio midpoint check (3 percent of the ratio).

The exacerbation rows marked with the # footnote are ambiguous. The footnote gives n = 7814, 1632, 8702 and 10352. The exacerbation rows instead sum to the column n values (7815, 1633, 8704, 10355). The # marker appears on both the BMI row and the exacerbation heading, so the footnote scope cannot be fixed from the record. This is listed as inconclusive and not sealed.

Table 1 cells with upper bounds (for example Asian, CIIS <20, printed "<19" for 1367 of 7815, which is 17.5 percent) were tested as bounds only. All 22 hold.

## Limitations & Scope of Verdict

The verdict covers the printed JATS record: the Results and Methods text, Table 1, Table 2 and their footnotes. The supplementary material, including supplementary figure E1, was not retrieved. The odds ratios and hazard ratios appear only in the text and in figures; their event counts by CIIS and by P pulmonale are not printed, so they cannot be recomputed here and were not read from the figures. No individual-level data were retrieved, and the paper refers readers to the sponsor's data-request route for individual data.

The verdict is FINDING_CONFIRMED on two defects in Table 1, one tier 3 and one tier 2. Neither changes a printed odds ratio or hazard ratio. The inconclusive # footnote scope and the one-participant race shortfalls are reported above and not sealed. No statement about the authors' conduct is made or implied.
