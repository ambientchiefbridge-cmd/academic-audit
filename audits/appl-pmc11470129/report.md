# Audit Report: Multi-scale analysis of urban forests and socioeconomic patterns in a desert city, Phoenix, Arizona

- Work ID: `appl-pmc11470129`
- Track: `applied-econ`
- DOI: `10.1038/s41598-024-74208-8`
- PMCID: `PMC11470129`
- Journal: Scientific Reports (2024)

## Target Work & Canonical Source Anchors

The audit uses one canonical source, `pmc_pmc11470129` (JATS XML, SHA-256 `7deef48c45eab8c4df1092f7c005ea2fe6fdf7e0038851f9e4895a542033d625`). The study uses tree canopy cover (PTCC) and stem density (SD) for 911 block groups in Phoenix, Arizona, drawn from a 2015 land-cover map, a LiDAR-derived tree-location dataset, and 2010 to 2014 American Community Survey indicators. Precheck counted 6 tables, 8 figures, and 0 supplements, with no retracted references and no prior-scrutiny notice. Figures were not read for values in this audit.

The numeric content that can be tested deterministically is Table 3 (Pearson correlations of PTCC and SD with eleven socioeconomic indicators, with a footnote defining the significance threshold) and Table 4 (OLS standardized coefficients, printed p-values, VIFs, and R-squared). Table 1 (descriptive statistics of PTCC and SD) and Table 2 (descriptive statistics of the socioeconomic variables) were read for internal consistency only.

## Audited Claims & Verbatim Quotes

The text states: "According to Table 3, all but median building age significantly correlated with PTCC at the 0.01 level, while all except population density significantly correlated with SD." The Table 3 footnote reads: "**Correlation is significant at the 0.01 level (p < 0.01)." The Methods state: "Firstly, we used Pearson's correlation coefficients to quantify the bivariate relationships between the two urban forest attributes and socioeconomic indicators."

The sample size is printed as "encompasses 911 block groups" in the Study area paragraph. Each correlation check binds its r value to the Table 3 cell, its threshold to the footnote, and its sample size to the Study area sentence. The source locators for every check are the verified Table 3 block and the Study area sentence returned by `desk.py quote`.

The Results text also states that the OLS model has VIFs below 3 and that all Table 4 indicators are significant at the 0.05 level. These statements were checked against the printed Table 4 values and are consistent with them (largest printed VIF 2.984; largest printed p 0.030).

## Deterministic Forensic Verification

Rows run: 22. Rows sealed as REPRODUCED_CLEAN: 22 (chk-1 through chk-22). Each row is a two-tailed `nhst` test with `test_type` r, the printed coefficient as `stat`, and the printed N as `df1`. Starred rows were tested for p below 0.01. Unstarred rows were tested for p of at least 0.01, which is the reading the footnote supports. Every value in the checks is printed. The p-values are derived by the kernel.

Printed values used: the 22 coefficients in Table 3, the threshold 0.01 in the footnote, and N = 911 in the Study area text. Derived values: the p-values, which are computed from r and df. Read off a figure image: none.

Degrees of freedom: the kernel takes `df1` as the printed N = 911 rather than N - 2 = 909, because the paper does not print N - 2 and the kernel's df input must bind to a printed token. I computed both. For every row the decision is the same at 909 and 911. The p-values differ by at most 0.00006 (for example, PTCC population density: 0.00656 at df 909, 0.00650 at df 911).

Rows near the threshold: PTCC population density (r = 0.090, starred; derived p = 0.0066) sits 0.0034 below the 0.01 threshold. Its decision is consistent. SD population density (r = 0.027, unstarred; derived p = 0.416) and PTCC median building age (r = -0.047, unstarred; derived p = 0.156) are not significant at the 0.01 level, which matches the text. No Table 3 row misses its significance mark.

Table 4 was not counted as a substantive check. Standardized coefficients, printed p-values, VIFs, and R-squared are printed, and I derived the standard error of each standardized coefficient as sqrt((1 - R^2)/df x VIF), with df = 905. That expression is an identity for OLS standardized coefficients. Applying it with each printed value rounded by half a unit in its last place gives the following derived p-value ranges, printed p in parentheses:

- PTCC model: Black 0.00348 to 0.00389 (0.004, consistent); Hispanic or Latino 0.00839 to 0.00902 (0.008, consistent only at the lower end of the rounding range); median household income 0.00664 to 0.00714 (0.007, consistent); housing units 0.000 (consistent); associate degree 0.00059 to 0.00064 (printed 0.000; see below).
- SD model: Black 0.00069 to 0.00079 (printed 0.000; see below); Hispanic or Latino 0.00001 (consistent); median household income 0.03207 to 0.03407 (0.03, consistent); housing units and associate degree 0.000 (consistent).

The printed standard-error column in Table 4 was not used. Its values do not match the standardized-scale standard errors derived above. For example, PTCC Black is printed as 0.019 and derived as 0.031, and SD Black is printed as 0.945 and derived as 0.030. The table states no unit, and no unstandardized coefficients or t values are printed, so the regression_consistency kernel cannot be bound to printed values. No regression check was sealed.

Discrepancies seen but not counted, per the bundle rules:

1. Table 1, PTCC standard deviation printed as 0.05. The same row prints a minimum of 0, a maximum of 36, and a mean of 8.2 for n = 911. Any sample with a 0 and a 36 and mean 8.2 has a sample standard deviation of at least about 0.96 (0.962 at a mean of 8.15, 0.961 at 8.2, and 0.960 at 8.25; the minimum is reached with all other values at the mean). The printed 0.05 is incompatible with the printed row. This is a single-cell discrepancy contradicted by its own row, so it is reported here and not sealed.
2. Text versus Table 1: the Results state the highest PTCC is 35%, while Table 1 prints a maximum of 36. This one-point mismatch is reported here.
3. Table 4 p-values printed as 0.000 where derived ranges are about 0.0006 (associate degree, PTCC) and about 0.0007 to 0.0008 (Black, SD). Printing these as 0.000 truncates them. The significance decision at 0.05 does not change, so these are not counted as p mismatches.
4. Table 4 printed SE column does not match the standardized scale (described above). Not counted; no check was built on it.
5. Table 2 gives means for percent Black (7), percent Hispanic or Latino (39), and percent White (75). The sum (121) exceeds 100, but the categories are not a partition because Hispanic or Latino is an ethnicity that overlaps the race categories. No conservation check was run.
6. Text: the Results say housing density and education are the most significant predictors of PTCC. Their printed p-values are both 0.000, and the derived ranges are consistent with the statement (housing about 0, education about 0.0006), so it is not counted as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram (diagrams/mechanism.svg) shows the path from the printed correlation and sample size to the derived p-value and then to the printed significance mark. The sensitivity analysis changes only the degrees of freedom. Using N - 2 = 909 instead of 911 changes no decision among the 22 rows, and it moves no p-value by more than 0.00006.

No counterfactual summary is sealed. The discrepancies that were not counted concern Table 1 and Table 4 only. None of the 22 Table 3 checks uses a value from Table 1 or Table 4, so no correction to those tables would change a Table 3 decision.

For the derived p-value bounds in Table 4, the rounding ranges use half a unit in the last printed place for each of R-squared (0.187 or 0.244), the standardized coefficient, and the VIF, with df = 905. Each range is an exact interval under those rounding assumptions. Nothing in this section is asserted beyond those ranges.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested as described above (df 909 and 911). Two-tailed tests were assumed because the footnote gives no tail direction. A one-tailed reading would halve each p-value; every starred row would still be significant at 0.01 at one tail, and no unstarred row would become significant at 0.01 under one tail (the smallest unstarred derived p is 0.156, which halves to 0.078).

The Table 3 tests assume independent observations across the 911 block groups. Neighboring block groups are plausibly spatially dependent, and the paper's own GWR and MGWR analysis treats that dependence explicitly. The correlation tests here do not account for it, so the significance marks in Table 3 describe the unadjusted correlations and nothing more.

The Table 1 standard deviation and the Table 4 p-value truncations are discrepancies of the printing, not of the Table 3 analysis. An alternative explanation for the Table 1 value is a units or formatting error in the printed table, which cannot be determined from the paper alone.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the 22 Table 3 correlation tests only. It makes no statement about the MGWR results, the maps in Figures 1 and 2, the Table 4 regression, or the abstract's claims about environmental justice, because none of those carry printed values the kernel could bind. The Table 1 standard deviation and the Table 4 discrepancies are reported above and were not counted, so they do not change the verdict. The audit did not read values from any figure image, and no supplementary material exists for this paper.

![Audit mechanism diagram](diagrams/mechanism.svg)
