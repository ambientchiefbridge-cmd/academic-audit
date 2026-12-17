# Daily exposure to virtual nature reduces symptoms of anxiety in college students

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9868517/) in Scientific reports (2023, [DOI 10.1038/s41598-023-28070-9](https://doi.org/10.1038/s41598-023-28070-9)) with the authors’ [public deposit](https://osf.io/r73x5/). The files used here are `PrePost_w.csv`, `2_analyze_data.R`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

This college study estimates the difference in changes between students who viewed virtual nature and controls. I compared all four adjusted outcomes in Table 2 and checked the meaning of the double star on the worry result.

## Audited Claims & Verbatim Quotes

The selected passages include “decreased by an average of 6.3 points” and “0.018**”. The methods anchor reads “We used four sets of stepwise regressions”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Worry, adjusted decrease. The paper gives 6.3. The calculation gives 6.299344.
- Worry, group p. The paper gives 0.018. The calculation gives 0.01750493.
- Worry, R squared. The paper gives 0.16. The calculation gives 0.1641783.
- Panic, group p. The paper gives 0.058. The calculation gives 0.05839822.
- Panic, R squared. The paper gives 0.13. The calculation gives 0.1337822.
- Depressive symptoms, group p. The paper gives 0.93. The calculation gives 0.9291245.
- Depressive symptoms, R squared. The paper gives 0.075. The calculation gives 0.0749147.
- Rumination, group p. The paper gives 0.69. The calculation gives 0.6853463.
- Rumination, R squared. The paper gives 0.087. The calculation gives 0.08664779.
- The text and table give 0.018. The legend assigns two stars to probabilities below 0.01. That mark is incompatible even at the lower rounding limit of 0.0175.

## Deterministic Forensic Verification

I ran the eight base and augmented linear model statements from the public R script using its cleaned wide table. The Python replay independently fits the four augmented models. They contain a constant, gender indicator, changes in sleep and physical activity, pandemic semester indicator and group assignment. There are 40 observations and 34 residual degrees of freedom. In the worry model the group coefficient is −6.29934 with standard error 2.52214. The script reports its negative as a decrease to match the wording in the results.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

For the four group tests treated as one family, a Holm adjustment would give roughly 0.070 for the smallest probability. The article reports individual tests. This is a sensitivity analysis, not a claim that a particular adjustment was mandatory. The distinction matters when interpreting the only probability below 0.05.

## Falsification Checks & Alternative Explanations

Using standardized coefficients in place of unstandardized coefficients changes the units but does not change the coefficient test when its standard error is transformed consistently. Both the printed probability and the full-precision R output exceed 0.01. The footnote could be the entry needing revision.

## Limitations & Scope of Verdict

I started with the deposited change scores and did not reproduce upstream cleaning, the weekly exposure calculations or subgroup interactions. The numeric result supports the individual comparison at 0.05. It does not establish a broad benefit across the four outcomes.

The printed significance symbol overstates precision. The reported probability and adjusted decrease both reproduce. The nominal worry result survives at 0.05.
