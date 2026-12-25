# Audit Report: Negative Consequences of Removing GLP-1 RA Obesity Coverage: A Cross-Sectional Cohort Comparison Study.

- Work ID: `psyc-pmc12955695`
- Track: `psych-behavior`
- DOI: `10.1002/osp4.70123`
- PMCID: `PMC12955695`
- Journal: Obesity science & practice

## Target Work & Canonical Source Anchors

- `pmc_pmc12955695` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12955695&retmode=xml` (SHA-256: `57e91d27de51e60bcf3fbc5941805f604ad30c99f2d627946da63c7e7bf3959c`)

The target is a cross-sectional survey of employees who lost employer coverage for glucagon-like peptide-1 receptor agonist obesity medication. The analytic sample is 247 employees, of whom 199 (80.57 percent) reported a negative impact on their relationship with the employer and 48 (19.43 percent) reported no impact. Table 1 gives descriptive statistics for the two groups, and Table 2 gives adjusted odds ratios from two multivariable logistic models. The article also reports prevalence figures for burnout, productivity, motivation and job satisfaction in the text. The supplementary survey instrument and Figure 1 were not retrieved, so items that depend on them are not assessed.

## Audited Claims & Verbatim Quotes

The main quantitative claims are the group sizes and percentages in the Table 1 header, the mean age and BMI reported in the Results text and the Table 1 row labels, the race, sex and income association p-values, and the adjusted odds ratios in Table 2. The abstract makes one comparative claim: employees with household incomes of 150,000 dollars or more were 2.5 times as likely to report negative impact, with the adjusted odds ratio printed as 2.57.

The Table 1 header reads "Negative impact ( n = 199, 80.57%)" and "No impact ( n = 48, 19.43%)" over a N of 247. The Results text reads "Of these, 247 employees completed the full survey and were included in the analytic sample (mean age, 49.27 years; SD, 9.89". The Table 1 age row reads "Age, mean (SD), yrs 49.47 (9.64) 51.01 (10.81)" and the BMI row reads "32.43 (7.88) 34.62 (10.58)". The abstract reads that employees with incomes of 150,000 dollars or more "were 2.5x as likely to report negative impact (aOR = 2.57)". Table 2 reads "2.57 (1.14–5.78) 0.022" for that income group, and "0.29 (0.12–0.70) 0.006", "0.34 (0.12–0.93) 0.036" and "1.20 (0.24–5.93) 0.82" for the race and ethnicity rows of Model 1. The ranges are shown with en dashes as printed in the source.

Every row percentage in the sex, race and income blocks of Table 1, and the 80.57 and 19.43 percent header values, was recomputed from its printed counts and matches the printed value to two decimals; the row percentages are not sealed because their row totals are not printed. Three of the 14 sealed checks are discrepancies; the other eleven reproduce.

## Deterministic Forensic Verification

The sealed checks are listed in the proof file by identifier. Each check binds every numeric parameter to a verbatim source quote, and the kernel recomputes the result from those bindings.

- Contingency checks on the sex, and household income blocks (chk-3, chk-5) reproduce: the printed counts sum to the column totals of 199 and 48 in the header. The race and ethnicity block (chk-4) reproduces its counts as a four by two table. The row percentages in these blocks were recomputed by hand from their counts, but their row totals are not printed in the paper, so they could not be bound to the source and are not sealed.
- The group-size header percentages (chk-6) reproduce against N = 247.
- The race and ethnicity p-value of 0.004 (chk-7) reproduces as an uncorrected chi-square on the four by two table, with a computed value of 0.0044. The household income p-value of 0.015 (chk-8) reproduces as an uncorrected chi-square on the two by two table, with a computed value of 0.0152.
- The BMI conservation check (chk-2) reproduces: the subgroup means of 32.43 (n = 199) and 34.62 (n = 48) average to 32.856 at the stated weights, which rounds to the printed 32.85 once the half-unit rounding of each mean is allowed for.
- The four adjusted odds ratios with confidence intervals and p-values (chk-9 to chk-12) reproduce the printed midpoint on the log scale and the rounding-consistent significance decisions. For the Hispanic row the p-value of 0.036 lies inside the range 0.032 to 0.047 implied by the rounded ratio and interval; for the household income row the printed 0.022 lies inside 0.022 to 0.023.

Three checks do not reproduce. The first (chk-1) concerns the overall mean age. The printed 49.27 years cannot be the weighted mean of the two subgroup means, 49.47 (n = 199) and 51.01 (n = 48). The weighted mean is 49.77, and the printed value lies below both subgroup means, which is not possible for a weighted average of them. Rounding each mean by its half unit moves the weighted mean by at most 0.005 years, so no rounding explanation is available. The second (chk-13) concerns the abstract's statement that the high-income group was "2.5x as likely" to report negative impact. The printed adjusted odds ratio is 2.57, which rounds to 2.6 at one decimal. The gap of 0.07 exceeds the combined half-unit tolerance of 0.055 for the two printed values, so the statement is not consistent with the table at the precision printed.

The third (chk-14) concerns the sex p-value, printed as 0.85. The printed counts (180, 43, 19 and 5) give 0.8552 by uncorrected chi-square, which prints as 0.86, 1.00 with the Yates correction, and 0.79 by Fisher's exact test. The Methods name only chi-square and Fisher's exact tests for categorical variables, so no named test gives 0.85. The recomputed value is 0.0002 beyond the rounding bound of the printed one. The check is sealed with the uncorrected chi-square, which fits the race and income rows.

The age mean is a table-arithmetic defect (severity tier 2). The other two are minor rounding differences and would be tier 3 alone. None affects the paper's headline finding, which rests on the direction and significance of the race and income associations, and those reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the age row, holding the subgroup sizes of 199 and 48 and the no impact mean of 51.01 fixed, a weighted mean of 49.27 would require the negative impact mean to be about 48.85 rather than 49.47. A single digit change in the printed text, from 49.77 to 49.27, would also produce the printed value, which is consistent with a transcription slip in the Results sentence. The Table 1 age row gives no reason to think that the subgroup means themselves are misprinted, because the pooled standard deviation computed from the subgroup means and standard deviations, 9.874 (range 9.869 to 9.879), lies within 0.02 of the printed 9.89 for the full sample.

For the odds ratio claim, the printed 2.5x would be exact if the adjusted odds ratio were between 2.45 and 2.55, which the printed interval of 1.14 to 5.78 does not contradict but the printed point estimate of 2.57 does. The conversion from odds to a plain multiplier of likelihood is itself a known source of misreading, so the abstract phrasing may be intended as a loose description of the odds ratio rather than as a literal ratio of probabilities. The counterfactual that reproduces the sentence is a point estimate near 2.5; the printed table gives 2.57.

For the BMI row, the same weighted-mean conservation test passes, so the discrepancy in the age row does not indicate a general problem with the subgroup means. The mechanism diagram shows the three stages of the verification: the printed source quotes, the recomputation of each printed value from its bindings, and the final verdict with its severity tier.

## Falsification Checks & Alternative Explanations

Each finding was tested against the most plausible benign explanations before it was sealed.

For the age discrepancy, the first alternative is that the overall mean includes participants excluded from the subgroup breakdown. The paper reports 247 analysed participants and subgroup sizes that sum to 247, so no missing-data exclusion is evident. The second alternative is that the overall mean is a median or was computed on a different analytic sample. The Results text describes it as a mean, and no alternative sample is described. The third alternative is that the subgroup means are misprinted rather than the overall mean. The subgroup standard deviations pool to a value consistent with the printed full-sample standard deviation, which argues against a misprint in the subgroup means. The remaining explanation is a transcription error in the single overall figure, which the arithmetic supports.

For the odds ratio claim, the alternative is that the abstract rounds down, or describes a different model, such as the unadjusted odds ratio. The unadjusted odds ratio is not printed in Table 2, so it cannot be checked. Truncation to one decimal would produce 2.5, but the paper states no truncation rule, and the convention for the other printed values is rounding. The claim does not state which adjustment it uses, although the sentence places the aOR of 2.57 directly after it.

The reproducible results were also checked for alternative explanations. The race and income p-values match uncorrected chi-square tests, and the Yates-corrected values differ substantially (for example 1.00 for sex and 0.024 for income), so the paper's tests appear to be uncorrected. For the sex p-value, dropping the later decimals of 0.8552 would give 0.85, so the same kind of truncation could explain it and the 2.5x figure. The paper states no such rule. Percentages in the text that do not reproduce as integer counts of 247 (for example 88.67 percent for burnout in the past year) were not sealed because their denominators are not stated, and the survey used skip logic, so the answered denominator may differ from 247. The mean age of 51.01 in the no impact group was not tested for integer granularity because the paper does not say whether ages were recorded in whole years.

Across these checks, the discrepancies are confined to the three items above, and the associations that carry the paper's conclusions reproduce under every alternative tested.

## Limitations & Scope of Verdict

The verdict covers the text, tables and abstract of the article as retrieved from the PubMed Central full-text record. The supplementary survey instrument, Figure 1 and any appendix tables were not retrieved, so statements that depend on them are not assessed. The raw survey data were not available, so the analysis is confined to printed summary statistics.

The article's statistical methods section does not name the test used for each p-value in Table 1, and it does not print the standard errors behind the odds ratios. Regression consistency therefore could not be tested beyond the midpoint and interval checks, and the adjusted odds ratios were not recomputed from the data. Percentages in the Results text for burnout, productivity, motivation, job satisfaction do not reproduce as integer counts out of 247, and their denominators are not stated, so they are reported as untested rather than as findings.

The discrepancies sealed here are limited to an overall mean age, a rounded odds ratio in the abstract and one non-significant p-value. All are arithmetic differences in printed figures. None is evidence about the cause of any outcome, and none bears on the direction of the reported associations, which reproduce.
