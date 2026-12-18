# Coral reefs benefit from reduced land-sea impacts under ocean warming.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10511326/) in Nature (2023, [DOI 10.1038/s41586-023-06394-w](https://doi.org/10.1038/s41586-023-06394-w)) with the authors’ [public deposit](https://github.com/jamisongove/Coral-Reef-Persistence). The files used here are `OLR_Probability_Scenario.m`, `OLR_REEF.BUILDER.COVER.csv`, `RunOrdinalRegression.m`, `deltaProbability_2variables.m`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How likely is moderate reef recovery after the 2015 marine heatwave in Hawaiʻi? I checked the four management scenarios in Figure 4 against the archived reef measurements and ordinal regression code. The distinction between a single outcome and reaching at least that outcome matters for interpreting each intervention.

## Audited Claims & Verbatim Quotes

The selected passages include “70% probability of moderate reef-builder cover” and “83% probability of moderate reef-builder cover”. The methods anchor reads “moderate (more than the 25th and less than the 75th percentile)”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- A moderate cover (%). Printed 70. Moderate cover alone gives 55.45793. The cumulative probability including high cover gives 69.86168.
- B moderate cover (%). Printed 83. Moderate cover alone gives 56.77161. The cumulative probability including high cover gives 83.15924.
- Initial low cover (%). The paper gives 83. The calculation gives 82.51659.
- C high cover (%). The paper gives 80. The calculation gives 79.68221.
- Mean cover. The paper gives 24.3. The calculation gives 24.34727.
- Standard error. The paper gives 1.7. The calculation gives 1.654326.
- Minimum cover. The paper gives 3.4. The calculation gives 3.4.
- Maximum cover. The paper gives 51.9. The calculation gives 51.9.
- Reefs surveyed. The paper gives 55. The calculation gives 55.

## Deterministic Forensic Verification

I translated the MATLAB regression and scenario calculations to Python. Screening all 495 sets of four predictors locally by the code’s corrected information criterion selected scraper biomass, wastewater, sediment and rainfall. The signed replay fits that model on 49 complete records using sample standard deviations from each available column. It evaluates the nearest positions on the original 300 point axes for biomass of 30 or 250 and effluent of 600000 or 2500, using the square root scale for effluent.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

At the first threshold the high cover probabilities are 14.40 percent in A and 26.39 percent in B. They rise to 79.68 percent in C. Dividing gives factors of 5.53 and 3.02. Both are inside the reported range. The second threshold gives the chance of at least moderate cover. Subtracting the first threshold gives the chance of moderate cover alone. The latter is still the most likely single category for A and B.

## Falsification Checks & Alternative Explanations

The paper defines moderate cover between two percentiles. In deltaProbability_2variables the second cumulative probability P2 is copied directly into PM. The scenario script reads PM for each single intervention. Holding the records, coefficients and grid fixed recovers both printed values by including high cover. This identifies a category difference larger than rounding. The low and high category checks use the outer tails and reproduce.

## Limitations & Scope of Verdict

These are fitted probabilities for the chosen model. They do not establish the causal effect of changing local management. Missingness varies across predictor sets and a ranking using a common sample could change. I did not repeat the trajectory analysis. Its pseudo F statistic uses a permutation reference distribution, so an ordinary parametric F tail is inappropriate.

The two intermediate category labels change. The headline threefold to sixfold joint advantage for high cover is supported by ratios of 3.02 and 5.53.
