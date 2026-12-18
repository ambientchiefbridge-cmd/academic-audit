# Global patterns of urban heat shaped by climate and morphology.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376166/) in Nature communications (2026, [DOI 10.1038/s41467-026-73062-8](https://doi.org/10.1038/s41467-026-73062-8)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376166/#associated-data). The files used here are `41467_2026_73062_MOESM3_ESM.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How often does projected climate change contribute more than changes in urban form to the thermal influence of surrounding buildings? I checked the main share across cities and the distribution of present-day heat classes. The article defines this measure in terms of a change in urban heat island intensity. It is distinct from total warming in the city.

## Audited Claims & Verbatim Quotes

The selected passages include “future daytime T BE change in 1531 cities (69%)” and “nighttime T BE change in 1517 cities (69%),”. The methods anchor reads “we divided cities into three T BE categories using the Jenks natural breaks method”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Climate dominates by day. The paper gives 1531. The calculation gives 1531.
- Climate dominates by night. The paper gives 1517. The calculation gives 1517.
- Climate share by day. The paper gives 69. The calculation gives 69.18211.
- Climate share by night. The paper gives 69. The calculation gives 68.54948.
- Distinct cities. The paper gives 2213. The calculation gives 2213.
- High daytime share. The paper gives 11.48. The calculation gives 11.47763.
- High nighttime share. The paper gives 6.87. The calculation gives 6.868504.
- Upper daytime break. The paper gives 0.41. The calculation gives 0.4070067.
- Upper nighttime break. The paper gives 0.39. The calculation gives 0.3945632.
- Cold zone daytime share. The paper gives 24.13. The calculation gives 24.12698.
- Arid zone nighttime share. The paper gives 10.67. The calculation gives 10.66998.
- Minimal interaction by day. The paper gives 38. The calculation gives 38.18346.
- Minimal interaction by night. The paper gives 43. The calculation gives 42.97334.
- Reinforcing warming by day. The paper gives 34. The calculation gives 34.11658.
- Reinforcing warming by night. The paper gives 34. The calculation gives 33.66471.
- Southern form increases. The paper gives 24.4. The calculation gives 24.42334.
- Northern form increases. The paper gives 12.0. The calculation gives 12.0433.
- Northern climate increases. The paper gives 60.2. The calculation gives 60.21651.

## Deterministic Forensic Verification

I read the city records for Figures 3 and 4, checked for duplicate identifiers, and required the present and projected series to cover the same cities. Each city has one vote. I independently located the two natural breaks for three ordered groups by minimizing the total squared deviation around group means over every possible pair of splits. This supplies an upper cutoff for each time of day. The last three checks read the positive categories in the regional summary directly to verify their transcription.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Using the displayed nighttime threshold of 0.39 degrees as an exact cutoff assigns 157 cities to the high group. The fitted break is 0.394563 degrees. Using the unrounded value assigns 152 cities, including 43 in the arid zone. The resulting shares are 6.87 percent overall and 10.67 percent among the 403 arid cities. This explains the apparent difference of five cities without changing any measurement.

## Falsification Checks & Alternative Explanations

I kept the comparable group in the denominator. Excluding those cities would inflate the climate percentage. I also counted minimal interactions and warming interactions separately. A dominant contribution and an interaction can describe the same place, so combining these classifications into a single total would double count cities. The climate shares round to the same integer despite different underlying counts.

## Limitations & Scope of Verdict

The city workbook contains classifications from the fitted models. I did not retrain those models or rerun the climate scenarios. This audit checks the aggregation and the empirical heat classes. It does not estimate uncertainty in the classifications, establish a causal mechanism for individual cities or account for their relative population sizes.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish whether the model applies beyond the stated conditions, or rule out alternative explanations for a pattern in the data.
