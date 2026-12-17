# Judgments of Learning Following Retrieval Practice Produce Minimal Reactivity Effect on Learning of Education-Related Materials

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10607076/) in Journal of Intelligence (2023, [DOI 10.3390/jintelligence11100190](https://doi.org/10.3390/jintelligence11100190)) with the authors’ [public deposit](https://osf.io/4wj7b/). The files used here are `exp1.csv`, `exp2.csv`, `exp3.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

The authors tested whether asking people to predict their own future recall improved later scores after retrieval practice. I checked all three final-test contrasts and the second experiment’s test of whether participants could distinguish stronger from weaker memories. These are separate questions.

## Audited Claims & Verbatim Quotes

The selected passages include “t (135) = 0.57,” and “M = 82.85,”. The methods anchor reads “A pre-planned one-tailed Bayesian independent t -test was performed”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Experiment 1, final test t. The paper gives 0.57. The calculation gives 0.5706512.
- Experiment 1, judgments mean. The paper gives 82.85. The calculation gives 82.85024.
- Experiment 1, comparison mean. The paper gives 81.50. The calculation gives 81.4951.
- Experiment 2, final test t. The paper gives -0.15. The calculation gives -0.1494463.
- Experiment 2, judgments mean. The paper gives 63.46. The calculation gives 63.46154.
- Experiment 2, comparison mean. The paper gives 64.25. The calculation gives 64.25439.
- Experiment 3, final test t. The paper gives 0.97. The calculation gives 0.9693252.
- Experiment 3, judgments mean. The paper gives 71.02. The calculation gives 71.02273.
- Experiment 3, comparison mean. The paper gives 67.61. The calculation gives 67.61364.
- Experiment 2, gamma t. The paper gives 3.54. The calculation gives 3.540999.

## Deterministic Forensic Verification

The OSF deposit supplies three data tables. I implemented the tests in R and Python. For each experiment, group one corresponds to the published judgment group by size and mean. I pooled the two within-group variances and used the reported sample sizes of 137, 77 and 132 to check the residual degrees of freedom. The separate calibration calculation uses 37 nonmissing gamma values out of 39 participants in the judgment group.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The first experiment gives p about 0.2846. Direct two-place rounding gives 0.28, while rounding first to 0.285 and then to two places can yield 0.29 as printed. The displayed t also permits 0.29. In the second experiment the effect points against the prediction, so the correct upper tail exceeds one half. Doubling every probability or always using the smaller tail would misrepresent the planned comparisons.

## Falsification Checks & Alternative Explanations

Footnotes 1 and 2 explain why one-sided tests appear with conventional two-sided intervals. The extra calibration test gives p about 0.00112 two-sided and 0.00056 for the stated greater-than-chance direction. Only the directional interpretation fits the printed bound below 0.001. The calibration tail is less explicit than the final-test tail, and both support above-chance discrimination.

## Limitations & Scope of Verdict

I did not reproduce the Bayes factors or the sensitivity analysis using 165 records. The public second experiment file contains 77 records. Agreement with a null test cannot show that any practical benefit is exactly zero.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
