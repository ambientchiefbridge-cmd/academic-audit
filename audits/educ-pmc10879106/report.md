# The inherence bias in preschoolers' explanations for achievement differences: replication and extension

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10879106/) in NPJ science of learning (2024, [DOI 10.1038/s41539-024-00218-w](https://doi.org/10.1038/s41539-024-00218-w)) with the authors’ [public deposit](https://osf.io/w9sur/). The files used here are `data_Study1.csv`, `data_Study2.csv`, `script_Studies_1_and_2.R`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Why do children think some classmates perform better than others? I tested the contrast between explanations based on personal attributes and those based on external circumstances. I also checked the separate ratings about a hypothetical classmate’s abilities and social relationships. These ratings include a control question about liking strawberries.

## Audited Claims & Verbatim Quotes

The selected passages include “N = 203) = 106.45,” and “N = 232) = 179.38,”. The methods anchor reads “children used more inherent than extrinsic factors”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Study 1, scenario 1, chi-square. The paper gives 106.45. The calculation gives 106.4483.
- Study 1, scenario 1, coded n. The paper gives 203. The calculation gives 203.
- Study 1, scenario 2, chi-square. The paper gives 179.38. The calculation gives 179.3793.
- Study 1, scenario 2, coded n. The paper gives 232. The calculation gives 232.
- Downward comparison, McNemar. The paper gives 103.39. The calculation gives 103.391.
- Downward, inherent explanations. The paper gives 158. The calculation gives 158.
- Downward, external explanations. The paper gives 30. The calculation gives 30.
- Upward comparison, McNemar. The paper gives 94.13. The calculation gives 94.12651.
- Upward, inherent explanations. The paper gives 161. The calculation gives 161.
- Upward, external explanations. The paper gives 35. The calculation gives 35.
- Frequency, item 1 mean. The paper gives 3.61. The calculation gives 3.609836.
- Frequency, item 2 mean. The paper gives 3.58. The calculation gives 3.578689.
- Frequency, item 3 mean. The paper gives 3.59. The calculation gives 3.591803.
- Frequency, item 4 mean. The paper gives 3.51. The calculation gives 3.514754.
- Frequency, item 5 mean. The paper gives 2.37. The calculation gives 2.367213.
- Frequency, item 6 mean. The paper gives 2.46. The calculation gives 2.463934.
- Frequency, item 7 mean. The paper gives 3.57. The calculation gives 3.568852.
- Duration, item 1 mean. The paper gives 3.27. The calculation gives 3.267213.
- Duration, item 2 mean. The paper gives 3.27. The calculation gives 3.272131.
- Duration, item 3 mean. The paper gives 3.30. The calculation gives 3.298361.
- Duration, item 4 mean. The paper gives 3.18. The calculation gives 3.178689.
- Duration, item 5 mean. The paper gives 2.52. The calculation gives 2.52459.
- Duration, item 6 mean. The paper gives 2.65. The calculation gives 2.65082.
- Duration, item 7 mean. The paper gives 3.26. The calculation gives 3.262295.
- Duration, teacher liking p. The paper gives 0.019. The calculation gives 0.01923674.
- The prose gives 0.019. Its smallest rounding-compatible value, 0.0185, exceeds the maximum of 0.001 stated in the Table 2 note.

## Deterministic Forensic Verification

I counted the two explanation codes in the first file and ran the archived goodness-of-fit calculation in R using those counts. The counts are 175 and 28 for frequency, then 218 and 14 for duration. In Study 2 each response has two separate indicators. I reran the archived McNemar calls in R, and used the discordant pairs with a one-count continuity correction in Python. The replay calculates the ratings from nonmissing responses. Base R and SciPy implement the two-sided midpoint comparisons specified in the original script.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

In the duration scenario, 305 responses give a mean of 3.17869 for perceived teacher liking. Against the stated midpoint of three the probability is 0.01924. This still meets 0.05. For the control item the unrounded probability is 0.00122, which prints as 0.001. The blanket threshold is therefore too strong even though the directions of the observed differences are unchanged. Neither item enters the first study’s comparison of coded explanations.

## Falsification Checks & Alternative Explanations

I checked the two scenarios separately. The frequency scenario has a much smaller probability for teacher liking and cannot be substituted for the duration result. The table specifies two-sided tests. I excluded missing ratings item by item and omitted nonresponses to the paired explanation questions. Both sets of explanation comparisons support the reported direction.

## Limitations & Scope of Verdict

The replay uses the coding in the deposit. I did not reclassify children’s open-ended responses, evaluate bias in the original coding, or assess the consequences of these beliefs for subsequent school outcomes. The two studies differ in how multiple answers were recorded. Social class predictors and the adjusted response-bias regressions are outside this check.

The overstatement is confined to the threshold in a ratings table. Both direct comparisons of explanations reproduce in each study.
