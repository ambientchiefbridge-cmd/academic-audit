# Audit Report: Host Factors and Hookworm Infection in Ghanaian Schoolchildren (two-year cohort)

- Work ID: `nutr-pmc13426945`
- Track: `nutrition-epidemiology`
- DOI: `10.1371/journal.pntd.0014492`
- PMCID: `PMC13426945`
- Journal: PLOS Neglected Tropical Diseases

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of the article, read from the local cache for PMC13426945. The study is a two-year longitudinal cohort of 274 children aged 4 to 16 in the Kintampo North Municipality of Ghana, screened for hookworm every six months at five time points. The paper reports three analyses: a Markov transition model of infection at six and 24 months (Table 3a and 3b), a hazard model of response to single-dose albendazole (Table 4), and a negative binomial model of the total number of infections (Table 5). Table 1 gives the frequency of infections and of participation. Table 2 gives participant characteristics by infection group (never, once, twice or more) with percentages and categorical p-values. The supplementary figures and the S1 Table were not retrieved.

## Audited Claims & Verbatim Quotes

The Results state that "Forty percent (19/47) of children who were infected at baseline were also infected at six months, while only 15.4% (23/149) of children who were not infected at baseline were newly infected at six months." They state that the albendazole treatment assessment "had an overall cure rate of 72.3% (60/83)" and give the reduction in the "27.7% (23/83) of children who remained hookworm-positive." They state that "Of the 196 children who were screened at all five time points, 55% were negative throughout." They also state that "Forty-eight percent (10/25) of the observed infections at 24 months occurred in children who were infected at 18 months." The Table 3a final-model row for the category Rarely reads "3.13 (0.75, 1.31)" with SE 0.726 and p 0.118. The Results text reports the odds ratio for the same model as "Hookworm infection at baseline more than tripled the odds of infection at six months (OR: 3.72; 95% CI:1.78, 7.77)."

The sealed claims are the Table 3a Rarely interval, the malaria p-value in the Discussion against Table 3a, and the 55 percent statement. The Discussion sentence reads "children with malaria had an OR of 4.2 (p = 0.42) risk of hookworm infection at six months". Verbatim quotes for each sealed claim are the source locators of the corresponding checks.

## Deterministic Forensic Verification

Table 1 was recomputed for all 13 printed percentages. Each equals its count over 274 at the printed decimals, rounding half-up. Table 2 was recomputed for all 372 printed n (%) cells, using the column denominators 274, 166, 63 and 45. All 372 reproduce at their printed decimals. The Table 1 and Table 2 totals also agree: 166 + 63 + 20 + 15 + 7 + 3 = 274 for the infection frequencies, 11 + 13 + 10 + 44 + 196 = 274 for participation, and 166 + 63 + 45 = 274 for the group sizes.

The Table 2 p-values were recomputed from the printed group counts. The paper does not name the test. Thirty-eight rows compare two categories across the three infection groups. Fisher's exact test reproduces 36 of them at the printed decimals, for example Gender (0.1242, printed 0.124), Household Prevalence Observed Data (0.7673, printed 0.767) and Pig ownership (0.0156, printed 0.016). The other two, household deworming (0.052) and malaria (0.376), reproduce under an uncorrected chi-square and not under Fisher's test. The four rows with three or more categories split the same way: tribe (0.114) and water source (0.852) reproduce under Fisher's test, and household prevalence (0.060) and study community (0.051) under the chi-square. No Table 2 p-value is sealed.

Table 3a and 3b, Table 4 and Table 5 were scanned for interval containment: every printed estimate lies inside its printed 95 percent interval except one, the Table 3a final-model Rarely row. The estimate 3.13 lies outside the interval (0.75, 1.31). This is sealed as a regression containment check. The printed standard errors are not on a single scale across rows, so the intervals were not recomputed from standard errors.

The Discussion gives p = 0.42 for baseline malaria with an odds ratio of 4.2. Table 3a prints 4.23 with p = 0.052 for the same predictor in the final six-month model. The two p-values are sealed as a mismatch.

The Results text was checked for each percentage against the counts. The 55 percent statement for the 196 children with five screenings is sealed: 109/196 is 55.6 percent, which rounds to 56 at whole percentages. The 40, 15.4, 72.3, 27.7 and 24 percent statements reproduce. The 48 percent statement for 10/25 does not reproduce, because 10/25 is 40 percent; this statement is written in words, and the kernel binding for a percentage requires a printed numeral, so it is listed as inconclusive with the arithmetic disclosed. The text reports effect sizes as percentages (36 percent fewer, 31 percent, 85 percent, 39 percent, 2 percent, 10 percent, and 40, 80, 55, 126, 83 and 4 percent); each reproduces from the printed IRR or HR.

![The Rarely odds ratio of 3.13 plotted against its printed interval of 0.75 to 1.31](diagrams/mechanism.svg)

Rows run: 372 Table 2 percentages, 13 Table 1 percentages, 42 Table 2 p-value rows, 45 printed intervals in Tables 3 to 5 (one sealed), one text p-value against its table (sealed), and the text percentages listed above (one sealed). Near-threshold passing cells, where the exact value lies within 0.0001 percentage points of a rounding boundary, are Almost Always for women (56/166 = 33.7349, printed 33.73), Food Insecure (110/166 = 66.2651, printed 66.27), and Non-Infected in the twice-or-more group (13/63 = 20.6349, printed 20.63). Each reproduces under half-up rounding, but a slightly different rounding rule would change the last printed digit.

## Counterfactual Mechanism & Sensitivity Analysis

The Table 2 p-values show why the choice of test matters. Under an uncorrected chi-square, 18 distinct rows would miss their printed values by up to 0.083. Under Fisher's exact test the same rows match, so those gaps come from the test and not from the paper.

For the Table 3a Rarely row, the printed estimate and interval cannot both be right. If the printed estimate of 3.13 were a typographical value, the interval would still need to contain it, and the paper prints no alternative value for either the estimate or the limits. The finding therefore identifies a printed inconsistency without determining which value is wrong. The bivariate row for the same category (2.80, 1.18 to 7.80) is internally consistent, and its interval contains the estimate.

For the 55 percent statement, the difference between 55 and the exact 55.6 is 0.6 percentage points. A truncated figure would explain it, but the paper does not describe truncation, and the same paper reports other percentages that round rather than truncate (for example 60.6 percent for 166 of 274, where 60.58 rounds up to 60.6). A denominator other than 196 would change the figure, but no other denominator for this sentence is given.

For the malaria p-value, the table value of 0.052 fits its printed interval (0.99, 18.11), which only just includes 1. A p of 0.42 would need a much wider interval. The text value is therefore the one that disagrees with the rest of the row, and the paper gives no second model that would explain it.

## Falsification Checks & Alternative Explanations

The Methods state the modelling approaches (Markov transition models, hazard models and negative binomial regression) but name no test for the Table 2 comparisons. Pearson chi-square, likelihood-ratio, Fisher exact and trend tests were tried on the two-category rows. Fisher's exact test explains 36 of 38 and the chi-square explains the other two, and all four larger rows match one of the same two tests, so no Table 2 p-value is a finding.

For the malaria check, the bivariate row was considered as the source of the Discussion figure. It prints an odds ratio of 0.46 with p = 0.129, so it does not match either number in the sentence.

For the Table 3a Rarely check, the alternative explanation was that the printed interval is correct and the estimate is misprinted, or the reverse. The table footnote defines AOR and states no rounding rule, and the Methods describe the final model as the pooled estimate from ten imputed datasets with stepwise selection, which can produce estimates whose intervals are reported from a different pooled analysis. The paper does not describe such a pooling for this row, so the containment failure stands as printed.

For the 55 percent check, the alternative explanations of a different denominator (for example children with complete data at a given time point) and of truncation were considered. Neither is stated in the paper, and the sentence names 196 as the denominator in the same clause.

The 48 percent statement was examined for the same alternatives. The paper's arithmetic gives 40 percent for 10/25, and no other denominator in the paragraph produces 48 percent for 10 cases. The statement is therefore left as an inconclusive item with the arithmetic disclosed, not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the Results and Discussion text. It does not assess the study design, the choice of predictors, the imputation procedure, or the Markov model specification. Supplementary figures and the S1 Table were not retrieved, so the thresholds reported in the text (height-for-age -1.33, hemoglobin 14.03 g/dl, PNA 0.23 and age 9.66 years) and the subset counts (60 and 23 participants) are not checked. The Table 3 and Table 4 standard errors are not on a single scale, so interval widths were not recomputed for each row.

The text reports the visit-count comparison (4.36, SD 1.13, versus 4.63, SD 0.88, p = 0.034). The weighted mean of the printed infected-group means is 4.63, which matches. A Welch test from the printed means and SDs gives p about 0.028, and rounding of the printed means allows a p value up to about 0.034, so no check is sealed for this comparison.

The odds ratio of 3.53 (95 percent CI 1.68 to 7.41) for baseline-infected children who received albendazole does not appear in any printed table, so it is recorded as inconclusive. The statement that ten percent of predictor data were missing cannot be recomputed because the predictor set is not printed. The verdict is therefore limited to the one Table 3a interval, the one Discussion p-value and the one text percentage. None of the sealed findings concerns the direction or size of the headline risk factors, which are carried by the Table 3 estimates whose intervals contain their point estimates.
