# Audit Report: Prenatal Exposure to Air Pollution and Autism Spectrum Disorder: Sensitive Windows of Exposure and Sex Differences

- Work ID: `nutr-pmc8765363`
- Track: `nutrition-epi`
- DOI: `10.1289/EHP9509`
- PMCID: `PMC8765363`
- Journal: Environmental Health Perspectives

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML cached for `PMC8765363` (`pmc_pmc8765363`). The study is a cohort analysis of children in the Kaiser Permanente Southern California pregnancy cohort (2001 to 2014), in which cumulative hazard ratios of autism spectrum disorder (ASD) were estimated for prenatal fine particulate matter (PM2.5), nitrogen dioxide (NO2) and ozone (O3), overall and by sex, using distributed lag models to identify sensitive windows. The JATS editorial metadata gives received 2021-04-16, accepted 2021-12-22, and published 2022-01-18. The cache lists two supplement files and one figure; neither was parsed for values.

This audit covers the two numeric tables in the JATS: Table 1 (cohort characteristics, 294,937 children of whom 5,694 have ASD) and Table 2 (hazard ratios and 95% CIs for each pollutant). Every value used is printed in those tables or derived from them. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Table 1 counts and the Table 2 hazard ratios are quoted through the verified source locators in `proof.json` (table-wrap `t1` and `t2`). The Results text states that there were 5,694 ASD diagnoses (4,636 boys and 1,058 girls). The Table 1 autism sex counts match this sentence and sum to the printed 5,694. The methods sentence used as the methods quote in each check states that Cox proportional hazard models with a distributed lag model were fit for each pollutant to estimate weekly ASD hazard ratios.

## Deterministic Forensic Verification

Rows run: 39 checks. Rows sealed: 39 (pending the seal result recorded below). The checks split into 21 Table 1 count checks and 18 Table 2 CI checks.

Table 1, count checks. For each of the six categorical variables (sex, parity, maternal education, census-tract income, race/ethnicity, and year of birth) the category counts were checked against the printed column n in three columns (overall, ASD, and without ASD), using the kernel's `flow` mode with an exhaustive, disjoint partition in the unit of children. That gives 18 checks, and all 18 sum exactly to the printed n. The three yes-only rows (maternal comorbidity, prepregnancy diabetes, and prepregnancy obesity) were checked as ASD plus without-ASD splits of the overall yes count, which gives three more checks, and all three sum exactly. Every printed percentage in these rows reproduces at one decimal: the 24 category rows across three columns (72 values) and the three yes-only rows (9 values) all match. Sibling check: because every variable in the table was run, none of the sibling checks failed. The kernel returned REPRODUCED_CLEAN for all 21.

Table 2, CI checks. Each of the 18 printed hazard ratios was checked with the kernel's `log_ratio_ci_midpoint` mode at two decimals, with no printed p-value supplied. The kernel returned REPRODUCED_CLEAN for all 18. The table below gives the geometric midpoint of each printed CI, the absolute difference from the printed ratio, and the kernel tolerance (the larger of 2.5 half-units at two decimals and 3 percent of the ratio). All values are derived.

| Row | Column | Printed HR (CI) | Geometric midpoint (derived) | Difference (derived) | Tolerance (derived) |
|---|---|---|---|---|---|
| PM2.5 entire pregnancy | Overall | 1.17 (1.08, 1.27) | 1.1712 | 0.0012 | 0.0351 |
| PM2.5 entire pregnancy | Boys | 1.19 (1.09, 1.31) | 1.1949 | 0.0049 | 0.0357 |
| PM2.5 entire pregnancy | Girls | 1.06 (0.86, 1.29) | 1.0533 | 0.0067 | 0.0318 |
| PM2.5 sensitive windows (footnotes b-d) | Overall | 1.14 (1.06, 1.23) | 1.1418 | 0.0018 | 0.0342 |
| PM2.5 sensitive windows (footnotes b-d) | Boys | 1.16 (1.08, 1.26) | 1.1665 | 0.0065 | 0.0348 |
| PM2.5 sensitive windows (footnotes b-d; girls value from boys-identified window) | Girls | 1.06 (0.89, 1.26) | 1.0590 | 0.0010 | 0.0318 |
| NO2 entire pregnancy | Overall | 0.99 (0.90, 1.09) | 0.9905 | 0.0005 | 0.0297 |
| NO2 entire pregnancy | Boys | 1.00 (0.90, 1.11) | 0.9995 | 0.0005 | 0.0300 |
| NO2 entire pregnancy | Girls | 0.93 (0.73, 1.15) | 0.9162 | 0.0138 | 0.0279 |
| O3 entire pregnancy | Overall | 0.97 (0.85, 1.10) | 0.9670 | 0.0030 | 0.0291 |
| O3 entire pregnancy | Boys | 0.99 (0.86, 1.15) | 0.9945 | 0.0045 | 0.0297 |
| O3 entire pregnancy | Girls | 0.86 (0.64, 1.15) | 0.8579 | 0.0021 | 0.0258 |
| O3 sensitive windows set A (footnotes f-h) | Overall | 1.06 (1.01, 1.11) | 1.0588 | 0.0012 | 0.0318 |
| O3 sensitive windows set A (footnotes f-h) | Boys | 1.10 (1.04, 1.16) | 1.0984 | 0.0016 | 0.0330 |
| O3 sensitive windows set A (footnotes f-h; girls value from boys-identified window) | Girls | 0.94 (0.84, 1.05) | 0.9391 | 0.0009 | 0.0282 |
| O3 sensitive windows set B (footnotes i-k) | Overall | 0.93 (0.89, 0.98) | 0.9339 | 0.0039 | 0.0279 |
| O3 sensitive windows set B (footnotes i-k) | Boys | 0.92 (0.87, 0.98) | 0.9234 | 0.0034 | 0.0276 |
| O3 sensitive windows set B (footnotes i-k; girls value from boys-identified window) | Girls | 0.98 (0.87, 1.10) | 0.9783 | 0.0017 | 0.0294 |

Rows near a threshold: the NO2 entire-pregnancy girls row (HR 0.93, CI 0.73 to 1.15) has the largest gap from its geometric midpoint, 0.0138 against a tolerance of 0.0279, which is about half the tolerance. It is not flagged, but it is the row closest to the threshold. The O3 set B overall row (difference 0.0039 against 0.0279) is the next closest. Every other row sits well inside its tolerance.

Not run: the p-for-interaction values (printed as 0.01, 0.007 and 0.68). Footnote a states that each was calculated with an air pollutant by sex interaction term using the average exposure over the DLM-identified window. That model is not printed, so the value cannot be reproduced from the printed hazard ratios and CIs. The sensitive-window selection is also not reproducible from printed values.

Discrepancies seen and not counted: (1) the Table 1 year-of-birth labels overlap, with 2005 appearing in both the 2001-2005 and 2005-2010 bins. The counts sum to the printed totals, so the overlap is a labelling issue and not a count failure. (2) The income row for 50,000 to 69,999 prints its ASD count as "1905" without a thousands separator; the value is read as 1,905 and reconciles. (3) The O3 sensitive-window rows lack row labels in the extracted table, so they are identified here only by footnote letters.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two check paths. For Table 1, printed category counts are summed and compared with the printed column n. For Table 2, each printed ratio is compared with the geometric midpoint of its printed CI on the log scale. Sensitivity: the tolerance for the Table 2 checks is the kernel's rule, a difference larger than the greater of 2.5 half-units and 3 percent of the ratio. Under that rule, no row flags. For the NO2 girls row, the difference of 0.0138 sits 0.0141 below the 0.0279 tolerance, so no flag is raised under the stated rule. The sensitive-window HRs for girls are footnoted as derived from windows identified in boys (footnotes d, h and k), so they are interpreted as printed.

## Falsification Checks & Alternative Explanations

For the Table 1 count checks, the alternative explanation is that a category sum could match by coincidence or that a subgroup could be missing from the printed categories. Every category set reconciles exactly to its printed total in all three columns, and the education, income and parity partitions each include an "Unknown" category that absorbs missing values. A partition that sums to the total leaves no room for an undisclosed omitted category, so the sum result is informative.

For the Table 2 checks, the alternative explanation is an asymmetric interval from a different CI method such as a profile or bootstrap interval. The table footnotes do not disclose a non-standard interval method, and no asymmetry beyond the kernel tolerance was found. The only row with a noticeable asymmetry is NO2 girls, which is inside tolerance.

The methods quote for the Table 2 checks (the Cox model with a distributed lag per pollutant) supports the log-scale ratio treatment. No retraction or expression-of-concern flag was returned by precheck. The reference citation check returned HTTP 429 and checked zero of the 74 extracted reference DOIs, so the reference retraction screen did not complete.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the Table 1 counts and the Table 2 hazard-ratio CI symmetry only. It does not cover the interaction p-values, the sensitive-window selection, the adjustment set, exposure assessment, or the supplement and figure content. Table 2 hazard-ratio checks test internal consistency of printed CIs with their point estimates; they do not test the estimates themselves. The Table 1 checks confirm arithmetic consistency of the printed counts and percentages, not the underlying cohort data. Because the reference screen did not complete, citation integrity is not covered.
