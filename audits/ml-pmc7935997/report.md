# Large-scale shift in the structure of a kelp forest ecosystem co-occurs with an epizootic and marine heatwave.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7935997/) in Communications biology (2021, [DOI 10.1038/s42003-021-01827-6](https://doi.org/10.1038/s42003-021-01827-6)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC7935997/#associated-data). The files used here are `42003_2021_1827_MOESM4_ESM.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How strong is the evidence for a decline in the annual number of marine heatwave days after the onset of the Pacific heatwave? I compared the regression results in Supplementary Table 2 with the annual records for northern California and checked whether the table applies its own significance rule.

## Audited Claims & Verbatim Quotes

The selected passages include “8.6x10-2 2.8x10-2 0.024 0.77 6.4x10-4 5.4x10-5 0.97 MHW days -5.5x10-3 4.2x10-3 0.74 -0.64 0.66 5.03x10-2 2.7x10-2 7.4x10-2 0.11 Purple urchin 9.8x10-3 0.46 3.03x10-2 0.56 0.88 1.8x10-2 0.25 0.64” and “3.7x10-3 2.1x10-2 0.78 -3.0x10-2 9.2x10-2 7.7x10-2 Spring nitrate 3.5 x10-2 0.11 8.6x10-2 2.8x10-2 0.024 0.77 6.4x10-4 5.4x10-5 0.97 MHW days -5.5x10-3 4.2x10-3 0.74 -0.64 0.66 5.03x10-2 2.7x10-2 7.4x10-2”. The methods anchor reads “Standardized indices overlaid with Ordinary Least Square Regression”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Heatwave trend p in percent. The paper gives 5.03. The calculation gives 5.027146.
- Heatwave count p in percent. The paper gives 5.03. The calculation gives 5.028613.
- Heatwave days slope after onset. The paper gives -0.64. The calculation gives -0.6423429.
- Heatwave days R squared after onset. The paper gives 0.66. The calculation gives 0.6575139.
- Heatwave days p before onset. The paper gives 0.74. The calculation gives 0.7376492.
- Heatwave days p across record. The paper gives 0.11. The calculation gives 0.1146668.
- Spring nitrate R squared before onset. The paper gives 0.11. The calculation gives 0.1050269.
- Spring nitrate R squared after onset. The paper gives 0.024. The calculation gives 0.02440725.
- Spring nitrate p after onset. The paper gives 0.77. The calculation gives 0.7675642.
- Spring nitrate p across record. The paper gives 0.97. The calculation gives 0.9664616.
- Kelp p before onset. The paper gives 0.98. The calculation gives 0.983738.
- Kelp p after onset. Printed 0.78. The six annual indices gives 0.7865593. Truncating the probability after two places gives 0.78.
- The p cell for the six-year trend is bold and shaded on page 4. The legend defines this as p below 0.05. The entry 5.03 times ten to the minus two is 0.0503. Even the low end of its rounding interval exceeds 0.05. Removing the shading resolves this mismatch.

## Deterministic Forensic Verification

The source workbook lists annual heatwave days, spring nitrate and canopy indices in Figure 4. I fit separate straight lines with an intercept using actual calendar years for 1985 through 2013, 2014 through 2019 and the full series. The comparisons use two-sided slope tests. The percentage entries multiply the probability by one hundred to match the coefficient printed in scientific notation. I read the shading visually in the supplementary PDF. The numerical test can be repeated without relying on color.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The six counts are 115, 117, 33, 35, 3 and 39. The raw slope is about minus 20.57 days per year. Using standardized values gives a slope of minus 0.642 and a probability of 0.05027. Both exceed the significance cutoff on the probability scale. Canopy area averaged 1.872 square kilometres before 2014 and 0.090 thereafter. The decline between periods is distinct from a slope within the last six years.

## Falsification Checks & Alternative Explanations

I retained every year in the environmental windows identified in the supplement. Truncating the late kelp probability gives 0.78 whereas rounding gives 0.79. This is a display sensitivity only. The alternative uses the same six observations and does not establish any sample exclusion. The heatwave label is a separate issue. Changing the scale from the standardized index to the counts leaves the decision unchanged.

## Limitations & Scope of Verdict

The separate animal time series have missing observations. Exploratory fits to the standardized entries give a whole-period urchin slope of 0.181 versus 0.25 and a late sunflower star slope of minus 0.0021 versus minus 0.021. These require clarification of the original inputs and scaling. I did not reconstruct the forecast models or establish what caused the ecosystem change. A [published correction](https://doi.org/10.1038/s42003-021-01993-7) preceded this audit.

The errors concern a short trend label and a final digit. The large difference in canopy area before and after onset remains evident in both workbook sheets.
