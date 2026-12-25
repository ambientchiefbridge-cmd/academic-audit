# Audit Report: Early life sugar rationing and ageing related diseases, biological ageing and mortality.

- Work ID: `appl-pmc13547371`
- Track: `applied-econ`
- DOI: `10.1038/s41467-026-76257-1`
- PMCID: `PMC13547371`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record for PMC13547371 retrieved from NCBI E-utilities (`pmc_pmc13547371`, SHA-256 `2640f55e677720be855acca5c5b82ac016627da1dcebe9e8094934dfa61a0f9a`). The article is a cohort study of 64,809 UK Biobank participants born around the end of post-war British sugar rationing. Its two printed tables are Table 1 (baseline characteristics by rationing exposure, with counts, percentages, P values and SMD) and Table 2 (linear-regression estimates of biological-age differences, Models 1 and 2). The paper states that missing data were imputed across 20 datasets (Supplementary Table 4), and that the detailed statistical methods are in the eMethods. The supplementary tables, eMethods and the deposited data (Zenodo) were not retrieved, so no value that depends on them is checked here.

Table 1 prints three columns: Total, Non-Rationed and Rationed. The header row prints the group sizes as 64,809, 23,937 and 40,872. The printed group sizes sum to the total, and every categorical block sums to the printed group sizes. Each percentage is a column percentage, so its denominator is the column n. The Results text states that rationed participants were "slightly older at baseline (mean age 55.4 vs. 53.2 years, P < 0.001, SMD = 2.012)", which matches the Table 1 means.

## Audited Claims & Verbatim Quotes

The main quantitative claims were compared with the printed tables. The abstract gives a sample of 64,809 participants, which matches the Table 1 total. The Results text gives the household income share below 18,000 pounds as 25.9% against 23.7%, current smoking as 10.9% against 12.0%, and parents still alive as 13.1% against 19.6%. Each of these matches the corresponding Table 1 cell in the rationed and non-rationed columns. The text gives mediation as approximately 60% (abstract) and 60.4% (multivariable model), which matches the printed 60.4%.

The abstract states that rationed individuals show "1.0–1.2-year younger biological ages across multiple clocks". Table 2 Model 2 gives PhenoAge -1.16, KDM biological age -1.03, MileAge -1.05 and Z-adjusted T/S log 0.15. Model 1 gives PhenoAge -1.25, at the upper edge of that range once rounded to one decimal. The Results text quotes MileAge (-1.05 years, 95% CI -1.42 to -0.57, p = 0.001), which matches the printed Model 2 row. These claim-to-table comparisons were made by hand and are not sealed as claim_consistency checks, because the printed quantities do not all share identical endpoint, arm and adjustment fields.

The Table 1 footnote reads that P values were two-sided and that chi-square tests were used for categorical variables and Mann-Whitney U tests for continuous variables. The Statistical analysis section states that "Group differences were assessed with χ² tests for categorical variables". These sentences are quoted in the proof bundle and are the methods basis for every Table 1 check.

## Deterministic Forensic Verification

Table 1 was run in full. Its categorical blocks contain 25 rows (sex 2, place of birth 3, birth month 4, ethnicity 2, education 4, household income 5, smoking 3, alcohol 2). Six further one-way rows (CVD, hypertension, diabetes, parents still alive, maternal smoking, breastfed) were checked as yes-counts against group size. The five continuous rows (age, Townsend index, BMI, MET minutes, birth weight) were checked as subgroup weighted means. In all, 14 checks were sealed: 12 REPRODUCED_CLEAN and 2 findings. The rows run were 31 categorical or one-way count rows and 5 mean rows. Of the 93 printed count percentages (three per row, for the non-rationed, rationed and total columns), all 93 reproduce at one decimal from their printed denominators. Each denominator is 23,937, 40,872 or 64,809, and each percentage was recomputed as count divided by denominator and rounded half-up.

The subgroup weighted means reproduce. For age, (23,937 × 53.2 + 40,872 × 55.4) / 64,809 = 54.58, against the printed total 54.6. For Townsend deprivation the value is -1.263 against the printed -1.3. For MET minutes it is 2496.37 against the printed 2496.4. BMI and birth weight are equal in all three columns. All gaps are inside the 2 × half-unit tolerance.

The P values for four categorical blocks (birth month, education, household income, smoking status) are below 0.001 under the uncorrected chi-square test, and they are sealed with that test named. Two printed P values are sealed as findings, because no benign alternative reproduces them. For place of birth, the printed P value is 0.001. The Pearson chi-square on the 2 × 3 counts is 6.223 on 2 degrees of freedom, p = 0.0445. The likelihood-ratio G statistic is 6.200, p = 0.0451. For ethnicity, the printed P value is 0.004. The Pearson chi-square is 10.139 on 1 degree of freedom, p = 0.00145. The Yates-corrected statistic is 10.005, p = 0.00156, the G statistic is 10.037, p = 0.00153, and the Fisher exact p is 0.00158.

Four P values are not sealed because they reproduce only under one of two unstated corrections. Sex (printed 0.656) gives a Yates-corrected p of 0.6564 and an uncorrected p of 0.6505. Alcohol (printed 0.036) gives 0.0356 under Yates and 0.0348 uncorrected. Maternal smoking (printed 0.622) gives 0.6215 under Yates and 0.6152 uncorrected. Breastfed (printed 0.204) gives 0.2039 under Yates and 0.2009 uncorrected. The Mann-Whitney P values for continuous rows cannot be recomputed from the printed summary statistics and are untested.

The standardized mean differences (SMD) of the fourteen categorical and yes-count rows were recomputed by hand from the printed counts, using the usual multinomial form with the average of the two group covariance matrices. The paper does not state its SMD formula, so no SMD is sealed. Twelve of the fourteen reproduce at the printed precision (for example birth month 0.206, household income 0.079, parents still alive 0.175). The two that do not are the same two rows whose P values fail: place of birth recomputes to 0.020 against the printed 0.031, and ethnicity to 0.0257, which rounds to 0.026, against the printed 0.025.

Table 2 was not sealed. Each row was checked by hand. Its CIs were not tested by a kernel mode, because no mode checks a linear-coefficient CI midpoint, and the CI method and degrees of freedom are not stated. For PhenoAge Model 1 the CI midpoint is -1.235 against the printed beta of -1.25. For PhenoAge Model 2 the midpoint is -1.175 against -1.16. For KDM Model 1 the midpoint is -1.125 against -1.11. For MileAge Model 2 the midpoint is -0.995 against -1.05, a gap of 0.055. These gaps exceed the rounding tolerance of 0.01. Under a symmetric Wald-type interval they would not occur, but the paper does not state its interval method.

For the Table 2 P values, the CI-implied normal-approximation P values differ from the printed values. For DNAm PhenoAge Model 1, the CI gives p = 0.079 against the printed 0.064. For Proteomic Age, the CI gives 0.29 against 0.088 (Model 1) and 0.35 against 0.103 (Model 2). For MileAge Model 2 the printed p = 0.001 would need a standard error of about 0.32, but the CI implies about 0.22. These P values depend on the unstated degrees of freedom and pooling method across the 20 imputed datasets, so they are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For place of birth, a printed P value of 0.001 on 2 degrees of freedom requires a chi-square statistic of 13.82. The printed counts give 6.22. For ethnicity, a printed P value of 0.004 on 1 degree of freedom requires a chi-square of 8.28. The printed counts give 10.14. Neither gap is explained by the half-unit rounding of the P value, which is 0.0005 at three decimals.

The printed percentages were tested against the half-unit rounding interval. Every one of the 93 percentages lies within the interval implied by its count and denominator. The printed counts sum exactly to the printed group sizes, so the rounding bounds on the denominators do not change any result. For the Table 2 CI midpoints, the largest rounding-explained gap is 0.01, so the PhenoAge, KDM and MileAge gaps lie outside rounding. Their effect on the claims is stated in the Limitations section.

Neither finding is a headline claim. The abstract and Results text rely on the hazard ratios, the biological-age coefficients and the mediation share, none of which depends on the Table 1 P values. Both findings are therefore recorded with headline_finding_impact does_not_affect_headline.

## Falsification Checks & Alternative Explanations

For the place-of-birth and ethnicity P values, the alternatives were run as listed above. The Pearson, G and Yates or Fisher variants all give p values below 0.05 and none reproduces the printed value. The table footnotes state that P values were two-sided and are computed on the counts printed in each block. The methods state that imputation was applied to missing data across 20 datasets. The printed Table 1 counts sum exactly to the printed group sizes, so the imputed counts appear to be the ones tabulated. If the P values were computed on a different set of rows (for example before imputation or after a further exclusion), the paper would need to state which rows were used, and it does not.

For the four P values that depend on the correction, the alternative Yates-corrected test is the most plausible explanation, because it reproduces the printed value at three decimals in each case. This is a correction the paper does not state, so the check is not sealed.

For the Table 2 CI midpoints, the alternative explanation is a non-Wald interval method, such as bootstrap or profile intervals, which can be asymmetric. The paper states only that estimates came from linear regression models. The P values in Table 2 have a further alternative: pooling across the 20 imputed datasets with Rubin's rules, which gives degrees of freedom of at least 19 and a different standard error. Neither is stated in the printed material, so the Table 2 rows are reported and not sealed.

Missing data may explain how the two P values arose, but do not reconcile them with the table. The printed counts of both rows cover all 64,809 participants, so the table shows no missing values in them. The two rows also have the only categorical SMDs that do not reproduce from the counts, which is consistent with their P values and SMDs having been computed on a version of the data (for example before imputation) that differs from the printed counts. The paper does not state this, and the table footnote gives the chi-square test as the source of the P values without naming another data set.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 counts, percentages and P values, the printed Table 1 means, and the printed Table 2 estimates. It does not cover the Supplementary tables, the eMethods, the imputation counts in Supplementary Table 4, the Mann-Whitney statistics, the Cox hazard ratios, the mediation analysis, the proteomic analysis or the organ-age analysis. The supplementary material was not retrieved, and the deposited data were not retrieved.

The sealed verdict is FINDING_CONFIRMED on two Table 1 P values, place of birth and ethnicity. Both findings are rated as not affecting the headline claims. Four further Table 1 P values and all Table 2 P values and CI midpoints are reported as unsealed, with the reasons given above. The Table 2 CI midpoint gaps and CI-implied P values are the most consequential unresolved items, because they concern the biological-age estimates that the abstract cites. Their status depends on the interval and pooling method, which the paper does not state.

The results support the statement that Table 1 is internally consistent in its counts and percentages, and that the subgroup means conserve to the printed totals. They do not test whether the imputed data were analysed correctly, and they do not verify the survival or mediation results.
