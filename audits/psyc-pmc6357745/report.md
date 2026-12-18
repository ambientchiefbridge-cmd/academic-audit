# Twentieth century redistribution in climatic drivers of global tree growth.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6357745/) in Science advances (2019, [DOI 10.1126/sciadv.aat4313](https://doi.org/10.1126/sciadv.aat4313)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC6357745/#associated-data). The files used here are `aat4313_Data_S2.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Did the mapped area where growth responds positively to temperature shrink by as much as the area sensitive to atmospheric water demand expanded? I checked the mapped changes in Table 1 and the observed climate ranges used to describe the contrast between the two periods.

## Audited Claims & Verbatim Quotes

The selected passages include “experienced changes in monthly T and P of -0.99° to +1.15°C and -15.01 to +12.54 mm”. The methods anchor reads “experienced changes in monthly T and P of -0.99° to +1.15°C and -15.01 to +12.54 mm”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Temperature lower limit. The paper gives -0.99. The calculation gives -0.99.
- Temperature upper limit. The paper gives +1.15. The calculation gives 1.15.
- Precipitation lower limit. The paper gives -15.01. The calculation gives -15.01.
- Precipitation upper limit. The paper gives +12.54. The calculation gives 12.54.
- Positive temperature response in million square kilometres. The later value of 12.1 less the earlier 20.8 gives -8.7, as printed in the change row.
- Positive precipitation response in million square kilometres. The later value of 77.4 less the earlier 77.5 gives -0.1, as printed in the change row.
- Negative vapor pressure deficit response in million square kilometres. The later value of 74.7 less the earlier 66.0 gives 8.7, as printed in the change row.
- Positive drought index response in million square kilometres. The later value of 77.4 less the earlier 78.0 gives -0.6, as printed in the change row.
- Positive temperature response in percentage points. The later value of 15.1 less the earlier 25.9 gives -10.8, as printed in the change row.
- Positive precipitation response in percentage points. The later value of 96.2 less the earlier 96.4 gives -0.2, as printed in the change row.
- Negative vapor pressure deficit response in percentage points. The later value of 92.8 less the earlier 82.0 gives 10.8, as printed in the change row.
- Positive drought index response in percentage points. The later value of 96.2 less the earlier 97.0 gives -0.8, as printed in the change row.

## Deterministic Forensic Verification

Data S2 contains four climate groups, each with two percentile boundaries for twelve months. I compared the lower and upper rows within each group and searched 96 values for each variable. December and February supply the lowest and highest temperature changes. October and August supply the precipitation limits. Table 1 provides a separate comparison. I subtracted the earlier period from the later one for all four responses in both units.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

All four extremes lie in the first group. Removing that group leaves an upper temperature change of 0.73 degrees instead of 1.15, and the upper precipitation change falls from 12.54 to 11.42 millimetres. The large changes in the area table also depend on the denominator used. Relative to the initial 20.8 million square kilometres the temperature-sensitive area fell by about 42 percent. Relative to the entire study envelope the change is 10.8 percentage points.

## Falsification Checks & Alternative Explanations

A single location can respond to several factors. The equal and opposite magnitudes do not imply that exactly the same land changed categories. The table reports each percentage to one decimal. I differenced the percentages as printed, and kept uncertainties separate because variation in a paired change depends on covariance between periods.

## Limitations & Scope of Verdict

These checks use the published monthly summaries and map totals. I inspected the supplied R code in Data S5. The spatial steps call for site and grid objects including growing season temperatures and precipitation. I did not recreate those inputs, rerun the spatial interpolation or estimate uncertainty in the mapped changes. The percentile limits do not describe the most extreme individual tree sites.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish whether the model applies beyond the stated conditions, or rule out alternative explanations for a pattern in the data.
