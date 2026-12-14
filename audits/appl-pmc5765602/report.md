# Audit Report: Forecasting imbalances in the global health labor market and devising policy responses.

- Work ID: `appl-pmc5765602`
- Track: `applied-econ`
- DOI: `10.1186/s12960-017-0264-6`
- PMCID: `PMC5765602`
- Journal: Human resources for health

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC5765602, retrieved from the NCBI eUtils efetch endpoint (source id `pmc_pmc5765602`, SHA-256 `724ff7c20a6cb8d6869087c736fd9b572d7a0865dfc163a903e35e3697aea1fc`). The paper is a 2018 analysis by Scheffler and co-authors that combines a needs-based estimate from WHO with a demand-based estimate from the World Bank. It reports projections of health worker need, demand, supply, and shortage for 2013 and 2030 across 165 countries, grouped by World Bank income group and WHO region. The JATS record contains five tables and three figures. Table 1 lists tracer indicators and has no counts. Tables 2 to 5 carry printed integer counts and printed integer percentage changes, and those are the only quantitative tables used here. No value was read from a figure image. Every number in this report is either printed in the paper's text or tables, or derived from those printed values by the arithmetic described below.

## Audited Claims & Verbatim Quotes

The methods statement used as the methods anchor for every check reads: "Regression analysis is used to produce estimates of health worker need, demand, and supply." The audit then tested the arithmetic of the four count tables that the text relies on. Table 2 gives world need of 44,728,633 in 2013 and 52,982,292 in 2030, and the text states an increase of 18%. Table 3 gives world demand of 48,266,256 and 80,155,338, with a stated increase of 66%. Table 4 gives world supply of 41,710,032 and 64,654,127, with a stated increase of 55%. Table 5 gives the demand-based world shortage as 6,556,224 in 2013 and 15,501,211 in 2030, which the text describes as an increase of 136%. The needs-based world shortage of 16,945,529 in 2013 is described in the text as "just under 17 million."

Row-level source locators for the four checks were obtained with `desk.py quote`. They cover the Table 2 income rows (`Low (29) 4 861 904 7 049 048 45%`), the Table 2 WHO-region rows (`Africa (43) 5 891 071 8 910 473 51%`), the Table 3 income rows (`Low (29) 637 584 1 400 074 120%`), and the Table 4 income rows (`Low (29) 692 757 1 384 576 100%`). Each locator is stored in `proof.json` with its verbatim quote and anchored numbers.

## Deterministic Forensic Verification

Four `supplement_conservation` checks in `denominator_conservation` mode were run. Each tests whether printed subgroup counts sum to the printed world total, with zero declared missing or excluded units.

1. Table 2, 2013 need, four income groups: the subgroups sum to 44,728,633 against a printed total of 44,728,633. Gap 0.
2. Table 2, 2030 need, six WHO regions: the subgroups sum to 52,982,292 against a printed total of 52,982,292. Gap 0.
3. Table 3, 2030 demand, four income groups: the subgroups sum to 80,155,338 against a printed total of 80,155,338. Gap 0.
4. Table 4, 2013 supply, four income groups: the subgroups sum to 41,710,032 against a printed total of 41,710,032. Gap 0.

All four are recorded as `REPRODUCED_CLEAN`, giving the two or more substantive checks the verdict requires.

Percentage changes were recomputed for every printed row in Tables 2, 3, and 4 as (2030 count / 2013 count minus 1) times 100, using the printed counts. Each table has 11 rows (four income groups, six regions, and the world total), so 33 percentages were tested. All 33 round to the printed integer. Each printed integer carries a half-unit bound of plus or minus 0.5 percentage points. The computed values lie inside those bounds. The world values are 18.453 (printed 18), 66.069 (printed 66), and 55.009 (printed 55). The smallest computed row is 2.802 (Table 2, Europe, printed 3). The largest is 119.591 (Table 3, Low income, printed 120).

Several count sums differ from the printed world total by one or two units. These were not counted as checks. Each printed row is an integer with a half-unit rounding bound. A four-row sum with a printed total therefore carries a bound of plus or minus 2.5 units, and a six-row sum carries plus or minus 3.5 units. The observed gaps are: Table 2 2013 regions, minus 1; Table 3 2013 income, minus 1; Table 3 2013 regions, plus 1; Table 3 2030 regions, plus 1; Table 4 2013 regions, minus 1; Table 4 2030 income, plus 1; Table 5 demand 2013 income, minus 1; Table 5 demand 2030 income, minus 1; Table 5 demand 2013 regions, plus 2; Table 5 demand 2030 regions, plus 1; and Table 5 needs 2030 regions, plus 1. All lie within the stated bounds.

Arithmetic verified but not entered as kernel checks: for all 22 printed demand-based shortage cells in Table 5 (ten income and region groups in each of two years, plus the two world totals), the printed value equals Table 3 minus Table 4 for the same group and year, with zero difference. No kernel mode tests cross-table differences, so this identity is reported here and not counted.

The text's stated needs-based shortage method (only countries with shortages contribute to totals) means the group-level needs-based values in Table 5 cannot be rebuilt from Tables 2 and 4. Each printed needs-based group value is at least as large as Table 2 need minus Table 4 supply for that group, which is consistent with a positive-only sum. The needs-based group values were not counted.

`regression_consistency` was not run. The paper prints no regression coefficient with a standard error, confidence interval, or t statistic in its text or tables, so no test was available.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the identity that connects Tables 3, 4, and 5 for the demand-based shortage: shortage equals demand minus supply. Using the printed world totals, the 2013 shortage is 48,266,256 minus 41,710,032, which equals 6,556,224, matching the printed value. The 2030 shortage is 80,155,338 minus 64,654,127, which equals 15,501,211, also matching the printed value.

Sensitivity to the printed rounding was derived from half-unit bounds on the two printed totals in each year. For 2013, demand lies between 48,266,255.5 and 48,266,256.5 and supply between 41,710,031.5 and 41,710,032.5, so the shortage lies between 6,556,223 and 6,556,225. For 2030, demand lies between 80,155,337.5 and 80,155,338.5 and supply between 64,654,126.5 and 64,654,127.5, so the shortage lies between 15,501,210 and 15,501,212. The printed values fall inside both ranges. The implied percentage increase lies between 136.435 and 136.436 percent, which rounds to the 136% stated in the text.

Counterfactual values that would reproduce a printed figure exactly are therefore within one or two units of the printed total under the rounding bounds. No larger adjustment to demand or supply is needed to reproduce the printed Table 5 world values. The needs-based group values depend on the country-level positive-only sum, which cannot be reproduced from the aggregates, so no counterfactual is given for them.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the one- and two-unit sum differences come from rounding of country-level values to integers in the published tables. This is consistent with the printed data. Every gap sits within the half-unit bound for its row count, as described above.

Alternative explanation two: the percentage changes use a different base year, a different formula, or a different country set. The formula (2030 over 2013 minus 1) reproduces all 33 printed integers, so no competing formula was needed to match them. The paper states that Tables 2 to 5 use the same 165 countries.

Alternative explanation three: the needs-based group values in Table 5 are inconsistent with Tables 2 and 4. The paper states that its needs-based totals include only countries with shortages, so the group values are positive-only sums. For example, the printed 2013 High-income needs-based value is 81,361, while Table 2 need minus Table 4 supply for that group is minus 9,740,970. This is a disclosed method difference for the totals, and it is not counted as a discrepancy.

Alternative explanation four: the counts sum correctly only because of an undisclosed exclusion. The checks used declared missing or excluded counts of zero. The paper states that data are missing for some countries and that 210 countries enter the WHO estimate while 165 enter the World Bank estimate. Its stated reconciliation is to 165 countries for all tables, which matches the tables themselves.

Whole-row duplication was checked. No two rows in Tables 2 to 5 share a value tuple, so no cloned-tuple finding is raised.

The checks test internal additivity and the arithmetic of printed percentages. They do not test whether the country-level inputs are correct, and they do not test the regression models that produced the counts.

## Limitations & Scope of Verdict

The verdict covers the printed tables in the PMC JATS record only. It rests on four substantive `supplement_conservation` checks and on the verified percentage changes in Tables 2 to 4. The Table 5 cross-table identity was verified but not counted as a check.

Not audited: the country-level data behind the regression models; the WHO and World Bank source reports cited for the estimates; the figure images, including the confidence bands in Figure 1; and the needs-based group values in Table 5, which depend on country-level positive-only sums that the paper does not print. The supplementary file count recorded by precheck was zero, and the paper states that much of the underlying data is publicly available from the WHO Global Health Observatory. That data was not retrieved for this audit.

The verdict is a statement about the internal arithmetic of the printed tables. It does not assess the validity of the projection models, the assumptions behind them, or the policy conclusions drawn from them.
