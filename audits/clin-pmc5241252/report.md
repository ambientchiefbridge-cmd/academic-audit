# Audit Report: Financial ties of principal investigators and randomized controlled trial outcomes: cross sectional study.

- Work ID: `clin-pmc5241252`
- Track: `clinical-trials`
- DOI: `10.1136/bmj.i6770`
- PMCID: `PMC5241252`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc5241252` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5241252&retmode=xml` (SHA-256: `9708931c75c19a9e4c64463668dd58a19b3923dafbd6f3d1b2713f82e08717f0`)

The paper is a cross-sectional study of 195 randomized drug trials published in 2013 (190 papers). It reports financial ties of 397 principal investigators (first and senior authors) to the manufacturer of the trial drug, and their association with positive primary outcomes. The audited source is the JATS XML text and the five printed tables. The appendix listing the included studies was not retrieved, and the supplementary file was not retrieved. The flowchart in Figure 1 was not used for any check.

## Audited Claims & Verbatim Quotes

The audited numbers are the printed cells of Tables 1 to 5 and the figures in the abstract and results text. Both mismatches sealed in this bundle sit in one row of Table 3. The Table 2 rows were examined and are reported as inconclusive.

1. Table 3, self-reported financial ties block. The row for no self-reported tie reads "No 48 (62) 30 (38) 78" (table `tbl3`). The abstract reads "76% (103/136) among positive studies and 49% (29/59) among negative studies". The positive cells of the block sum to 92 + 48 = 140 and the negative cells to 25 + 30 = 55. The same 136 and 59 appear in the total-ties and industry-funding blocks of Table 3 and in Table 4.
2. Table 2, type of financial ties. For each tie type, the total column exceeds the sum of the self-reported and search-identified columns (gaps of 6 to 31 investigators). The Any financial ties row does reconcile (197 + 34 = 231), and the text states "Overall, 231 (58%) principal investigators had financial ties." The Any row is sealed as a passing check. The eight type rows are not sealed, for the reason given under Falsification Checks.

## Deterministic Forensic Verification

Every number below was computed from the printed cells in a script run on the cached JATS XML. Values are marked as printed (as printed in the paper) or derived (computed here from printed values). No value was read off a figure image.

Tally of rows run, passed, and sealed:

- Percentage cells, Tables 1 to 4: 114 run, 114 reproduce at the printed integer precision (Table 1: 76; Table 2: 10; Table 3: 12 distinct cells, the industry block being printed twice; Table 4: 16).
- Chi-square p values, Table 1 blocks: 11 run, 11 reproduce with the uncorrected Pearson test at the printed decimals. The two-sided 0.05 chi-square test named in the methods is the test that reproduces. Yates-corrected values differ for the registration block (printed 0.001, Pearson 0.0011, Yates 0.0032) and the analysis-type block (printed 0.004, Pearson 0.0043, Yates 0.0090), so only the uncorrected form matches.
- Flows (count partitions): 3 sealed. Table 3, self-reported block: 2 run, 2 failed (140 against 136, and 55 against 59). Table 2, Any financial ties row: 1 run, 1 passed (197 + 34 = 231).
- Table 2 type rows, self-reported plus search columns against the total: consultancy 125 against 156, speakers' fees 53 against 81, type not specified 50 against 81, honorariums 21 against 52, employee 45 against 52, travel 34 against 52, stock 28 against 41, patent 14 against 20 (sums derived). Inconclusive, because the paper does not state that these columns partition each type total.
- Hand recomputation of unadjusted odds ratios from the printed cells: 7 run, 6 reproduce. No kernel mode recomputes an odds ratio from counts, so these are reported by hand. The Table 3 self-reported ratio does not reproduce, as a consequence of the two sealed counts: the printed cells give 2.30 (95% Wald interval 1.22 to 4.34, derived), while the printed 2.84 (1.5 to 5.3) is reproduced only with 44 and 34 in the No row (2.84, 1.52 to 5.33, derived). The Table 3 total-ties ratio gives 3.23 (1.70 to 6.15, derived), the Table 3 industry ratio 1.65 (0.87 to 3.14, derived), and the four Table 4 unadjusted ratios 3.03 (1.30 to 7.09), 2.72 (0.67 to 11.03), 4.94 (1.87 to 13.11), and 2.10 (0.64 to 6.90), all derived, all within rounding of the printed values.
- Log-midpoint consistency of printed odds ratios with their intervals: 60 run (Table 3: 8, Table 4: 8, Table 5: 44), 60 consistent once each printed value and interval is taken at its printed precision. Adjusted odds ratios were tested in this way only, because the adjusted models are not printed.
- Text p values reconstructed from printed estimates and intervals (Wald, log scale): adjusted self-reported 2.94 (1.4 to 6.1) gives p = 0.0041 (printed 0.004); adjusted total-ties 3.57 (1.65 to 7.7) gives 0.0012 (printed 0.001); Table 5 adjusted total-ties 3.37 (1.4 to 7.9) gives 0.0059 (printed 0.006); Table 4 non-industry adjusted 2.53 (0.42 to 15) gives 0.309 (printed 0.31). The stratified industry-funded value 3.36 (1.2 to 9.8) gives 0.024 from the printed rounded bounds alone. Allowing the printed odds ratio to sit at the log-midpoint of its rounded interval gives a range of about 0.026 to 0.027, and the printed P = 0.027 lies inside it. This one is at the edge of the rounding range and is not a finding.

Sums and cross-table reconciliations that hold: Table 1 blocks each sum to 195 studies (or 397 investigators for the continent and country blocks), with present and absent counts of 132 and 63 (231 and 166 for investigators), matching Table 3 and Table 2. Table 2 self-reported plus no-tie counts give 197 + 186 + 14 = 397. The positive and negative counts of the total-ties block (103 + 33 = 136; 29 + 30 = 59), the industry block (98 + 38 = 136; 36 + 23 = 59), and Table 4 (81 + 17 + 11 + 27 = 136; 22 + 14 + 3 + 20 = 59) agree with each other and with the abstract. The self-reported block is the only one that does not (140 and 55).

Text-against-table checks that reproduce: 103/136 = 76% and 29/59 = 49%; 112/228 = 49% (non-US principal investigators, derived from Table 1 and the 231 total); 119/169 = 70% (US); 117 (60%) and 132 (68%) of 195 studies; 17 of 34 additional ties (50%); 74/195 first authors based in the US (38%); 191, 92 and 61 excluded papers out of 456 (42%, 20%, 13%); the flow arithmetic 250 + 396 = 646, 87 + 148 = 235, 235 - 45 = 190, and 646 - 190 = 456.

Leads from the precheck tool: four were returned. Two (Table 3, columns 2 and 3) concern rows whose percentages reproduce on their own block totals, as shown above. Two text leads assumed a denominator of 396: 132 of 195 studies (67.7%, printed 68%) and 17 of 34 principal investigators (50%). Both reproduce with the correct denominator and are not findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the self-reported block, the single change that reconciles all of the printed values is a No-row count of 44 positive and 34 negative studies in place of 48 and 30. Under that change the row sums to 78, the block totals to 136 and 59, the printed percentages become 56 (44) rather than 62 (38) (derived, 44/78 = 56.4%, 34/78 = 43.6%), and the unadjusted odds ratio reproduces as 2.84. The Table 4 absent-exposure cells (17 + 27 = 44 positive; 14 + 20 = 34 negative) independently give the same two values. Because the printed odds ratio and its interval are consistent with 44 and 34, the change is a single-row digit difference of 4 in each count. It does not alter any printed odds ratio, and the adjusted estimates, which the paper does not allow to be recomputed, are not affected by this count.

The two sealed checks describe one row and probably one error: the positive count is 4 too high and the negative count 4 too low, and the row total of 78 is unaffected. They are sealed separately because the paper prints two separate totals, 136 and 59.

## Falsification Checks & Alternative Explanations

The two Table 3 mismatches were tested against these alternatives. (a) The self-reported block covers a different set of studies: its rows sum to 195 (117 + 78), the same population as every other block, so this alternative is not supported. (b) The abstract and the other blocks are wrong and the self-reported block is right: the printed odds ratio 2.84 (1.5 to 5.3) and the Table 4 absent cells agree with the abstract, so the printed 48 is the value that disagrees. (c) The percentages of that row were computed from the printed counts 48 and 78, so the percentages cannot identify the error. No exclusion, missing-data footnote, or adjustment in the paper explains a difference of four studies.

The eight Table 2 type rows were examined and left inconclusive. The methods define total ties as the "sum of the self reported financial ties and the financial ties identified via the additional search", which on one reading makes each type total the sum of its two columns. A second reading also fits the printed table. The search column's Any row, 34, is the number of investigators whose ties were found only by the search. If the type rows of that column describe the same 34 people, then a new type of tie found for an investigator who had already self-reported a different tie would enter the type total and neither column. Footnote 2 states that investigators may have more than one type of tie. Under this reading every total may exceed its two columns and none may fall below, and all eight rows follow that pattern. The paper does not say which reading applies, so the gaps are not a deterministic failure.

## Limitations & Scope of Verdict

This verdict covers the printed counts, percentages, odds ratios, and text p values of the JATS XML source, and the fact that these numbers do not reproduce with each other in the one Table 3 row named. It does not cover the adjusted models: the adjusted odds ratios in Tables 3 to 5 were tested only for log-midpoint consistency with their printed intervals, because the covariates, coding, and model form are not printed in full. The two Table 3 flows are count partitions; they do not depend on any model. The Table 2 type totals are outside the verdict.

One shortfall was reviewed and is not sealed. The Table 5 RCT-type rows (46 and 147) sum to 193 of 195. Table 1 prints an Unknown row of two studies that Table 5 does not show, so the shortfall is explained by a printed category and is not a finding. Table 5 also reports the industry-funding unadjusted ratio, which is identical in both columns; it is counted once.

The appendix listing included studies and the supplementary file were not retrieved, so any count that depends on them is not checked. The 14 investigators without a disclosure opportunity are treated as printed. Text statements that compare first and senior authors (55.7% versus 60.7%, P = 0.31) and the interaction P = 0.15 cannot be recomputed from printed values, and they are not sealed.

Headline impact: the two Table 3 mismatches concern descriptive counts. None of the printed headline odds ratios for the association between financial ties and positive outcomes changes when the sealed discrepancies are corrected, so each check is marked as not affecting the headline. The sealed mismatches are count-level inconsistencies inside the paper and do not establish the cause of any difference in the trial results.
