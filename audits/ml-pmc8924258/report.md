# Projected climate-driven changes in pollen emission season length and magnitude over the continental United States.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8924258/) in Nature communications (2022, [DOI 10.1038/s41467-022-28764-0](https://doi.org/10.1038/s41467-022-28764-0)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC8924258/#associated-data). The files used here are `41467_2022_28764_MOESM4_ESM.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Do regional changes in annual pollen totals and the change in the length of the pollen season agree with the two published figure datasets? I compared the historical period with the final twenty years of this century. My main comparison holds land cover and the direct effect of carbon dioxide constant.

## Audited Claims & Verbatim Quotes

The selected passages include “relatively small increases (16 and 26%, respectively)” and “larger increases in E pol,ann (up to 40%),”. The methods anchor reads “Each symbol represents the multi-model mean of the spatially and temporally averaged 15 model members.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Northeast annual increase. The paper gives 16. The calculation gives 16.06345.
- Largest regional increase. The paper gives 40. The calculation gives 39.64238.
- Pacific Northwest increase. The paper gives 26. The calculation gives 26.15771.
- Oak share change in points. The paper gives 8. The calculation gives 7.67265.
- Number of early groups. The paper gives 11. The calculation gives 11.
- Smallest high warming duration gain. Printed 2. Differencing the mean dates for maple gives 1.038596. Counting the next whole day for a positive fraction gives 2.
- Moderate warming duration minimum. The paper gives 1. The calculation gives 0.564552.
- Late group duration minimum. The paper gives 10. The calculation gives 9.72712.
- Late group duration maximum. The paper gives 14. The calculation gives 13.69328.

## Deterministic Forensic Verification

The Figure 5 sheet supplies ten regional totals. I divided each future value by the corresponding historical total and subtracted one before expressing the change as a percent. The contributions from individual groups sum to 100 percent for each column. The oak comparison uses a difference between shares in percentage points. For Figure 1 I subtracted the start date shift from the end date shift. Moving both dates earlier lengthens the season only if the start moves farther.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The Northeast and Southeast define the annual range. The other regions have increases of 37.76 percent in the mountains, 34.73 percent in California and 26.16 percent in the Pacific Northwest. For maple the start advances 8.405 days and the end advances 7.367 days. Their difference is 1.039 days. Rounding upward gives two days, whereas rounding to the nearest day gives one. Under moderate warming the smallest gain is 0.565 days, consistent with one day.

## Falsification Checks & Alternative Explanations

The workbook uses the same late elm label twice. I separated the entries using their timing signs, as specified by the article, and excluded birch from the early group because it has a separate timing response. The resulting group contains eleven entries, including maple explicitly listed in the paper. Neither elm entry defines the early minimum. The upper endpoint is 18.57 days. Rounding upward is one way to obtain the published minimum. The paper does not specify such a convention. The data comparison uses the same plant groups in both calculations.

## Limitations & Scope of Verdict

I did not reconstruct plant distributions, meteorological fields or the daily emission model. Annual totals and maximum daily emissions are different quantities. The separate production doubling experiment is outside this comparison. The annual changes do not quantify exposure or symptoms for individuals.

The lower endpoint for season extension changes by one displayed day. All early groups still gain time, and the separate headline range for climate-driven annual emissions reproduces.
