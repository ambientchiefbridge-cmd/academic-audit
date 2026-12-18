# Drought drives rapid shifts in tropical rainforest soil biogeochemistry and greenhouse gas emissions.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5890268/) in Nature communications (2018, [DOI 10.1038/s41467-018-03352-3](https://doi.org/10.1038/s41467-018-03352-3)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC5890268/#associated-data). The files used here are `41467_2018_3352_MOESM5_ESM.xlsx`, `PMC5890268.1.xml`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How much did carbon dioxide emissions rise on slopes and in valleys during the 2015 Caribbean drought? I used the archived chamber summaries to check the two increases in the abstract and several methane comparisons. I also recomputed the rainfall shortfall at El Verde from the article totals.

## Audited Claims & Verbatim Quotes

The selected passages include “Soil carbon dioxide emissions increase by 60% on slopes and 163% in valleys.” and “total precipitation in 2015 was only 2035 mm, compared to a mean and standard error of 4219 ± 772 mm per year for the previous decade (2004-2013), representing a 48% decline”. The methods anchor reads “nine automated gas flux chambers, three in each topographic zone”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Slope carbon dioxide increase. The paper gives 60. The calculation gives 59.70267.
- Valley carbon dioxide increase. The paper gives 163. The calculation gives 163.2098.
- Annual rainfall decline. Printed 48. Subtracting the rainfall fraction from one gives 51.76582. Using the rainfall fraction itself gives 48.23418.
- Ridge methane uptake increase. The paper gives 76. The calculation gives 76.18231.
- Slope before drought. The paper gives 3.79. The calculation gives 3.793667.
- Slope during drought. The paper gives 6.06. The calculation gives 6.058587.
- Slope standard deviation before. The paper gives 2.92. The calculation gives 2.920911.
- Slope standard deviation during. The paper gives 4.26. The calculation gives 4.255415.
- Valley methane before drought. The paper gives 17.43. The calculation gives 17.42925.
- Valley methane spread before. Printed 29.60. Pooling the displayed chamber summaries gives 29.60562. Truncating the result to two decimals gives 29.6.
- Valley methane during drought. Printed 1.67. Weighting the chamber means by count gives 1.677217. Truncating the result to two decimals gives 1.67.
- Valley methane spread during. The paper gives 4.09. The calculation gives 4.0888.
- Slope methane uptake. The paper gives 1.93. The calculation gives 1.933592.
- Slope methane spread during. The paper gives 1.73. The calculation gives 1.725851.

## Deterministic Forensic Verification

For each location, period and gas I weighted each chamber mean by the number of observations. The pooled variance combines the sum of squared deviations within each chamber with the variation of chamber means around the pooled mean. I divided the resulting sum by the combined observation count less one. The rainfall check reads 2035 and 4219 millimetres from the archived article XML independently of the spreadsheet.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The two slope means are 3.794 and 6.059. Giving each chamber equal weight gives an increase of about 55 percent. In the valleys the same change of weights raises the estimate from 163 to about 171 percent. The direction survives in both locations. The ridge average instead falls from 1.830 to 1.509, so the overall time effect should not be read as an increase at every site. Two ridge chambers contributed before drought and three during it.

## Falsification Checks & Alternative Explanations

Annual rainfall divided by the historical mean measures the remaining fraction. The loss uses the complement. The same two values give both results, so no stations need to be removed. For valley methane I obtain 1.6772 during drought and a pre-drought standard deviation of 29.6056. Truncating gives 1.67 and 29.60 while nearest rounding gives 1.68 and 29.61. These latter differences concern published precision. The chamber entries are already rounded, so the reconstructed spread in particular need not equal the spread calculated on the original observations.

## Limitations & Scope of Verdict

Only chamber summaries were available for this calculation. Weighting individual measurements can give extra influence to chambers with longer records. I did not refit the repeated measures analysis, establish the timing of methane recovery or estimate the effects of other environmental factors. The baseline precipitation is the decade specified by the study.

The rainfall shortfall and small methane differences do not change the two headline carbon dioxide increases. The methane uptake direction also holds.
