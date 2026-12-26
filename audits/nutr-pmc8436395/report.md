# Audit Report: Household Transmission of Severe Acute Respiratory Syndrome Coronavirus 2 in the United States: Living Density, Viral Load, and Disproportionate Impact on Communities of Color.

- Work ID: `nutr-pmc8436395`
- Track: `nutrition-epi`
- DOI: `10.1093/cid/ciab701`
- PMCID: `PMC8436395`
- Journal: Clinical infectious diseases : an official publication of the Infectious Diseases Society of America

## Target Work & Canonical Source Anchors

- `pmc_pmc8436395` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8436395&retmode=xml` (SHA-256: `02788bfefa6508130d37a1323812ee462c55cdef0c576550d38bf78b5149780e`)

The study is a prospective household cohort of 91 index cases and 176 household contacts enrolled in North Carolina between April and October 2020. The paper reports a secondary household attack rate of 32 percent (33 of 103 susceptible contacts), 51 percent in households with a non-White or Hispanic index case, and 19 percent in other households. This audit used the cached full-text JATS XML only. Every table in the main text (Tables 1 to 4) was read in full from that source, and every printed count row was added to its block total before any percentage was tested. Supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

The audit examined the printed counts and percentages of all four main-text tables. The Table 4 comparison is quoted directly from the source: "Non-White 41 21 51%" and "White, non-Hispanic 62 12 19%" (printed as a row and a column, with the attack-rate column). The Table 1 comorbidity block prints "High blood pressure 12 (15) 24 (21)" under the heading "Comorbidities (excluding those aged <18 years)" and the adult index total "Adults aged >18 years (n = 83 index, 116 HC)". The Table 3 rooms block prints "2 or fewer 5 (8) 2 (6) 3 (10)". The Table 3 home-ownership block prints "Renting apartment 4 (7) 2 (7) 2 (7)" and "Renting home 17 (29) 11 (36) 6 (21)" under the heading "Home ownership (missing n = 1)".

The headline claims were compared with the tables. The 33 of 103 count and the 51 and 19 percent attack rates reproduce from Table 4 counts. The 95 percent confidence intervals for the attack rates and odds ratios, and the P values of .008 and .047, are not reproduced by unclustered tests on the printed counts. The paper states that a robust variance estimator for clustered outcomes was used, and that estimator's inputs are not printed.

## Deterministic Forensic Verification

Twenty-eight checks were run and all twenty-eight were sealed. Twenty-four reproduce: eleven in Table 1, four in Table 2, seven in Table 3 and two in Table 4. The Table 3 total of seven is six contingency checks plus one subgroup weighted-mean check on the household-size row. Twenty-seven checks are contingency checks on printed counts and percentages with their printed denominators, and one is the subgroup mean check. Four are discrepancy checks, each covering one printed row that does not reproduce.

Each contingency check recomputes every printed percentage as its count divided by the printed denominator and compares the result with the printed value at the printed precision. Where a denominator is not printed, it was derived only from printed values: a printed total minus a disclosed missing count (for example, 60 minus the 1 missing in the home-ownership block gives 59 and 32 minus 1 gives 31), or the sum of two printed cells in the same block. Where no two-operand derivation was possible, the row was not sealed.

The four discrepancy checks are as follows. First, Table 1 high blood pressure among index cases: 12 of 83 adults is 14.5 percent, printed as 15 percent. Second, Table 3 number of rooms, 2 or fewer, uninfected households: 3 of 28 is 10.7 percent, printed as 10 percent. Third, Table 3 renting apartment among infected households: 2 of 31 is 6.5 percent (6.45 exactly), printed as 7 percent. Fourth, Table 3 renting home among infected households: 11 of 31 is 35.5 percent (35.48 exactly), printed as 36 percent. In each case the printed value is one unit from the value that the printed counts give.

The P values that could be recomputed from printed counts were tested as well. The Table 2 race-ethnicity P value of .01 is reproduced by Fisher exact p of 0.0097 on the printed counts. The Table 3 rooms P value of .06 is reproduced by an uncorrected chi-square p of 0.057 across the three printed room categories. The Table 3 P value of .003 for more than 3 people in fewer than 6 rooms is reproduced by a Fisher exact p of 0.0031 on the printed 2 by 2 counts. The complementary cells for that comparison (19 and 26) were derived as 32 minus 13 and 28 minus 2.

The rows that were run and not sealed are listed in the examination inventory. Table 2 symptom severity and hospitalization rows print no denominator; their percentages reproduce only on implied denominators of 57, 29 and 28, and the printed rows sum to 53 and 25, so the rows were not bound. Table 2 obesity and education by transmission status use arm-specific denominators that are not printed, and the education block has three categories, which cannot be bound to a two-operand derivation. The race-ethnicity P value of .01 is reproduced by hand, but the non-White transmission count (19) is a three-cell sum and was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each discrepancy, the value that the printed count and the surrounding totals would give, and the alternative denominators that were rerun, are listed below. All values are computed from printed counts.

For high blood pressure among index cases, the printed adult index total in the same block is 83 and the printed percentage requires a value of 14.5 to 15.5 percent. The count 12 over 83 gives 14.46 percent. The count 12 over 80, the adult total printed in the education block, gives 15.0 percent. The comorbidity block does not state which adult total it uses, and the diabetes row in the same block reproduces only on 83 (4 of 83 is 4.8 percent; 4 of 80 is 5.0 percent). The row is therefore counted as a discrepancy, with the alternative denominator recorded here.

For the uninfected room category, the printed total of 28 and the row values 3, 8 and 17 sum to the block total. No integer count out of 28 reproduces 10 percent. Three out of 29, 30 or 31 reproduce it. The table prints no missing count for the rooms block, so no alternative denominator is supported by the paper.

For renting apartment and renting home among infected households, the disclosed missing count of 1 gives a denominator of 31 for that column, and the infected column sums to 31 (2 plus 11 plus 18). For the renting apartment row, the count 2 reproduces 7 percent on any integer denominator from 27 through 30. For the renting home row, the count 11 would need a denominator between 30.14 and 30.99, and no integer lies in that range, so no integer denominator reproduces 36 percent. The two rows share no integer denominator that reproduces both printed values: 2 of 31 and 11 of 31 give 6.45 and 35.48 percent. Both rows are counted as discrepancies.

The four discrepancies are one printed unit from their printed values, and none of the four rows is used in a headline claim of the paper. Each row was sealed as a separate check so that the reproducing rows in the same blocks remain visible.

## Falsification Checks & Alternative Explanations

The principal benign explanations for a percentage that does not reproduce on the printed total are unreported missing data and a footnoted subgroup denominator. For the comorbidity block, the paper prints no missing count and no subgroup footnote, so the alternative denominator of 80 is not supported by the printed text. For the rooms block, the paper prints no missing count. For the home-ownership block, the paper prints one missing count, and the infected column is the only column that the disclosed missing count can fit. The uninfected and all-household columns of that block reproduce exactly.

The rounding tolerance used for these checks is half of the printed unit. Values that fall within that tolerance were accepted, including two cells that sit on a half-unit tie (4 of 32 printed as 13 and 12 percent) which reproduce under either half-up or half-even rounding. The differences between each exact value and its printed value are 0.52 to 0.71 percentage points (14.46 against 15, 10.71 against 10, 6.45 against 7, and 35.48 against 36), all beyond the 0.5 half-unit tolerance, which is why they were sealed. Three of the four printed values (15, 7 and 36) are what results if the percentage is first rounded to one decimal and then to a whole number (14.46 to 14.5 to 15, 6.45 to 6.5 to 7, 35.48 to 35.5 to 36). The paper does not describe such a step, and it does not account for the fourth value (10.71 printed as 10).

The text gives two sets of living-density percentages. The first, 43 percent of non-White and 8 percent of White households with more than 3 people in fewer than 6 rooms, follows a citation of Supplementary Table 2 and describes the enrolled households. The second, 42 percent (11 of 26) and 12 percent (4 of 34), describes the 60 households in the risk-factor analysis. The second set reproduces from its printed counts, and 11 plus 4 gives the 15 of 60 households printed in Table 3. The two sets cover different household groups, so their difference is not treated as a discrepancy. The first set, and the 71 versus 43 percent for living space, have no printed counts in the main text and were not tested.

The paper reports an odds ratio of 3.3 with a 95 percent interval of 1.02 to 10.9 for high living density. The midpoint of that interval on the log scale is consistent with the odds ratio. The width of the interval is wider than an unclustered Wald interval on the printed counts (1.35 to 8.2), which is consistent with the paper's stated robust estimator, so the interval width was not treated as a finding.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages of Tables 1 to 4 in the cached full-text XML and the printed P values that can be recomputed from those counts. The verdict does not cover the supplementary tables, the figures (no figure values were read from image data), the viral load comparisons (which require individual-level data), the phylogenetic analysis, or any statement that cites supplementary material. The clustered odds ratios and attack-rate intervals depend on a robust variance estimator whose inputs are not printed, so those values are not deterministic from the printed text.

The four discrepancies are small rounding-scale differences in table percentages. None of them alters the attack rates, the viral load comparison, or the living-density comparison that the abstract reports. Their significance to the paper's conclusions is limited to the table arithmetic itself. The audit does not assess whether the study design, sampling, or analysis choices support the paper's causal interpretation.
