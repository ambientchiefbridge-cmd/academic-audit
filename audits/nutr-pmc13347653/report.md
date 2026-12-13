# Audit Report: Prenatal Air Pollution Exposure and Autism Spectrum Disorder in the ECHO Consortium.

- Work ID: `nutr-pmc13347653`
- Track: `nutrition-epi`
- DOI: `10.1021/ehp.6c00106`
- PMCID: `PMC13347653`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

This audit covers a 2026 Environmental health perspectives article that reports associations of prenatal fine particulate matter (PM2.5), nitrogen dioxide and 8-hour maximum ozone with Social Responsiveness Scale scores and parent-reported autism spectrum disorder diagnosis in 8,035 mother-child pairs from the ECHO Cohort. The study design is a multi-cohort observational analysis using quantile regression within census divisions, pooled by meta-analysis, plus logistic regression for diagnosis.

The canonical source is the PubMed Central JATS XML for PMC13347653, retrieved from the NCBI efetch endpoint and recorded with SHA-256 `de2a76fdb4df48a3628c0c4d7e419e733e7a39b9aea93ba300e528d1209428a3` in the bundle source snapshot. Every quotation and number in this report was taken from that file. The supplementary tables (including Supplementary Table S2 and Figure S1) were not part of the cached source, so no value from them is used.

## Audited Claims & Verbatim Quotes

Three rows of Table 1 were audited. Each is a categorical count with a printed percentage. The verified source locators are stored in `proof.json`.

- Educational level: "less than high school 302 (4.3)", "high school degree, GED, or equivalent 808 (11.5)", "some college, associate's degree 1892 (27.0)", "bachelor's degree and above 4014 (57.2)", with "% missing 12.7".
- Urbanicity of residential address in pregnancy: "nonmetropolitan 1079 (13.5)", "metropolitan 6930 (86.5)", with "% missing 0.3".
- Marital status: "single, widowed, or separated 885 (18.1)", "married or living with a partner 4003 (81.9)", with "% missing 39.2".

The table footnote states the denominator rule: "Percentages are calculated based on valid observations and before imputations." That footnote is the methods quotation attached to each check.

## Deterministic Forensic Verification

Printed values are the counts and percentages in Table 1. Derived values are the denominators, which I computed as the sum of the printed category counts (7,016 for education, 8,009 for urbanicity, 4,888 for marital status), and the exact percentages. Rounding intervals were computed for each printed one-decimal percentage as the printed value plus or minus 0.05.

The education row gives exact percentages of 4.3044, 11.5165, 26.9669 and 57.2121. Each lies inside its printed interval. The urbanicity row gives 13.4723 and 86.5277, and the marital status row gives 18.1056 and 81.8944. All seven values lie inside their printed intervals. The denominators implied by the four education percentages, taken together, form the interval [7,011.4, 7,020.4], which contains 7,016. The printed missing-data shares are also consistent with the printed totals: for example, 12.7 percent missing of N = 8,035 implies a valid count between 7,010.5 and 7,018.6, which contains 7,016.

Three discrepancies were observed and are not counted as findings. First, the Hispanic count of 1,241 is printed as 15.5 percent; the exact share over the category sum is 15.4469 percent, a deviation of 0.053 point. Second, the healthy-weight BMI count of 3,437 is printed as 49.5 percent; over the category sum of 6,952 the exact share is 49.439 percent, a deviation of 0.061 point. Third, the race categories sum to 8,034 against a stated N of 8,035. These are below the 0.2 point threshold or are single-subject differences, so they are recorded here only.

Other textual discrepancies were also observed and not counted. The Results paragraph gives medians of 4.05, 11.46 and 6.27 for PM2.5, NO2 and O3 with interquartile ranges of 7.23 to 11.28, 15.21 to 26.67 and 36.86 to 43.13. Each printed "median" lies outside its interquartile range, but each equals the computed interquartile width (4.05, 11.46 and 6.27), which suggests a labeling issue. The psychiatric-history count is printed as 31.68, which is not an integer count. The sample flow does not reconcile on the printed numbers: 8,324 minus the 433 sibling exclusions is 7,891, not 8,035, and 14,158 minus 2,364 and 3,326 is 8,468, not 8,324. Figure S1 would be needed to resolve the flow, and it was not available.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that reproduces the printed percentages is a valid-observation denominator equal to the category sum. If the denominator were the full N of 8,035 instead, the education percentages would be 3.76, 10.06, 23.55 and 49.96, none of which matches the printed 4.3, 11.5, 27.0 and 57.2. The urbanicity percentages under N would be 13.43 and 86.25, and the marital status percentages would be 11.01 and 49.82, against printed values of 13.5 and 86.5 and 18.1 and 81.9. These are computed values, and they show that the printed percentages are not computed over N.

For the Hispanic discrepancy, the count of 1,241 reproduces the printed 15.5 only for denominators between 7,980.7 and 8,032.4. Over N = 8,035 the exact value is 15.4449. The sensitivity therefore depends on the denominator choice, but the discrepancy is below the 0.2 point threshold and is not counted.

No value in this section was read from a figure image. All numbers are printed in Table 1 or computed from the printed counts.

## Falsification Checks & Alternative Explanations

The principal alternative explanation is that the printed percentages were computed over the full N of 8,035 with a different rounding rule. This is ruled out for the three rows checked: under N the education and marital status values differ from the printed values by several percentage points, and no single rounding convention bridges that gap. A second alternative is that the percentages were computed over a subset of participants defined by another variable. The interval of denominators implied by the education percentages, [7,011.4, 7,020.4], is consistent with the category sum and with the printed missing-data share, and the table footnote states that percentages use valid observations. No other subset was identified in the source that would produce the printed values.

A third alternative is that the counts were imputed before tabulation. The footnote states that percentages are computed before imputation, and the printed missing-data shares are nonzero for these covariates, which is consistent with unimputed counts. This explanation is not contradicted by the printed values.

The meta-analytic coefficients (for example PM2.5 beta 0.74, 95 percent CI 0.09 to 1.40; O3 beta 0.83, 95 percent CI 0.05 to 1.61; O3 highest quantile beta 2.19, 95 percent CI 0.06 to 4.32) were not recomputed. Their printed interval midpoints (0.745, 0.83 and 2.19) are consistent with symmetric intervals, but p values for the coefficients were not printed, and the division-level estimates are in the supplement. The heterogeneity statistics (I-squared of 19, 20 and under 1 percent, with heterogeneity p values of 0.28, 0.27 and 0.87) were not recomputed because the number of divisions contributing to each pooled estimate is not printed in the main text.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies only to the three recomputed Table 1 rows and the table footnote. It does not extend to the quantile regression coefficients, the pooled meta-analytic estimates, the heterogeneity statistics or the logistic regression results, which depend on division-level estimates and on supplementary material not in the cached source. The sample-flow arithmetic is unresolved on the printed numbers, and the resolution would require Figure S1. The verdict is not a statement about the validity of the exposure model, the outcome measurement, or the causal interpretation of the associations.

Discrepancies below the 0.2 point threshold, single-subject count differences, and labeling issues are listed in the deterministic verification section and were not counted. All recomputed values are reproducible from the printed counts with the stated denominators.
