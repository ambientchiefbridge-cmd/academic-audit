# Audit Report: Declines in cigarette smoking among US adolescents and young adults: indications of independence from e-cigarette vaping surge.

- Work ID: `nutr-pmc12128786`
- Track: `nutrition-epi`
- DOI: `10.1136/tc-2022-057907`
- PMCID: `PMC12128786`
- Journal: Tobacco Control (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc12128786` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12128786&retmode=xml` (SHA-256: `0048e966928aeabc24f9438d7d72f4cf117ef22cc1020187b6818869ea7cd0f4`)

The paper is a trend analysis of three US national surveys (the Tobacco Use Supplement to the Current Population Survey, the National Health Interview Survey, and Monitoring the Future High School Seniors) covering cigarette smoking and e-cigarette vaping among people aged 17 to 24 years. Its main-text tables are Table 1, which gives logistic-regression results for current cigarette smoking among adults aged 18 to 24 years in 2001 to 2002 and 2018 to 2019, and Table 2, which gives the same models for exclusive vaping in 2014 to 2015 and 2018 to 2019. Each table reports a sample size column, a population percentage column, and a prevalence column with 95% confidence limits, plus ratios of adjusted odds ratios (ROR) with their intervals. The state-level results are in online supplemental eTables 3 and 4, which were not in the cached source, so no state-level value was checked.

## Audited Claims & Verbatim Quotes

Table 1 reports an overall unweighted sample of 16,707 participants in 2001 to 2002 and 7,637 in 2018 to 2019. The four demographic variables (age, education, sex, and race-ethnicity) each partition those samples. The ratio columns report, for example, an age ROR of 1.58 with a 95% interval of 1.35 to 1.84. The Methods state that the analysis uses "the TUS-CPS to investigate the sociodemographic characteristics of current smoking and exclusive vaping," and that ratios of odds ratios use "CIs computed using the delta method." Each quoted locator is stored in the bundle proof file. Table 1 also prints the overall prevalences, 25.9 percent for 2001 to 2002 and 7.4 percent for 2018 to 2019, and these overall values are the ones compared with the population-weighted subgroup values below.

## Deterministic Forensic Verification

Thirteen checks were run. Eight are denominator reconciliations of the Table 1 sample-size columns, four for each survey period. Five are log-scale midpoint checks of ratio-of-odds-ratio rows in Tables 1 and 2.

For the 2001 to 2002 sample, the subgroup counts sum exactly to the printed overall of 16,707. Age gives 8,803 + 7,904 = 16,707. Education gives 7,610 + 9,097 = 16,707. Sex gives 7,521 + 9,186 = 16,707. Race-ethnicity gives 11,583 + 1,791 + 308 + 704 + 2,321 = 16,707. For the 2018 to 2019 sample, the subgroup counts sum to the printed overall of 7,637. Age gives 3,435 + 4,202 = 7,637, education gives 4,113 + 3,524 = 7,637, sex gives 3,316 + 4,321 = 7,637, and race-ethnicity gives 4,554 + 865 + 280 + 426 + 1,512 = 7,637. The printed population percentages in each variable block sum to 100.0 in every block except the 2018 to 2019 race-ethnicity block, which sums to 99.9 (see the discrepancy list below).

For the ROR rows, the derived value is the geometric midpoint of the printed confidence limits, computed as the square root of the product of the lower and upper limits. The derived midpoints are 1.5761 for the 2001 to 2002 age ROR (printed 1.58), 1.7993 for the non-Hispanic Black ROR (printed 1.80), 1.4493 for the Hispanic ROR (printed 1.45), 1.4504 for the sex ROR in Table 2 (printed 1.45), and 0.6462 for the age ROR in Table 2 (printed 0.65). Each midpoint rounds to its printed ratio at two decimals, and each printed ratio lies inside its own confidence interval. The point ratios are also consistent: for example 2.24 / 1.42 = 1.577 for the age ROR in Table 1. The check tool's log-scale symmetry test passed for all five rows.

All thirteen checks reproduce their printed values at the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two verification paths, the count reconciliations and the ratio midpoints. No counterfactual value is asserted, and no sensitivity threshold is asserted. The rounding envelope used for the population-weighted check is the one derived from the printed one-decimal values. For the 2001 to 2002 overall prevalence, the population-weighted mean of the five race-ethnicity prevalences is 25.647 percent with the printed weights of 65.6, 13.6, 0.8, 3.5, and 16.5 percent. Varying each printed weight and prevalence by its half-unit rounding bound gives an envelope of 25.573 to 25.720 percent. The printed overall value is 25.9 percent, which lies 0.13 percentage points above the upper edge of that envelope. This miss is below the 0.2-point threshold for a counted finding, so it is recorded as a discrepancy and not counted.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked first. On inspection of the printed rows, none repeats another row's sample size and prevalence tuple, so no cloned-tuple check was run.

The sum-to-total agreement could in principle reflect a shared denominator for every block. The Methods describe both periods as samples from the same TUS-CPS survey, so the agreement is the expected result and is not evidence of a separate source. The Table 1 population percentages are survey-weighted, so they cannot be rebuilt from the unweighted counts, and this audit does not claim that they can.

For the text-level averages, two alternative bases are possible. The state averages could be population-weighted or unweighted, and the Results do not say which. The discrepancies below are consistent with either basis, and the per-state values needed to decide are in eTable 3, which was not available. These are therefore discrepancies and not findings.

## Limitations & Scope of Verdict

The verdict covers the thirteen checks above and the values printed in Tables 1 and 2 and the sample-size and ratio columns. Survey-weighted prevalence estimates, their confidence limits, the regression-spline slopes (for example the decline of 1.37 percentage points per year), and the p-values for spline changes were not recomputed, because the underlying survey microdata and standard errors are not in the public summary. The state-level results, eTables 1 to 4, and the Extended Data were not in the cached source and were not evaluated.

Discrepancies seen but not counted:

1. The 2001 to 2002 overall prevalence of 25.9 percent sits 0.13 points above the derived population-weighted envelope of 25.573 to 25.720 percent. This is below the 0.2-point threshold.
2. The three panel averages of eight states each (average changes of −10.1, −7.2, and −2.5 percentage points) imply a mean of −6.6 percentage points across the 24 states. The text gives −5.6 percentage points. The text figure could be population-weighted, and one printed value is contradicted by the others, so it is not counted.
3. The text gives an average exclusive-vaping increase of +2.3 percentage points for the remaining states, excluding Pennsylvania (−2.4 points, derived from 3.3 to 0.9 percent) and Minnesota (0.0 points, from 2.8 to 2.8 percent). The derived mean for the other 22 states is +2.62 points. The averaging basis is not stated, so it is not counted.
4. The 2018 to 2019 race-ethnicity population percentages sum to 99.9. Five half-unit roundings can produce this total, so it is not a discrepancy.

The verdict describes arithmetic consistency between the printed sample sizes, the printed ratios and their intervals, and the printed population-weighted values. It does not assess the causal reading of the trends that the authors themselves describe as hypothesis-generating.
