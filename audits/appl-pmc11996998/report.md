# Audit Report: What drives parents' use of air quality indexes during wildfire smoke events: predictors of index knowledge, frequent checking, and following health guidance

- Work ID: `appl-pmc11996998`
- Track: `applied-econ`
- DOI: `10.1007/s11111-025-00491-w`
- PMCID: `PMC11996998`
- Journal: Population and environment

## Target Work & Canonical Source Anchors

- `pmc_pmc11996998` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11996998&retmode=xml` (SHA-256: `5c4b51d3527bf2fbbc0a929da1dc97e20acf2cd449f3922b8b8510acb922ded4`)

The target is a cross-sectional online survey of parents or guardians of children aged 18 or younger, fielded in July and August 2023 in California, Oregon, Washington and British Columbia. The stated total is n = 2100, with California 539, Oregon 524, Washington 537 and British Columbia 500. The study reports three dependent variables, knowledge of where to check air quality index information, frequency of checking during wildfire season, and adherence to health messages about reducing outdoor activity. Binary and ordinal logistic models with three nested specifications (Models 1 to 3) are reported in Tables 2 to 4. The Online Appendix (Figure A1 and the regional demographic comparisons) was not downloaded, so nothing in it was examined.

## Audited Claims & Verbatim Quotes

The audit covered four groups of printed statements. The first group is the ten blocks of Table 1, which carry a printed total of n = 2100 ("Survey participant characteristics (n = 2100)"). The second group is three count-and-percentage sets in the results text, for example "76%, n = 1600", with counts 1600, 362 and 138 of 2100, the checking frequencies 971, 399, 103 and 127 of 1600, and the adherence counts 1386 and 214 of 1600. The third group is the confidence-interval arithmetic of every odds ratio and intercept in Tables 2 to 4. The fourth group is the text's significance and median-income statements, which are not numeric checks and are discussed under falsification.

The sealed discrepancy is the Model 3 row of Table 3 for bachelor's degree, printed as "Bachelor’s degree (vs. less than bachelor’s degree) 1.36 [1.11, 1.68] 1.21 [0.63, 1.52]". The printed odds ratio is 1.21 and the printed 95% interval is 0.63 to 1.52.

## Deterministic Forensic Verification

Rows run: 14 checks were run and sealed. Ten check the Table 1 blocks (age, gender, household income, education, ethnicity, parent or child health condition, prior smoke-related health impact, wildfire smoke risk perception, local air quality perception, and risk avoidance). Each block's counts sum exactly to 2100, and the printed percentages reproduce at the printed decimal under half-up rounding. Those blocks contain 38 count cells and 36 numeric percentages. Three further checks cover the results-text sets. They contain 9 numeric percentages, and every set sums to its printed denominator (2100 or 1600). In total, 45 printed percentages were tested and all reproduce. The sealed discrepancy is the one check that failed.

Printed values, derived values and figure values are kept apart. The counts and percentages above are printed. The sums, the percentages recomputed from them, and the log-scale midpoints are derived by the audit. No value was read off a figure image.

The odds-ratio check ran the midpoint kernel on 113 rows of Tables 2 to 4 that have positive bounds, including intercept rows. One row failed (sealed). Two intercept rows with a lower bound printed as 0.00 cannot be tested on the log scale. Near-threshold rows, with asymmetry statistics below the kernel's 0.35 threshold, are Table 2 Model 2 other gender (2.26 [0.71, 10.13], statistic 0.25), Table 3 Model 2 other gender (4.89 [1.58, 21.51], statistic 0.26) and Table 4 Model 2 other gender (2.16 [0.57, 14.27], statistic 0.34). These rows are not sealed. Their category has 26 respondents, and the paper does not name its interval method.

Derived, not sealed. Two checks were run by hand. First, the results-text percentages for prior smoke-related health impacts by jurisdiction (Figure 3a) reproduce as whole counts of the jurisdiction samples: British Columbia 55.20% of 500 is 276, California 59.93% of 539 is 323, Oregon 72.33% of 524 is 379, and Washington 65.92% of 537 is 354. The printed standard errors match the binomial form sqrt(p(1-p)/n) for those counts. Second, for Table 2 Model 1 and Table 4 Model 1, the printed predicted probabilities and standard errors imply analysis sizes through SE = sqrt(p(1-p)/n). For Table 2 Model 1 these are about 484 (British Columbia), 528 (Washington), 503 (Oregon) and 528 (California), summing to about 2043 against the printed 2044. For Table 4 Model 1 they are about 328, 418, 398 and 424, summing to about 1567 against the printed 1568. These values are consistent with the printed totals within rounding, but they are derived and were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed row, the printed odds ratio is 1.21 and the printed interval is 0.63 to 1.52. On the log scale the midpoint of the interval is exp(mean of ln 0.63 and ln 1.52), which equals 0.979. The printed ratio therefore sits 0.23 above that midpoint. Under half-unit rounding of both interval limits, the midpoint lies between 0.973 and 0.984, and the printed ratio's own rounding range (1.205 to 1.215) does not reach it. The gap is therefore not a rounding effect.

Two counterfactual values would reproduce the printed ratio. A symmetric interval around 1.21 with the upper limit at 1.52 would have a lower limit of 0.963. A symmetric interval with the lower limit at 0.63 would have an upper limit of 2.324. The kernel's asymmetry statistic is 0.945 standard errors on the log scale, against a flag threshold of 0.35. Every other Model 3 row in Tables 2 to 4 is symmetric within rounding, which is the pattern a Wald-type interval produces.

## Falsification Checks & Alternative Explanations

The first benign alternative is an interval method that is asymmetric by design, such as profile likelihood. The paper does not name an interval method. Rerunning the kernel with the asymmetric-method flag set to true clears the row by construction. That rerun is recorded here, but this is not a non-finding on the list the audit accepts (rounding, footnoted denominators, or unstated degrees of freedom). The finding therefore stays sealed. The argument against this alternative is that the other Model 3 rows are symmetric, so a profile method would have to apply to this one row only.

The second alternative is transcription. One printed bound, or the odds ratio itself, could differ from the source table. The audit cannot tell these apart without the source data. The printed numbers do not state which is correct.

Text statements that were not sealed, each with its reason:

1. Results text gives the median household income bracket as "$80–89,999 CAD/USD". Table 1 has no $80,000–89,999 bracket, and its counts (570 below $50,000, 1506 through $69,999, of 2033 respondents who reported income) place the median in the $50,000–69,999 bracket. No kernel tests a median bracket, so this is reported, not sealed.
2. Results text says prior smoke-related health impacts "significantly predicted higher frequency of checking" in Model 3. The printed Model 3 odds ratio is 1.22 with interval 0.97 to 1.55, which includes 1. No p-value is printed, and no kernel tests significance wording, so this is reported, not sealed.
3. Results text says Washington adherence was "significantly more likely" than British Columbia in Model 1 (odds ratio 1.59, interval 1.07 to 2.37). A later sentence gives the Tukey-adjusted comparison of the same pair as p = 0.100. The unadjusted interval and the adjusted comparison answer different questions, so this is reported, not sealed.
4. Table 2 n = 2044 and Tables 3 and 4 n = 1568 are printed without per-variable missingness, so the analysis samples cannot be reconstructed.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic only: Table 1 block sums and percentages, the results-text count sets, and the confidence-interval arithmetic of the odds ratios and intercepts in Tables 2 to 4. Respondent-level data were not retrieved, so no model was refitted, no Tukey comparison was recomputed, and no predicted probability was reproduced directly. The Online Appendix was not downloaded. The overall verdict is FINDING_CONFIRMED on one kernel failure, with headline impact recorded as does_not_affect_headline, because the row is a Model 3 coefficient that the results text does not discuss and the abstract does not rely on it. The finding rests on the paper not naming an asymmetric interval method; if one had been used for this row alone, the row would be explained.
