# Audit Report: Impact of the Seattle Sweetened Beverage Tax on substitution to alcoholic beverages.

- Work ID: `appl-pmc8765634`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0262578`
- PMCID: `PMC8765634`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC8765634, recorded as source `pmc_pmc8765634` (`jats_xml`) with SHA-256 `0d247d08b5265916d2f939f16fbdbfbbdda74761936df2a0e5d44423e027db1d` in `source_snapshot.json`. The paper is a difference-in-differences analysis of universal product code (UPC) level retail scanner data. It compares volume sold of beer (N = 1,059 UPCs) and wine (N = 2,655 UPCs) in Seattle, Washington, with Portland, Oregon, over a pre-tax period in 2017 and the same 42-week periods in 2018 and 2019. The main text prints two tables. Table 1 gives the mean and standard deviation of volume sold per UPC for beer, wine and total alcohol in each city and period. Table 2 gives ratios of incidence rate ratios (RIRR) with 95% confidence intervals from Poisson models. The scanner data are proprietary and were not retrieved, so every check below uses only the printed values in the JATS text and tables. The cached source contains two figures; they are image files and no value was read from them.

## Audited Claims & Verbatim Quotes

The audit covers the six city-period rows of Table 1, the four beer and total-alcohol RIRRs in Table 2 (year 1 and year 2), and the Results and Abstract sentences that repeat those values. Quotes were extracted from the cached JATS XML.

- Table 1 footnote a: "Total volume sold was computed for each universal product code (UPC) in each site and time period. Means and SDs were computed across UPCs."
- Table 2 footnote a: "RIRRs were computed from Poisson regression models with robust standard errors clustered on universal product code (UPC)."
- Abstract: "volume sold of beer in Seattle relative to Portland increased by 7% (ratio of incidence rate ratios [RIRR] = 1.07, 95% CI:1.00,1.15)".
- Results: "Based on a DID model including additional interaction terms with an indicator for beer, volume sold of beer increased relative to volume sold of wine in Seattle relative to Portland at both one-year post-tax (RIRR = 1.05, 95% CI: 1.01, 1.10)".

The printed Table 1 means and UPC counts are the inputs to the pooled-mean checks. The printed Table 2 point estimates and intervals are the inputs to the midpoint checks. The Abstract and Results repeat the Table 2 values for beer, wine and total alcohol; each repetition was compared by hand and agrees with the table at the printed precision. The percentages in the Abstract and Results (7%, 3%, 4%, 5%) are the RIRRs minus one, rounded.

## Deterministic Forensic Verification

Precheck reported two tables and two figures, with no count or percentage leads. The leads run listed one estimate lead (`TEXT vs TABLE`), discussed below. Ten `table_ratio_and_subgroup` checks were run and sealed: six `subgroup_weighted_mean_conservation` checks on Table 1 and four `log_ratio_ci_midpoint` checks on Table 2. Every check is REPRODUCED_CLEAN. Rows run and rows sealed: Table 1, 6 run and 6 sealed; Table 2, 6 ratio rows run (beer, wine and total, years 1 and 2) and 4 sealed, with the two wine rows not counted; text, 1 estimate run by hand and not sealed.

Table 1 pooled-mean checks. The total-alcohol mean for each row should equal the mean of beer and wine weighted by their UPC counts. Because 1,059 + 2,655 = 3,714, the weights sum to one, so the rounding of the two printed subgroup means moves the pooled mean by at most 0.5 in total (derived). The pooled values, the rounding bounds and the printed totals are as follows (all derived from the printed means and counts):

- Seattle pre-tax: pooled 121,846.44; bounds [121,845.94, 121,846.94]; printed 121,847 (half-unit interval [121,846.5, 121,847.5]). The intervals overlap.
- Seattle year 1: pooled 114,841.68; bounds [114,841.18, 114,842.18]; printed 114,842. The intervals overlap.
- Seattle year 2: pooled 103,188.92; bounds [103,188.42, 103,189.42]; printed 103,189. The intervals overlap.
- Portland pre-tax: pooled 134,957.26; bounds [134,956.76, 134,957.76]; printed 134,957. The intervals overlap.
- Portland year 1: pooled 122,483.25; bounds [122,482.75, 122,483.75]; printed 122,483. The intervals overlap.
- Portland year 2: pooled 108,840.28; bounds [108,839.78, 108,840.78]; printed 108,840. The intervals overlap.

The six city-period rows are sibling rows of the same table, and all six were run; none fails. The printed UPC counts add exactly to the total row (1,059 + 2,655 = 3,714), which is a count-sum check that also holds.

Table 2 midpoint checks. A Wald-type log-scale interval has its printed ratio at the geometric midpoint of its limits, so the check compares the square root of the product of the two limits with the printed ratio, using the rounding interval of each printed value (derived):

- Beer year 1: printed 1.05, interval 1.01 to 1.09; geometric midpoint 1.0492; midpoint bounds [1.0442, 1.0542]; printed-value interval [1.045, 1.055). Overlap.
- Beer year 2: printed 1.07, interval 1.00 to 1.15; geometric midpoint 1.0724; bounds [1.0674, 1.0774]; printed-value interval [1.065, 1.075). Overlap.
- Total year 1: printed 1.04, interval 1.01 to 1.07; geometric midpoint 1.0396; bounds [1.0346, 1.0446]; printed-value interval [1.035, 1.045). Overlap.
- Total year 2: printed 1.05, interval 1.00 to 1.10; geometric midpoint 1.0488; bounds [1.0438, 1.0538]; printed-value interval [1.045, 1.055). Overlap.

Rows not sealed. The two wine rows have narrow intervals (width 0.04 for year 1 and 0.05 for year 2). For a width of 0.05 or less with no printed p-value, a midpoint check can only test containment at the interval edges, so these rows are not counted as substantive. Their midpoints (0.9998 and 0.9747) are consistent with the printed 1.00 and 0.97 at printed precision. The paper prints no standard errors or p-values for any Table 2 row, so the intervals cannot be recomputed from first principles.

Derived check on the beer and wine RIRRs. The beer and wine models in the Methods have six parameters, one for each site-period cell, so the Poisson estimates reproduce the ratio of cell totals. The cell totals are the printed mean multiplied by the printed UPC count. On that basis the beer RIRR is 1.04908 for year 1 and 1.07275 for year 2, and the wine RIRR is 0.99789 for year 1 and 0.97252 for year 2. Each rounds to the printed value (1.05, 1.07, 1.00 and 0.97). The rounding bounds from the half-unit uncertainty in the four means are below 0.00005 for each value. This check was computed by hand and not sealed, because the kernel has no mode for difference-in-differences recomputation from cell means. The total-alcohol RIRR is not recomputed this way, because its model adds a beer indicator and is not saturated in the cells.

Text numbers from Table 1. The Results give beer, wine and total volume for pre-tax and year-2 periods. Each matches its table cell. The Results also state that pre-tax beer volume was 332 million ounces and wine 121 million ounces. Derived from the printed means and counts, beer is 332.03 million (313,529 x 1,059) and wine is 120.51 million (45,390 x 2,655), which rounds to 121 million. The ratio of the two is 2.76, which the text describes as almost three times. That wording is a qualitative description and was not treated as a numerical claim.

Elasticities. The Discussion gives implied cross-price elasticities of 0.35 (beer) and -0.15 (wine). These equal 0.07 / 0.20 and -0.03 / 0.20 (derived). The 20% increase in taxed SSB prices is taken from an external reference that was not retrieved, so the elasticities were not checked against that source.

Not testable from printed values. The Wald-test p-values (0.29 for the beer difference between years, 0.003 for the wine difference), the parallel-trends p-values (0.009, 0.44, 0.27 and 0.27), and the standard deviations in Table 1 cannot be recomputed, because no test statistics, covariances or microdata are printed. The UPC coverage percentages in the Methods (83.7%, 91.5% and the period shares) have no printed denominators for the original volume, so they cannot be tested.

Leads.

- `TEXT vs TABLE` (Results, beer-indicator model): the sentence prints RIRR 1.05 (95% CI 1.01, 1.10) for beer relative to wine in the same site and period. The lead compares it with the Table 2 beer row, which prints 1.05 (1.01-1.09). These are not the same quantity. The sentence says it comes from a model with an interaction term for beer, which is a different model from the separate beer regression in Table 2. Its own second estimate (1.10, 95% CI 1.03, 1.19) has no table row. Both pairs are consistent with the midpoint rule within rounding (1.054 and 1.107 against printed values 1.05 and 1.10), but neither is sealed, because no table prints the interaction model's estimates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the paper is a multiplicative difference-in-differences: the Seattle change from pre-tax to each post-tax period is divided by the Portland change. The RIRR therefore depends only on the four printed site-period means and their UPC counts. To match its printed value of 1.05 at two decimals, the year 1 beer RIRR must lie in [1.045, 1.055); the computed value of 1.04908 sits inside that range. Each printed mean is rounded to whole ounces, so the rounding moves a mean by at most 0.5 in 294,363 or similar (about 1.7 parts per million). Across the four means, that moves the year 1 beer RIRR by about 0.00001 (derived bounds [1.04908, 1.04909]), so the rounding of the printed means cannot account for any difference at the second decimal.

For the pooled-mean checks, the sensitivity to rounding is bounded by 0.5 in the pooled mean (derived). The printed totals sit inside those bounds for all six rows. No alternative denominator was needed, because the printed counts add up to the printed total.

For the Table 2 midpoint checks, the sensitivity is set by the rounding of the interval limits. The widest rounding effect is 0.005 on each limit, which moves the geometric midpoint by at most about 0.005 for the year 2 beer row (bounds [1.0674, 1.0774]). A printed value of 1.07 remains consistent within that band.

What would have reproduced a different printed figure? For the wine year 2 row, the printed 0.97 corresponds to a computed 0.97252 from the Table 1 means. A printed 0.98 would require a computed value above 0.975, which is not reached by any rounding of the four printed means (bounds about 0.97247 to 0.97256).

## Falsification Checks & Alternative Explanations

Alternative 1, the pooled-mean checks depend on the Table 1 total being computed over the same UPCs as the beer and wine means. The footnote states that totals were computed for each UPC and that means were computed across UPCs, and the total row's N (3,714) equals the sum of the beer and wine N's. The check therefore uses the printed denominators. If the total had been computed over a different UPC set, the pooled value would not match, and six of six rows match within rounding.

Alternative 2, excluded UPCs. The Methods state that a small number of UPCs were excluded (under 0.1% of units), and that the analytic sample was balanced across site and year. The printed Table 1 N values are the analytic sample sizes, so the exclusion does not change the denominators used here.

Alternative 3, a different model for the Table 2 intervals. The paper does not state how its intervals were built. The midpoint check assumes a symmetric interval on the log scale, which is the usual Wald form for a Poisson coefficient. A non-Wald interval (for example a profile-likelihood interval) would not produce this symmetry, but all four checked rows are consistent with it, so the Wald form is not contradicted by the printed values.

Alternative 4, the beer RIRR from the Table 1 means uses the Poisson model's saturation in the six site-period cells. The paper's stated model has exactly those six parameters (intercept, site, two period indicators and two interaction terms), so the point estimate depends only on cell totals. Clustered robust standard errors change the confidence intervals but not the point estimates.

Alternative 5, the total-alcohol RIRR. Its model includes a beer indicator, so it is not saturated in the cells. Its point estimates are therefore not expected to equal the cell-total ratio, and no claim is made that they do. The total rows are checked only by the midpoint rule.

Alternative 6, the wine rows. Their narrow intervals mean that the midpoint rule tests only containment, so these rows are not counted. Their values are consistent with their printed points by hand.

## Limitations & Scope of Verdict

The verdict covers the printed values in Table 1 and Table 2 and the Abstract and Results sentences that repeat them. It does not cover the underlying scanner data, which were not retrieved, or any value read from the two figures. The paper prints no standard errors or p-values for the Table 2 rows, so the confidence intervals and the Wald-test p-values cannot be recomputed, and the wine intervals can be tested only for containment. The beer-indicator interaction model is reported in the text without a table, so its estimates are not sealed. The external 20% price change used for the elasticities was not checked.

The verdict is REPRODUCED_CLEAN. It reflects the ten sealed checks above, all of which pass, and the hand computations listed in the Deterministic Forensic Verification section. No discrepancy was found that would need a finding entry. Each hand computation is stated with its inputs so that it can be repeated from the printed values.
