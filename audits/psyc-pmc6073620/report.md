# Audit Report: Psychosocial Correlates of Food Addiction and Its Association with Quality of Life in a Non-Clinical Adolescent Sample.

- Work ID: `psyc-pmc6073620`
- Track: `psych-behavior`
- DOI: `10.3390/nu10070837`
- PMCID: `PMC6073620`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target is a 2018 Nutrients paper reporting food addiction prevalence and its psychosocial correlates in 593 Chinese adolescents aged 13 to 17 years. The paper prints three tables and no figures. The canonical source is the PMC JATS XML record for PMC6073620, fetched from the NCBI efetch endpoint and cached with SHA-256 `5834fbe708bf545092da67e0d99743801d6613c9761f26b1722e202b58729f63`. The editorial metadata in the cached record lists received 2018-06-06, accepted 2018-06-26, and published 2018-06-28. The precheck found no supplement files, no trial registration numbers, no linked code repositories, and no newer published version.

The printed sample counts used in this audit are 593 total, 41 with food addiction, and 552 without. The printed prevalence is 6.91 percent. Each of these values was checked against the printed counts: 41 divided by 593 is 6.914 percent, which rounds to the printed value.

## Audited Claims & Verbatim Quotes

Four groups of printed values were audited. The first is the Table 1 p-values for three categorical comparisons between the food addiction and non-food-addiction groups, plus the alcohol-history comparison. The second is the Table 2 crude odds ratio for depression and the adjusted odds ratio for depression. The third is the Table 1 total, food addiction, and non-food-addiction mean and SD for SDQ total difficulties. The fourth is the abstract prevalence.

The methods state which tests were used. The verbatim sentence is: "Categorical variables were compared using Pearson’s chi-square test or Fisher’s exact test, as appropriate." The continuous comparison is described as: "Continuous variables were compared using the independent-samples t test." The table footnotes assign the tests: footnote b is Pearson's chi-square and footnote c is Fisher's exact test.

The Table 1 depression row reads: "Depressed 165 (27.8) 20 (48.8) 145 (26.3) 0.002 b". The Table 2 depression row reads: "Depressed 165 (27.8) 2.67 (1.41, 5.08) ** 2.58 (1.32, 5.05) **". The abstract reads: "The prevalence of food addiction was 6.91% in our sample."

## Deterministic Forensic Verification

Seven checks were run with the `contingency`, `table_ratio_and_subgroup` kernels. All seven returned REPRODUCED_CLEAN with no anomaly.

The three `contingency` checks used the printed 2 by 2 counts, with rows for food addiction and non-food-addiction and columns for the outcome and its complement. For depression, the counts were 20 and 21 for food addiction and 145 and 407 for non-food-addiction. The kernel's uncorrected Pearson chi-square p-value was 0.00191, which rounds to the printed 0.002. The Yates-corrected value (0.00347) and the Fisher value (0.00338) do not round to 0.002, so the printed p-value matches only the uncorrected test. The same pattern held for low self-esteem (uncorrected 0.00223 against printed 0.002) and for loneliness (uncorrected 0.01197 against printed 0.012).

The alcohol-history check (footnote c) used counts 2 and 39 against 10 and 542. The two-sided Fisher p-value is 0.19855, which rounds to the printed 0.199. The uncorrected chi-square value (0.17850) does not match, which is consistent with the footnote's choice of the exact test for sparse cells.

The two `log_ratio_ci_midpoint` checks tested whether each printed interval is symmetric on the log scale around its odds ratio. For the crude depression odds ratio of 2.67 (1.41, 5.08), the geometric midpoint of the printed bounds is 2.676. Its endpoint rounding bounds allow values from about 2.670 to 2.682, so the printed odds ratio is inside the tolerance. For the adjusted odds ratio of 2.58 (1.32, 5.05), the geometric midpoint is 2.582. Neither check flagged an anomaly.

The `subgroup_weighted_mean_conservation` check used the subgroup values 13.2 (SD 6.8, n = 41) and 8.9 (SD 5.6, n = 552) against the printed total of 9.2 (SD 5.8, n = 593). The derived weighted mean is 9.197. The derived pooled sample SD is 5.788. The kernel's feasible pooled SD range under rounding is 5.734 to 5.842, which contains the printed 5.8. All values in this paragraph are derived from printed numbers, not from figures.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarises how each printed value was recomputed. Printed counts feed the test statistics, the test statistics are compared with the printed p-values at their rounding bounds, and the printed odds ratios are compared with the odds ratios derived from the same counts.

For the depression comparison, a printed p-value of 0.002 means a true value in the interval 0.0015 to 0.0025. The uncorrected chi-square p-value of 0.00191 falls inside that interval. The Yates value of 0.00347 falls outside it. No cell count in the table was changed to test sensitivity, because the counts themselves reproduce the printed percentages, and no alternative counts were proposed.

For the crude odds ratio of 2.67, the derived value is 2.6732 with a Woolf 95 percent interval of 1.4081 to 5.0751. Each printed value (2.67, 1.41, and 5.08) is reproduced by rounding the derived values 2.6732, 1.4081, and 5.0751. For the self-esteem and loneliness crude odds ratios, which were computed but not entered as kernel checks, the derived values are 2.8641 (1.4216, 5.7704) and 2.3437 (1.1863, 4.6303). These also round to the printed values.

The adjusted odds ratios were not re-estimated. The adjusted models include covariates whose values are not printed, so only the interval symmetry of the printed adjusted odds ratio was tested. No value that would have reproduced a printed adjusted estimate was derived, because the covariate matrix is not available.

## Falsification Checks & Alternative Explanations

Each check was tested against the most likely benign explanations. For the chi-square and Fisher checks, the first alternative is a different test variant, such as Yates correction, which the kernel tests explicitly. For the three chi-square comparisons, the printed p-values matched only the uncorrected Pearson variant named in footnote b. For the alcohol comparison, the printed value matched only the Fisher variant named in footnote c. A reader could argue that Yates correction was applied and the printed value was rounded differently, but the Yates values differ from the printed values by more than the rounding tolerance.

The second alternative is a transcription error in the table. The percentages in the depression, self-esteem, loneliness, female, and alcohol rows were checked against the counts and match at one decimal place. The row totals sum to the printed sample sizes.

The third alternative is that the odds ratio intervals were computed on a different scale. The derived Woolf intervals on the log scale reproduce the printed crude intervals, so the printed intervals are consistent with the stated method.

The fourth alternative is that the subgroup mean and SD were computed on a different sample. The printed subgroup sizes sum to 593, which matches the printed total. The weighted mean and pooled SD are consistent with the printed total within rounding.

The methods quote for the three chi-square checks and the Fisher check is the sentence beginning "Categorical variables were compared using Pearson’s chi-square test". The methods quote for the odds ratio checks is the sentence beginning "The correlations of food addiction (dependent variable)", and the methods quote for the subgroup check is the sentence beginning "Continuous variables were compared using the independent-samples t test". No benign explanation was found for any recomputed value.

## Limitations & Scope of Verdict

This verdict covers the printed Table 1 and Table 2 values, the abstract prevalence, and the printed means and SDs that could be recomputed from printed counts. It does not cover the adjusted regression models, the quality-of-life analyses, or the Results text beyond the quoted sentences. The adjusted odds ratios and their p-values were not re-estimated because the covariate data are not printed.

Two discrepancies were observed and not counted. The Results text gives the mean age as 15.0 plus or minus 1.5 years, while Table 1 prints 15.0 plus or minus 1.4 years for the total sample. Table 2 prints the conduct-problems crude odds ratio with a comma as the decimal separator ("1,14"), which was read as 1.14. Neither affects a recomputed value.

The printed values were read from the JATS XML table markup. No figure images were used, because the paper contains none. Derived values are the odds ratios, percentages, weighted means, and pooled SD calculated in this audit. The verdict is limited to arithmetic consistency with the printed numbers and does not assess the study design, the measurement instruments, or the choice of covariates.
