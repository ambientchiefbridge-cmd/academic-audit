## Target Work & Canonical Source Anchors

The audited article is "Negative effects of adverse childhood experiences and absence of positive childhood experiences on healthcare employees: survey findings built on 10 years of trauma-informed development" (Frontiers in Public Health, 2024; DOI 10.3389/fpubh.2024.1494587; PMCID PMC11743665). The canonical source is the PMC full-text JATS XML (source id pmc_pmc11743665), cached as retrieved for this bundle; its hash is recorded in source_snapshot.json. The survey reports 349 respondents, 156 at Campus A and 193 at Campus B. This bundle audits the descriptive contingency tables (Tables 1 to 4 and Table 7) and the text percentages that cite them. The regression tables (Tables 5, 6 and 8) and the supplementary material were not recomputed here; the supplement was not retrieved.

Every check uses the table's own printed counts and printed percentages. Percentages were tested against three denominators in this order: the printed column or header n, the sum of the printed counts in the same block and column (for two-category blocks, the two printed counts), and the Campus B alternative of 188 described below. Three-category row sums were classified but not bound, because the bindings accept only two operands.

![Mechanism: printed counts, denominators and the contingency checks](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The bundle checks the following printed statements against the tables. Each quotation is the flattened table text returned by the verified source locator for the corresponding check.

- Table 1, Overall column, primary role "Clinical, non-nursing, non-physician": "46 (23.8) 38 (24.4) 46 (23.8)". The Campus A and Campus B counts are 38 and 46, so the Overall count should equal 84 if the columns partition the sample.
- Table 1, Overall column, primary role "Non-clinical staff": "21 (10.9) 16 (10.3) 21 (10.9)". The same reasoning gives 37.
- Table 1, Campus B, training row "No": "308 (88.3) 136 (87.2) 167 (89.1)".
- Table 1, Campus B, time on campus rows: "157 (83.4)" and "29 (15.5)", with Overall "295 (84.5)" and "51 (14.6)".
- Table 1, Campus B, parent and caregiver blocks: "108 (57.5)" and "80 (42.5)" appear identically in both blocks.
- Table 2, Campus A, ACE block: "57 (36.8)", "55 (35.5)" and "42 (27.7)", with Overall "85 (24.9)".
- Table 2, Campus B, authority item: "154 (81.0)" and "36 (19.0)".
- Table 4, Total score row: "160 (46.9) 102 (29.9) 79 (23.2)" under the headings 0-2, 3-5 and 6-7 PCEs, while the caregiver rows print "39 (19.9) 58 (29.6) 99 (50.5)" and "40 (27.6) 44 (30.3) 61 (42.1)".
- Results text: "About one-third (32.3%) of participants", with Table 2 printing "112 (32.2)".
- Table 7, header: "Total 184 (100.0) 109 (100.0) 75 (100.0)".
- Text, Results on nurses: Campus A usual or always support 69.3 percent, Campus B 52.3 percent. Table 7 reproduces these values on Campus A n = 75 and Campus B n = 109.

## Deterministic Forensic Verification

The verification used the contingency kernel with printed cells, printed denominators and printed percentages. Counts by table:

- Table 1: 75 printed percentage cells. 55 reproduce and are in one pass check. 10 cells fail and are each sealed as a separate check. 10 Campus B cells reproduce only on 188 and are not sealed (see the falsification section).
- Table 2: 63 printed percentage cells. 46 reproduce and are in one pass check. 12 Overall and Campus B cells reproduce only on three-count block sums and are not bound. 3 cells fail and are each sealed as a separate check. The Campus A "0 ACEs" (36.8) and "1 to 3 ACEs" (35.5) cells both reproduce on 155 and are explained by the count error in the "4 to 10 ACEs" cell of the same block.
- Tables 3 and 4: 22 Total-column cells per table. 19 reproduce on 349 and are in one pass check per table. 3 fail on 349 and are each sealed. Two row-total checks per table are sealed, where the printed total is smaller than the sum of its printed category cells.
- Tables 3 and 4 category cells: 66 per table. 61 reproduce on their three-cell row sums and 5 do not. None of the 66 can be bound, so none is sealed; all are listed in the reasons below.
- Table 7: 40 printed count cells across 20 rows. Each block is tested with its two printed column totals; 9 block checks are sealed.
- Campus sums: 5 checks test Overall against Campus A plus Campus B, covering 15 rows in Table 1 and 1 row in Table 2.
- Table 4 header: 1 check tests the Total score row against the caregiver block.
- Results text: 1 check tests the 32.3 percent workplace violence figure against Table 2.

In total 354 printed cells were run (75 + 63 + 22 + 22 + 66 + 66 + 40). Of these, 198 are bound in a sealed percentage or column check: 65 in Table 1, 49 in Table 2, 44 in Tables 3 and 4 Total columns, and all 40 in Table 7. The other 156 are not bound there: 10 Table 1 Campus B cells, 12 Table 2 cells whose denominators are three-count sums, the 2 explained Table 2 Campus A cells, and 132 Tables 3 and 4 category cells whose denominators are three-cell row sums. The bundle contains 43 contingency checks: 4 pass checks and 39 failing checks. Each failing check has its own quotation and bindings, and each fails the kernel with a margin or percentage mismatch.

Campus sums that fail in Table 1 (printed Overall, then the derived campus sum): training "No" 308 and 303; "50% or more" 295 and 291; "Less than 50%" 51 and 50; clinical 46 and 84; non-clinical 21 and 37; under 2 years in role 46 and 45; more than 10 years in role 182 and 178; 5 to 10 years in healthcare 55 and 53; 16 or more years 207 and 204; leadership "No" 242 and 238, "Yes" 101 and 100; parent "No" 191 and 189, "Yes" 155 and 152; caregiver "No" 201 and 199, "Yes" 148 and 145. In Table 2, "4 to 10 ACEs" prints 85 against 84.

Table 4 prints 160, 102 and 79 as the totals for 0-2, 3-5 and 6-7 PCEs. The caregiver block sums to 79, 102 and 160, and Table 2 gives 79 for 0-2 PCEs and 160 for 6-7 PCEs. The first and last totals are reversed.

The text's 32.3 percent for workplace violence recomputes to 32.18 percent (112 of 348), and Table 2 prints 32.2. The printed 32.3 is the Campus A value in that row.

Sealed failing percentage rows in Table 1: Campus B training "No" (89.1); Campus B "50% or more" (83.4) and "Less than 50%" (15.5); Overall "Clinical" (23.8) and "Non-clinical" (10.9); Overall ">10 years" (52.2); Campus B parent "No" and "Yes" (57.5 and 42.5); Campus B caregiver "No" and "Yes" (57.5 and 42.5).

Sealed failing percentage rows in Table 2: Campus A "4 to 10 ACEs" (27.7); Campus B authority "No" (81.0) and "Yes" (19.0).

Sealed failing rows in Tables 3 and 4: Total-column "Clinical" (23.8) and "Non-clinical" (10.9), and ">10 years" (52.2) in each table; row-total checks for "Clinical" and "Non-clinical" in each table.

Table 7 is sealed as nine block checks. Each block's printed column totals (109 for Campus A, 75 for Campus B) disagree with the block sums (Campus A 74 to 75, Campus B 106 to 109 depending on block).

Not sealed, with the reason for each. Ten Campus B cells in Table 1 (years in current role: "<2", "2 to 5", "6 to 10", ">10"; years in healthcare: "<5", "5 to 10", "11 to 15", "16+"; leadership "No" 72.9 and "Yes" 23.9) reproduce exactly on 188, which no printed table states; they are unsealed because their denominator is not stated. Three-category row sums in Tables 2 to 4 cannot be bound with two operands, so the Overall and Campus B cells in Table 2 that reproduce on those sums are listed, not sealed. In Table 3, the parent "Yes" category cell 57 (37.8) gives 37.7 on its row sum of 151, and the non-clinical category cell 5 (14.0) gives 13.9 on its row sum of 36. In Table 4, the clinical category cells 19 (22.9), 24 (30.1) and 39 (47.0) do not reproduce on their row sum of 82, and the leadership "Yes" cell 54 (54.6) gives 54.5 on 99; the "16+ years" cell 48 (23.7) gives 23.6 on 203. These five category cells per table are unsealed because the denominators are sums of three printed counts.

## Counterfactual Mechanism & Sensitivity Analysis

The printed Overall values in Table 1 match Campus A plus Campus B only if the clinical and non-clinical rows are 84 and 37 (derived sums). Printed 46 and 21 equal the Campus B counts, and their percentages (23.8 and 10.9) equal the Campus B percentages, so the Overall cells appear to repeat Campus B. Tables 3 and 4 repeat the same 46 and 21 totals.

For Campus B training "No", the printed 167 gives 86.5 percent on 193. The Campus B training counts 6, 15 and 167 sum to 188, not 193. With 172 in place of 167 the three counts sum to 193, the percentages 3.1, 7.8 and 89.1 reproduce on 193, and the Overall 308 equals 136 plus 172. A count change of 167 to 172 is the single cell that reconciles the column.

For Campus B time on campus, the printed 157 and 29 give percentages of 83.4 and 15.5 only with 161 and 30 (derived on 193). Overall 295 equals 134 plus 161, and Overall 51 equals 21 plus 30.

For Campus A ACE 4 to 10, the printed 42 gives 27.7 percent on no integer denominator from 150 to 160. With 43 on 155, the percentage reproduces and the Campus A block sums to 155 (57 + 55 + 43, derived), and Overall 85 equals 43 plus 42. The other two cells in the block (36.8 and 35.5) also reproduce on 155, so one count error accounts for the whole block.

In Table 1, the Campus B column is five respondents short in the training row and in every two-row block from leadership downward. The year blocks are short by the same total. A Campus B base of 188 instead of the printed 193 is consistent with that pattern, but the paper does not state it.

For Table 3 and Table 4 clinical rows, the printed 24 (Table 3) and 24 (Table 4) cannot be the cell values implied by the printed percentages. A row denominator of 84 gives 34 (40.5 percent) in Table 3, and a denominator of 83 gives 25 (30.1 percent) in Table 4. Each implied value differs from the printed value by one digit.

For Table 7, the sealed column-total checks show the Campus A and Campus B totals reversed relative to block counts. Each two-category block sums to 75 for Campus A and 109 for Campus B (for example, burnout: 39 plus 36 and 55 plus 54, derived). The text's 69.3 percent (52 of 75) and 52.3 percent (57 of 109) reproduce on those sums.

Sensitivity to the Campus B denominator. The ten unsealed Campus B cells in Table 1 reproduce exactly on 188, the sum of the Campus B counts in the parent block. Under the printed n of 193 they do not reproduce, and their own block sums (186 or 187) do not reproduce them either. Because the paper prints 193 and does not state 188, these cells are listed rather than sealed.

## Falsification Checks & Alternative Explanations

Alternative explanations considered for each sealed row. (1) Unanswered items. Blocks in these tables sum to less than their printed totals (for example Table 1 Campus B years in role sums to 187 against 193). Unanswered items can lower a block sum, but they cannot make a block's cells exceed the printed total, so the row-total checks for "Clinical" and "Non-clinical" in Tables 3 and 4 are not explained by missing answers. Missing answers also cannot explain the campus sums: a respondent who answered an item is counted in Overall and belongs to one of the two campuses, whose header counts (156 and 193) sum to 349. (2) Denominator choice. Each sealed percentage was retested on the printed n, the two-count block sum, and the 188 alternative. The sealed Campus B cells fail on 193 and on their own block sums; the parent and caregiver cells also fail on 188, by 0.053 percentage points. (3) Rounding. The Overall 52.2 percent cell for more than 10 years is 52.149 percent when computed as 182 of 349. The difference, 0.051 percentage points, is just outside the half-unit tolerance, and it is sealed as a minor rounding discrepancy rather than as a headline quantity.

Missing-data footnote. The only table footnote that states a method is "Row percentages are rounded and may not total 100." No footnote states that Campus B totals differ from 193, that unanswered items are removed from the denominators, or that the Overall column is restricted to any subset. The footnote therefore does not explain the sealed discrepancies.

One further observation. The Campus B parent and caregiver blocks print identical counts and percentages (108 and 57.5, 80 and 42.5). Two different questions can produce equal counts, so this repetition is listed for the reader and is not a sealed check. The campus-sum gaps in both blocks are sealed.

## Limitations & Scope of Verdict

The verdict covers only the descriptive contingency tables (Tables 1 to 4 and 7) and the cited text percentages that match them. The regression tables (Tables 5, 6 and 8) were not recomputed, because they print odds ratios and confidence intervals without standard errors, and no regression_consistency check was sealed. The abstract's ACE and PCE percentages (24.9, 29.9 and 23.2) match the Table 2 Overall column; its regression estimates were not recomputed. The supplementary material was not retrieved. The verdict does not state whether any headline claim changes; the headline impact is recorded as unclear. Several sealed discrepancies are one-digit or rounding-scale differences, and they are recorded at their own tier. No claim is made about the intent of any author; each discrepancy is a difference between printed values and deterministic recomputation from those values.
