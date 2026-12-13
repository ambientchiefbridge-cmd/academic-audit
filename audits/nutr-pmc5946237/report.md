# Audit Report: Testing the Predictive Validity of the Healthy Eating Index-2015 in the Multiethnic Cohort

- Work ID: `nutr-pmc5946237`
- Track: `nutrition-epi`
- DOI: `10.3390/nu10040452`
- PMCID: `PMC5946237`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target is a 2018 Nutrients cohort analysis of the Healthy Eating Index-2015 (HEI-2015) and mortality in the Multiethnic Cohort. The canonical source is the PMC JATS XML record, `pmc_pmc5946237` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5946237&retmode=xml` with SHA-256 `88c9944ffb06ee2df6502171d26cf9984031fb40d5688a3ec4580befeb9e5e5a`. The cached XML contains four tables: Appendix Table A1 (HEI-2015 means by ethnic group and sex), Table 1 (scoring standards), Table 2 (descriptive characteristics by quintile), and Table 3 (hazard ratios for all-cause, cardiovascular disease, and cancer mortality). The reported analysis covers 156,804 participants (70,170 men and 86,634 women) after exclusions. The text reports 51,442 deaths over 17 to 22 years of follow-up. The sample was assembled from the Multiethnic Cohort enrollment of 1993 to 1996.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the quintile 5 versus quintile 1 hazard ratios in the abstract and Table 3, and the group means in Appendix Table A1. The abstract gives 0.79 (0.76, 0.82) for all-cause mortality in men and 0.84 (0.78, 0.91) for cancer mortality in women. Table 3 prints the same values, and the verbatim Table 3 row for men quintile 5 reads "5520 252,489 0.79 (0.76, 0.82) 1924 0.76 (0.71, 0.82)". The women quintile 5 cancer entry reads "1465 0.84 (0.78, 0.91)". The Appendix Table A1 total row reads "Total group 65.0 ± 10.3 70,170 68.8 ± 10.4 86,634". The method sentence for the Cox models reads "modeled separately for men and women through Cox regression". The method sentence for the group comparisons reads "Mean HEI-2015 scores by ethnic group and sex were compared using ANOVA". Each quotation was extracted with the verified quote tool and anchored to its table or section xpath.

## Deterministic Forensic Verification

Four checks were run. Checks 1 and 2 apply the log-scale confidence-interval midpoint test to the men and women quintile 5 hazard ratios. Checks 3 and 4 apply the subgroup weighted-mean conservation test to the men and women rows of Appendix Table A1, using each ethnic group's printed mean and group size and the printed total mean at one decimal.

Printed values are the hazard ratios, confidence limits, group sizes, and total means listed above. Derived values are the midpoints, bounds, and weighted means computed from them. For check 1 the log-scale midpoint of 0.76 and 0.82 is 0.7894, and rounding each printed value by its half-unit at two decimals gives a range of 0.7844 to 0.7944. That range contains the printed 0.79. For check 2 the midpoint of 0.78 and 0.91 is 0.8425, with a range of 0.8375 to 0.8475, which contains the printed 0.84. The implied log-scale standard errors are about 0.0194 for the men comparison and 0.0393 for the women comparison, derived from the printed intervals with a 1.96 multiplier.

For check 3 the men weighted mean is 65.0401 across n = 70,170 (derived). Shifting each subgroup mean by its own half-unit at one decimal gives bounds of 64.9901 and 65.0901, and the printed total of 65.0 has its own interval of 64.95 to 65.05. The two intervals overlap, so the check is clean. For check 4 the women weighted mean is 68.8289 across n = 86,634 (derived), with bounds of 68.7789 and 68.8789, against the printed 68.8 (interval 68.75 to 68.85). Both checks are clean.

Additional arithmetic was run outside the four counted checks. The event counts in Table 3 sum to 51,442 all-cause deaths, 17,662 CVD deaths, and 14,778 cancer deaths across both sexes (derived), which match the totals in the text. The Table 2 quintile sizes sum to 70,170 for men and 86,634 for women. The percentages of ethnic composition by quintile in men were used to rebuild quintile sizes: the implied sizes are shown below with rounding bounds of plus or minus 0.05 percentage points per cell (derived). Every printed quintile size falls inside its bound. The rebuilt sizes sum to 70218.2 against a printed total of 70,170, a difference of 48.2 that is inside the summed row bound of 175.4 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram summarizes the logic of the checks. The printed hazard ratios and their confidence limits are read from Table 3, the log-scale midpoint is recomputed, and the result is compared with the printed point estimate under rounding. The group-mean check follows the same pattern using group sizes as weights. No figure image was read, so no value in this section was taken from a figure.

Sensitivity to rounding is the main counterfactual. The printed point estimates would need to lie outside the rounding-derived midpoint range to produce a mismatch. For the men comparison the range of midpoints is 0.7844 to 0.7944, and 0.79 lies inside it, so no single-value correction is required to reproduce the printed estimate. For the women comparison the range is 0.8375 to 0.8475, and 0.84 lies inside it. For the weighted means, the group-level rounding does not move the total beyond the printed one-decimal tolerance. The printed totals of 65.0 and 68.8 would be reproduced by the derived means of 65.04 and 68.83 under the stated rounding.

Crude event rates from Table 2 and Table 3 are a separate quantity and were not used as a check. Crude mortality per 1000 person-years is 19.85 for men in quintile 1 and 21.86 for men in quintile 5, a crude ratio of 1.102 (derived). For women the crude ratio is 1.204 (derived). These crude ratios are above one, while the adjusted hazard ratios are below one. The difference is expected because the Cox models adjust for age at entry, which is about 4.3 years higher in men in quintile 5 than in quintile 1 according to the printed Table 2 means (56.8 and 61.1 years). The crude ratio therefore does not contradict the printed adjusted estimate, and it was not counted as a defect.

## Falsification Checks & Alternative Explanations

Each counted check carries a methods quotation, as required for a clean verdict. The falsification sought an alternative reading that would make the printed values inconsistent. A first alternative is that the printed hazard ratios are inconsistent with their intervals. The log-scale midpoint test rules this out for both comparisons within rounding. A second alternative is that the Appendix means cannot be produced from the printed group sizes. The weighted means reproduce the printed totals within one-decimal rounding. A third alternative is that the quintile sizes in Table 2 are internally inconsistent. The rebuilt sizes from the ethnic row percentages fall within their rounding bounds.

The check that would be most sensitive to a defect is the men comparison, because its interval is narrowest relative to the estimate. Its implied standard error of about 0.0194 on the log scale is close to the value of about 0.0195 obtained from a crude two-group approximation using death counts of 5,003 and 5,520 (derived). The close agreement suggests the printed interval is consistent with the printed event counts, but this is an approximation and not a proof of the model output.

The method sentences state that the models adjusted for age, body mass index, diabetes, energy intake, ethnicity, education, marital status, smoking, physical activity, and alcohol intake. The recomputation tests only the arithmetic of the printed values. It does not test whether these covariates were correctly specified, whether the proportional hazards assumption held, or whether the ethnicity-stratified supplementary tables agree with the main text. Those questions were outside the scope of a deterministic recomputation.

## Limitations & Scope of Verdict

The verdict covers four arithmetic checks on Table 3 and Appendix Table A1 and the derived rebuilding of Table 2 quintile sizes. Figure 1 and Figure 2 were not read, so nothing in the report depends on figure images. The supplementary tables S1 to S5 referenced in the text were not available in the cache and were not analyzed, so the ethnicity-stratified and component-removal results in the text were not checked. Citation integrity lookups returned HTTP 429 and were not completed, so no retraction or reference check is claimed. Precheck leads were reviewed and none were flagged for fabrication, terminal-digit, or rounding anomalies in the tables.

The verdict is REPRODUCED_CLEAN for the printed quantities that were recomputed. It does not assert that the regression models were correctly specified, that the data were analyzed as described, or that the supplementary results are consistent with the main text. All derived values in this report were computed in a local script from the printed numbers; no value was taken from an external source.
