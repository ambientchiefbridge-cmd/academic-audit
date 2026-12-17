# Beware the myth: learning styles affect parents', children's, and teachers' thinking about children's academic potential

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10582039/) in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00190-x](https://doi.org/10.1038/s41539-023-00190-x)) with the authors’ [public deposit](https://osf.io/exa9p/). The files used here are `E3_Data.xlsx`, `E2_Data_Combined.xlsx`, `Child_Learning_Style_E1-3.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Do the ratings adults gave hypothetical schoolchildren depend on the label attached to the learner? I checked Experiment 3 across all seven subjects and separately compared the number of participants in the Experiment 2 workbook with the methods and abstract.

## Audited Claims & Verbatim Quotes

The selected passages include “b Learning Style*Subject Type = -0.60,” and “b Learning Style = 0.07,”. The methods anchor reads “We ran a mixed linear effects model including main effects of Subject Type”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Style by subject type coefficient. The paper gives -0.60. The calculation gives -0.5972917.
- Learning style. The paper gives 0.07. The calculation gives 0.06604167.
- Subject type coefficient. The paper gives -0.69. The calculation gives -0.6897917.
- Experiment 2 teachers. The paper gives 94. The calculation gives 94.
- Experiment 2 parents. The paper gives 79. The calculation gives 79.
- Math visual mean. The paper gives 7.36. The calculation gives 7.355.
- Math visual SD. The paper gives 1.79. The calculation gives 1.787442.
- Math hands-on mean. The paper gives 5.82. The calculation gives 5.815.
- Math hands-on SD. The paper gives 1.91. The calculation gives 1.910241.
- Science visual mean. The paper gives 7.62. The calculation gives 7.62.
- Science visual SD. The paper gives 1.55. The calculation gives 1.548415.
- Science hands-on mean. The paper gives 7.80. The calculation gives 7.795.
- Science hands-on SD. The paper gives 1.72. The calculation gives 1.722734.
- Language visual mean. The paper gives 7.15. The calculation gives 7.15.
- Language visual SD. The paper gives 1.86. The calculation gives 1.864101.
- Language hands-on mean. The paper gives 5.67. The calculation gives 5.67.
- Language hands-on SD. The paper gives 1.69. The calculation gives 1.68681.
- Social studies visual mean. The paper gives 6.96. The calculation gives 6.955.
- Social studies visual SD. The paper gives 1.96. The calculation gives 1.960149.
- Social studies hands-on mean. The paper gives 5.55. The calculation gives 5.55.
- Social studies hands-on SD. The paper gives 1.72. The calculation gives 1.715287.
- Art visual mean. The paper gives 8.61. The calculation gives 8.61.
- Art visual SD. The paper gives 1.55. The calculation gives 1.545914.
- Art hands-on mean. The paper gives 9.09. The calculation gives 9.085.
- Art hands-on SD. The paper gives 1.10. The calculation gives 1.097175.
- Gym visual mean. The paper gives 7.07. The calculation gives 7.07.
- Gym visual SD. The paper gives 2.04. The calculation gives 2.036131.
- Gym hands-on mean. The paper gives 9.01. The calculation gives 9.01.
- Gym hands-on SD. The paper gives 1.23. The calculation gives 1.231863.
- Music visual mean. The paper gives 6.69. The calculation gives 6.685.
- Music visual SD. The paper gives 1.87. The calculation gives 1.874391.
- Music hands-on mean. The paper gives 8.25. The calculation gives 8.25.
- Music hands-on SD. The paper gives 1.56. The calculation gives 1.558733.
- The group sizes sum to 173, one more than 172 in the abstract. The deposited workbook has 173 unique respondents with two answers apiece.

## Deterministic Forensic Verification

I used the archived R model and sum contrasts with a base R reshape in place of the workbook import and gather step. The mixed model includes a random intercept for each participant. In this balanced design, each person rates both labels in all seven subjects. Equal weighting of the four combinations of label and subject type recovers the fixed contrasts. For the interaction Python divides the difference of the two label contrasts by four. The script checks the negative signs of the interaction and subject type coefficients before comparing the signed values.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The visual label leads in math, language arts and social studies. In science the hands-on mean is higher by only 0.175. Omitting science would enlarge the mean advantage for the visual label in the core group. Keeping all four specified subjects gives the same qualitative pattern. This comparison measures expectations about grades, independent of whether adapting instruction to a label actually changes learning.

## Falsification Checks & Alternative Explanations

I checked for repeated IDs across the two groups and for a partially answered questionnaire. There are 346 rows and 173 distinct identifiers, with a smarter and a sportier response per person. The parent and teacher counts correspond to the final sample after exclusions. Counting each answer as a separate respondent would double that total.

## Limitations & Scope of Verdict

I did not verify the qualitative coding or Experiment 1. This count check does not refit the Experiment 2 response model. The ratings are bounded judgments of hypothetical students. No inference about actual intelligence or differences in real test scores follows from these calculations.

The sample size difference concerns the Experiment 2 abstract. It does not change the Experiment 3 contrasts or the underlying responses.
