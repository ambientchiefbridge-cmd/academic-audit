# Audit Report: Assessing Women's Negative Sanitation Experiences and Concerns: The Development of a Novel Sanitation Insecurity Measure.

- Work ID: `psyc-pmc5551193`
- Track: `psych-behavior`
- DOI: `10.3390/ijerph14070755`
- PMCID: `PMC5551193`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

- `pmc_pmc5551193` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5551193&retmode=xml` (SHA-256: `c151c684d38d987bae4289759494833fb6b7de7c9ae67335bfa6853910fa1b77`)

The target is a 2017 mixed-methods scale development study of a sanitation insecurity measure for women in rural Puri district, Odisha, India. The analysed sample is 1,408 women: 1,437 surveyed, less 1, 8 and 20 excluded (the flow was re-added and agrees). The sample was split into random halves, N1 = 703 for exploratory factor analysis and N2 = 705 for confirmatory factor analysis. The printed numbers are in Table 1 (demographics, counts and percentages by life stage), Table 2 (factor loadings, no counts), Table 3 (factor means and standard deviations by life stage) and Table A1 (the instrument). Figure 1 is a design schematic with no printed values, and no value was read from a figure image. Supplementary Tables S1 to S4 were not retrieved, so item-level frequencies and model fit statistics from them are untested.

Printed values are the counts, percentages, means, standard deviations, stated sample sizes and footnote totals. Derived values are the denominators that the footnotes imply (1,331 for the water source, 1,406 for latrine ownership, 1,407 and 394 for the assistance card, 1,406 for caste) and the weighted means and pooled standard deviations computed from printed subgroup values.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 count and percentage pairs, the Table 1 mean age with its standard deviation, the Table 3 overall and stage-level factor means, and the stage sizes in Section 3.1 ("The final sample size was 1408, including 341 (24%) unmarried women (stage 1), 320 (23%) women married three years or less, 395 (28%) women married over three years and 352 (25%) women over age 49"). Representative quoted table rows are "Some Secondary 588 42% 235 69% 232 73% 114 29% 8 2%", "In Compound 273 20% 68 21% 71 24% 70 19% 64 19%" and "Under Construction 177 13% 44 13% 37 12% 49 13% 47 13%". The Table 3 overall row is quoted as "1.78 (0.76) 2.5 (1.09) 2.12 (0.91) 1.43 (0.43) 1.15 (0.43) 1.11 (0.28) 1.47 (0.75)". The Table 1 footnote states "Data are number and percent or mean and (standard deviation)." The footnotes name the missing-data totals: "1 missing ( stage 3 )" for the assistance card, "2 participants with missing data" for latrine ownership and "77 participants with missing data" for the water source. Section 3.7 repeats the overall Factor 4 mean as "2.50 (Factor 4: Night concerns)".

## Deterministic Forensic Verification

Nineteen kernel checks were sealed: ten reproduced and nine recorded a discrepancy. Fifteen are contingency checks of the Table 1 counts and percentages (chk-1 to chk-8, chk-11 to chk-14 and chk-17 to chk-19), and four are weighted-mean checks (chk-9, chk-10, chk-15 and chk-16). Every number in these checks is a printed token bound to the quoted source text.

Passing checks (REPRODUCED_CLEAN):
- chk-1, village status (control and intervention) with all-participant and stage columns: the column totals 1,408, 341, 320, 395 and 352 reproduce, and all ten percentages match.
- chk-2, religion by stage: row totals 1,389 and 19 reproduce, and all eight percentages match.
- chk-3, religion, all-participant column: 1,389 and 19 against 1,408 give 99% and 1%.
- chk-4, education, all-participant column: 335, 410, 588 and 75 against 1,408 reproduce all four percentages.
- chk-5, assistance card "Yes" row, four cells (all-participant, stages 1, 2 and 4): all match. The all-participant cell uses the printed 1,408; the footnote-derived 1,407 gives the same printed value. The stage 3 cell is not sealed (see below).
- chk-6, latrine ownership "Yes" and "No" rows, four columns with printed denominators: all eight percentages match.
- chk-7, latrine ownership "Yes" and "No", stage 3 cells (103 and 241 against 395): 26.08% and 61.01%, both matching.
- chk-8, caste percentages against 1,408: all six match their printed counts. The Forward/General count itself fails in chk-17.
- chk-9, mean age by stage (21, 24, 35 and 63.6 years) against the printed overall 36 and SD 18: the implied weighted mean is 36.26 and the implied pooled SD is 17.9, both within the printed precision.
- chk-10, Table 3 Factor 5: the stage means weighted by 341, 320, 395 and 352 give 1.1553 against the printed 1.15. The gap of 0.0053 is within two half-units (0.01).

Failing checks (discrepancies, all sealed):
- chk-11, Table 1 education, stage columns with row and column totals. The stage 3 column sums to 396 (80 + 190 + 114 + 12) against the printed 395. The "Some Secondary" row sums to 589 (235 + 232 + 114 + 8) against the printed 588. Both margins close if the stage 3 "Some Secondary" count is 113 rather than 114. The printed percentages in this table reproduce.
- chk-12, water source "In Dwelling", stage 2 cell: 43 of 320 is 13.44%, printed as 15%. Using the footnote-derived denominator of 297 gives 14.48%, which also does not print as 15%.
- chk-13, water source "In Compound", all-participant cell: 273 of 1,408 is 19.39%, printed as 20%. Using the footnote-derived 1,331 gives 20.51%, which prints as 21%. Neither denominator reproduces the printed 20%.
- chk-14, latrine ownership "Under Construction", stage 3 cell: 49 of 395 is 12.41%, printed as 13%. Using 393 gives 12.47%, which also prints as 12%. The other four cells in this row reproduce.
- chk-15, Table 3 Factor 4 overall mean: the stage means 2.56, 2.49, 2.07 and 1.67 weighted by 341, 320, 395 and 352 give 2.184, against the printed 2.50. The gap is 0.316. The latrine rows of the same table give 1.8 for women with a functional latrine and 2.4 for women without one. An overall mean cannot be higher than both groups that make it up, so 2.50 fails on a second split as well.
- chk-16, Table 3 Factor 6 overall mean: the stage means 1.20, 1.31, 1.30 and 2.01 give 1.4556, against the printed 1.47. The gap of 0.0144 exceeds the 0.01 allowance, and raising every stage mean by half a unit gives at most 1.4606. The latrine rows (1.38 and 1.51) weighted by 414 and 994 give 1.472, which fits the printed 1.47. The stage rows and the latrine rows therefore disagree with each other, and the overall value may be the correct one.
- chk-17, Table 1 Forward/General caste: the stage counts 150, 151, 171 and 155 add to 627, against 672 printed for all women. With 627 the six caste rows add to 1,406, which is 1,408 less the 2 women with missing caste. 627 of 1,408 is 44.5%, and the printed 48% is higher than the share in every stage. Section 3.1 repeats the 48%.
- chk-18, Table 1 caste cells: 124 of 341 is 36.36%, printed 37%, and 59 of 320 is 18.44%, printed 19%. Removing the one missing woman from each stage gives 36.47% and 18.495%, which still fail.
- chk-19, Table 1 has children: 0 of 341 unmarried women is printed as 1%. The stage counts add to the printed 906, and the other four percentages reproduce.

Cells and rows that were not sealed, with reasons. The water-source cells other than those in chk-12 and chk-13 (13 cells) and the assistance-card stage 3 cell (286 of 394) depend on footnote-derived denominators that are not printed, so the gate cannot bind them. Those cells are reported as inconclusive. For the water source the Outside Compound all-participant cell gives 66% at 1,408 and 69.6% at 1,331, which prints as 70%, so its result depends on the denominator. For the assistance-card stage 3 cell, 286 of 395 gives 72.4% (printed 73%) and 286 of 394 gives 72.6%, which prints as 73%. Overall means for Factors 1, 2, 3 and 7 were not run as conservation checks, because footnotes 1 to 4 disclose missing values and the kernel check is switched off in that case. Computed with the stage sizes, they are 1.779, 2.116, 1.431 and 1.112, against printed 1.78, 2.12, 1.43 and 1.11.

Rows near a threshold: Table 1 "Some Secondary" stage 2, 232 of 320, is 72.50%, printed 73%, which holds only under half-up rounding. The education cell 80 of 395 (20.25%, printed 20%) and the latrine stage 2 cell 37 of 320 (11.56%, printed 12%) reproduce but sit near a rounding boundary.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path each check follows: a printed count and its printed denominator are recomputed, the result is compared with the printed value at the printed precision, and for means the subgroup sizes and means are weighted and compared with the printed total. A percentage tolerance is half a printed unit. Two-decimal means have a tolerance of two half-units (0.01), and zero-decimal means have a tolerance of one unit.

The values that would reproduce each printed figure follow from the same arithmetic. For water "In Compound" at 1,408, the printed 20% requires a count between 275 and 288; the printed 273 is two counts short. At 1,331 it requires 260 to 272, and 273 is one count above. For water "In Dwelling" stage 2 at 320, the printed 15% requires 47 to 49; at 297 it requires 44 to 46. For latrine "Under Construction" stage 3, the printed 13% requires 50 to 53 at both 395 and 393. For the education margins, a stage 3 "Some Secondary" count of 113 closes both the column total (395) and the row total (588). For Factor 6, the printed value 1.46 reproduces the weighted 1.4556. For Factor 4, the weighted value is 2.184, which is 0.316 below the printed 2.50.

## Falsification Checks & Alternative Explanations

Each sealed discrepancy was rerun under the benign denominators the paper does not rule out. For water "In Dwelling" stage 2, both 320 and 297 fail. For water "In Compound", both 1,408 and 1,331 fail. For latrine "Under Construction" stage 3, both 395 and 393 fail. No footnote gives a missing count for education, so no alternative denominator explains the education margins. Latrine stage 3 would need a denominator of 392 to print 13%, but the footnote states two missing latrine values, which gives 393.

The caste rows were tested as a partition. The stage columns add to 340, 319, 395 and 352, which are the stage sizes less the two missing women named in the footnote, so each woman has one caste entry. The All column adds to 1,451 only because Forward/General is printed as 672. For the two caste percentages in chk-18, leaving out the women who did not know their caste would give 37% and 19%, but it would also change the Forward/General cells to 45% and 48%, against 44% and 47% printed.

The stated item counts were checked. Section 3.6 gives 50 items for the final CFA model and lists 11, 13, 6, 4, 4, 6 and 9 items for Factors 1 to 7. These sum to 53. The claim-consistency flow kernel accepts only people, pairs, observations, person-time, clusters and events as units, so items cannot be bound and the statement is reported here without a sealed check. Separately, Section 3.3 gives four items for Factor 6 in the exploratory solution and Section 3.6 gives six for the final model. Table 2 shows three Factor 6 items with loadings in the final model, and with three the seven counts add to 50. The six in Section 3.6 is therefore probably a misprint. No kernel check covers a count of items.

The Discussion says that Factor 3 scores differed "by life stage but not by ownership of a functional latrine". Table 3 marks that difference (1.08 against 1.14) as p < 0.001, and Section 3.7 counts six factors that differ by latrine ownership. The statements conflict, and they are reported here without a sealed check.

The significance markers in Table 3 were not recomputed, because the paper prints no test statistics or degrees of freedom for them. The other 22 caste percentages by stage were recomputed by hand and reproduce.

## Limitations & Scope of Verdict

The verdict covers the printed counts, percentages, means and footnote totals in Tables 1 and 3, and the stage sizes in Section 3.1, as recorded in the cached JATS XML. It is limited to the nine sealed discrepancies, and it does not assess the validity of the measure. None of the failing values enters the factor analysis, so the seven-factor scale is not affected. Table 3 does not print the number of women in each stage, so chk-15 and chk-16 use the Table 1 stage sizes. Section 3.7 describes these scores as covering all women, and the footnotes list only single missing values for other factors. Factor 6 is sensitive to small changes in those sizes; Factor 4 is not. Not tested: the factor loadings and fit indices in Table 2 and Sections 3.3 and 3.4; the supplementary Tables S1 to S4, which were not retrieved; item-level frequencies quoted in Section 3.2, for which the main text gives no counts; the significance markers in Table 3; and the Factor 6 item-count statement, which no kernel check covers. Thirteen water-source cells and one assistance-card cell remain inconclusive because their denominators are footnote-derived and cannot be bound. None of these inconclusive results is a pass.
