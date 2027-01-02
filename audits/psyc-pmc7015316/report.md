# Audit Report: Human milk oligosaccharide 2'-fucosyllactose links feedings at 1 month to cognitive development at 24 months in infants of normal and overweight mothers.

- Work ID: `psyc-pmc7015316`
- Track: `psyc-behavior`
- DOI: `10.1371/journal.pone.0228323`
- PMCID: `PMC7015316`
- Journal: PLoS ONE (2020)

## Target Work & Canonical Source Anchors

The target is a 2020 PLoS ONE article by Berger, Plows, Jones, Alderete, Yonemitsu, Poulsen, Ryoo, Peterson, Bode and Goran. It studies 50 Hispanic mother-infant pairs recruited in Los Angeles County. The study relates breast milk feeding frequency, breast milk human milk oligosaccharides (HMOs) and maternal pre-pregnancy BMI to Bayley-III cognitive scores at 24 months.

The canonical source is the PMC JATS XML, `pmc_pmc7015316` (`jats_xml`), retrieved from the NCBI eutils efetch endpoint. The article has one numbered table (Table 1, baseline characteristics by maternal pre-pregnancy BMI group: normal weight n = 17, overweight n = 18, obese n = 15, total n = 50) and three figures (regression scatter plots and mediation diagrams). The supplementary material (S1 Fig, S2 Fig and the STROBE checklist) was not downloaded.

The Table 1 n row, 50, 17, 18 and 15, sums correctly (17 + 18 + 15 = 50). The text gives the same group shares: 34.0%, 36.0% and 30.0% of 50 are 17, 18 and 15 mothers. The text also gives 86.0% secretors (43 of 50) and 76% with at least a high school diploma (38 of 50), which reproduce from the table.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 1, Caesarean section delivery, the Secretor and Infants rows). The table reads: "Caesarean section delivery (%) c 25.1 25.4 20.3 29.3 0.46 Secretor (%) c 86.0 85.4 83.6 88.9 0.73" and "Female (%) c 53.8 57.9 50.8 52.5 0.68". These are the source locators for chk-1 to chk-9 and chk-12 to chk-15. Total, normal weight, overweight and obese columns are in that order.

Claim 2 (Table 1, the n row and the Age row). The table reads: "n 50 17 18 15 Mothers Age at delivery (years) 30.6 ± 7.1 31.3 ± 7.1 28.7 ± 7.9 32.0 ± 7.1 0.38". This is the source locator for chk-10 and the additional locator for the percentage checks (the column n values).

Claim 3 (Table 1, breast milk feedings per day at 6 months). The table reads: "Breast milk feedings/day, 6 months (number) 4.02 ± 3.2 4.69 ± 3.2 3.11 ± 3.4 4.40 ± 2.9 0.32". This is the source locator for chk-11.

Claim 4 (Results, regression). The text reads: "Breast milk feeding frequency (β = 0.34) and HMO 2’FL (β = 0.59) at 1 month predicted higher infant cognitive development scores (both P≤ 0.01)". The Results also report "Maternal pre-pregnancy BMI predicted lower infant cognitive development score (β = -0.31, P = 0.03)" and "estimation of mediation effect = 0.13, P = 0.04". These claims were not sealed (see the Verification section).

Claim 5 (Methods, statistics). The Methods state: "Descriptive statistics are presented as mean ± standard deviation (SD) for continuous variables and as percentages for categorical variables". The Table 1 footnote states: "Values are mean ± SD or %." Together these give the unit and form of every printed value in the table, and the Methods describe no weighting.

## Deterministic Forensic Verification

The audit ran 40 percentage cells from Table 1 and 10 continuous rows with printed overall means and SDs. Percentages were tested against the printed column n for each group. A percentage reproduces if some whole-number count out of the printed n gives it at the printed precision. For each failing cell, every smaller base was also tried, since a smaller base could indicate missing data. Where the text prints a percentage with one decimal (for example 6.70 is read as 6.7), the percentage is tested at one decimal, and no padding is applied.

Percentages. Of the 40 cells, 29 reproduce at the printed n. The eleven that do not are sealed as chk-1 to chk-9, chk-12 and chk-13, each with GRIM returning ARITHMETIC_IMPOSSIBILITY at three decimals of the proportion. The first nine fit no base up to the printed n either:

- chk-1: Caesarean section delivery, all 50 pairs, 25.1% (n = 50). No count out of 50 or fewer gives 25.1% at one decimal. The nearest value a base up to 50 gives is 25.0% (1/4), 0.1 point away. This is classed as tier 3 because the gap is one printed unit.
- chk-2: Caesarean section delivery, normal weight, 25.4% (n = 17). The nearest value a base up to 17 gives is 25.0% (1/4), 0.4 point away.
- chk-3: Caesarean section delivery, overweight, 20.3% (n = 18). The nearest value a base up to 18 gives is 20.0% (1/5), 0.3 point away.
- chk-4: Caesarean section delivery, obese, 29.3% (n = 15). The nearest values a base up to 15 gives are 28.6% (2/7) and 30.0% (3/10), 0.7 point away.
- chk-5: Secretor status, normal weight, 85.4% (n = 17). The nearest value a base up to 17 gives is 85.7% (6/7), 0.3 point away.
- chk-6: Secretor status, overweight, 83.6% (n = 18). The nearest value a base up to 18 gives is 83.3% (15/18), 0.3 point away.
- chk-7: Infant female sex, normal weight, 57.9% (n = 17). The nearest value a base up to 17 gives is 58.3% (7/12), 0.4 point away.
- chk-8: Infant female sex, overweight, 50.8% (n = 18). The nearest value a base up to 18 gives is 50.0% (1/2), 0.8 point away.
- chk-9: Infant female sex, obese, 52.5% (n = 15). The nearest value a base up to 15 gives is 53.3% (8/15), 0.8 point away.

The smallest base that would produce each failing value is larger than the printed n: 167 for chk-1, 59 for chk-2, 59 for chk-3, 41 for chk-4, 41 for chk-5, 55 for chk-6, 19 for chk-7, 59 for chk-8 and 40 for chk-9. For example, 57.9% of infants who are female would need 19 normal-weight infants, while the table prints 17.

The other two fail at the printed n and would fit only a smaller base:

- chk-12: Secretor status, obese, 88.9% (n = 15). 13 of 15 is 86.7% and 14 of 15 is 93.3%. 8 of 9 would give 88.9%.
- chk-13: Infant female sex, all 50 pairs, 53.8% (n = 50). 26 of 50 is 52.0% and 27 of 50 is 54.0%. Bases of 13, 26 or 39 would give 53.8%.

The paper states no missing data and no other denominator for either row, so both are sealed. The 28 education cells and the overall secretor rate (43 of 50) reproduce at their column n by hand.

Overall percentages. The overall value of each of the 10 percentage rows was compared with its three group values weighted by 17, 18 and 15. Eight rows agree within the tolerance of 0.1: infant female sex (53.724 against 53.8) and the seven education rows. Two fail and are sealed:

- chk-14: Caesarean section delivery. The groups give 24.734% (24.684 to 24.784 over rounding), against 25.1% printed.
- chk-15: Secretor status. The groups give 85.802% (85.752 to 85.852 over rounding), against 86.0% printed.

Continuous rows. The kernel subgroup weighted-mean check, with the mean and SD of each group, was run on 10 rows. Eight pass. Two fail and are sealed:

- chk-10 (age at delivery, total SD). The printed total SD of 7.1 years is inconsistent with the three group means, SDs and n. The within-group sum of squares alone is 2573.3, and the between-group term is 102.7. The total sample SD is 7.39 at the point values, and the lower bound over the rounding intervals is 7.33. The population-SD form gives 7.32 and a lower bound of 7.26. Both exceed the printed 7.1 plus 0.05. The kernel flags pooled_sd_anova_violation under both conventions.
- chk-11 (breast milk feedings per day at 6 months, overall mean). The printed overall mean is 4.02. The group means 4.69, 3.11 and 4.40 with n 17, 18 and 15 give 4.0342, and the rounding envelope is 4.0292 to 4.0392. The printed value's own envelope is 4.015 to 4.025, so the two do not overlap. The gap of 0.0142 exceeds the kernel tolerance of 0.01. This is classified as tier 3.

The eight passing rows are BMI (27.524 against 27.5), age in days (728.66 against 728, gap 0.66 within the tolerance of 1), birth weight (3.3068 against 3.31), feedings per day at 1 month (7.158 against 7.16), weight at 1 month (4.579 against 4.58), weight at 6 months (7.864 against 7.87, gap 0.006), weight at 24 months (12.756 against 12.8, gap 0.044 within 0.1) and cognitive score (9.222 against 9.22). Each passed with no SD identity violation.

Counts for this report: 40 percentage cells run, 29 pass and 11 fail (chk-1 to chk-9, chk-12, chk-13). 10 overall percentages run, 8 pass and 2 fail (chk-14, chk-15). 10 continuous rows run, 8 pass and 2 fail (chk-10, chk-11). 15 checks are sealed in total, and all 15 fail.

Regression and p-value claims were not sealed. The article prints standardized beta and P values without standard errors, t statistics, confidence intervals or residual degrees of freedom. The Results also print a bootstrap mediation effect with no interval. None of these can be recomputed with the available kernel types.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two routes the audit used: a percentage route, in which the printed percentage and group n are tested for feasibility (GRIM), and a summary route, in which the printed group means, SDs and n are combined into a total mean and SD.

Printed values and derived values are kept apart. Printed: every percentage, mean, SD and n listed in the Claims section. Derived: the incorrect-or-total subtractions, the weighted means (for example 201.71 / 50 = 4.0342), the pooled SDs (7.39 sample and 7.32 population at the point values), and the smallest feasible bases for each percentage.

Sensitivity to rounding. Each percentage was tested under three rounding rules: round-half-up at the printed decimal, truncation, and ceiling. None reproduces any of the nine values in chk-1 to chk-9 at any base up to the printed n. Converting a percentage to a proportion divides it by 100. The article prints no token 100 in any passage, so this division is stated rather than bound to a quote; the proportion values used are 0.251, 0.254, 0.203, 0.293, 0.854, 0.836, 0.579, 0.508, 0.525, 0.889 and 0.538.

Sensitivity to the SD convention. The pooled-SD identity for age (chk-10) was run with sample SD (n - 1) and with population SD (n). The violation holds under both. The lower bound under population SD is 7.26.

What value would have reproduced the printed figures. For chk-10, the group rows as printed imply a total sample SD of about 7.4 years at the point values. For chk-11, the overall 6-month feeding mean would be 4.03 to 4.04, not 4.02, given the printed group means. For the nine percentages in chk-1 to chk-9, the only consistent bases are larger than the printed n, and no smaller base fits.

Effect on the headline. The failing rows describe the baseline sample, and three of them (secretor status, infant female sex and age) are covariates in the adjusted models. The regression estimates were not recomputed, because the paper prints no standard errors for them. Their effect on the headline claims is therefore unclear and is marked that way in proof.json. The Caesarean rows and the 6-month feeding mean are not covariates, and their impact is marked as not affecting the headline.

## Falsification Checks & Alternative Explanations

Each sealed check was run through its benign alternatives. For chk-1 to chk-9, no smaller base (which would indicate missing data) reproduces the printed value, and no rounding rule does. Chk-12 and chk-13 would each fit a smaller base, but no single smaller n fits either block, and the paper states no missing data. An adjusted or model-based percentage could take any value, but the table footnote says only that values are mean and SD or percent, and the Methods name no adjustment or weighting for them. For chk-10, both SD conventions flag the violation. For chk-11, the weighted-mean rounding envelope is symmetric and does not depend on the SD convention.

The Methods say the sample consists of 50 mother-infant pairs: "Participants in this study were 50 mother-infant pairs recruited from maternity clinics in Los Angeles County." The Table 1 n row also reads 50, with 17, 18 and 15 in the groups. No missing-data statement is made in the Methods, the Results or the table footnotes, and the article's Data Availability statement refers to the manuscript and supporting files, which were not downloaded.

Education block. Table 1 prints education categories as percentages only. The 28 cells reproduce at their column n (50, 17, 18 and 15) by hand, and the printed decimals are read as printed (for example 6.70 is 6.7 and 8.00 is 8.0). Counts are not printed, so these cells were not sealed as kernel checks. Their column sums give 17, 18 and 15 as required.

Discrepancies not sealed, with reasons:

1. Regression coefficients (beta = 0.34, 0.59, -0.31, 0.21, 0.30, 0.57, 0.41, -0.55, -0.32) and P values. No standard errors, t statistics or intervals are printed, so no kernel check applies. Untested.
2. Mediation effect 0.13, P = 0.04 (bootstrap). The number of resamples and the interval are not printed. Untested.
3. Group P values for the nine continuous infant and age rows. Footnote b names analysis of variance, and the Methods add a polynomial contrast. A one-way ANOVA computed by hand from the printed means, SDs and n gives 0.40 (age), 0.67 (age in days), 0.62 (birth weight), 0.57 and 0.31 (feedings at 1 and 6 months), 0.34, 0.99 and 0.62 (weights) and 0.15 (cognitive score). Each printed value lies inside the range allowed by rounding of the means and SDs. These agree and are not sealed, because no F statistic is printed.
4. Chi-square p values for categorical rows (Table 1 footnote c, Mantel-Haenszel linear-by-linear). The tests need the full counts in every group, which are not printed for the categories. Untested.
5. Paired t-tests for HMO changes from 1 to 6 months (for example 2'FL and LSTb both P = 0.50; DSLNT 435 plus or minus 181 against 365 plus or minus 207, P at most 0.01). The paired n and the correlation are not printed. Untested.


Alternative explanations for the age SD and feedings mean (chk-10 and chk-11): a different total population, such as a subset with complete data, would change the totals, but the paper prints n = 50 for every column and discloses no missing data. These explanations are therefore not available from the text, and the checks are sealed on the printed figures.

## Limitations & Scope of Verdict

This verdict covers the printed values in Table 1 and the arithmetic they imply. It does not judge the study design, the measurement of HMOs or the Bayley-III scoring, or the causal interpretation of the mediation model. The audit used the JATS XML text and the table. The three figures were not read numerically, and the supplementary material was not downloaded.

The regression and mediation results were not recomputed, because the paper prints standardized coefficients and P values only. Any conclusion about the headline claims depends on those results, which are outside the verdict. The verdict is therefore limited to baseline descriptive arithmetic and does not establish whether the regression findings hold.

Two of the sealed defects, the age SD and the 6-month feeding mean, are minor in size, and the feeding mean is at the level of one or two rounding units. The percentages are more serious in kind: for the nine in chk-1 to chk-9, the nearest value that a base up to the printed n can give is between 0.1 and 0.8 percentage points away (for example 57.9% against 58.3%, and 52.5% against 53.3%). The verdict gives each defect its tier and its impact classification in proof.json.
