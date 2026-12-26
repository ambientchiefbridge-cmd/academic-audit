# Audit Report: The impact of Medicaid expansion on spending and utilization by older low-income Medicare beneficiaries

- Work ID: `appl-pmc10480074`
- Track: `applied-econ`
- DOI: `10.1111/1475-6773.14155`
- PMCID: `PMC10480074`
- Journal: Health Services Research (2023)

## Target Work & Canonical Source Anchors

The target is a difference-in-differences study of ACA Medicaid expansions (27 expansion states including DC, compared with nonexpansion states) on coverage, spending and utilization among Health and Retirement Study respondents aged 69 and older with income at or below 135% of the federal poverty level, linked to Medicare beneficiary summary files. The main sample is 7,567 respondents (Table 1 n column). Standard errors are clustered by state.

The canonical source is the PMC JATS full text, `pmc_pmc10480074` (SHA-256 `1c885dd868cd656bc7a6a23af8c2cd745569b843826cb5fc2e81f585f86ee167`). The abstract, the results text, Table 1, Tables A1 to A4 and their notes were examined. The event-study figures (Figures 1, 2, A1 and A2) were not used for any number. The HRS and Medicare microdata were not retrieved, and the online supplementary appendix was not retrieved.

## Audited Claims & Verbatim Quotes

Six claim groups were compared with the printed tables. The abstract gives three intervals: Medicaid coverage 9.8 percentage points (95% CI 0.020-0.176); institutional outpatient spending 4.4 percentage points (95% CI 0.005-0.083); and Part B enrollment 2.4 percentage points (95% CI -0.003 to 0.050, p = 0.079). The results text gives p = 0.015 for Medicaid coverage, p = 0.026 and p = 0.020 for the outpatient spending and visit estimates, and "about 6%" for the outpatient change. Table A1 reports, for each characteristic, a weighted difference between expansion and nonexpansion states with a 95% interval. Table A3 reports robustness estimates with the footnote "*** p < 0.001; ** p < 0.05; * p < 0.1."

Verbatim quotes used for the sealed checks:

- Table A1 (female and male rows): "Female, % 71.0 71.9 1.1 (-4.3 to 2.0) 0.48 Male, % 29.0 28.1 1.1 (-2.0 to 4.3) 0.48"
- Table A1 (physician office visits row): "Any physician office visits, % 87.2 87.6 -2.0 (-4.5 to 0.17) 0.07"
- Table A3 (months of Medicaid coverage, QMB column): "Number of months of Medicaid coverage 1.293 *** (0.369) 8770 1.556 *** (0.530) 3766"

The hyphen in these quotations is the one the verification tool prints; the source uses the same characters for negative numbers and ranges.

## Deterministic Forensic Verification

Run summary. Every row was run through the stated test, and the number of rows is given for each group.

1. Table A1 printed intervals: 28 rows with a printed 95% interval were tested for whether the printed estimate equals the centre of its printed interval, within half a unit of the printed decimals. Twenty-six rows agree. Two rows do not agree. They are not sealed: the kernel needs a standard error, none is printed, and a derived standard error cannot be bound to a printed token (see the note after the sealed list). The Male row (1.1, interval -2.0 to 4.3, centre 1.15) is inside rounding and is not sealed, although the kernel at its default tolerance of 0.03 flags it. Table A1 reports weighted means, so no weighted-mean or count-conservation check was counted as substantive.
2. Coefficient cells in Tables 1, A2, A3 and A4: 122 cells with a printed estimate and standard error were tested for significance stars against z = estimate / SE, under the normal reference and over a degrees-of-freedom grid from 1 to infinity. 113 agree. Nine do not. One is sealed (sealed check 1). Two (Table A3, 0.050*** with SE 0.016, and 0.052*** with SE 0.017) reach a minimum p of 0.0011 and 0.0015 at the extreme of rounding, which is inside the half-unit tolerance for a p printed to three decimals, so they are not sealed. Six are consistent only with a finite degrees of freedom the paper does not state: Table 1 log inpatient stays (0.135*, normal p 0.044); Table A3 0.028* (SE 0.014, normal p 0.046); Table A3 0.059* (SE 0.029, normal p 0.042); Table A3 0.043 and 0.027 with no star (normal p 0.098 and 0.092); and Table A4 0.119 with no star (normal p 0.094). These are listed, not sealed.
3. Text p-values for the abstract and results: Medicaid coverage p = 0.015 (normal p 0.012); Part B p = 0.079 (normal 0.065); outpatient spending p = 0.026 (normal 0.021); outpatient visits p = 0.020 (normal 0.016). Each printed value lies between the normal limit and the value at one degree of freedom, at rounding bounds, so each is inside the range the stated test allows when the degrees of freedom are not given. Not sealed.
4. Abstract intervals: three regression_consistency checks with the printed estimate, printed SE and printed interval (sealed checks 2 to 4). All three pass at the kernel tolerance.
5. Percentages and ratios in the text, compared by hand because the units differ: 9.8 percentage points equals the Table 1 coefficient 0.098; "23%" equals 0.098 / 0.427 = 22.95%; "about 6%" equals 0.044 / 0.750 = 5.9% and 0.046 / 0.752 = 6.1%. All agree.

Sealed checks (four in total: one failing check and three passing checks):

1. `chk-tableA3-qmb-months-p-below-0-001`, REGRESSION_CI_STAT_IMPOSSIBILITY, the sealed finding. Printed estimate 1.556 with SE 0.530, starred as p below 0.001. Kernel p range 0.00329 to 0.00337. The claimed p is entered as 0.001, the upper bound of "p < 0.001", so the test fails only in the direction that matters: the claimed p lies below the smallest value the printed estimate and SE can give.
2. `chk-abstract-medicaid-coverage-ci`, REPRODUCED_CLEAN. Estimate 0.098, SE 0.039, interval 0.020 to 0.176. Containment holds and the SE-implied limits (0.0216 and 0.1744) are within 0.002 of the printed limits.
3. `chk-abstract-institutional-outpatient-ci`, REPRODUCED_CLEAN. Estimate 0.044, SE 0.019, interval 0.005 to 0.083. SE-implied limits (0.0068 and 0.0812) are within 0.002 of the printed limits.
4. `chk-abstract-partb-enrollment-ci`, REPRODUCED_CLEAN. Estimate 0.024, SE 0.013, interval -0.003 to 0.050. SE-implied limits (-0.0015 and 0.0495) are within 0.0015 of the printed limits.

The bundle holds four sealed checks. Each is bound to printed table or abstract tokens through input_bindings.

Not sealed, Table A1 female and physician rows. Both printed estimates fail the centre test by hand, as set out in the Counterfactual section. The kernel's regression_consistency check needs a standard error to compare the estimate with the interval, and neither row prints one. The standard error derived from the interval width is not a printed token, so the gate cannot bind it, and the rows are reported as inconclusive for sealing.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the two appendix cells is the same. A printed estimate must sit at the centre of its printed symmetric interval, because the interval is the estimate plus or minus a multiple of the SE. For the female row, the centre of -4.3 to 2.0 is -1.15, and rounding the printed limits moves it only between -1.20 and -1.10, while the printed estimate 1.1 lies between 1.05 and 1.15. The two cannot both hold. The male row, 1.1 (-2.0 to 4.3), is the mirror image of the female interval, and the complementary shares sum to 100.0 in both columns (71.0 + 29.0; 71.9 + 28.1). For weighted shares of complementary indicators the two printed differences should therefore sum to zero, but they sum to 2.2. A printed value of -1.1 for the female row would match the mirror-image interval. The proof does not assert which printed value is correct.

For the physician row, the centre of -4.5 to 0.17 is -2.165 (rounding bounds -2.19 to -2.14), and the printed estimate -2.0 (bounds -2.05 to -1.95) lies outside them. The printed p of 0.07 agrees with the interval-implied SE at the centre (z = 1.82, two-sided normal p 0.069). It does not agree with the printed estimate (z = 1.68, p 0.093).

For the Table A3 cell, the z statistic is 1.556 / 0.530 = 2.936; over the half-unit rounding of both values it lies between 2.932 and 2.940, which gives a normal two-sided p between 0.0033 and 0.0034. A p below 0.001 would require z of at least 3.29, which needs an SE of about 0.473 or less at the printed estimate. The sensitivity to the reference distribution runs the other way: a t distribution at any finite degrees of freedom gives a larger p.

The sensitivity to the SE multiplier is small for the three abstract intervals. The implied multiplier from the printed width and SE, at printed precision, is 1.962 to 2.039 for Medicaid coverage, 1.974 to 2.135 for institutional outpatient spending and 1.926 to 2.160 for Part B. The normal multiplier of 1.96 sits at the lower edge for the first two, and a t multiplier near 2.0 fits all three.

## Falsification Checks & Alternative Explanations

For the two appendix rows, the kernel was rerun under a t reference at 40 degrees of freedom. The same mismatch remained, because the gap is the estimate minus the interval centre and does not depend on the SE or the multiplier. Asymmetric intervals from a bootstrap would explain a difference between estimate and centre, but the paper does not state a bootstrap, and the table note states that weighted means are reported. No other benign alternative is stated in the paper.

For the Table A3 cell, the alternatives are a different standard error or a different p-value method (for example, a wild cluster bootstrap or randomization inference). The paper states only that standard errors are clustered by state, and no other method is described. If the paper had used another method and disclosed it, this check could change. A different star level is also possible: if *** meant p < 0.01, the usual convention, this cell and the 0.050 and 0.052 cells would all fit their stars. The notes to Tables A3 and A4 both print 0.001, so the cell is tested against the printed level, and the discrepancy may lie in the note and not in the estimate. A t distribution with few clusters, or a multiple-testing correction, would raise the p-value and cannot give p below 0.001.

The stated degrees of freedom are absent. The number of state clusters is not printed. The text p-values, the six star cells above and the interval multipliers are all consistent with some finite t distribution, so they are inside what an unstated degrees-of-freedom choice explains. They are not sealed.

The Male row in Table A1 is flagged by the kernel at its default tolerance of 0.03, because the gap is 0.05. At printed rounding the estimate 1.1 and the centre 1.15 can both be 1.10 to 1.15, so the row is inside the half-unit tolerance and is not a finding.

The two Table A3 cells printed as p below 0.001 at 0.050 with SE 0.016 and at 0.052 with SE 0.017 reach minimum p values of 0.0011 and 0.0015 at the rounding extremes. The gap to 0.001 is 0.0001 and 0.0005, inside the half-unit tolerance of a p printed to three decimals. They are listed as inside rounding.

Partitions of the sample-composition differences were checked by hand. Education rows sum to 0.0 (-14.1 + 5.0 + 6.7 + 2.4). Race rows sum to -0.1 (7.7 - 6.5 - 1.3), inside rounding. These were not counted as conservation checks because the values are weighted differences.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the PMC full text: the abstract, the results text, Table 1, Tables A1 to A4 and their notes. The microdata and the supplementary appendix were not retrieved, so no estimate was re-estimated and no regression was rerun on data. The event-study figures were not read for numbers.

The verdict is FINDING_CONFIRMED on the basis of one robustness star (Table A3). The two appendix rows (Table A1) are reported as inconclusive for sealing. None of these affects the main difference-in-differences estimates in Table 1 or the three headline abstract intervals, which reproduce within the kernel tolerance. The findings are sealed with headline_finding_impact set to does_not_affect_headline and severity tier 2.

Of 122 coefficient cells, 113 agree with their printed stars under the normal reference; the others were classed as sealed, inside rounding, or dependent on an unstated degrees of freedom. Of 28 Table A1 rows with a printed interval, 26 agree. The bundle holds four checks: one failing and three passing. The verify output is the reference for the final count.
