# Audit Report: Association Between Maternal Protein Intake and the Risk of Adverse Pregnancy Outcomes.

- Work ID: `nutr-pmc13468393`
- Track: `nutrition-epi`
- DOI: `10.3390/nu18152543`
- PMCID: `PMC13468393`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc13468393` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13468393&retmode=xml` (SHA-256: `9dd882d6159360e712a5c5b8bb06c65264eeaf84bd26e70651314756849e7450`)

The paper is a secondary analysis of 7,067 nulliparous participants in the Nulliparous Pregnancy Outcomes Study: Monitoring Mothers-to-Be (nuMoM2b) who completed a first-trimester food frequency questionnaire. Protein intake in grams per kilogram per day is divided into quartiles. The outcomes are hypertensive disorders of pregnancy (HDP, n = 1642), gestational diabetes (GDM, n = 302), large for gestational age (LGA, n = 543) and small for gestational age (SGA, n = 749). The paper has three tables: Table 1 (maternal characteristics by quartile, with p-values), Table 2 (unadjusted and adjusted logistic regression) and Table 3 (nonlinearity tests with a four-knot restricted cubic spline). Supplementary Tables S1 and S2, Figure S1 and the participant flow figure (Figure 1) were not retrieved. All checks use the cached JATS text and tables.

## Audited Claims & Verbatim Quotes

The audited claims are the printed table values, their p-values, the sample size and the association statements in the Abstract and Results. Passages used as sources for the checks:

- Table 1, race block, total column: "More than one race 112 (6.3) 110 (6.2) 92 (5.2) 102 (5.7) 416 (5.8)"
- Sample size: "Participants (n = 7067)"
- Table 3, SGA row: "Small for gestational age (SGA) < 10th percentile 70.51 0.62 0.733"
- Results text: "However, for HDP (Table 3, χ2(2) = 10.87, p = 0.004) and GDM (Table 3, χ2(2) = 7.95, p = 0.019)"
- Methods, tests: "Chi square tests were used to compare demographic characteristics, maternal outcomes between quartiles of protein intake."
- Methods, missing data: "Missing data were handled using complete-case analysis and no imputation was performed given the low proportion of missing data across all models"

Text against table: the SGA adjusted OR of 0.78 (95% CI 0.61–0.99) in the Abstract and Results matches Table 2. The Abstract's insurance p = 0.04 is the Table 1 value 0.036 rounded to two decimals. The Results' unadjusted HDP p-values (0.02 and 0.03) match Table 2. The Table 3 statistics quoted in the Results match Table 3. The Discussion describes the SGA association for "0.8–≤1.0 g" of protein per kilogram, while the Methods define quartile 3 as 0.8–<1.1 g/kg. This is a difference in wording, and it is not a numeric check.

## Deterministic Forensic Verification

Quartile sizes. Table 1 prints no quartile totals. The race column sums to 1,767, 1,767, 1,767 and 1,766, and it includes an explicit "Unknown/Not reported" row, so it is treated as exhaustive. Those derived sizes are used only as upper bounds on denominators. They are not bound as printed values, because no printed number carries them.

Counts from the script, taken after the final change:

- Table 1 percentage cells: 140 tested (28 rows and the total column, including the one-row blocks). 120 reproduce on at least one denominator the printed counts allow. 20 do not: 4 total-column cells (sealed as chk-1 to chk-4) and 16 quartile-column cells (unsealed, below).
- Table 1 p-values: 6 blocks with at least two rows were recomputed by Pearson chi-square from the printed counts. Five reproduce (chk-5 to chk-9). Insurance does not reproduce from its three printed rows, and it is unsealed for the reason given below. Employment, chronic hypertension and ethnicity print one row each, so their complementary counts are not printed and they were not tested. The ethnicity p of 0.008 reproduces only if the non-Hispanic count is derived as 7,067 less the Hispanic count, and that count is not printed.
- Table 2 outcome percentages: 16 cells. Fourteen reproduce on a quartile size of at most the derived size. GDM Q1 and Q2 do not, and GDM Q3 does so only on a size that conflicts with its odds ratio (all three unsealed, below).
- Table 2 unadjusted ORs: 12 rows. Six reproduce from the derived quartile sizes within printed rounding: HDP Q2 and Q3, all three GDM rows, and LGA Q3. HDP Q1 reproduces except the upper limit: Woolf's method gives 1.4154 against the printed 1.41, and the paper does not state its method, so it is not sealed. Five rows do not reproduce at printed rounding (LGA Q1 and Q2; SGA Q1, Q2 and Q3). Smaller denominators that the printed percentages also allow reproduce all three LGA rows together (for example with 1,705 to 1,714 in quartile 4) and all three SGA rows together (with 1,716 to 1,719 in quartile 4). This fits a few missing birthweights, with slightly different numbers for the two outcomes, although the paper does not print those numbers. They are not evidence of an error.
- Table 2 adjusted ORs: 12 p-values were compared with their printed CIs on the log scale. Ten agree within rounding. HDP Q1 (printed p 0.730; p implied by the printed CI 0.625 to 0.721; Mplus-style z gives 0.667) and GDM Q3 (printed p 0.545; implied 0.487 to 0.542; Mplus-style z gives 0.490) do not. The paper names STATA, not Mplus, and the ratio kernel fails a p-value only when it and the CI disagree about significance, which neither row does. Both are unsealed.
- Table 3: four chi-square tests with 2 degrees of freedom (the paper prints χ2(2)) reproduce their printed p-values: chk-10 to chk-13.
- Count sums: the HDP, GDM, LGA and SGA quartile counts sum to the printed n values (1,642; 302; 543; 749). These sums are recorded here and not sealed, because a sum of four counts cannot be bound with two operands.

Sealed checks: 13 in total. 4 are findings (chk-1 to chk-4) and 9 are REPRODUCED_CLEAN (chk-5 to chk-13).

| Check | Cell | Printed | Recomputed | Tier |
|---|---|---|---|---|
| chk-1 | Race, More than one race, total | 5.8 | 416/7067 = 5.887 | tier3_minor_rounding |
| chk-2 | Education, Bachelor’s or higher, total | 53.7 | 3800/7067 = 53.771 | tier3_minor_rounding |
| chk-3 | Ethnicity, Hispanic/Latina, total | 16.9 | 1199/7067 = 16.966 | tier3_minor_rounding |
| chk-4 | Insurance, Self-pay, total | 17.1 | 1249/7067 = 17.674 | tier2_table_arithmetic |

None of the four sealed cells bears on the SGA association, so each is recorded as not affecting the headline.

Unsealed insurance p-value. Table 1 prints p = 0.036 for insurance, and the three printed rows give a Pearson p of 0.0123 (6 df). The rows add up to 6,941 of the 7,067 participants. The printed percentages show that the missing people are not all simply unanswered: the Q1 to Q3 percentages need denominators of 1,756 to 1,758, 1,755 to 1,758 and 1,758 to 1,760, while the three rows add up to only 1,730, 1,734 and 1,740. Each column therefore included about 18 to 29 people in a category the table does not print. In Q4 the three percentages do not share one denominator, so every size from 1,759 to 1,766 was tried. Adding a fourth row of that size gives p between 0.019 and 0.047 over the 288 combinations the percentages allow, and 12 of those combinations give 0.036. The printed p-value is thus compatible with the paper's own table, and it cannot be tested without the unprinted row.

Unsealed Table 1 quartile cells, with the quartile size and the block sum as alternatives:

- Age, 35–39, Q4: printed 7.9%; 141 / 1766 = 7.98% (quartile size 1766); with the block sum 1766 as denominator, 7.98%.
- BMI, Obese (Class I), Q1: printed 11.6%; 202 / 1767 = 11.43% (quartile size 1767); with the block sum 1749 as denominator, 11.55%.
- Race, Unknown/Not reported, Q1: printed 8.8%; 157 / 1767 = 8.89% (quartile size 1767); with the block sum 1767 as denominator, 8.89%.
- Race, Asian, Q2: printed 3.9%; 70 / 1767 = 3.96% (quartile size 1767); with the block sum 1767 as denominator, 3.96%.
- Race, Native Hawaiian/ Other Pacific Islander, Q2: printed 0.2%; 5 / 1767 = 0.28% (quartile size 1767); with the block sum 1767 as denominator, 0.28%.
- Race, Asian, Q4: printed 5.8%; 104 / 1766 = 5.89% (quartile size 1766); with the block sum 1766 as denominator, 5.89%.
- Race, Native Hawaiian/ Other Pacific Islander, Q4: printed 0.4%; 8 / 1766 = 0.45% (quartile size 1766); with the block sum 1766 as denominator, 0.45%.
- Race, More than one race, Q4: printed 5.7%; 102 / 1766 = 5.78% (quartile size 1766); with the block sum 1766 as denominator, 5.78%.
- Race, Unknown/Not reported, Q4: printed 10.3%; 183 / 1766 = 10.36% (quartile size 1766); with the block sum 1766 as denominator, 10.36%.
- Education, Bachelor’s or higher, Q1: printed 50.9%; 901 / 1767 = 50.99% (quartile size 1767); with the block sum 1767 as denominator, 50.99%.
- Education, ≤High school/No diploma, Q1: printed 20.3%; 360 / 1767 = 20.37% (quartile size 1767); with the block sum 1767 as denominator, 20.37%.
- Education, ≤High school/No diploma, Q2: printed 16.3%; 293 / 1767 = 16.58% (quartile size 1767); with the block sum 1766 as denominator, 16.59%.
- Education, Some college/Assoc/Tech, Q3: printed 27.0%; 478 / 1767 = 27.05% (quartile size 1767); with the block sum 1766 as denominator, 27.07%.
- Education, ≤High school/No diploma, Q3: printed 15.5%; 275 / 1767 = 15.56% (quartile size 1767); with the block sum 1766 as denominator, 15.57%.
- Education, Some college/Assoc/Tech, Q4: printed 30.0%; 531 / 1766 = 30.07% (quartile size 1766); with the block sum 1765 as denominator, 30.08%.
- Education, ≤High school/No diploma, Q4: printed 18.4%; 326 / 1766 = 18.46% (quartile size 1766); with the block sum 1765 as denominator, 18.47%.

Unsealed Table 2 outcome percentages (GDM):

- GDM, Q1: count 63, printed 3.5%; 63 / 1767 = 3.57%, and no denominator from 63 to 1767 rounds to 3.5.
- GDM, Q2: count 84, printed 4.7%; 84 / 1767 = 4.75%, and no denominator from 84 to 1767 rounds to 4.7.
- GDM, Q3: count 76, printed 4.5%; 76 / 1767 = 4.30%. A printed 4.5 needs a denominator of 1,671 to 1,707, but the printed odds ratio of 0.96 (0.70–1.32) reproduces on 1,767 and 1,766 and on no pair of denominators that gives both printed percentages.

These 19 cells (16 in Table 1 and 3 in Table 2) are listed rather than sealed because the quartile sizes are derived, not printed. The gate cannot bind a derived denominator, and the paper's missing-data statement does not supply the per-quartile counts.

Other unsealed rows are the Table 1 total column for BMI (the whole column fits a common denominator between 6,968 and 6,974, against a category sum of 6,966, so a few BMI values are not accounted for in the printed categories), the Table 1 education block (the three categories sum to 7,064 of 7,067), the insurance quartile columns (Q1 to Q3 each fit one denominator near the quartile size, but in Q4 the government row needs 1,763 to 1,766 and the commercial row needs 1,759 to 1,762, so no single denominator fits that column), and the two adjusted p-values noted above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed total-column cell, the count that the printed percentage implies on the printed n of 7,067 is given below. Race, More than one race: printed 5.8 implies 407 to 413, against 416 printed. Education, Bachelor’s or higher: printed 53.7 implies 3,792 to 3,798, against 3,800 printed. Ethnicity, Hispanic/Latina: printed 16.9 implies 1,191 to 1,197, against 1,199 printed. Insurance, Self-pay: printed 17.1 implies 1,205 to 1,211, against 1,249 printed. The text does not indicate which of the printed counts or percentages is the source of the difference.

The headline SGA association, aOR 0.78 (95% CI 0.61–0.99), has a CI-implied Wald p of 0.034 to 0.057, which includes the printed 0.045. None of the sealed cells enters the SGA model, so the headline is not affected by any sealed finding. The sensitivity checks on the Table 3 statistics give p-values of 0.0044, 0.0188, 0.2592 and 0.7334 for HDP, GDM, LGA and SGA. These agree with the printed 0.004, 0.019, 0.259 and 0.733.

## Falsification Checks & Alternative Explanations

For each sealed total-column cell, the alternative denominators were the printed n of 7,067 and each block's own sum (race 7,067, education 7,064, ethnicity 1,199, insurance 6,941). For the self-pay total, a denominator of 7,067 or less gives at least 17.67, so 17.1 cannot be reproduced by any admissible value. For the ethnicity total, the same logic gives at least 16.97. For the education total, the block sum of 7,064 gives 53.80, which also rounds to 53.8. These checks do not rescue any of the four cells.

For the insurance p-value, three versions were run: the three printed rows (0.0123), all 126 uncounted people as a fourth row (0.0331), and a fourth row of the size the printed percentages imply (0.019 to 0.047). The last range includes the printed 0.036, so this item was not sealed.

Every unsealed quartile cell was tested against each admissible quartile size. Fifteen of the 16 Table 1 cells miss on every size up to the derived one. The exception is BMI, Obese (Class I), Q1, which fits a size of 1,748, one below the sum of its own column. None can be sealed, because the quartile size that the check needs is derived rather than printed. The cells are therefore listed as open.

The unadjusted HDP Q1 upper CI limit differs by 0.005 from Woolf's method. A different interval method could account for it. The paper does not state its method, so this is not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached JATS XML. Supplementary Tables S1 and S2, Figure S1 and Figure 1 (participant flow) were not retrieved, so the missing-data counts that the paper describes as low are not available here. Quartile sizes are derived, and the adjusted models cannot be recomputed without individual data. Only the adjusted p-values against printed CIs were tested. The four sealed findings are percentages that miss the exact value by between 0.07 and 0.57 percentage points, and none affects the reported headline association. The unsealed items are listed above and should be read as open rather than as clean.
