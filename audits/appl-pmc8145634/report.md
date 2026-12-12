# Audit Report: Influenza Vaccination and COVID-19 Mortality in the USA: An Ecological Study.

- Work ID: `appl-pmc8145634`
- Track: `applied-econ`
- DOI: `10.3390/vaccines9050427`
- PMCID: `PMC8145634`
- Journal: Vaccines

## Target Work & Canonical Source Anchors

The target work is an ecological study that relates county-level influenza vaccination coverage among people aged 65 and older to county-level COVID-19 mortality rates in the United States, using data up to 14 December 2020. The canonical source is the PubMed Central JATS XML record `pmc_pmc8145634`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8145634&retmode=xml` with SHA-256 `3f709aeab3a8e75c6bda2defcf3a5a9e1e8ce4a9da9ba939c7d024e0214b470c`. The paper states that information was available for 3244 counties, and that 2482 counties with at least one confirmed case and no missing covariates were analyzed. The ratio 2482 divided by 3244 is 76.5 percent (derived). The article has no tables in the main text. Its supplementary Table S1 and Table S2 are referenced but were not used in this audit. The text reports 3 figures, and no figure image was read for any value in this report.

## Audited Claims & Verbatim Quotes

The central quantitative claim is that a 10 percent increase in elderly influenza vaccination coverage is associated with a lower county-level COVID-19 mortality rate. The main estimate is the inverse-variance pooled mortality-rate ratio (MRR) from the propensity-score stratified models. The paper also reports tertile, quintile and continuous propensity-score MRRs, and three stratum-specific MRRs. The verbatim sentence that defines the pooling method is "Lastly, we obtained an overall estimate of the association by applying the inverse-variance weighted method to the stratum-specific association estimates." The verbatim results sentence that the audit checked first is "a 5% reduction in the number of deaths from COVID-19 using the PS stratification approach (inverse-variance weighted MRR: 0.95, 95% CI: 0.92-0.98)." The subsequent sentences give the tertile MRR 0.88 (0.86 to 0.92), the quintile MRR 0.91 (0.88 to 0.94) and the continuous MRR 0.88 (0.85 to 0.91). The stratum-specific values are 1.10 (1.03 to 1.17) in the lowest propensity tertile, 0.90 (0.85 to 0.95) in the second, and 0.88 (0.82 to 0.94) in the third. Each of these quotes was extracted with the quote tool and matched the source XML.

## Deterministic Forensic Verification

Seven checks of type `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint` were run on the seven printed ratios, each with two decimals and ratio kind MRR. Each check tests whether the printed ratio sits at the geometric midpoint of its printed confidence interval on the log scale, within half a unit in the last printed digit, and whether any printed p-value contradicts the interval. No p-values are printed in the text, so no decision check was run. All seven checks returned REPRODUCED_CLEAN with no anomaly. The kernel's implied log-midpoint ratios were 0.95, 0.889, 0.91, 0.879, 1.098, 0.899 and 0.878, and its asymmetry z values were 0.031, 0.6237, 0.0323, 0.0334, 0.0624, 0.0545 and 0.0669. These are derived outputs of the kernel.

A pooled-estimate rebuild was also computed outside the kernel because no registered check type covers rate-ratio pooling. Each stratum's log MRR was weighted by the inverse square of a standard error derived from its printed interval, using the usual 1.96 multiplier on the log scale. On the printed stratum values, the rebuilt pooled MRR is 0.9527 with an interval of 0.9193 to 0.9873. The printed 0.95 differs from the rebuilt 0.9527 by 0.0027, and the printed upper limit 0.98 differs from the rebuilt 0.9873 by 0.0073. Both printed values fall inside the rounding corner ranges given in the sensitivity section. This rebuild is labeled as derived and is not counted as a separate kernel check. It assumes Wald-type 95 percent intervals on the log scale, a method the paper does not state.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question is what printed values would have to be for the pooled MRR to fall outside its printed interval. Across all 512 rounding corners of the nine printed stratum numbers (three estimates and two interval limits per stratum), the rebuilt pooled MRR ranges from 0.9344 to 0.9726 and the pooled lower limit from 0.9033 to 0.9374 (both derived). The rebuilt upper limit ranges from 0.9667 to 1.0091 (derived). Because the printed pooled values lie inside these ranges, no rounding corner of the stratum values is needed to reproduce them. The printed 5 percent reduction equals 1 minus 0.95 (derived). Across the rebuild's corner range, the implied reduction runs from about 2.7 percent to about 6.6 percent (derived). This sensitivity range is a rounding-only bound and does not include model uncertainty, which the paper does not report.

## Falsification Checks & Alternative Explanations

The falsification requirement for a clean verdict is a verbatim methods quote, and each check cites the inverse-variance sentence above. The main alternative explanation for a pooled interval that is narrower or wider than expected is a different variance source, such as clustering by state or the model-based standard errors from the quasi-Poisson fit. The paper's stratum intervals are not reproduced from model output here, so this audit cannot distinguish these sources. A second alternative is that the stratum intervals were computed on a log scale with a different multiplier. The stratum 1 result, in which the interval excludes 1.0 with a derived Wald z of about 2.93 on the log estimate, is reported as printed and is not treated as an anomaly. The paper itself describes a heterogeneous effect across propensity strata. The mean county mortality count of 118 with standard deviation 426 printed in the methods was not recomputed, because county-level counts are not in the article.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed ratios, their intervals, and the pooled estimate, within two-decimal rounding. It does not evaluate the confounder adjustment, the choice of propensity-score method, the ecological design, or whether the association is causal. The county data, the supplementary tables, and the quasi-Poisson model output were not available as recomputable inputs, so the regression coefficients, standard errors and balance statistics were not reproduced. The figure images were not read, and no value in this report was taken from a figure. The verdict is REPRODUCED_CLEAN for the printed MRRs and their intervals. It is not a finding about the validity of the study's conclusions.
