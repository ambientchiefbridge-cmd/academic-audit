# Audit Report: HIV incidence in a multinational cohort of men and transgender women who have sex with men in sub-Saharan Africa: Findings from HPTN 075.

- Work ID: `psyc-pmc7906338`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0247195`
- PMCID: `PMC7906338`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7906338, recorded in `source_snapshot.json` (SHA-256 `054bdf9176460e2b30cfb0a68cf9dfa9db9c75d6ddc3caa3c816d1d11ba8ac8a`). The study is the HPTN 075 prospective cohort of men who have sex with men and transgender women at four sites in Kenya, Malawi and South Africa, conducted 2015 to 2017. The analysis covers the 329 participants who tested HIV-negative at enrollment, of whom 21 acquired HIV over 301.9 person-years (the sum of the four site person-years in Table 2). The JATS record gives a received date of 2020-06-26, an accepted date of 2021-02-02 and a publication date of 2021-02-25. The XML contains three tables and no figures. Supplementary tables S1 and S2, the questionnaires and the dataset were not downloaded. A correction dated 2021-03-24 (10.1371/journal.pone.0249331) was read at the publisher's site. It covers the Data Availability statement and one author affiliation, and it does not mention any value audited here.

## Audited Claims & Verbatim Quotes

The audit covers every printed count, percentage and p-value in Tables 1 and 3, the incidence and hazard-ratio columns of Table 2, and the Results and Abstract figures that restate table values. The quotes below are the passages on which the five confirmed discrepancies rest.

- Table 1, Homophobic experiences row: "Any 146 44.6".
- Results, Study population paragraph: "(146/327; 44.4%)" for the same variable.
- Table 3, HBV row, Blantyre 'Yes' cell: "17/83 (34.9%)".
- Table 1, CIAI with a man (times) row: "250 76.5 1+ 77 23.6".
- Results, Study population paragraph: "condomless insertive anal sex was reported by 23.6% (77/327)".
- Methods: "p > 0.10 as criterion for elimination". Table 2 footnote: "p > .01 for exit of variables in the multivariable analysis".

The Results also state "UHR: 10.5, 95% CI: 1.35, 83.0", and Table 2 prints "10.5 (1.3, 83.0)" for the same estimate. These two values agree within the printed rounding and are recorded as a passing comparison.

## Deterministic Forensic Verification

The bundle contains 45 kernel checks. The contingency kernel recomputes each printed percentage as the exact count over the stated denominator, rounded to the printed decimals with no slack, and recomputes Pearson chi-square p-values for the Table 3 rows and compares them with the printed p-values at half a unit of the printed precision. The claim kernel compares matched values with a tolerance equal to the sum of the two half-units of their printed decimals.

Table 1 blocks with two categories were run as one-row tables. Each denominator is the sum of the two printed counts, bound as a two-operand sum, because the printed percentages have no printed total. The 19 such blocks were sealed. The CIAI block was split into a passing row (76.5) and a failing row (23.6). Blocks with three or four categories (study site, education, number of sexual partners, number of men with CRAI, number of men with CIAI) cannot be expressed with a two-operand sum and were recomputed by hand, not sealed.

Table 3 has two groups in every row, and every denominator is printed inside its cell. All 20 rows were sealed, with the HBV row split into a passing check (Blantyre 'No', Cape Town both cells, and the p-value) and a failing check (Blantyre 'Yes'). All 20 printed chi-square p-values reproduce from the printed counts under the Pearson statistic, which is the test the Methods name ("Chi-square tests"). Two rows fall within half a unit of their printed p-value only narrowly: CIAI times (Pearson p = 0.03953, printed 0.040) and oral GC/CT (p = 0.53854, printed 0.539). Both pass the kernel tolerance.

The text-to-table comparisons used the matched mode. Two comparisons fail and are sealed as CLAIM_CONSISTENCY_MISMATCH: the homophobic percentage, and the exit threshold of the stepwise Cox model (0.10 in the Methods, .01 in the Table 2 footnote). The hazard-ratio lower limit in the Results agrees with Table 2 within rounding and is recorded as a pass.

The 23.6% printed in the Results text beside 77/327 was sealed as its own contingency check, because the sentence prints its own count and denominator.

Sealed results: 5 discrepancies and 40 passing checks. Of the 45 checks, 3 are claim comparisons and 42 are contingency checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1, 1+ CIAI row. The printed count is 77 and the block total is 327 (250 + 77). 77/327 = 23.547%, which rounds to 23.5. The printed 23.6 would need a count between 77.02 and 77.34 out of 327, and no integer lies in that range. With 326 as the denominator, 77 gives 23.62 (which rounds to 23.6), but 250/326 gives 76.69 for the 0 row, which prints as 76.5. The printed pair therefore sums to 100.1 and no single denominator reproduces both values. The overall N of 329 gives 23.4. The Results sentence repeats 23.6% with 77/327 printed beside it, so the same arithmetic applies there.

Stepwise model threshold. The Methods remove a variable at p > 0.10 and the Table 2 footnote removes it at p > .01. The entry threshold is 0.10 in both places. An exit threshold of .01 would be stricter than the entry threshold, so a variable could enter the model and be removed at once. The model cannot be refitted from the printed values, so the effect on the adjusted hazard ratios (5.8 and 2.7) is unclear.

Table 3, HBV row, Blantyre 'Yes'. The printed cell is 17/83, which is 20.48% (printed 20.5 under the stated rounding). The printed 34.9% corresponds to 29 of 83 (34.94%). Substituting 29 for 17 (and 54 for 66) in the 2 by 2 table gives a Pearson p-value of 0.0017. The printed p-value, 0.255, reproduces from the printed counts 17 and 11 (Pearson p = 0.2547). The printed percentage in this cell and its printed p-value therefore rest on different counts. No denominator gives 34.9% for a count of 17.

Results text, homophobic experiences. The sentence prints 146/327 and 44.4%. 146/327 = 44.65%, which rounds to 44.6, the value in Table 1. 146/329 = 44.38%, which rounds to 44.4, so the text percentage matches the overall N of 329 and not the 327 printed beside it. The difference is 0.2 percentage points, beyond the two half-units of 0.05 each.

Table 1, number of sexual partners (three categories, block total 325). The printed 29.3 for the 2 row does not reproduce: 95/325 = 29.23 (printed 29.2). The printed 54.2 for the 0-1 row and 16.6 for the 3+ row reproduce at 325. Under a denominator of 324, 95/324 gives 29.32 (29.3) but 176/324 gives 54.3 and 54/324 gives 16.7. No single denominator reproduces the three printed values. This row is reported here and not sealed because the denominator cannot be bound with the two-operand format.

Table 2 incidence rates. No kernel check covers crude rates. By hand, with person-years allowed a rounding of plus or minus 0.05, 49 of the 54 printed rates reproduce. The five that do not are Kisumu (3/80.1 = 3.74, printed 3.8), men-only attraction (12/138.8 = 8.65, printed 8.7), high concealment (11/133.5 = 8.24, printed 8.1), HBV negative (15/253.0 = 5.93, printed 6.0) and syphilis negative (19/286.0 = 6.64, printed 6.7). The printed value 31.7 for two or more male partners (1/3.2) reproduces only when person-years are 3.15 to 3.16, which lies within the printed rounding.

No printed value in this paper is read from a figure. Every value is either printed in a table or text, or derived by the arithmetic stated above.

## Falsification Checks & Alternative Explanations

For each confirmed discrepancy, alternative denominators were tested. The overall N of 329 and the block sums were each tested. The block sum reproduces the passing rows of each block; the overall N reproduces none of the 2-category blocks with missing values. The footnote "N may not add to total due to missing values" explains why block sums fall below 329 in Table 1, and it was used to justify block sums as denominators. Within the blocks, the education block (324) and the CRAI and CIAI count blocks (327) reproduce all printed percentages at their own totals, and the sexual-partners block (325) reproduces two of its three rows. Those blocks support the block sum over the overall N of 329.

For the Table 3 p-values, the paper names only the chi-square test. The Pearson statistic was used because it is the uncorrected chi-square test. The Yates-corrected values differ from the printed p-values for most rows (for example, Age p = 0.266 against printed 0.202), so the Yates values were not treated as the printed test. Fisher's exact values were not used for the same reason. Under the Pearson statistic, all 20 printed p-values reproduce within half a unit.

The HBV finding is not explained by missing data, because the Blantyre row total of 83 is printed in the same cell and matches the Blantyre column total used for the other rows. The threshold finding is not explained by a second model, because the paper describes only one stepwise Cox model. The homophobic finding is not explained by a different population: both values are described in the paper as the 327 participants who answered the item.

The hazard ratios in Table 2 each lie inside their printed interval. Log-scale midpoints were checked by hand; with the one-decimal rounding of the interval limits, all 32 are consistent with the printed ratios. They were not sealed as checks, because the interval limits carry too little precision to test a midpoint.

## Limitations & Scope of Verdict

This verdict covers the printed counts, percentages, p-values and hazard-ratio intervals in the three tables, and the Abstract and Results figures that restate them. It does not cover the supplementary tables (S1, S2), the questionnaires or the dataset, none of which were downloaded. The STI incidence figure of 26.1% in the Results cannot be compared with S2. The correction dated 2021-03-24 does not address any value audited here. The first Discussion paragraph names HBV at enrollment as independently associated with HIV acquisition, while a later paragraph and Table 2 name only receptive intercourse and rectal infection; this wording conflict is noted and not sealed. The Poisson confidence intervals for the overall and subgroup incidence rates were not recomputed as sealed checks.

Five Table 1 blocks (study site, education, number of sexual partners, number of men with CRAI, number of men with CIAI) have three or four categories and were not sealed; the one discrepancy among them (29.3 for the sexual partners block) is reported above but is not a sealed check. The Table 2 rate discrepancies are likewise reported but unsealed, because no kernel tests crude rates.

Of the five confirmed discrepancies, four are percentages: one Table 1 percentage off by 0.1 point and repeated in the Results text, one Table 3 cell off by 14.4 points, where the printed p-value reproduces from the other printed counts, and one Results percentage off by 0.2 point. None of these figures appears in the Abstract. The fifth is the exit threshold of the stepwise model, whose effect on the adjusted hazard ratios in the Abstract is unclear, so the overall headline impact is recorded as unclear. The verdict is FINDING_CONFIRMED for these five discrepancies only.
