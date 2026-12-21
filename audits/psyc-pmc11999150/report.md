# Audit Report: A multidimensional quiet quitting scale: Development and test of a measure of quiet quitting.

- Work ID: `psyc-pmc11999150`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0317624`
- PMCID: `PMC11999150`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc11999150` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11999150&retmode=xml` (SHA-256: `331fcccbc74c38587770cb05eb421142a282d3119cb1748b46327903b9854108`)

The target paper develops and tests a multidimensional measure of quiet quitting, which the authors define through behavioral and emotional dimensions. It reports four studies. Study 1 is an item-content adequacy task with 37 MBA students, analysed with one-way ANOVA and summarised in Table 3. Study 2 is a survey of 985 full-time employees, Study 3 is a multi-country survey of 2,128 employees, and Study 4 is an organization-embedded field sample of 1,897 full-time employees. Each of Studies 2 to 4 reports a confirmatory factor analysis footer with chi-square, degrees of freedom and RMSEA values in Tables 8, 12 and 16.

The source is the PMC JATS XML cached in the audit folder, retrieved 2026-12-21. The precheck found 22 table-wrap elements and no figures, one funder group, one editor entry, and no retraction, prior-scrutiny or external-check flags. No supplement was reviewed.

## Audited Claims & Verbatim Quotes

Two groups of printed statistics were audited. The first group is the item-level means and standard deviations in Table 3, which the table footer describes as a sample of 37 with responses on a 1 to 7 scale. The second group is the model-fit footers of Tables 8, 12 and 16, which report chi-square, degrees of freedom, RMSEA and sample size for the Study 2, Study 3 and Study 4 confirmatory factor models.

The methods text states: "We recruited 37 MBA students with little professional work experience". The Table 3 footer states: "Sample Size = 37. Responses were made on a scale ranging from 1 (Strongly Disagree) to 7 (Strongly Agree)." The Table 8 footer states: "Chi2 = 5789.56; df = 2013; chi2/df = 2.9; RMSEA = 0.044". The Table 12 footer states: "Chi2 = 11350.65; df = 2013; chi2/df = 5.6; RMSEA = 0.047". The Table 16 footer states: "CFA: Chi2 = 10938.22; df = 2013; chi2/df = 5.4; RMSEA = 0.048". The sample sizes are given as "985 full-time employees", "2,128 employees worldwide" and "1,897 full-time employees".

Every printed value above was taken from the JATS XML through the verified quote tool. Table 3 cells are printed as mean and SD pairs in the form "5.05 (2.27)".

## Deterministic Forensic Verification

Table 3 contains 40 cells, one mean and SD pair for each of the 20 items in the behavioral and emotional columns. Each cell was run through a GRIM test (mean only) and a GRIMMER test (mean and SD) at N=37, two decimals, integer responses from 1 to 7, and one item per score. The GRIM test found all 40 printed means feasible. The GRIMMER test under the sample-SD convention (denominator N minus 1) found 36 of 40 cells feasible. The four cells that were not feasible under that convention are B2 behavioral (5.27, 1.31), E1 emotional (5.05, 1.89), E4 emotional (4.89, 1.96) and E3 behavioral (4.49, 2.00). Under the population-SD convention (denominator N) only 21 of 40 cells were feasible, so the table follows the sample-SD convention for most rows. Under the population-SD convention, B2 behavioral, E1 emotional and E4 emotional are feasible, while E3 behavioral is not feasible under either convention.

Four GRIMMER cells were sealed as substantive checks: B1 behavioral (5.05, 2.27), B4 behavioral (5.00, 2.13), E2 behavioral (3.49, 2.01) and E7 emotional (5.19, 1.70). The derived integer sums are 187, 185, 129 and 192, with derived sums of squares of 1131, 1089, 595 and 1100 respectively. The derived sample SDs are 2.27237, 2.13437, 2.00862 and 1.69702. Each rounds to the printed value.

Three RMSEA checks were sealed for the model-fit footers. Recomputed as the square root of (chi-square minus df) divided by (df times (N minus 1)), the values are 0.04366 for Study 2 (printed 0.044), 0.04670 for Study 3 (printed 0.047) and 0.04836 for the first Study 4 model (printed 0.048). The derived chi-square divided by df ratios are 2.876, 5.639 and 5.434, which round to the printed 2.9, 5.6 and 5.4. The printed chi-square values fall inside the windows that would round RMSEA to the printed value: 5761.2 to 5935.5 for Study 2, 11271.0 to 11673.5 for Study 3 and 10624.3 to 10990.7 for Study 4.

Counts for this bundle: 40 cells were run through GRIM, 40 through GRIMMER under the sample-SD convention, and 40 through GRIMMER under the population-SD convention. Four GRIMMER checks and three RMSEA checks were sealed, for seven substantive checks in total. The Study 4 second model (chi-square 10638.64, df 1949, N 1897) gives RMSEA 0.04849, consistent with the printed 0.048, but it was not sealed because the paper does not explain its change in degrees of freedom. Table 10 and Table 15 dominance sums were added by hand: the Study 2 OCBI column sums to 0.51 against a printed overall fit of 0.50, and each standardized column sums to about 1.00. These rounding-consistent sums were not sealed.

Discrepancies seen but not counted, listed for the orchestrator:

1. Table 3, E3 behavioral, printed 4.49 (2.00). The only integer sum that rounds the mean to 4.49 is 166 (166 divided by 37 is 4.4865). With sum 166, the sum of squares must have the same parity as 166, so 889 is not available. The nearest feasible sample SDs are 1.99474 (sum of squares 888) and 2.00862 (sum of squares 890). The population-SD nearest values are 1.99488 and 2.00838. The printed 2.00 misses the nearest feasible value by less than 0.01 in SD units, which the brief treats as below the 0.2-point threshold, so the cell is recorded here and not sealed. The check also fails at N of 36 and 38, so no denominator in that range reproduces it.
2. Table 3, B2 behavioral, E1 emotional and E4 emotional fail under the sample-SD convention and pass under the population-SD convention. The paper does not state which convention it uses, so these are not counted. At N=38 E1 and E4 also become feasible under the sample-SD convention, but the footer states N=37.
3. Table 15, Study 3, OCBI column, row labelled "0QQ Behavioral": the printed standardized dominance value is 0.015. The same row's dominance value of 0.06 divided by the overall fit of 0.37 gives 0.16, the OCBO column gives 0.05 divided by 0.31 for 0.16, and the printed rank of 2 agrees with 0.16. The printed value is a single-cell typo contradicted by other cells, so it is not counted.
4. Table 11, Study 3, Continuance Commitment against Turnover intention, printed r = -0.04 with a significance star. At N=2,128 the two-tailed threshold is about |r| = 0.0425, and -0.04 rounds from the interval [-0.045, -0.035). The star is consistent only for an unrounded |r| of at least 0.0425, so the flag is near the threshold and is not counted.
5. Table 11 footer defines only the single star for p below 0.05, yet the Affective Commitment row carries a double star (-0.07). This is a symbol-definition issue and is not counted.
6. Table 18 labels the age categories as 1, 2, 3 and 5, with code 4 absent. The label is not a statistic and is not counted.
7. The degrees of freedom in the Study 4 footers fall from 2013 to 1949 when a single QQ Emotional item is removed. The paper does not state the change, so the discrepancy is unexplained and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the E3 behavioral cell, the printed SD of 2.00 would be reproduced by a sample sum of squares of 889 (SD 2.00169). Because the sum of squares of integer ratings always has the same parity as their sum, and the sum here is 166, an even number, the value 889 cannot occur. The adjacent achievable values give SDs of 1.99474 and 2.00862, so the printed value sits between two feasible SDs. Sums of 165 and 167 give means 4.459 and 4.514, which round to 4.46 and 4.51, so the printed mean of 4.49 is compatible only with the sum 166.

For the four sealed GRIMMER cells, the printed mean fixes a single integer sum. For B1, sums of 186 and 188 give means 5.027 and 5.081, which round to 5.03 and 5.08, so only 187 gives 5.05. For B4, sums of 184 and 186 round to 4.97 and 5.03, so only 185 gives 5.00. For E2, sums of 128 and 130 round to 3.46 and 3.51, so only 129 gives 3.49. For E7, sums of 191 and 193 round to 5.16 and 5.22, so only 192 gives 5.19.

For the three RMSEA checks, the printed chi-square values lie well inside the windows that round to the printed RMSEA, so the sealed results are not sensitive to a rounding change of the printed chi-square. A change in the denominator from N to N minus 1 moves the Study 2 RMSEA from 0.04364 to 0.04366, which does not change the printed value.

Values in this report are classified as follows. Printed values are the means, SDs, sample sizes, chi-square values, degrees of freedom and RMSEA figures copied from the tables and methods text. Derived values are the integer sums, sums of squares, recomputed SDs, RMSEA values, chi-square divided by df ratios and dominance sums computed by the audit. No values were read from a figure image, because the paper reports no figures in its XML.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the Table 3 failures is the choice of SD denominator. The paper does not state whether SDs are sample or population values. Under the sample convention, 36 of 40 cells are feasible. Under the population convention, 21 of 40 are feasible. The sealed cells B1, B4 and E2 are feasible under both conventions, so their results do not depend on this choice. E7 is feasible only under the sample convention, and the seal records that assumption.

A second alternative is a different denominator. The table footer states N=37, and the methods text states the same number. Testing N=36, 37 and 38 showed that E3 behavioral is infeasible at all three values under both conventions. For B2 behavioral, E1 emotional and E4 emotional, N=38 under the sample convention makes E1 and E4 feasible, but N=38 contradicts the printed footer, so this alternative was not used to pass those cells.

A third alternative for the RMSEA footers is the denominator N or N minus 1 in the RMSEA formula. The two forms differ by less than 0.00003 in each study, so the rounded printed values are unchanged under either form.

The sample-size consistency of the three CFA footers was also checked against the survey descriptions in Table 2 and the sample-size text. The Study 2, 3 and 4 sample sizes match the footers, and the printed degrees of freedom are 2013 in all three first-model footers. The second Study 4 model with df 1949 was not sealed because its df change is not explained in the paper.

No retraction, expression of concern or prior-scrutiny item was flagged by the precheck for this paper, so no prior-scrutiny note is recorded in proof.json.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the seven substantive checks sealed in proof.json: four GRIMMER checks on Table 3 cells and three RMSEA checks on the CFA footers of Studies 2, 3 and 4. It is not a verdict on the validity of the scale, its factor structure, its measurement invariance, or the substantive conclusions about voice, commitment and turnover intention.

The regression coefficients in Tables 9 and 14 and the relative-weight values in Tables 10 and 15 were not recomputed beyond the dominance sums noted above. The text extraction of the OLS tables omits some cells, so no coefficient-level test was sealed. The Study 2 and Study 3 correlation matrices in Tables 4 and 11 were spot-checked for significance flags near the threshold and were not tested for positive semidefiniteness; the one near-threshold flag is listed above.

The supplement is not in the cache and was not reviewed, although the precheck counted one supplement. The raw survey data are not available, so no sample-level recomputation was possible. The verdict does not rely on any figure image.

Seven checks were sealed, and the discrepancies above were listed rather than counted, under the audit brief's rounding-tolerance rule. Whether the E3 behavioral cell should be sealed as a finding instead is a decision for the orchestrator, because the repository runbook and the brief state different rules for kernel failures of this size.
