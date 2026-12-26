# Audit Report: Financial strain contributes to daily depressive and anxiety symptoms in Hispanic and Latino family caregivers of people living with dementia: A daily diary study.

- Work ID: `appl-pmc13588142`
- Track: `applied-econ`
- DOI: `10.1002/bsa3.70095`
- PMCID: `PMC13588142`
- Journal: Alzheimer's & dementia. Behavior & socioeconomics of aging

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of PMC13588142, retrieved from NCBI E-utilities (SHA-256 `0deee8d34809e87f0cfd44671fe795f78e12974aa478a53f40e4182649d3c371`). The paper is a cross-sectional analysis of baseline surveys and 21-day daily diaries from 186 Hispanic and Latino family caregivers of people living with Alzheimer's disease and related dementias, drawn from 201 enrolled participants, yielding 3,195 daily observations. Outcomes are binary daily indicators of depressive and anxiety symptoms, modelled with multilevel logistic regression. The primary predictor is baseline financial strain, a three-item subscale summed to a 3 to 15 score.

The audit used nine printed tables (Tables 1 to 9) and the Results, Discussion and Methods text. Every number checked was taken from the cached XML by exact quotation. The paper's three figures were not present in the cached source (precheck reports zero figures for this work), so no figure values are read off an image. Supplementary material is not retrieved in the cached source, so no supplement values are used.

## Audited Claims & Verbatim Quotes

The count and percentage claims were checked against the printed counts and the stated N in each table caption. The table captions state N = 186 for Tables 1, 2 and 5, and n = 3195 for Table 4. Table 3 prints percentages of daily observations; its caption states N = 186, but every percentage reproduces only on the 3,195 daily observations shown in Table 4 and in the Methods text, so 3,195 is used as its denominator.

Four printed values disagree with their own counts or with the text. The first is the children block of Table 1, where the row "3 or more 8 (4.4)" is quoted with the caption "Hispanic and Latino ADRD family caregiver demographics (N = 186)". The second is the Table 2 insurance row "Other (specify) 11 (15.9)", quoted with the Table 2 caption (N = 186). The third is the Methods and Results sample statement, "Of the 201 participants in the sample, 186 H&L ADRD family caregivers with 3195 daily observations were included in the analyses. Twenty-four participants were excluded due to missing data on the outcomes or predictor variables." The fourth is the Discussion sentence "35% of caregivers reported a household income below $25,000", set against the Table 1 row "Low (less than $25,000) 67 (36.0)".

Each of these four is sealed as a discrepancy. Each has its own quote, verbatim and located in the cached XML.

## Deterministic Forensic Verification

Twenty-eight checks were run and sealed. Four are discrepancies and are sealed as FINDING_CONFIRMED with severity tiers and a headline impact.

- Discrepancy 1 (`chk-f1-t1-children-3plus-pct`, contingency): 8 of 186 is 4.301%, which rounds to 4.3. The printed value is 4.4. Tier 3, does not affect the headline.
- Discrepancy 2 (`chk-f2-t2-insurance-other-pct`, contingency): 11 of 186 is 5.914%, which rounds to 5.9. The printed value is 15.9. No whole count out of 186 prints 15.9%. Tier 3, does not affect the headline.
- Discrepancy 3 (`chk-f3-sample-exclusions-denominator`, supplement_conservation, denominator_conservation): the printed sample is 201, the analyzed subsample is 186, and 24 participants are stated as excluded. 186 + 24 = 210, not 201. The printed difference is 201 - 186 = 15. Tier 2, does not affect the headline.
- Discrepancy 4 (`chk-f4-t1-income-below-25k-matched`, claim_consistency, matched): Table 1 gives 67 of 186 as 36.0% (computed 36.02%). The Discussion gives 35%. The gap is 1.0 point, and the two printed half-units add to 0.55 points. Tier 2, does not affect the headline.

Twenty-four further checks passed and are sealed as REPRODUCED_CLEAN.

- Partitions with printed totals, each reproducing its printed percentages: Table 1 relationship to the care recipient (9, 114, 35, 15, 10, 3; total 186), household income (15, 81, 67, 23; total 186), sex (165, 21; total 186), employment (107, 74, 5; total 186), and care for others (146, 37, 3; total 186); Table 2 AD8 frequency (1, 2, 10, 20, 77, 76; total 186); Table 4 depressive symptoms (1,407 and 1,788; total 3,195) and anxiety symptoms (1,218 and 1,977; total 3,195); and all three Table 5 items (resources, difficulty paying, and financial strain on the caregiver; each totals 186).
- Percentages without a printed partition, each reproducing at its printed denominator: the two children rows that were not part of the discrepancy (60.8% and 23.7%), the Table 2 sex percentages (67.7% and 28.5% of 186), the insurance rows other than "Other" (seven rows), the 12 chronic-condition rows of Table 2, and the 20 daily behavioral symptom rows of Table 3 (each count over 3,195).
- Eight odds ratios, each with its printed 95% confidence interval and printed p value, checked by the log-scale midpoint and p-value rule: Table 6 financial strain (unadjusted, depressive); Table 7 financial strain (unadjusted, anxiety); Table 8 financial strain, caregiver age and caregiver sex (adjusted, depressive); Table 9 financial strain, caregiver age and caregiver sex (adjusted, anxiety).

Across the 24 passing checks, every printed percentage equals the exact value rounded to the printed decimals, every partition sums exactly to its printed total, and every odds-ratio confidence interval contains its point estimate. The remaining odds ratios (the intercepts and the BPSD stress rows in Tables 6 to 9) were recomputed by hand; each printed p value lies inside the range implied by the printed rounding of the odds ratio and its interval. These rows were not sealed because the value of each is the same quantity already tested in the sealed rows or because the printed p value is below 0.001. The number of checks run is 28: 4 discrepancies and 24 passing. The number sealed is 28.

Values derived from the table data and recomputed for this report: the AD8 mean from the Table 2 frequency distribution is 7.140 and the standard deviation is 0.948. Both match the printed 7.14 and 0.95. The daily observation rate for depressive symptoms is 1,788 of 3,195 (55.96%), which matches the printed 56.0%.

Items that are not sealed. The children block of Table 1 sums to 165, not 186. The 21 unanswered caregivers are not printed as missing, so the shortfall is listed as unsealed. The sex block of Table 2 sums to 179, not 186. Seven caregivers are not printed as missing, so this shortfall is also listed as unsealed. The percentages in both blocks reproduce on 186, and those rows are sealed.

The random-intercept variances in Tables 6 and 7 (3.29 in every model) and the printed ICC values do not reproduce under the logistic latent-scale formula ICC = variance / (variance + pi^2/3). That formula reproduces the printed ICCs in Tables 8 and 9 exactly (10.50 gives 0.761, and 8.96 gives 0.731). Under it, a variance of 3.29 gives 0.50, while the printed ICCs of 0.75, 0.77, 0.72 and 0.73 imply variances of about 9.87, 11.02, 8.46 and 8.96. The paper does not state the ICC formula for Tables 6 and 7, so these values are listed as unsealed.

The mean and standard deviation of financial strain (9.41, SD 3.05), the BPSD stress mean and standard deviation (13.6, SD 14.0), the caregiver distress means per behavior in Table 3, the mean and standard deviation of the chronic-condition counts, and Cronbach's alpha values cannot be recomputed from the printed counts and are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For discrepancy 1, the printed 4.4% matches neither 8/186 (4.301%) nor 8/165 (4.848%, the children block sum). The denominator 182 gives 4.396%, which rounds to 4.4. However, 113/182 = 62.09% and 44/182 = 24.18%, which would print as 62.1 and 24.2, not the printed 60.8 and 23.7. The printed rows for the other two categories therefore reproduce only on 186, and 182 cannot be the table's denominator.

For discrepancy 2, 11/186 = 5.914% and 15.9% of 186 is 29.57. No whole count out of 186 prints as 15.9% (29/186 = 15.59%, 30/186 = 16.13%). The count of 11 is consistent with the insurance rows summing to 186, so the percentage is the value that does not reproduce. Denominator 69 would give 15.94% for a count of 11, but no subgroup of 69 is described in the paper.

For discrepancy 3, the sample is described as 201, with 186 analyzed and 24 excluded. The printed difference is 15. If the exclusions were 15, the statement would reconcile. If the enrolled sample were 210, it would also reconcile. Neither value is printed. The analyzed subsample of 186 caregivers and 3,195 observations is printed consistently in the Results, in Table 4 and in the model captions, so the analytic results do not depend on this sentence.

For discrepancy 4, 67/186 = 36.02%, so the table value is 36.0. A 35% figure would correspond to 67 of 191 caregivers, which does not match the sample. Alternative denominators from the paper do not reproduce 35%: 67/163 = 41.10% (income reported) and 67/201 = 33.33% (all enrolled). The Results paragraph repeats 36.0%, so the Discussion sentence is the value that differs.

Sensitivity of the headline. The headline claim rests on the odds ratios for financial strain in Tables 6 to 9. Each of these, with its interval and p value, passed. The four discrepancies do not appear in any model table, so none of them changes a model estimate or a confidence interval. The impact of each is therefore assessed as not affecting the headline finding.

## Falsification Checks & Alternative Explanations

For each finding, the benign alternatives the paper does not rule out were rerun. For discrepancy 1, the alternative denominators 182 and 165 were run as described above. For discrepancy 2, the alternative denominators 69 and 186 were run. For discrepancy 3, the alternative counts 15 and 210 were checked against the printed text. For discrepancy 4, the denominators 163, 191 and 201 were checked. None of these alternatives reproduces the printed value together with the adjacent printed values, so none is treated as a non-finding.

The paper states that household income was excluded from the primary models because of missing data, and that a reduced sample of n = 163 was used in supplementary analyses. The supplementary sample of 163 (186 minus 23 with missing income) reproduces the printed income missing count in Table 1, so it is consistent with the table and is not a discrepancy.

A reported p value of 0.480 for caregiver age in Table 8 falls inside the range 0.468 to 0.498 implied by the rounding of its odds ratio and interval. The printed sex estimate of 0.76 for Table 8 falls within the range 0.741 to 0.766 implied by its interval, so the printed value is within rounding of the interval. The text's description of odds ratios as "75% higher likelihood" and "62% higher likelihood" is a wording choice: the quantity reported is an odds ratio, not a probability ratio. This wording is noted and is not a numeric discrepancy.

The sentence describing anxiety symptoms as "nearly two-thirds of days (61.9%)" describes 61.9%, which is not two-thirds. This is also a wording matter and is not sealed.

## Limitations & Scope of Verdict

The verdict covers only the deterministic checks described above, performed on the JATS XML text of the paper. Scanned tables, figures, and supplementary files were not examined, and the Methods text was not checked against any external protocol. Introduction figures drawn from other sources, such as the out-of-pocket cost comparisons and prevalence rates, were not verified.

The four discrepancies are small in magnitude and concern descriptive statements. None of them enters the regression estimates on which the paper's main conclusions rest, and the impact of each is recorded as not affecting the headline. The unsealed items are listed above with their reasons. They are not treated as confirmed or ruled out.
