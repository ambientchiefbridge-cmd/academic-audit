# Audit Report: Autonomous artificial intelligence for diabetic eye disease increases access and health equity in underserved populations

- Work ID: `appl-pmc11263546`
- Track: `applied-econ`
- DOI: `10.1038/s41746-024-01197-3`
- PMCID: `PMC11263546`
- Journal: npj Digital Medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC11263546 (`pmc_pmc11263546`), the cached copy from which every quote in this bundle was extracted with `desk.py quote`. The paper compares Johns Hopkins primary care sites that switched to an autonomous AI system for diabetic eye disease (DED) testing ("AI-switched") with sites that did not ("non-AI"), in 2019 and 2021. The XML carries two tables. Table 1 gives patient demographics with counts, column percentages and chi-squared p-values for each site type in each year. Table 2 gives subgroup adherence rates and their changes with 95% confidence intervals.

Prior scrutiny: Crossref lists an author correction dated 2024-08-23 (DOI `10.1038/s41746-024-01229-y`), and the PMC record carries a change-history entry for the same date. This audit verified the PMC full text as published. The text of the correction was not retrieved or compared in this run, so the audit does not say what it changed.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 demographic counts, the column percentages, the column totals, and the chi-squared p-values for each breakdown. The Methods sentence that names the test is quoted in every check's `falsification_checks.methods_quote` field: categorical and binary variables were compared using chi-squared tests, with no further specification. Each check's `source_locator` and `additional_locators` are verbatim spans of the Table 1 block returned by `desk.py quote`, one span per printed row, plus the Total patients row and the header row that carries the p-values.

The Table 2 changes are described in the Methods as Poisson regression models with a generalized estimating equation framework and propensity score weighting. Those model outputs are not recomputed here.

## Deterministic Forensic Verification

Fourteen contingency checks were sealed: seven breakdowns (gender, age, race, ethnicity, preferred language, insurance coverage, national area deprivation index) in each of two years. Each check uses the printed counts as a table with one row per category and one column per site type, reconciles the column sums to the printed Total patients row, recomputes each printed column percentage against its column total, and recomputes the chi-squared p-value. All 14 checks passed, and the verdict is REPRODUCED_CLEAN.

The Methods do not name a continuity correction. For the four two-category breakdowns (gender, age, language), the printed p-values match the Yates-corrected chi-squared value and not the uncorrected value. For example, the 2019 age p-value is printed as 0.015; the Yates value is 0.0146 and the uncorrected value is 0.0139. Those checks therefore use `chi2_yates`. The multi-category breakdowns use the uncorrected chi-squared test. This choice is an assumption recorded in each check's test_method.

Values are labelled as follows. Counts, percentages, totals and p-values are printed. The percentages are re-derived by this audit from counts and totals, and the chi-squared p-values are derived by this audit with SciPy. No value was read off a figure image.

![Schematic of the Table 1 recomputation pipeline](diagrams/mechanism.svg)

Ten printed percentages miss their rounding interval by less than 0.03 points. They were left out of the checks and are recorded here as discrepancies not counted, following the routine's rule for misses under 0.2 point. The items are: race, American Indian or Alaska Native, AI-switched 2019 (25 of 5505, exact 0.454, printed 0.4); ethnicity, Hispanic or Latino, AI-switched 2021 (159 of 5580, exact 2.849, printed 2.9); ethnicity, Hispanic or Latino, non-AI 2021 (594 of 12010, exact 4.946, printed 5.0); ethnicity, Unknown, non-AI 2021 (392 of 12010, exact 3.264, printed 3.2); insurance, Military, AI-switched 2019 (339 of 5505, exact 6.158, printed 6.1); insurance, Medicare Advantage, non-AI 2019 (285 of 12169, exact 2.342, printed 2.4); insurance, Self-Pay, AI-switched 2019 (64 of 5505, exact 1.163, printed 1.1); insurance, Medicare Advantage, AI-switched 2021 (243 of 5580, exact 4.355, printed 4.3); insurance, Self-Pay, non-AI 2021 (105 of 12010, exact 0.874, printed 0.8); and national area deprivation index, 2nd quartile, non-AI 2019 (3453 of 12169, exact 28.375, printed 28.3). The largest miss is 0.025 points.

Geography was not sealed. Its two printed rows (metropolitan and micropolitan) do not sum to the printed totals: the gaps are 1, 11, 1 and 7 patients by column. The Methods list small town and rural categories that are not printed, so the printed rows are not a complete partition. The geography p-values (0.130 and 0.405) therefore cannot be recomputed from printed cells and are not counted.

The sum reconciliations for the other six breakdowns are exact in every column. For each breakdown, the printed categories sum to the printed Total patients row (5505, 12169, 5580 and 12010 for AI-switched 2019, non-AI 2019, AI-switched 2021 and non-AI 2021).

## Counterfactual Mechanism & Sensitivity Analysis

No finding was confirmed, so no counterfactual summary is sealed. The Table 1 checks test printed counts against printed totals, which leaves no alternative denominator to test.

Two sensitivities were examined. First, the choice of continuity correction moves the two-category p-values by up to 0.014 (age, 2021), and each printed p-value matches under the chi2_yates variant used here. Second, the Table 2 changes were compared with raw differences between printed rates. The raw differences differ from the printed changes by 0.1 to 0.6 points in every row examined (for example, AI-switched overall: 46.1 to 54.5 gives +8.4, printed +8.8). That pattern is what the model-based changes described in the Methods would produce, so it is not counted as a discrepancy.

The overall adherence rates in the Results text were checked as raw weighted means of the two site-type rates, using the printed Total patients row as weights. For 2019, (5505 times 46.1 plus 12169 times 40.4) divided by 17674 is 42.18, which rounds to the printed 42.2. For 2021, (5580 times 54.5 plus 12010 times 40.3) divided by 17590 is 44.81, which rounds to the printed 44.8. These two values were not counted as checks. The sibling breakdowns of Table 2 were not run through the same weighted-mean test, and the weights are an assumption that the adherence denominators equal the Table 1 totals.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a chi-squared mismatch is the continuity correction. Because the Methods do not state one, the audit tested both variants and used the one that reproduces the printed p-value at its printed precision. Where the uncorrected value would also round to the printed value, the check is equally valid under either choice. No check depended on a choice that the paper excludes.

The ten percentage misses are all below 0.03 points, which may reflect a different rounding or truncation convention in the source. The audit did not determine their cause. A different denominator, such as the number of patients eligible for DED testing rather than the total, was not tested because the paper does not state one and the printed percentages reproduce under the printed totals for every other row.

The primary result, a 7.6 percentage point greater increase at AI-switched sites, is a model output. Alternative model specifications could move it, and the audit did not attempt to reproduce it because the model inputs are not printed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the printed numerical consistency of Table 1 only: fourteen contingency checks. It makes no claim about the Table 2 model estimates, the propensity-weighted analysis, the Results text beyond the weighted overall rates above, the supplementary file (not downloaded or inspected in this run), the correction notice's content, or the causal interpretation of the AI deployment. The geography breakdown and the mean income values quoted in the Results text were not verified.

The verdict describes the PMC version of the paper. Because a correction is recorded for this article, the reader should compare the PMC text against the publisher's corrected version before relying on any single number. The audit reports consistency only and makes no statement about intent.
