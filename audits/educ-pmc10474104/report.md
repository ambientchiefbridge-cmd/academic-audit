# "You did incredibly well!": teachers' inflated praise can make children from low-SES backgrounds seem less smart (but more hardworking)

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10474104/) in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00183-w](https://doi.org/10.1038/s41539-023-00183-w)) with the authors’ [public deposit](https://osf.io/rk9q2/). The files used here are `data_study2.xlsx`, `analyses_study2.R`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Do children infer that the more highly praised student is less able or worked harder? These are two distinct questions about the same vignette. I focused on the second study, where a direct reconstruction is possible from the individual responses and the analysis code.

## Audited Claims & Verbatim Quotes

The selected passages include “0.83, thought the student who received inflated praise put in more effort than the student who received modest praise, z = 6.33,” and “0.79, deemed the student who received inflated praise less smart than the student who received modest praise, z = 5.71,”. The methods anchor reads “to examine whether children thought that one student put in more effort than the other.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Inflated vs modest effort z. Printed 6.33. Using the effort responses for the spread gives 6.749191. Taking the ability response column for the spread gives 6.331302.
- Inflated vs modest effort share. The paper gives 0.83. The calculation gives 0.8253968.
- Inflated vs modest ability z. The paper gives 5.71. The calculation gives 5.713614.
- Inflated vs modest ability share. The paper gives 0.79. The calculation gives 0.7936508.
- Modest vs none ability z. The paper gives 4.84. The calculation gives 4.841875.
- Modest vs none ability share. The paper gives 0.76. The calculation gives 0.7619048.
- Inflated vs none ability z. The paper gives 4.84. The calculation gives 4.841875.
- Inflated vs none ability share. The paper gives 0.76. The calculation gives 0.7619048.
- Modest vs none effort z. The paper gives 4.08. The calculation gives 4.082822.
- Modest vs none effort share. The paper gives 0.73. The calculation gives 0.7301587.
- Inflated vs none effort z. The paper gives 4.08. The calculation gives 4.082822.

## Deterministic Forensic Verification

I ran the archived R condition recoding and six proportion calculations using a CSV export of the workbook. The Python replay independently decodes which of three vignettes each child saw in each position and matches the side of the chosen student to the direction of praise. It then divides each proportion minus one half by the sample standard deviation of the binary answers divided by the square root of 63. This follows the supplied choice of scale.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

For inflated versus modest praise, the ability judgment has 50 successes and the effort judgment has 52. Keeping the effort numerator fixed and switching only the column used to compute the standard deviation reproduces the printed statistic. Using the null standard deviation of one half would instead give 5.17. All three reference choices leave the effort result below the stated probability threshold.

## Falsification Checks & Alternative Explanations

I checked vignette order, direction and missingness. All 63 answers are available per contrast. The final effort call selects mi_smart for the spread and mi_effort for the response. Changing which tail is used would change a probability and leave z unchanged. The effort paragraph also prints 73 in one proportion slot. The corresponding 46 of 63 is 0.73016, or 73 percent.

## Limitations & Scope of Verdict

This analysis covers judgments in fictional scenarios. It does not establish how praise changes a student’s subsequent learning. The separate teacher experiment and exploratory analyses of gender and social background remain outside this comparison.

The corrected effort statistic is larger. The ability comparisons reproduce and both sets of judgments still depart from an even split in the reported directions.
