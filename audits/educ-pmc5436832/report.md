# Profile formation of academic self-concept in elementary school students in grades 1 to 4

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5436832/) in PloS one (2017, [DOI 10.1371/journal.pone.0177854](https://doi.org/10.1371/journal.pone.0177854)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC5436832/). The files used here are `pone.0177854.s003.zip`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Are the grade-specific sample sizes in the elementary school self-concept table recoverable from the released SPSS file? The fourth grade reading figure is important for judging the information available to compare academic domains. I also checked the association between mathematics and German school marks in the upper grades.

## Audited Claims & Verbatim Quotes

The selected passages include “n 1,255 854 862 370 1,173 1,169” and “** .42 * .41 *** 422 1.73 .41 .68 ASC”. The methods anchor reads “Descriptive statistics were computed using IBM SPSS Statistics version 22.0”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Fourth grade reading count. Printed 370. Fourth grade gives 862. Second grade gives 370.
- First grade general count. The paper gives 422. The calculation gives 422.
- First grade math count. The paper gives 365. The calculation gives 365.
- First grade writing count. The paper gives 367. The calculation gives 367.
- First grade reading count. The paper gives 363. The calculation gives 363.
- Second grade general count. The paper gives 716. The calculation gives 716.
- Second grade math count. The paper gives 356. The calculation gives 356.
- Second grade writing count. The paper gives 356. The calculation gives 356.
- Second grade reading count. The paper gives 370. The calculation gives 370.
- Third grade general count. The paper gives 726. The calculation gives 726.
- Third grade math count. The paper gives 334. The calculation gives 334.
- Third grade writing count. The paper gives 333. The calculation gives 333.
- Third grade reading count. The paper gives 338. The calculation gives 338.
- Fourth grade general count. The paper gives 1,255. The calculation gives 1255.
- Fourth grade math count. The paper gives 854. The calculation gives 854.
- Grade 3 mark correlation. The paper gives .65. The calculation gives 0.6498971.
- Grade 4 mark correlation. The paper gives .67. The calculation gives 0.6707201.
- First grade general mean. The paper gives 1.73. The calculation gives 1.727488.
- First grade math mean. The paper gives 1.75. The calculation gives 1.752511.
- First grade writing mean. The paper gives 1.75. The calculation gives 1.751135.
- First grade reading mean. The paper gives 1.73. The calculation gives 1.73416.

## Deterministic Forensic Verification

I reviewed the supplied Mplus variable order and compared SPSS imports using pyreadstat and a separate numeric reader. The replay reads compressed records in the archived file. I counted a scale as observed when at least one of its three items was available and averaged valid items within student. This reproduces the first three grade blocks and the fourth grade general and mathematics counts. For the school marks I used complete pairs within grade.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Restricting reading to complete item sets removes only sixteen fourth graders. In contrast, selecting grade two recovers exactly 370 under the available-item rule. This is a counterfactual match of a count. It cannot establish which records entered the original models. Fourth grade writing has 854 available responses versus 862 shown. The reading count from the archive thus appears in a neighboring column. The paired mark correlations remain about 0.650 and 0.671.

## Falsification Checks & Alternative Explanations

I checked the grade field, item blocks, missing codes, and the possibility of requiring responses to all three reading questions. No grade-specific reading exclusion rule was identified to bring the fourth grade count down to 370. The result is classified by the sample needed to recover that single entry. Copying a count across rows could produce the same pattern.

## Limitations & Scope of Verdict

The counts describe available item data. I did not rerun the categorical factor models or the interactions in Mplus. A few descriptive values also depend on scoring. For example third grade available-item general self-concept averages 1.560, compared with 1.60 reported. Additional scoring instructions or a different export could help reconcile these values.

The discrepancy changes the documented availability of reading measures. It does not establish a different fitted relationship among academic self-concepts.
