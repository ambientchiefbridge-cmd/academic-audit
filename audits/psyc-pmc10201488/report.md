# Audit Report: Depression and anxiety during and after episodes of COVID-19 in the community.

- Work ID: `psyc-pmc10201488`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-023-33642-w`
- PMCID: `PMC10201488`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc10201488` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10201488&retmode=xml` (SHA-256: `f27017d5a396c9deda4e4955c735f9bd248b619fdbaa5c0dc71f0c07fc512e5e`)

The paper is an observational analysis of the UK COVID-19 symptoms tracker survey, April to December 2020. It reports 16,771 respondents in the Table 1 note and Table 2, and it uses logistic regressions for moderate or severe anxiety (GAD-7 at least 10) and depression (PHQ-9 at least 10), with OLS models for the continuous scores. Two tables are printed: Table 1 (descriptive statistics) and Table 2 (odds ratios and OLS coefficients for the main model and four sensitivity columns). One figure is printed, as an odds-ratio plot. The supplementary file is not downloaded. The source is the cached JATS XML of the publication, published 2023-05-22.

## Audited Claims & Verbatim Quotes

The audited claims are the sample size in the Methods and Table 1 note, the odds ratios and confidence intervals in the abstract, Results and Discussion, the Table 2 odds ratios and stars, the OLS standard-deviation conversions in the text, and the Table 1 counts and percentages.

Three statements contradict the tables. The Methods state that the survey "collected 16,711 cross-sectional responses", while the Table 1 note states "Sample size: 16,771", and Table 2 prints N = 16,771. The Discussion states "ORs of 2.41 and 3.63 for anxiety and depression among currently ill respondents", while Table 2, Panel B, column 1 prints 3.636***, and the Results and abstract print 3.64 with CI 3.06-4.32.

The Results also state that the past-illness odds ratios are significant "at the 1% level (5% for anxiety, past illness)", while Table 2, column 1 prints 1.359*** for anxiety and 1.243** for depression, with a note that defines ** as 5 and *** as 1 percent.

Quotes were extracted with the verification tool from the cached XML. The Methods quote is "The survey collected 16,711 cross-sectional responses between April and December 2020". The Table 1 note quote is "Sample size: 16,771. Observations are weighted using estimated probability weights at the age-gender level". The Discussion quote is "ORs of 2.41 and 3.63 for anxiety and depression among currently ill respondents". The Table 2 quote is "Ongoing illness (symptoms) 3.636*** 4.069*** 4.157*** 3.707*** 3.434*** 4.511***".

## Deterministic Forensic Verification

Four kernel checks were run and all four fail. All use the matched-claim mode of the claim-consistency check, with the printed values as the only inputs.

1. Sample size, Methods against Table 1 note: printed 16,711 against printed 16,771, a difference of 60 respondents. Two integer counts printed without decimals may differ by at most 1 respondent (half a unit each). The check fails (derived). The gap is a single-digit change in the tens place.

2. Depression odds ratio, Discussion against Table 2: printed 3.63 (two decimals) against printed 3.636 (three decimals), a difference of 0.006. The tolerance is 0.005 plus 0.0005, which is 0.0055. The check fails (derived). Rounded half-up, 3.636 is 3.64, which is also the value in the Results and abstract.

3. Past-illness depression, significance level: the text gives 1%, Table 2 prints ** (5%). The check fails. The printed CI of 1.05-1.47 gives a two-sided p of about 0.012 (derived), which agrees with the table.

4. Past-illness anxiety, significance level: the text gives 5%, Table 2 prints *** (1%). The check fails. The printed CI of 1.13-1.63 gives p of about 0.001 (derived), which agrees with the table. Checks 3 and 4 come from one sentence in which the two levels are exchanged.

Recomputation of the remaining printed statistics, performed by hand, found no other kernel failure that could be sealed under the rules:

- Table 2, 20 logit odds ratios (columns 1 to 5 of both panels): the starred level matches the level implied by the printed odds ratio and standard error in all 20 cells. The standard errors are on the odds-ratio scale, so the log-scale standard error is the printed value divided by the odds ratio (derived). The printed confidence intervals in the Results and abstract (2.01-2.90, 3.06-4.32) reproduce from these values (derived).
- Table 2, OLS column 6: the GAD-7 effect of 2.703 divided by the anxiety standard deviation of 5.861 gives 0.46 (derived), and the PHQ-9 effect of 4.511 divided by 6.635 gives 0.68, reported as 0.7 (derived). The past-illness effects give 0.13 and 0.14 (derived).
- Table 1, percentages: 60 printed percentage rows were run against the sum of their own block. 52 reproduce at the printed decimals. Eight do not. They are listed under Falsification Checks with the reason each is unsealed: six are within the rounding of weighted counts, and two pair an unweighted count with a weighted percentage.

Counts: four checks were run, and all four failed and were sealed. Of the 60 Table 1 percentage rows, 52 passed and 8 missed. Twenty logit odds ratios were checked, and all 20 stars matched.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sample size, the printed counts differ by 60 (derived). A match would require a printed value within 1 of 16,771 or 16,711, and the two printed figures differ in one digit. The Table 1 note and Table 2 agree on 16,771, so the Methods figure is the one that does not match. The two odds-ratio values print at different decimal places. Read at three decimals, 3.636 rounds to 3.64. A printed two-decimal value of 3.63 would need the underlying estimate below 3.635, which is below the printed three-decimal value. The Results and abstract both print 3.64, so the Discussion figure is the outlier.

The odds-ratio findings are not sensitive to either figure. The Discussion figure is a comparison statement and is not used in any model. The sample-size figure is not used in any model either, because the regression N in Table 2 is 16,771 in every column except column 5.

## Falsification Checks & Alternative Explanations

For the sample size, a difference between responses collected and responses analysed would run in the opposite direction, because an analysed sample cannot exceed the collected total. The Methods state only removals (27 and 211 observations excluded from the original sample), which would make the collected total larger than the analysed one. The Table 1 counts sum to 17,646 in every complete block, which is a separate question.

For the depression odds ratio, the Discussion sentence refers to the same estimate the Results report, the currently ill contrast in the main model. The other Table 2 columns give different values (4.069 without weights, 3.434 in the restricted column 5), so they do not explain the printed 3.63.

Eight Table 1 percentages miss their block total at the printed decimals (derived, using each block's own sum). Scotland prints 4.04 where 712 of 17,646 gives 4.0349, so 4.03. West Midlands prints 12.23 where 2,159 of 17,646 gives 12.2351, so 12.24. Greater London prints 18.68 where 3,295 of 17,646 gives 18.6728, so 18.67. August prints 0.18 where 33 of 17,646 gives 0.1870, so 0.19. Missing comorbidity prints 1.83 where 322 of 17,646 gives 1.8248, so 1.82. Missing risky condition prints 8.54 where 1,508 of its own block sum of 17,647 gives 8.5454, so 8.55. The anxiety row prints 23.90 where 2,947 of 17,646 gives 16.70 and of 16,771 gives 17.57. The depression row prints 30.20 where 3,957 of 17,646 gives 22.42 and of 16,771 gives 23.59.

The six one-unit misses are inside the rounding of weighted counts. The Table 1 note says observations are weighted, so a printed count can stand for any weighted total within half a unit. On 17,646, the ranges are 4.032 to 4.038 for Scotland (printed 4.04), 12.232 to 12.238 for West Midlands (12.23), 18.670 to 18.676 for Greater London (18.68), 0.184 to 0.190 for August (0.18), 1.822 to 1.828 for missing comorbidity (1.83) and 8.543 to 8.549 for missing risky condition (8.54). Each printed value can be reached. The block sums of 17,645 (income) and 17,647 (risky condition, smoking) against 17,646 elsewhere fit the same rounding.

The anxiety and depression percentages equal the Table 2 outcome means (0.239 and 0.302) on N = 16,771, which are weighted regression means. The printed counts divided by 16,771 give 0.176 and 0.236, which are the unweighted means printed in Table 2, column 2. The two rows therefore pair an unweighted count with a weighted percentage. Because the note says observations are weighted, the percentage cannot be recomputed from the count, and the rows are unsealed.

The demographic blocks total 17,646 against a sample size of 16,771, a gap of 875. A weighted total need not equal the number of respondents, and the paper does not print the weights, so this gap is unsealed.

The Table 1 income block sums to 17,645 against 17,646 in the other blocks. Table 2 column 5 prints N = 4,699, while the non-missing income categories of Table 1 sum to 4,614 (derived). The 4,699 is a number of observations and the 4,614 a sum of counts from a table described as weighted, so the two are not on one stated basis, and the difference is unsealed.

For the significance levels, a result that reaches 1% also reaches 5%. The sentence, however, names past-illness anxiety as the exception to the 1% level, so it assigns 5% as the level reached. For depression no such reading is available, because 1% is stricter than the 5% in the table.

The 17.5%, 57.8% and 24.7% prevalences in the Results reproduce on 17,646 (derived). On 16,771 the 3,087 symptomatic respondents are 18.4% (derived). These are weighted percentages, so they are unsealed for the reason given above.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on four sealed text-against-table mismatches. None changes a reported odds ratio, confidence interval or significance star in Table 2. The headline odds ratios in the abstract reproduce from Table 2.

The supplementary file was not downloaded. The linear-probability estimates (16 and 27 percentage points, 4.9 and 3.8 points) are stated to be available on request and are not printed in the source, so they were not checked. The weights are not printed, so the unsealed Table 1 rows cannot be decided on the printed values alone. The kernel does not test odds-ratio-scale standard errors, so Table 2 ORs were checked by hand. The statements about robustness and primary-care implications have no numerical value to test.
