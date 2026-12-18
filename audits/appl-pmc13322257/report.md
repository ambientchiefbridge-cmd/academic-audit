# Accelerating glacier recession contrasts rock glacier stability in a temperate mountain range.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13322257/) in Science advances (2026, [DOI 10.1126/sciadv.aee5865](https://doi.org/10.1126/sciadv.aee5865)) with the authors’ [public deposit](https://zenodo.org/records/19656373). The files used here are `Teton_Lidar_paper-Paper.zip`, `TetonCryosphere-v1.0.0.zip`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Did streams fed by snowfields in the Teton Range warm faster than streams supplied by glaciers? I checked the size and uncertainty of the modeled August changes between 2015 and 2024. The three water sources provide a direct comparison over the same interval.

## Audited Claims & Verbatim Quotes

The selected passages include “increased by +3.41°C” and “0.091° to 7.48°C)”. The methods anchor reads “We modeled stream temperature from 2015 to 2024”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Snowfield change. The paper gives +3.41. The calculation gives 3.405646.
- Snowfield lower limit. The paper gives 0.091. The calculation gives 0.09051822.
- Snowfield upper limit. The paper gives 7.48. The calculation gives 7.475986.
- Snowfield warming share (%). The paper gives 97.8. The calculation gives 97.75.
- Cirque glacier change. The paper gives +0.89. The calculation gives 0.8889247.
- Cirque glacier lower limit. The paper gives -0.32. The calculation gives -0.3177453.
- Cirque glacier upper limit. The paper gives 2.58. The calculation gives 2.582534.
- Cirque glacier warming share (%). The paper gives 93.0. The calculation gives 92.975.
- Rock glacier change. The paper gives +0.59. The calculation gives 0.5922728.
- Rock glacier lower limit. The paper gives -0.37. The calculation gives -0.371873.
- Rock glacier upper limit. The paper gives 1.93. The calculation gives 1.933559.
- Rock glacier warming share (%). The paper gives 87.9. The calculation gives 87.925.

## Deterministic Forensic Verification

I reran the Figure 3 notebook’s Python grouping and summary on the released predictions. The file contains 112000 values. I grouped by source and calendar year to recover annual means. For each source, I compared 4000 predictions for August 15 in each endpoint year. The R analysis calculates changes within a posterior draw. I paired the two endpoint vectors in their stored order, calculated their differences and took the central 95 percent using linear quantile interpolation.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The difference of two means is invariant to the order of predictions. The interval for a difference depends on how draws are paired. The archived table omits explicit draw identifiers. Keeping its row order reproduces all six published limits. In that order the numbers of positive differences are 3910 for snowfields, 3719 for cirque glaciers and 3517 for rock glaciers. Dividing by 4000 gives the reported percentages at the displayed precision.

## Falsification Checks & Alternative Explanations

I compared the endpoint calculation to the Figure 3 code from the companion archive at Zenodo record 20602531. The notebook computes uncertainty bands within a year. Subtracting the two bands would discard the pairing used for changes. I also checked that both years have the same number of predictions for every water source. Intermediate years are unnecessary for this comparison.

## Limitations & Scope of Verdict

The archived predictions allow a replay of the stream temperature summaries. I did not refit the hierarchical model to the sensor time series, check the digital elevation measurements or calculate a separate rate of ice loss. The warming shares count increases in modeled August temperature. They do not predict how often any particular stream will warm from one observed summer to the next.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish whether the model applies beyond the stated conditions, or rule out alternative explanations for a pattern in the data.
