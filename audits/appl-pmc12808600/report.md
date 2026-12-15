# Audit Report: Cigarette purchasing behaviors and financial burden of cigarette spending after a major tobacco tax increase in California: A descriptive analysis of household panel data.

- Work ID: `appl-pmc12808600`
- Track: `applied-econ`
- DOI: `10.1016/j.pmedr.2025.103352`
- PMCID: `PMC12808600`
- Journal: Preventive medicine reports (2026)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12808600, recorded as source `pmc_pmc12808600` with SHA-256 `661d1f696f9b6580eaaf1e2a51d7702c8bf37c71e3a89152c1e8c344f55e26e1` in `source_snapshot.json`. The paper is a descriptive longitudinal analysis of the NielsenIQ Consumer Panel for a cohort of 2324 California households observed continuously from 2016 to 2022. It follows outcomes after California Proposition 56, a $2 per pack cigarette excise increase effective April 2017. The four outcomes are the share of households that bought cigarettes, packs per purchasing household, annual spending per purchasing household (inflated to 2022 dollars), and the percent of household income spent on cigarettes.

The main text prints two tables. Table 1 gives the 2016 cohort composition, with a count and a percentage for each covariate. Table 2 gives yearly values for 2016 and 2018 to 2022, a 5-year average, an absolute change, and p-values. The Methods state that all analyses used NielsenIQ sampling weights. The household-level weights are not printed, but the Table 1 note states that its percentages are weighted column percentages. Supplementary Tables S1 and S2 and the supplementary appendix file are not in the cached canonical source. The precheck found no figures in the record.

## Audited Claims & Verbatim Quotes

The audit covers the 2016 all-household rows of Table 2 and the 5-year average of the all-household purchase rate. Quotes were extracted with `desk.py quote`.

- Results: "Table 2 shows that 10.6 % of California households purchased cigarettes in 2016."
- Results: "the annual quantity of cigarettes purchased by the low-income group decreased from 103.1 packs in 2016 to 68.2 packs in 2018"
- Methods: "All analyses were performed using SAS V.9.4 procedures that accounted for NCP sampling weights."
- Methods: "We also calculated the 5-year average of each outcome in 2018-2022 and the absolute change between 2016 and the 5-year average."

The printed values in Table 2 are the subgroup and all-household means used below. The household-level weights are not printed. The subgroup weights were built from the weighted Table 1 shares and the printed purchase rates, as described in the next section. The recomputed weighted means, averages and bounds are derived.

## Deterministic Forensic Verification

Four `table_ratio_and_subgroup` checks in the `subgroup_weighted_mean_conservation` mode were run. Each has the verdict REPRODUCED_CLEAN.

1. The 2016 all-household share of households buying cigarettes (printed 10.6) against the three income groups (12.9, 11.3, 9.2). The weights are the printed Table 1 income shares (26.2, 22.0, 51.8), scaled to 1000 as integers (262, 220, 518). The weighted mean is 10.631. The kernel tolerance is 0.10 and the gap is 0.031.
2. The 2016 all-household packs per purchasing household (printed 90.8) against the income groups (103.1, 121.8, 65.7). The weights are the Table 1 share times the 2016 purchase rate, times 10 (3380, 2486, 4766). The weighted mean is 90.708. The gap is 0.092 against a kernel tolerance of 0.10.
3. The 2016 all-household percent of income spent (printed 1.7) against the income groups (3.9, 1.4, 0.2), with the same weights as check 2. The weighted mean is 1.657. The gap is 0.043.
4. The 5-year average of the all-household purchase rate (printed 6.7) against the five yearly values for 2018 to 2022 (8.3, 8.2, 7.0, 6.0, 4.2). The denominator is the fixed cohort of 2324 households each year, so the weights are equal. The mean is 6.74. The gap is 0.04.

The rounding bounds below are my own computation. I took the corners of the rounding box for each printed input (plus or minus 0.05 on each share, purchase rate, and subgroup value). The kernel tolerance covers only the rounding of the printed total, so these bounds come from this computation and not from the kernel:

- Check 1: implied 10.631, bounds [10.565, 10.698]. The printed 10.6 is consistent.
- Check 2: implied 90.708, bounds [90.515, 90.901]. The printed 90.8 is consistent.
- Check 3: implied 1.657, bounds [1.598, 1.716]. The printed 1.7 is consistent.
- Check 4: implied 6.74, bounds [6.69, 6.79]. The printed 6.7 is consistent.

Derived values in this section: the weights, the weighted means, the gaps and the bounds. Printed values: the subgroup and all-household means and the Table 1 shares and rates.

Two further 2016 all-household values were computed and are consistent with the printed numbers, but they are not sealed as checks. The 2016 spending value (printed $566) implies $564.9 with bounds [$563.6, $566.2]. The kernel's tolerance at whole-dollar resolution would flag a gap of 1.09 against 1.0 without modeling input rounding, so the spending row is left out. The simple mean of the five printed 2018 to 2022 pack values is 67.46 (printed 67.5). Purchasing-household counts change by year, so an equal-weight identity is not expected for that row, and it is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the weights reconstruct the all-household rows from the printed income-group values. The choice of weights is the one place where the result could change. Using unweighted cohort counts (371, 644 and 1309 of 2324) with the same 2016 purchase rates gives an all-household purchase rate of 10.37, which rounds to 10.4. The printed value is 10.6. The printed Table 1 shares therefore reproduce the printed all-household rate, and the unweighted counts do not.

The following discrepancies were seen but not counted as findings:

- Table 1 percentages are not proportions of the printed counts. For example, 371 of 2324 is 16.0 percent, while the printed figure is 26.2. This is explained by the table note, which states "%: weighted column percentage", so it is not a discrepancy.
- The Discussion states that middle- and high-income households purchasing cigarettes "decreased every subsequent year." Table 2 shows middle-income values of 7.6 (2018) then 7.7 (2019), and high-income values of 5.9 (2018) then 6.7 (2019). This is a narrative statement and was not counted.
- The between-group comparisons in the Results, such as the low-income absolute change being significantly smaller than the middle- and high-income changes, rely on interaction p-values that the main text does not print. They were not checked.
- The sensitivity analysis with 3883 households reports lower p-values for 2016 versus 2018. Its values are in Supplementary Table S2, which was not available.

## Falsification Checks & Alternative Explanations

The subgroup weights are built from printed weighted shares, but the paper does not state that its all-household rows combine the income groups this way, and this is the main alternative explanation. The reconstruction is supported in two ways. First, the same weights reproduce three different all-household rows (purchase rate, packs, and income share) within rounding bounds. Second, the unweighted alternative fails for the purchase rate, as described above. Three rows consistent with one weighting make the reconstruction plausible. They do not establish the paper's actual weights.

A second alternative is that the 5-year averages mix years with different denominators. The income groups are reclassified each year, so their yearly denominators can differ. For that reason only the all-household purchase rate (check 4) is treated as a fixed-denominator average. The income-group averages are not counted.

The Methods state that a two-tailed p below 0.05 was used. No test statistics are printed for the GEE models, so none of the reported p-values could be recomputed. The lack of printed statistics is the reason no nhst check was run.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four arithmetic consistency checks on the 2016 all-household rows of Table 2 and on one five-year average. It does not verify the GEE p-values, the income-group comparisons, the interaction tests, the sensitivity analysis, the supplementary tables, or the NielsenIQ data, which were not accessible. The precheck found no figures, so no figure values were used. The weighting of the all-household rows is inferred and is not stated by the paper. The verdict concerns the arithmetic of the printed numbers only. It makes no claim about the causal effect of Proposition 56, about the design, or about the reasons for any value.
