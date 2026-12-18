# Audit Report: Childhood experiences and adult self-rated physical health in 22 countries.

- Work ID: `appl-pmc12908356`
- Track: `applied-econ`
- DOI: `10.1186/s44263-026-00253-2`
- PMCID: `PMC12908356`
- Journal: BMC global and public health

## Target Work & Canonical Source Anchors

The target is a 2026 analysis of the Global Flourishing Study, an international survey of 202,898 individuals from 22 countries collected in 2022 and 2023. The paper reports a random effects meta-analysis of country-level regressions of adult self-rated physical health on childhood predictors. The canonical source recorded in source_snapshot.json is the PMC JATS full text (SHA-256 52c1b02b...). The paper has three tables and one supplementary file, Additional file 1, which was not analyzed. Table 1 is a descriptive table of the observed sample. Table 2 gives meta-analyzed coefficients, confidence intervals, standard errors, heterogeneity, and global p-values. Table 3 gives E-values and E-value limits.

## Audited Claims & Verbatim Quotes

The following passages support the checks. All numbers are printed values.

1. Abstract: "an international survey of 202,898 individuals from 22 countries collected in 2022-2023".
2. Table 1, Relationship with Mother block: "Relationship with Mother Very Good 0.63 127,836 Somewhat Good 0.26 52,439 Somewhat Bad 0.05 11,060 Very Bad 0.02 4642 Not Applicable 0.03".
3. Table 2 footnote: "*p <.05; **p <.004 (Bonferroni corrected threshold)".
4. Methods: "a random effects meta-analysis of the regression coefficients was estimated" with confidence intervals, prediction intervals, heterogeneity, and I squared.
5. Methods: "Bonferroni-corrected p-value thresholds were provided based on the number of childhood variables".
6. Methods: "For each indicator, E-values were calculated to evaluate the sensitivity of results to unmeasured confounding."

The quotations were extracted with `desk.py quote`. The JATS text flattens table cells, so row layout was recovered from the XML.

## Deterministic Forensic Verification

Table 1 was checked block by block. There are 12 blocks and 78 count-and-proportion cells. Each block's counts were summed and compared with the stated total of 202,898. Ten blocks sum exactly to that total: Relationship with Mother, Relationship with Father, Parent Marital Status, Childhood Income, Outsider, Childhood Health, Childhood Service Attendance, Gender, Year of Birth, Country. Each of these ten blocks was sealed as a supplement_conservation denominator check with declared missing or excluded set to 0, because the Missing categories are printed inside each block. Rows run: 12 block sums and 78 cells. Rows sealed: 10 conservation checks.

Two sibling blocks fail the same conservation check by one count and are listed here as failures of the table. Childhood Abuse sums to 202,897 (-1). Immigration Status sums to 202,899 (+1). Their printed percentages reproduce, but a single printed percentage cannot identify which cell differs by one count. These are reported only and were not sealed.

Every printed proportion was recomputed as count divided by 202,898. The largest difference between a recomputed and a printed proportion is 0.0050, within the rounding bound of 0.005 for a two-decimal value. Printed values are the counts and proportions. Derived values are the block sums and the count divided by total. No values were read from a figure image.

The counts are treated as raw, unweighted counts. The printed proportions equal the raw counts divided by 202,898, so the block check does not depend on survey weights and is not a check of a weighted mean.

Table 2 was checked row by row for consistency of the printed estimate, confidence interval, and standard error. Under a normal critical value of 1.96, all 27 rows are consistent with the printed intervals within the rounding windows. Under a t distribution with 21 degrees of freedom, a critical value of 2.0796, the rows for Health growing up poor, Cohort 1943-1953, Cohort 1943 or earlier, Gender other are not consistent with their printed intervals. The paper does not name the reference distribution, so no Table 2 check was sealed. Rows run: 27. Rows sealed: 0.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Table 1 result changes only if one block total is wrong. For the childhood abuse block, the printed counts fall one short of the stated total, and for the immigration status block they exceed it by one. A single corrected count in either block would make it conserve. The printed percentages cannot say which count is affected. One count changes a proportion by about 0.000005 (1 divided by 202,898), far below the rounding bound of 0.005, so the one-count difference does not move any printed percentage out of its rounding window.

For Table 2, the choice of reference distribution is the only sensitivity. With the normal reference, the printed intervals are reproduced for every row. With a t reference of 21 degrees of freedom, the four rows listed in the verification section are not reproduced within rounding. The result therefore depends on an unstated choice, and the sealed Table 1 checks do not depend on it.

Table 3 E-values cannot be reproduced without the conversion from regression coefficient to E-value, which the paper does not state. The Bonferroni threshold of .004 corresponds to 0.05 divided by 12, which is 0.0042. Table 2 lists 11 variables, which would give 0.0045. The number of childhood variables is not stated, so the threshold was not checked.

## Falsification Checks & Alternative Explanations

Alternative explanations were tested for the Table 1 checks. The sum of each block is the same under any treatment of the Missing rows, because those rows are printed inside each block. The total of 202,898 matches the abstract. The Table 1 title says observed sample, so no imputed or weighted counts are assumed. The Methods say imputation was used for analyses, but Table 1 is not described as an imputed table.

For the two one-count sibling failures, the alternative of an individual rounding error in a count table was considered. The counts are integers, so this explanation was not assumed to hold. The failures are reported rather than sealed because the printed percentages do not identify the affected cell.

For Table 2, the alternative reference distributions are the normal and the t with 21 degrees of freedom. The normal reference is consistent with every row, so the Table 2 consistency check passes under that reading. Under the t reading, the four rows listed in the verification section do not reproduce. Because the paper does not state which reading applies, this is reported and not treated as a finding.

Not checked: the E-value conversion, the prediction intervals, the heterogeneity values, the global p-values, the threshold rows in Table 2, and Additional file 1.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of Table 1 and the consistency of the printed Table 2 intervals with their standard errors. It does not address the meta-analytic estimates, the country-level models, the survey design, the weights, the E-values, or the Bonferroni threshold. The supplement was not analyzed. The JATS text flattens table cells, so row layout was recovered from the XML and not from the typeset page. The findings are arithmetic facts about printed numbers and do not state a cause.
