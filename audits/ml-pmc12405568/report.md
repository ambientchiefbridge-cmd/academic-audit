# Climate impacts and future trends of hailstorms in China based on millennial records.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12405568/) in Nature communications (2025, [DOI 10.1038/s41467-025-63028-7](https://doi.org/10.1038/s41467-025-63028-7)) with the authors’ [public deposit](https://github.com/atrmli/data). The files used here are `Fig4.xls`, `Hailstorm-PDO-NAO-variability.xlsx`, `Hailstorm-day-records.xlsx`, `Hailstorm-prediction.xlsx`, `func_plot_fig3.m`, `func_plot_fig4.m`, `mycorr.m`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Do the archived projections for China support both the reported growth in hailstorm days and the levels assigned to the two endpoint years? I compared the Figure 4 data to the scenario paragraph and repeated the correlation calculations for the historical trends and the two Pacific oscillation components.

## Audited Claims & Verbatim Quotes

The selected passages include “coefficient of 0.99 after 1800,” and “an increase of 107%.”. The methods anchor reads “under the RCP 8.5 scenario,”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Trend correlation after 1800. The paper gives 0.99. The calculation gives 0.9902804.
- RCP 8.5 growth (%). The paper gives 107. The calculation gives 106.9854.
- RCP 8.5 days in 2017. Printed 300. The archived 2017 level gives 324.0609. Rounding the baseline to hundreds gives 300.
- RCP 8.5 days in 2072. Printed 620. The archived 2072 level gives 670.7588. Applying the ratio to that rounded baseline and rounding to tens gives 620.
- RCP 2.6 growth (%). The paper reports 59. The script returns 62.43258. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside RCP 8.5 days in 2017.
- RCP 4.5 growth (%). The paper reports 75. The script returns 79.22901. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside RCP 8.5 days in 2017.
- RCP 6.0 growth (%). The paper reports 76. The script returns 94.99212. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside RCP 8.5 days in 2017.

## Deterministic Forensic Verification

I checked the original Hail-fut sheet of Fig4.xls against the prediction workbook. The scenario labels differ between releases. The eight means at the named years match exactly in the same column order. The signed replay checks the binary Excel numeric cells at those positions. I used the RCP names from the original figure file. I divided each change by its own 2017 value. For the earlier observations I translated the MATLAB correlation routine and paired trends by calendar year.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Rounding the 2017 level to hundreds and applying the deposited growth factor gives about 621, or 620 to tens. This rescales the series and leaves the percentage change nearly unchanged. It is one possible numerical explanation. The lower scenarios use 2017 and 2072 by analogy to the explicit high scenario. Their percentages depend on that interpretation. The differences for those scenarios remain even when I round the inputs to individual days.

## Falsification Checks & Alternative Explanations

I checked both source formats, distinguished mean columns from standard deviations and inspected the Figure 4 plotting code. No change of year or ensemble member is needed to reproduce the highest growth rate. The rounded baseline experiment accounts for two displayed endpoints but cannot establish how the authors obtained them. The article gives no separate years for the other three increases.

## Limitations & Scope of Verdict

The reported totals aggregate hail observations and may exceed the number of calendar days in a single place. I did not train the neural network or reproduce the decomposition. The 0.99 correlation is between smooth trends. It cannot by itself establish a cause. The archived oscillatory components give correlations of about minus 0.22 and plus 0.43 with the Pacific index. Separate Fourier filters in the supplement target different series.

All four endpoint changes remain positive. The stated growth under the highest scenario reproduces, while the absolute counts and the other three magnitudes differ.
