# ChatGPT-generated help produces learning gains equivalent to human tutor-authored help on mathematics skills

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11125466/) in PloS one (2024, [DOI 10.1371/journal.pone.0304013](https://doi.org/10.1371/journal.pone.0304013)) with the authors’ [public deposit](https://doi.org/10.6084/m9.figshare.23935269). The files used here are `Participants.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

This study compares automated hints, human-authored hints and no hints in four mathematics lessons. I checked whether the learner records recover the reported differences and whether the results can support the stronger equivalence wording in the title. The linked GitHub repository contains tutoring materials. I used the authors’ Figshare participant file for the statistical analysis and implemented the reported analyses independently.

## Audited Claims & Verbatim Quotes

The selected passages include “(F(2, 262) = 5.037,” and “(F(3, 262) = 6.737,”. The methods anchor reads “a Two-Way ANOVA on ranked data was conducted”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Hint type, F. The paper gives 5.037. The calculation gives 5.036818.
- Math topic, F. The paper gives 6.737. The calculation gives 6.736893.
- Hint by topic, F. The paper gives 0.901. The calculation gives 0.9005059.
- ChatGPT vs human, adjusted p. The paper gives 0.416. The calculation gives 0.4161665.
- ChatGPT vs control, adjusted p. The paper gives 0.011. The calculation gives 0.01093752.
- Human vs control, adjusted p. The paper gives 0.087. The calculation gives 0.08716555.
- ChatGPT overall, points. The paper gives 17.00. The calculation gives 17.00102.
- ChatGPT college, points. The paper gives 9.52. The calculation gives 9.517857.
- ChatGPT statistics, points. The paper gives 18.83. The calculation gives 18.83478.
- ChatGPT elementary, points. The paper gives 29.47. The calculation gives 29.47308.
- ChatGPT intermediate, points. The paper gives 9.53. The calculation gives 9.528571.
- Human overall, points. The paper gives 11.62. The calculation gives 11.62326.
- Human college, points. The paper gives 6.25. The calculation gives 6.25.
- Human statistics, points. The paper gives 11.10. The calculation gives 11.10476.
- Human elementary, points. The paper gives 20.50. The calculation gives 20.5.
- Human intermediate, points. The paper gives 5.80. The calculation gives 5.8.
- Control overall, points. The paper gives 1.85. The calculation gives 1.853333.
- Control college, points. The paper gives -7.41. The calculation gives -7.405556.
- Control statistics, points. The paper gives -7.56. The calculation gives -7.563636.
- Control elementary, points. The paper gives 22.66. The calculation gives 22.656.
- Control intermediate, points. The paper gives -4.00. The calculation gives -3.996.

## Deterministic Forensic Verification

I ranked the stored gain scores across all participants using average ranks for ties. For each main effect I compared the additive model with the model containing only the other factor. For the interaction I compared the additive model with all twelve cells. All tests used the full residual mean square with 262 degrees of freedom. Separate R fits with each factor entered last gave the same adjusted sums of squares. I also verified the three reported probabilities from the printed F statistics, including the two flagged by an initial screen which read the same passage twice.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each comparison. The verifier runs the script and compares each target separately. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The three unadjusted two-sided Dunn probabilities, in increasing order, are 0.003646, 0.043583 and 0.416167. Applying Holm adjustment reproduces all three displayed probabilities. The human versus control comparison would cross 0.05 without adjustment. This numerical match identifies a compatible procedure, without uniquely identifying the authors’ software settings. A separate Welch interval for the unranked ChatGPT minus human mean gain spans about −4.16 to 14.91 percentage points at 95 percent confidence.

## Falsification Checks & Alternative Explanations

Checking the outcome scale matters here. A sequential analysis of unranked gains gives a different interaction. Even on ranks, entering condition first gives 4.823. Adjusting each factor for the other reproduces the reported tests. I calculated gains directly from the deposited gain column, avoiding a fresh subtraction of separately rounded pretest and posttest averages.

## Limitations & Scope of Verdict

I did not regrade generated hints, rerun language model generation or evaluate robustness across other tutors. The difference of 5.38 percentage points between hint sources is compatible with outcomes in either direction. An equivalence conclusion would require an educationally justified margin and a test designed to assess it. The narrower abstract claim of no detected difference is supported by the replay.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
