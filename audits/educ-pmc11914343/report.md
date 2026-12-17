# Between-word processing and text-level skills contributing to fluent reading of (non)word lists and text

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11914343/) in Reading and writing (2025, [DOI 10.1007/s11145-024-10533-8](https://doi.org/10.1007/s11145-024-10533-8)) with the authors’ [public deposit](https://osf.io/mkurw/). The files used here are `Rubicon_P2_modeling_data.txt`, `Rubicon_P2_regressionANDcommonality - separate discrete variables (manuscript).R`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does naming digits in sequence predict how fluently children read, beyond their speed on individual items? The answer is reported separately for children in two grades. I compared the actual grade labels of the pupils included in each regression with the intended grouping. Table 5 supplies ten final proportions of variance explained. Table 6 supplies the ten standardized serial naming coefficients from the same models.

## Audited Claims & Verbatim Quotes

The selected passages include “digits - .31* - .28* - .20 - .19 - .14 - .19 - .49 - .61 - .48 - .49 Serial digits .32** .23* .32** .27** .21* .08 .39* .56** .33* .40* Vocabulary” and “.00 .07 .00 .00 .01 .02 Total R 2 .50 .55 .47 .56 .46 .55 .52 .46 .60 .64 Hierarchical regressions with four steps. Asterisks indicate significance of R 2 change S simple list, C complex”. The methods anchor reads “The analyses were conducted separately for Grades 3 and 5.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Grade 3, text, serial beta. Printed .21. Selecting by the retained grade gives 0.1108796. Applying the original grade mask gives 0.213129.
- Grade 3, simple nonwords, serial beta. Printed .32. Selecting by the retained grade gives 0.2399566. Applying the original grade mask gives 0.3170837.
- Grade 3, complex nonwords, serial beta. Printed .23. Selecting by the retained grade gives 0.204087. Applying the original grade mask gives 0.2297205.
- Grade 3, simple words, serial beta. Printed .32. Selecting by the retained grade gives 0.2026357. Applying the original grade mask gives 0.3221625.
- Grade 3, complex words, serial beta. Printed .27. Selecting by the retained grade gives 0.2004374. Applying the original grade mask gives 0.2713492.
- Grade 5, text, serial beta. The paper gives .40. The calculation gives 0.4005461.
- Grade 5, simple nonwords, serial beta. Printed .08. Selecting by the retained grade gives 0.3175501. Applying the original grade mask gives 0.07590396.
- Grade 5, complex nonwords, serial beta. Printed .39. Selecting by the retained grade gives 0.3717027. Applying the original grade mask gives 0.3887281.
- Grade 5, simple words, serial beta. Printed .56. Selecting by the retained grade gives 0.5866112. Applying the original grade mask gives 0.5566061.
- Grade 5, complex words, serial beta. Printed .33. Selecting by the retained grade gives 0.3850473. Applying the original grade mask gives 0.3325805.
- Grade 3, text, total R². Printed .46. Selecting by the retained grade gives 0.2685013. Applying the original grade mask gives 0.4590259.
- Grade 3, simple nonwords, total R². Printed .50. Selecting by the retained grade gives 0.4362316. Applying the original grade mask gives 0.4969106.
- Grade 3, complex nonwords, total R². Printed .55. Selecting by the retained grade gives 0.4935144. Applying the original grade mask gives 0.5465905.
- Grade 3, simple words, total R². Printed .47. Selecting by the retained grade gives 0.3860663. Applying the original grade mask gives 0.4679027.
- Grade 3, complex words, total R². Printed .56. Selecting by the retained grade gives 0.4194192. Applying the original grade mask gives 0.5606484.
- Grade 5, text, total R². Printed .64. Selecting by the retained grade gives 0.6770128. Applying the original grade mask gives 0.6404507.
- Grade 5, simple nonwords, total R². Printed .55. Selecting by the retained grade gives 0.5688794. Applying the original grade mask gives 0.5459354.
- Grade 5, complex nonwords, total R². Printed .52. Selecting by the retained grade gives 0.5590698. Applying the original grade mask gives 0.5239086.
- Grade 5, simple words, total R². Printed .46. Selecting by the retained grade gives 0.5322396. Applying the original grade mask gives 0.4567515.
- Grade 5, complex words, total R². Printed .60. Selecting by the retained grade gives 0.6797759. Applying the original grade mask gives 0.5984606.

## Deterministic Forensic Verification

I ran the ten final regression calls from the archived R script, keeping the original row order and replacing the missing-value code −99999 as instructed. There are 78 third graders and 61 fifth graders. Removing incomplete records across the entire data frame leaves 58 and 52. The supplied code applies a grade test from the original 139 rows to the shorter data frame. In R the first regression group then contains 58 third graders and 20 fifth graders. The second contains the remaining 32 fifth graders. These group assignments reproduce all twenty printed entries. I kept the identical 110 records and changed only the grade selection. The Python implementation checks the archived formulas and independently fits standardized least squares with six predictors.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

With aligned grades the probabilities for serial naming in Grade 3 are 0.05086 and 0.07867 for simple and complex nonwords, 0.11177 and 0.10590 for simple and complex words, and 0.421 for text. None meets 0.05. The original mixed group gives 0.0453 for text. In Grade 5, simple nonwords move from p = 0.654 to 0.0066. All five Grade 5 coefficients remain positive. The Grade 5 text coefficient rounds to the same value under either assignment. Vocabulary in the Grade 3 text model moves from p = 0.0195 to 0.148.

## Falsification Checks & Alternative Explanations

I checked the R row names against the grade field before and after omission. I also kept every child with data on just the variables entering each fit. This alternative leaves two of five Grade 3 serial coefficients below 0.05, with p = 0.406 for connected text. All five Grade 5 tests remain below 0.05. Neither reasonable missing-data choice recovers the stated pattern across both grades. The discrepancy is a row alignment problem, independent of coefficient rounding.

## Limitations & Scope of Verdict

These calculations concern the final six-predictor regressions. Separate stepwise changes and commonality analyses are outside this comparison. The relation is observational. Failure to cross a probability threshold in a smaller sample cannot establish a zero effect. The pattern in older readers survives. The data cannot establish a causal change as individual children develop.

The claim across reading tasks weakens. All five third-grade tests lose significance when grade labels are aligned on the same complete cases. Fifth-grade associations persist.
