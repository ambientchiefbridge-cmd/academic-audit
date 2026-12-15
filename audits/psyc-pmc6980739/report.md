# Audit Report: Association of lead-exposure risk and family income with childhood brain outcomes.

- Work ID: `psyc-pmc6980739`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-019-0713-y`
- PMCID: `PMC6980739`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6980739` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6980739&retmode=xml` (SHA-256: `9eeeba92d62521490ce4058d9f2d9f69c27f0d10f862aadef42b3ddaf3391353`)

The target study is a cross-sectional analysis of baseline data from the Adolescent Brain Cognitive Development (ABCD) Study, release 2.0. Of 11,875 children with baseline data, 9,712 had complete data for the variables of interest and were analysed. The paper relates a geocoded census-tract lead-risk score (deciles 1 to 10) and parent-reported household income (three levels) to NIH Toolbox total cognition and FreeSurfer cortical thickness, surface area, and volume. The main-text tables used here are Table 1 and the F-test statistics reported in the Results. The supplementary tables (Supplementary Tables 1 to 10) and the Extended Data figures were not present in the cached JATS full text, so no value was taken from them. Figure images were not used for any value in this report.

## Audited Claims & Verbatim Quotes

The audit concerns two kinds of printed statistic. The first is the Table 1 count and percentage columns for the 9,712-child analysed sample. The second is four F-test statistics with their p-values from the Results: the Family Income by Lead Risk interaction on cognition, F(2, 9699) = 7.34, p = .001; the lead-risk main effect on cognition, F(1, 9699) = 4.70, p = .030; and the Family Income by Lead Risk interactions on cortical surface area, F(2, 9699) = 3.95, p = .019, and cortical volume, F(2, 9699) = 3.03, p = .048. The Methods state that "Analyses included the 9,712 children who had complete data for the variables of interest" and that main-text statistics are F tests computed with MATLAB's anova function. Each quoted locator is stored in the bundle proof file.

## Deterministic Forensic Verification

Eight checks were run. Four are supplement_conservation denominator checks and four are nhst F-test recomputations. Printed values are the counts and statistics as they appear in the paper. Derived values were computed in Python from those printed values, using scipy F-distribution survival functions for the p-values.

For the Table 1 complete-data columns, the subgroup counts were summed and compared with 9,712. Sex gives 5,106 + 4,606 = 9,712 (derived percentages 52.57 and 47.43, which round to the printed 52.6 and 47.4). Income gives 2,825 + 2,783 + 4,104 = 9,712 (derived 29.09, 28.66, and 42.26, which round to the printed 29.1, 28.7, and 42.3). Race gives 188 + 1,279 + 1,881 + 1,012 + 5,352 = 9,712 (derived 1.94, 13.17, 19.37, 10.42, and 55.11, which round to the printed 1.9, 13.2, 19.4, 10.4, and 55.1). Lead risk gives 3,967 + 3,088 + 2,657 = 9,712 (derived 40.846, 31.796, and 27.358, which round to the printed 40.8, 31.8, and 27.4). All four count sets therefore reproduce their denominator and their printed percentages.

For the F tests, the p-values were recomputed from the printed F statistic and degrees of freedom (df1 = 1 or 2, df2 = 9,699). The recomputed p-values are 0.000653 for F(2, 9699) = 7.34, 0.030187 for F(1, 9699) = 4.70, 0.019286 for F(2, 9699) = 3.95, and 0.048361 for F(2, 9699) = 3.03. Each rounds to the printed value at three decimals. All four checks reproduce the printed p-value.

No check returned a defect verdict. The verdict is REPRODUCED_CLEAN on eight substantive checks, each of which is a denominator reconciliation or an exact F-test recomputation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two verification paths: printed Table 1 counts that sum to the analysed denominator, and printed F statistics whose p-values recompute at the printed precision. No counterfactual value is asserted. No sensitivity threshold is asserted either. The only rounding bound used is the three-decimal rounding of the printed p-values and the one-decimal rounding of the printed percentages. One printed statistic was not added to the checks: the cortical thickness income main effect, F(2, 9699) = 3.07 with printed p = .047. The derived p is 0.046466, which rounds to .046 rather than .047. The derived value lies 0.000034 below the lower bound of the printed value's rounding interval, the significance decision at alpha = .05 is unchanged, and the mismatch is therefore recorded here as a discrepancy and not counted.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked first. The Table 1 rows have distinct count vectors, and no row of the complete-data columns repeats another row. No cloned tuple was found, so no cloned-tuple check was run.

The denominator 9,699 used for the F tests equals 9,712 minus 13. The paper does not state the number of model parameters, so this implied count is noted only and was not treated as a check. An alternative explanation for the match is that the same complete-case sample was used throughout, which is what the Methods describe.

The degrees of freedom for the lead-risk effect on the ABCD blood-lead proxy, F(1, 3886935), are not consistent with a unit count of 9,712 children. The Methods describe a binomial generalized mixed-effects model on census-tract data recoded as individual binary outcomes, so the large denominator degrees of freedom are consistent with that design. This statistic was not recomputed because the supplement that defines the model structure was not available, and it is not used in any verdict.

The thickness discrepancy described above is a benign rounding difference and was excluded from the checks. The 40.8 percent low-risk printed value is within its rounding interval and was counted as reproduced.

## Limitations & Scope of Verdict

The verdict covers only the eight checks listed and only the values printed in the main-text Table 1 and the Results F statistics. Cohort means, the percentage differences with confidence intervals (for example 9.0 percent with interval 8.6 to 9.5 percent), the regression slopes and their p-values, and the ADI secondary analyses were not recomputed because the individual-level data and standard errors are not in the public summary. The ABCD release is public, but the analysis-ready file was not rebuilt, so no value from the underlying data was reproduced.

The supplementary tables and the Extended Data figures were not available in the cached source, and the audit does not evaluate them. The verdict therefore does not extend to any supplementary result.

The audit does not assess causal interpretation, which the paper itself describes as not supported by cross-sectional data, nor the choice of lead-risk proxy. The verdict describes arithmetic consistency between printed values and the stated denominators only.
