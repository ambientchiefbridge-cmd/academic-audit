# Audit Report: Girl child marriage, socioeconomic status, and undernutrition: evidence from 35 countries in Sub-Saharan Africa.

- Work ID: `nutr-pmc6407221`
- Track: `nutrition-epi`
- DOI: `10.1186/s12916-019-1279-8`
- PMCID: `PMC6407221`
- Journal: BMC medicine

## Target Work & Canonical Source Anchors

The target is the 2019 BMC Medicine article by Efevbera, Bhabha, Farmer and Fink on girl child marriage, socioeconomic status and undernutrition across 35 Sub-Saharan African countries. The canonical source is the PMC JATS XML record for PMC6407221, retrieved from NCBI eutils and identified by the SHA-256 hash recorded in `source_snapshot.json`. This audit reads only that full-text XML. No publisher PDF, supplementary file or microdata was opened.

Three tables are in the source. Table 1 gives descriptive statistics for 249,269 non-pregnant women aged 20 to 49, split into 111,724 adult-married and 137,545 child-married women. Table 2 gives pooled risk-difference estimates for underweight (body mass index below 18.5), with N = 249,269. Table 3 gives secondary-outcome estimates. The checks in this bundle use Tables 1 and 2 only.

## Audited Claims & Verbatim Quotes

The abstract states the central pooled estimate in this form: "(risk difference = - 0.020, 95% CI [- 0.026, - 0.014], p < 0.01)". The Table 2 caption reads "Risk difference of girl child marriage (binary) and underweight for pooled analysis (N = 249,269)". The Table 2 footnote states that "Coefficients presented are risk difference estimates from logistic regression models." Table 2 row values for the model with the girl child marriage term are "- 0.020** (- 0.026, - 0.014)" in Model 1 and "- 0.018** (- 0.024, - 0.011)" in Model 2.

Table 1 provides the counts that the percentages are built on. Its footnote reads "Analyses clustered the standard errors at the country and survey cluster level". The Table 2 footnote reads "Ninety-five percent CIs in parentheses are based on cluster standard errors."

The audited claims are therefore: the category counts in Table 1 sum to the printed group sizes; the printed percentages match those counts within rounding; and each pooled coefficient in Table 2 lies inside its printed 95% interval.

## Deterministic Forensic Verification

Four checks were run. Checks chk-1 and chk-2 are contingency checks on Table 1. Checks chk-3 and chk-4 are regression-consistency checks on the Model 1 and Model 2 girl child marriage coefficients in Table 2.

For Table 1, the education counts sum to the printed column totals: 68,599 + 32,582 + 10,543 = 111,724 for adult-married women, and 114,880 + 20,536 + 2,129 = 137,545 for child-married women. The wealth-quintile counts also sum to the same totals. The two group sizes sum to 249,269, which matches the printed N. These sums are derived.

The recomputed percentages, all derived from printed counts, are as follows. Adult education: 61.40, 29.16 and 9.44 percent. Child education: 83.52 and 14.93 percent. Adult wealth: 34.03, 18.15, 17.95, 14.60 and 15.27 percent. Child wealth: 40.37, 19.42, 12.14 and 8.60 percent. Each of these lies inside the rounding interval implied by its printed value. For a value printed to one decimal place the interval is plus or minus 0.05 point. For a value printed to an integer the interval is plus or minus 0.5 point.

For Table 2, the Model 1 interval (- 0.026, - 0.014) implies a standard error of 0.00306 under a normal approximation, a Wald statistic of about -6.53 and a two-sided p near 6e-11. The Model 2 interval (- 0.024, - 0.011) implies a standard error of 0.00332, a statistic of about -5.43 and a p near 6e-8. Both point estimates lie inside their intervals, and both are consistent with the printed double-asterisk marking (p below 0.01). The standard errors and p-values are derived from interval width, not printed, and are not the cluster-robust values the paper reports.

Printed values used: all Table 1 counts and percentages, the Table 2 coefficients and intervals, and N. Derived values: the column sums, the recomputed percentages, the standard errors, the statistics and the approximate p-values. No figure image was read.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked here is simple. Each Table 1 percentage is a count divided by a column total, rounded to the printed precision. The sensitivity question is how far a printed value could move before it leaves its rounding interval, and what count would have been needed to reproduce it.

Three printed percentages fall outside their rounding interval by less than 0.2 point. They are not counted as findings and were excluded from the contingency parameters. For child-married women, the secondary-or-higher share is printed as 1.6. The computed value is 1.548 (2,129 of 137,545). A count between 2,132 and 2,269 would reproduce 1.6, so the printed count is 3 below the lower bound. For the child-married Middle wealth quintile, the printed 20 would require a count between 26,822 and 28,196, against a printed 26,792, and the computed share is 19.479. For adult-married women, the partner-education Primary share is printed as 32. The computed share is 31.49, and a count between 35,194 and 36,310 would reproduce 32, against a printed 35,186. These counts are derived and are reported only to show the size of each gap.

For the pooled estimate, rounding the printed risk difference of -0.020 to three decimals gives an interval of -0.0205 to -0.0195. Every value in that interval lies inside the Model 1 confidence interval, so the containment result does not depend on the rounding of the point estimate. The same holds for Model 2, whose printed value -0.018 has an interval of -0.0185 to -0.0175.

The published intervals were used as printed. The sensitivity analysis does not recompute the cluster-robust standard errors, because the number of clusters and the cluster variables are not given in the text.

## Falsification Checks & Alternative Explanations

Each clean check carries a methods quote from the source: the Table 1 footnote on clustered standard errors for chk-1 and chk-2, and the Table 2 footnote on cluster-based intervals for chk-3 and chk-4. None of the four checks returned a defect.

The three last-digit gaps listed above have a plausible benign explanation that the paper does not state. When rounded shares are forced to total 100, a largest-remainder adjustment can move one share up by a rounding unit. The printed child-married wealth shares (40, 19, 20, 12, 9) sum to 100 only with Middle at 20. The adult-married partner-education shares (52, 32, 16) sum to 100 only with Primary at 32, and the child-married education shares (83.5, 14.9, 1.6) sum to 100.0 only with the secondary share at 1.6. This pattern is an alternative explanation for the gaps. It was not tested against the authors' software, so it is stated only as a possibility.

A second alternative is a weighted denominator. The text does not say whether the Table 1 counts are weighted, so a weighted percentage could differ from an unweighted one. The unweighted recomputation matches the printed values in all Table 1 category shares except the three cells noted above.

The regression checks test only containment and the algebra implied by the printed interval. They do not test the printed double-asterisk significance levels against the paper's own cluster-robust variance, because that variance cannot be rebuilt from the published table.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four checks: two contingency checks on the Table 1 education and wealth distributions, and two regression-consistency checks on the Table 2 girl child marriage coefficients. It does not cover the Table 1 p-value footnote (p below 0.001 for each variable), which depends on clustered standard errors that are not reproducible from published counts. It does not cover the asterisk-level p-values beyond the containment and interval algebra described above.

Table 3 was not checked. Panel 1 prints one value per row under column headers for two different thresholds, and its confidence intervals are printed to two decimals as "(0.34, 0.34)" and "(0.38, 0.38)", which have zero width at that precision. The layout is ambiguous, so these values were not used. The Results prose was not checked against the tables beyond the quotes listed above. The Table 1 median and mean rows (age at marriage, age gap, education gap) were not recomputed, because only published medians and means are available. The supplementary files in the cached record were not analyzed.

The discrepancies noted in the forensic section are recorded here as observations. They were not counted as checks and do not change the verdict. Their scope is limited to the printed rounding of three shares in Table 1.
