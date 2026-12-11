# Audit Report: Do neighborhoods have boundaries? A novel empirical test for a historic question

- Work ID: `appl-pmc11611108`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0313282`
- PMCID: `PMC11611108`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC11611108, retrieved from the NCBI efetch endpoint. Its SHA-256 is `54ff977ccf875aecf3eedf9e88ed94607bb80a4e87b6d1d455f8502111cbe507`, as recorded in the cached source snapshot. The article is a single-author paper in PLOS ONE with a published date of 2 December 2024 in the XML front matter. It proposes a clustering procedure for census block groups within U.S. commuting zones, using everyday mobility-pattern correlations from a SafeGraph panel, and it tests the resulting clusters with Theil entropy indices for race, education, occupation, income, and age, plus a Milwaukee-only analysis of COVID-19 case timing and offense timing.

The precheck reported six tables and two figures, no supplement files, no linked code repositories, and no trial registration identifiers. The reference-integrity lookup returned an HTTP 400 error, so references were not checked for retraction and that check is not counted. The data availability statement says the SafeGraph data cannot be redistributed, so no mobility or census data were downloaded or recomputed. Every value used here is either printed in the article tables or derived from those printed values. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The audit targets three sets of printed numbers. The first is the correlation matrix in Table 1, which lists the pairwise Pearson correlations among the mobility correlation and the five demographic correlations. The second is the regression table in Table 2, which reports four OLS models of mobility correlation on demographic correlations, with standard errors in parentheses, a significance footnote, sample sizes, AIC and BIC values, and adjusted R-squared values. The third is the nationwide segregation summary in Table 5, which reports Wald-type percentages with 95 percent intervals across 349 commuting zones.

The verbatim anchors used in the structured checks are the Table 1 matrix rows, the Table 2 Model 1 race and income cells and the Model 2 occupation cell, and the Table 2 significance footnote. The quote tool verified each anchor against the cached XML. The text makes a related claim that race has the largest effect in Model 1 and that a full-range change in racial-composition correlation corresponds to a difference of .44 in mobility correlation. The printed Model 1 race coefficient is 0.220, so 2 times 0.220 equals 0.44 (derived), with rounding bounds of 0.439 to 0.441 (derived). The methods section also gives a worked example of a Pearson correlation between two three-category age vectors, reported as -0.65. Recomputing that example gives -0.6547 (derived), which rounds to the printed value.

The text describes a Milwaukee result in which 993 of 1,000 random cluster sets had lower criminal-offense segregation and 959 had lower COVID-19 segregation. Those counts cannot be recomputed without the Milwaukee tract data, so they are reported as printed and not checked.

## Deterministic Forensic Verification

Five registered checks were run. Each was verified against the cached XML before its numbers were entered.

Check chk-1 applies the positive semi-definiteness test to the six-by-six Table 1 matrix at three decimals. The printed matrix is symmetric with unit diagonal. Its smallest eigenvalue is 0.6147 (derived). Every one of 20,000 random perturbations of the off-diagonal entries, each within plus or minus 0.0005, stayed positive semi-definite. The check verdict is REPRODUCED_CLEAN.

Check chk-2 reconstructs the Model 1 R-squared from the Table 1 correlations. Regressing the mobility correlation on the five predictor correlations gives standardized coefficients of -0.0229 for income, 0.1336 for race, 0.1385 for education, 0.0713 for occupation, and 0.0490 for age (all derived). The implied R-squared is 0.06847 (derived), with a feasible interval of 0.06799 to 0.06895 under rounding of Table 1 (derived). The printed Model 1 adjusted R-squared is 0.068 (printed). The adjustment at n = 478,884 and five predictors changes the value by about 0.00001 (derived). The two values agree within rounding. The check verdict is REPRODUCED_CLEAN.

Checks chk-3, chk-4, and chk-5 recompute two-sided t-tests from printed Table 2 coefficients and standard errors, using the residual degrees of freedom implied by the printed N and parameter count. The implied parameter counts come from the printed AIC and BIC values, as described in the falsification section. Model 1 race has t = 73.33 (derived) and a footnote marking of three stars, p < 0.001. Its rounding range is t between 62.71 and 88.20 (derived). Model 2 income has t = 0.333 (derived), p = 0.739 (derived), no star, and a rounding range of t between 0.14 and 0.60 (derived), with p between 0.55 and 0.89 (derived). Model 2 occupation has t = 7.30 (derived), p of about 2.9e-13 (derived), three stars, and a rounding range of t between 6.90 and 7.74 (derived). Each printed marking matches the recomputed p-value. The check verdicts are REPRODUCED_CLEAN.

Several further arithmetic checks were run without a registered check type and are reported here only as consistency observations. The printed AIC and BIC values imply 6 parameters for Model 1, 5 for Model 3, 431 for Model 2, and 430 for Model 4 (all derived, from BIC minus AIC divided by ln(N) minus 2). The Model 2 and Model 4 counts equal the slopes plus an intercept plus 425 commuting-zone fixed effects, but the number of commuting zones in the full-sample regression is not stated, so the count is noted and not treated as a discrepancy. The Table 6 cluster-size shares also reconcile across the nationwide and size-stratified panels. A least-squares fit of the nationwide census-block-group shares on the small, medium, and large commuting-zone shares gives shares of 28.4 percent, 35.7 percent, and 35.9 percent (derived). The fitted nationwide shares match the printed values to within 0.06 percentage points (derived). The Table 5 intervals match Wald intervals at n = 349 within about 0.15 percentage points for every row except as noted below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain of recomputations. Table 1 supplies the correlation structure from which the Model 1 R-squared and standardized coefficients are reconstructed. Table 2 supplies the coefficient, standard error, and footnote values used for the significance checks. Under the printed values, what would change a verdict is a different printed number. For example, if the Model 1 race standard error were printed as 0.22 instead of 0.003, the t-statistic would fall to 1.0 (derived) and the three-star marking would be inconsistent, so the check is sensitive to that cell. Under rounding of the printed values, no check changes its verdict.

The standardized coefficients derived from Table 1 suggest a sensitivity to the wording of the race-effect claim. In standardized units, education has the larger coefficient (0.1385, with rounding range 0.1376 to 0.1394) than race (0.1336, with range 0.1326 to 0.1345), and the education coefficient is larger in all 20,000 rounding-consistent draws (derived). The race claim in the text is correct for the raw Table 2 coefficients, which are on the same correlation scale, so it is not a computational error. It depends on the unit of comparison, and it is reported as a discrepancy seen but not counted.

The Table 5 intervals were compared with Wald intervals at n = 349 (derived). Income, race, education, age, the all-category row, and the combined row fall within about 0.15 percentage points of the Wald values. The occupation upper bound printed as 54.4 falls below every Wald upper bound for the printed proportion of 49.3 percent, which range from 54.50 to 54.60 (derived) across rounding. The interval method is not stated, so this difference is reported and not counted. It does not change the conclusion that the occupation proportion is not distinguishable from 50 percent.

## Falsification Checks & Alternative Explanations

For each REPRODUCED_CLEAN check, the falsification fields were filled from the methods text. The alternative explanation for the R-squared match is that Table 1 was computed on a different sample than Model 1. The Model 1 and Model 2 sample size is 478,884, and Table 1 contains an income correlation, which suggests it was computed on the same subsample. The consistency of the reconstructed R-squared with the printed value supports that reading, but it is not a proof.

The alternative explanation for the significance-star checks is that the stars were assigned from a clustered or otherwise adjusted standard error that differs from the printed value. The printed standard errors are the only ones available, and the stars are consistent with those values. That agreement does not test the clustering or fixed-effect adjustments themselves, because the adjustment method is described only in prose.

The alternative explanation for the Table 5 offset is a different interval construction such as a bootstrap or a Wilson interval, not an error. A Wilson interval at n = 349 would also not reproduce the printed occupation upper bound, so the printed bound is treated as unexplained rather than resolved.

The Table 6 consistency check uses printed rounded shares, so its residuals reflect rounding, and no finding was made from it.

No falsification check produced an impossibility result. The verdict is therefore REPRODUCED_CLEAN, not FINDING_CONFIRMED.

## Limitations & Scope of Verdict

This verdict covers only the arithmetic of the printed Table 1 correlation matrix and the printed Table 2 regression cells, plus the internal consistency of the printed AIC, BIC, and Table 5 and Table 6 values. It does not reproduce the clustering procedure, the commuting-zone results in Tables 3 and 4, the Milwaukee analysis, or any SafeGraph mobility, census, COVID-19, or crime data. Those inputs were not available in the cache, and the data availability statement says the mobility data cannot be redistributed. The verdict also does not assess whether clusters are meaningful as neighborhoods; the paper itself says they are not claimed to be objective neighborhoods.

The regression checks assume that the printed standard errors and footnote markings are the values on which the stars were assigned. Model 2 and Model 4 include commuting-zone fixed effects, whose count is not printed. The t-tests therefore use the residual degrees of freedom implied by the printed N and parameter counts. Those degrees of freedom do not change any verdict, because each test has hundreds of thousands of residual degrees of freedom.

The registered regression_consistency type was not used for the coefficient checks because it does not test star markings. The correlation_matrix_forensics ols_reconstruction mode is documented in the schema with corr_matrix and outcome_index parameters, but the implementation accepts r_xx, r_xy, and n. The checks here use the implemented parameter names. This schema and implementation mismatch is noted for the repository maintainers.

Discrepancies seen but not counted: the wording that race has the greatest effect holds for raw coefficients and not for standardized coefficients derived from Table 1, and the printed occupation upper bound in Table 5 is about 0.1 percentage point below Wald. The text also describes one proportion as more than one-quarter of commuting zones at a threshold equal to the printed third quartile, which is at the boundary of what the printed quartile supports. None of these changes the verified verdict.
