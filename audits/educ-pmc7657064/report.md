# Audit Report: Are teachers techno-optimists or techno-pessimists? A pilot comparative among teachers in Bolivia, Brazil, the Dominican Republic, Ecuador, Finland, Poland, Turkey, and Uruguay

- Work ID: `educ-pmc7657064`
- Track: `education-policy`
- DOI: `10.1007/s10639-020-10380-4`
- PMCID: `PMC7657064`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record `pmc_pmc7657064` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7657064&retmode=xml` with SHA-256 `70c3d2c40119927f2ae9ca27add507969a6a9ff87a494ade419098059f4184c9`. The paper reports a cross-sectional questionnaire study of teachers. Its abstract states that the survey "involved a sample of 873 teachers representing eight countries." The paper contains six tables. Table 1 gives sociodemographic characteristics by country. Table 2 gives item means and standard deviations for the attitude-to-new-media indicators with one-way F statistics. Table 3 gives Spearman correlations. Table 4 gives pairwise post hoc comparisons of the smartphone-restriction item, with 95% confidence intervals, standard errors, t values and Cohen's d. Table 5 gives standardized regression coefficients and model statistics. Table 6 gives factor loadings. Two figures are present but were not used for any number in this report. The study was conducted between June and October 2019 and was published online on 2020-11-11.

## Audited Claims & Verbatim Quotes

The audit covers the printed statistics in Table 4 and in Table 2, and the sample-size statements in the abstract and Table 1. The abstract sentence quoted above gives the total sample. The methods state that responses to the attitude items were given "on a 5-step Likert scale (1- I strongly disagree, 5- I strongly agree)." The results text gives group means for the smartphone-restriction item: "Uruguay (AVG = 2.187, SD = 1.091) and Finland (AVG = 2.489, SD = 1.083)," and "Ecuador (AVG = 3.745, SD = 1.105) and the Dominican Republic (AVG = 3.520; SD = 1.294)." The Table 4 title reads "Differences between countries regarding restricting the use of mobile phones (Post Hoc Comparisons)." Each verbatim locator used in the sealed checks was produced by `desk.py quote` against the cached JATS text.

## Deterministic Forensic Verification

Twenty-eight rows of Table 4 were run through the `regression_consistency` kernel. Each row supplies the printed mean difference as beta, the printed standard error, and the printed t statistic. The kernel tests whether t equals beta divided by SE within the printed precision. All 28 rows were sealed as REPRODUCED_CLEAN. No row failed. The confidence intervals were not used as kernel inputs, so the interval-containment test was not run as a separate check.

Derived values not sealed as kernel checks. For each row, the recomputed ratio mean/SE lies between 0.389 and 10.183 in absolute value, and the rounding bounds from the printed mean and SE contain the printed t in all 28 rows. The printed interval half-widths divided by the printed SE lie between 3.030 and 3.049 across all rows, which is consistent with a single critical value applied to every pair. This is a descriptive regularity and was not counted as a check.

The group means in the results text reproduce the Table 4 mean differences. For example, 3.745 minus 2.489 gives 1.256, which matches the printed Ecuador-Finland difference. The Ecuador-Uruguay, Dominican Republic-Uruguay and Finland-Uruguay differences also match, each within 0.001 of the printed value.

For Table 2, the one-way F statistic was recomputed in Python from the printed item means, standard deviations and per-country N values, using the total N of 873 and degrees of freedom (7, 865). Rounding bounds were obtained by evaluating all 65,536 corners of the printed means and SDs at plus or minus 0.0005. Six of the seven recomputed F statistics fall inside the bounds of the printed values. Item 3 (printed F = 3.582) falls just outside its lower bound of 3.5827. This is listed below and was not counted. These F values are derived and were not sealed as kernel checks, because the printed table gives only significance stars for p, not exact p values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested in the sealed checks is simple. For each pairwise comparison, the t statistic is the printed mean difference divided by the printed standard error. If the printed t reproduces that ratio within rounding, the three printed numbers are internally consistent. The diagram shows that path. For all 28 rows, the rounding interval of the ratio contains the printed t. No counterfactual value was needed, because no row failed. The sensitivity bound for each row is the interval produced by moving the printed mean and SE by half a unit of their last printed decimal in every combination, which is reported as the rounding range in each check's counterfactual summary. The narrowest ranges in Table 4 are for Poland-Turkey, with a t range of -0.371 to -0.363 around a printed value of -0.367, and Brazil-Turkey, with a range of 0.385 to 0.393 around a printed value of 0.389. The widest is for Ecuador-Uruguay, with a range of 10.147 to 10.220 around a printed value of 10.150.

## Falsification Checks & Alternative Explanations

Several discrepancies were found and are reported here without being counted as findings, because each either falls within the rounding tolerance, disappears under a plausible denominator the paper does not rule out, or cannot be column-aligned from the printed table.

First, the sample-size column of Table 1 does not match the abstract total. The eight printed country N values (137, 104, 145, 145, 88, 106, 87, 107) sum to 919, not 873. The per-country N values in Table 2 (154, 102, 98, 141, 88, 96, 87, 107) sum to 873, which matches the abstract. Five Table 1 values differ from the Table 2 values: Bolivia (137 versus 154), Dominican Republic (145 versus 98), Ecuador (145 versus 141), Poland (106 versus 96) and Brazil (104 versus 102). Finland (88), Turkey (87) and Uruguay (107) agree. A flow reconciliation of the Table 2 per-country N values against the 873 total passes, and the Table 1 values fail. The paper does not state how the Table 1 counts were obtained, so the mismatch is recorded here and not counted.

Second, the GRIM feasibility test was applied by hand to the 56 printed Table 2 means, using each country's Table 2 N and integer responses on a 1 to 5 scale. For seven of eight countries, the Table 2 N is a value that makes all seven of that country's means feasible. For Bolivia, with N = 154, the means for items 3 (3.815), 4 (3.980) and 5 (2.869) cannot be produced by 154 integer responses. Item 4 at 3.980 is also infeasible at N = 137. No single N between 20 and 399 makes all seven Bolivia means feasible. For each of the three items there is an N that makes the printed mean feasible, for example N = 151 or 157 for item 3 and N = 147 to 153 for item 4. An item-level denominator produced by missing responses would explain the pattern, and the paper does not report item-level N. The nearest value that 154 integer responses can produce is between 0.001 and 0.003 away from each of the three printed means. This is recorded here and not counted.

Third, item 3 of Table 2 recomputes to an F statistic whose lower rounding bound is 3.5827, while the printed value is 3.582. The shortfall is 0.0002 and is recorded here and not counted.

Fourth, the Table 1 gender block lists the "Choose not to say" row with six printed values for eight country columns. The extracted table does not show which two columns are blank, so the row cannot be assigned to countries reliably. For the same reason the Table 1 school-type and financial-situation rows were not checked column by column.

Fifth, the Table 5 regression statistics are partly garbled in the extracted table. Several p values read "p < 0.219" with an F statistic printed as "F(270.48)". The coefficients are not paired with standard errors, so the regression check does not apply to them. The R-squared values are consistent with their printed R values, but this was not counted.

Alternative explanations for the clean Table 4 result: the t statistic could in principle be computed from unrounded means and SEs, which the printed precision cannot distinguish; the rounding bounds above account for that. The paper does not name the post hoc procedure, so the critical value used for the confidence intervals cannot be attributed; the interval-containment test was therefore not used.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the internal arithmetic of Table 4: the t statistic against the printed mean difference and standard error, for all 28 pairwise comparisons. Twenty-eight substantive checks were sealed. The verdict does not cover the raw data, which are not available. It does not cover Table 1 sample counts, Table 5 regression statistics, or the item-level denominators of Table 2. The Table 1 and Table 2 per-country N mismatch and the Bolivia GRIM pattern are recorded in this report as unresolved discrepancies and are not counted against the verdict. The paper itself states that its samples are small and not representative, that the teachers were recruited non-randomly in most countries, and that self-declared responses were used. No supplementary file was available. The figures were not used for any number. Every number in this report is either printed in the source, derived from printed values by the calculation described above, or derived from the sealed kernel outputs.
