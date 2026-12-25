# Audit Report: Low FVC/TLC in Preserved Ratio Impaired Spirometry (PRISm) is associated with features of and progression to obstructive lung disease

- Work ID: `appl-pmc7083974`
- Track: `applied-econ`
- DOI: `10.1038/s41598-020-61932-0`
- PMCID: `PMC7083974`
- Journal: Scientific Reports (2020)

## Target Work & Canonical Source Anchors

- `pmc_pmc7083974` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7083974&retmode=xml`

The study is a cohort analysis of 1,131 current and former smokers with PRISm at enrollment in COPDGene, stratified into quartiles of post-bronchodilator FVC divided by CT-derived total lung capacity. The audited source is the cached JATS XML. Figure images were not read, and the supplementary tables (S1 to S9) were not retrieved. Table 1, Table 2 and all results paragraphs were examined in full.

## Audited Claims & Verbatim Quotes

The audited claims are the baseline characteristics by FVC/TLC quartile (Table 1), the exacerbation rates and progression to COPD by quartile (Results), the all-cause mortality by quartile (Results), and the overall exacerbation counts. The headline comparison is progression to COPD at 5 years, 36% in the lowest quartile versus 17% in the highest, which the abstract states and the results text gives as 35.9% (56 of 156) and 17% (25 of 145). The sealed discrepancies are five Table 1 rows (LAMA, ICS, LABA, ICS/LABA and BDR, the last defined in the table footnote as bronchodilator response). In each, the printed percentages do not reproduce from the counts over the quartile n printed in the header (283, 283, 282, 283).

## Deterministic Forensic Verification

Eleven contingency checks were run and sealed. Eleven Table 1 rows whose printed percentages reproduce were sealed together in one check; each of the five medication and bronchodilator rows was sealed as a separate check; and four results-text sets (exacerbations, severe exacerbations, progression, mortality) and the overall exacerbation counts were each sealed as one check. In total 82 printed percentages were recomputed at one decimal or at the printed precision. 66 reproduce and 16 do not. All 16 failures are in the five medication and bronchodilator rows; the other 66 percentages reproduce exactly.

The quartile sizes add to the printed total: 283 + 283 + 282 + 283 = 1,131. The count of exacerbation subjects (967), progression subjects (617) and mortality subjects (960) also match the printed denominators, and the printed counts in the text sum to the overall figures (349 exacerbations, 196 severe exacerbations, 100 deaths).

The sealed failures are the following. LAMA in the very low quartile is 33 of 283, which is 11.7%, not the printed 12.1%. In the low, high and very high quartiles, LAMA counts of 18 (of 283), 18 (of 282) and 15 (of 283) give 6.4%, 6.4% and 5.3%, against printed 6.5%, 6.5% and 5.4%. ICS, LABA, ICS/LABA and BDR fail in most cells in the same way; the full list is in the Deterministic check entries of the proof. Each printed value is higher than the value computed on 283, which points to a smaller denominator for these rows.

Values printed in the table are recorded as printed. Values derived here are the recomputed percentages and the denominators that would reproduce them. The table has no printed sum for these rows, so no block total could be used to check the denominator. Column-specific denominators that reproduce the printed values were found by a search over integers. Very High reproduces all five rows at n = 280. In the Very Low quartile, n = 273 reproduces LAMA, ICS, LABA and ICS/LABA, and BDR needs 277 or 278, so no single value fits all five. In the Low quartile, n = 278 or 279 reproduces the four medication rows, and BDR needs 280 or 281. In the High quartile no single value fits even the medication rows: ICS needs 270 to 275 and ICS/LABA needs 277 to 280. These denominators are derived by the search and are not stated in the paper.

Text claims that reproduce: the progression percentages 35.9%, 23%, 22% and 17% (quartile n 156, 160, 156 and 145), the exacerbation percentages 44%, 37%, 31% and 31% (n 262, 250, 232 and 223), the severe exacerbation percentages 26%, 18%, 16% and 20% (same denominators), and the mortality percentages 12.9%, 11%, 11.3% and 5.9% (n 248, 246, 247 and 219). The overall exacerbation percentages 36.1% (349 of 967) and 20.3% (196 of 967) also reproduce.

The text also reports a trend test of P < 0.001 and a severe exacerbation trend of P = 0.095. Neither test statistic is printed, so neither could be checked and neither is sealed.

The odds ratio of 2.67 (95% CI 1.45 to 5.00, P < 0.001) is not sealed. The CI is not symmetric on the log scale about 2.67 (the implied lower limit from a symmetric log interval is about 1.43), and no standard error is printed, so a Wald test cannot be reconstructed from printed values. The Table 2 hazard ratio for the very low quartile (1.87, 0.89 to 3.87, P = 0.10) has the same issue: its Wald-implied P is about 0.095, which sits on the rounding boundary.

The Table 2 column header reads "9.75%" where the upper confidence limit label should read 97.5%. No value is affected.

Counts stated in this report: 11 checks run, 11 sealed (6 pass, 5 discrepancy). Rows: 11 passing Table 1 rows in one check, 5 failing Table 1 rows in five checks, 4 results-text sets and 1 overall-count set; 82 printed percentages recomputed, 16 fail.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

If the five medication and bronchodilator rows were computed over the subset of participants with a recorded answer, the denominator would be smaller than 283 in each quartile. Under that reading the printed percentages are reproduced for the Very High quartile at n = 280, and for the Very Low quartile at 273 (four rows) and 277 or 278 (BDR). The paper does not state this, so the rerun under those denominators is an alternative explanation only and does not clear the check.

With the printed denominator, the largest single gap is ICS/LABA in the very low quartile: 21.6% printed against 20.8% recomputed, a difference of 0.8 percentage points. The sixteen failing cells differ by between 0.1 and 0.8 percentage points, and every printed value is higher than the value recomputed on the printed n, so the half-unit rounding tolerance does not absorb them.

The headline progression comparison does not depend on these rows. Progression uses its own printed denominators (156 and 145 for the very low and very high quartiles), and those reproduce exactly. The multivariable odds ratio is not recomputed here.

Neither the sealed failures nor the unsealed items change the direction of any printed comparison between quartiles.

## Falsification Checks & Alternative Explanations

Each of the five failing rows was checked against the table footnotes and the Methods. The footnote states denominators for three other variables (6-minute walk, percent gas trapping and FRC, PRMfSAD) and gives subject counts for those analyses. No footnote states a denominator for the medication or bronchodilator-response rows, and the Methods state that there were no missing values in the covariates. Medication use is not one of the listed covariates. The alternative that the rows use a subset with recorded answers is therefore plausible but unstated, and it is recorded as an assumption, not as an explanation.

A second alternative is that the percentages were computed on the full cohort of 1,131 and then rounded from a different pooled figure. That reading does not reproduce any row at the printed precision in any quartile and is not supported.

A third alternative is a typographical error in the counts. A single transcription error would not explain the pattern, because the failures recur across sixteen cells in five rows, and the counts themselves are not contradicted by any other printed figure. The check treats the printed counts as correct.

For the progression, exacerbation and mortality percentages, the denominators printed in the text are the ones used, and no alternative is needed.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 percentages, the printed percentages in the Results paragraphs on exacerbations, progression and mortality, and the overall counts. The multivariable regression, zero-inflated negative binomial, logistic and Cox models were not refitted, and their supplementary tables were not retrieved. The exclusions (1, 121 and 7 subjects) and the printed subgroup totals are taken as printed.

The COPDGene individual-level data were not downloaded, so no check against records was possible. Figure values, including the regression coefficients in Figure 1 and the survival curves in Figure 4, were not read and are outside this audit.

The verdict is FINDING_CONFIRMED for the five Table 1 rows. The findings are small in size (0.1 to 0.8 percentage points per cell) and do not alter any comparison between quartiles or any headline result.
