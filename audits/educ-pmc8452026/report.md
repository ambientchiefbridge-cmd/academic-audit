# The relation between home numeracy practices and a variety of math skills in elementary school children

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8452026/) in PloS one (2021, [DOI 10.1371/journal.pone.0255400](https://doi.org/10.1371/journal.pone.0255400)) with the authors’ [public deposit](https://osf.io/vty3c/). The files used here are `data_all_participants.csv`, `data_subset_participants.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Which home activities are associated with children’s arithmetic, conditional on the other activities? I examined calculation and fluency separately. The related parental models address a different question. They ask whether parents who expect more advanced skills also report more challenging activities at home.

## Audited Claims & Verbatim Quotes

The selected passages include “10.1371/journal.pone.0255400.t006 Table 6 Effect sizes and t-values associated with multiple regression analyses of numeracy practices on math subtests across all participants. Practice Quantity Estimation 1 Symbolic number understanding 1 Counting 1 Transcoding 1 Arithmetic calculation 1 Arithmetic fluency 2 η 2 p t η 2 p t η 2 p t η 2 p t η 2 p t η 2 p t Informal <0.001 -0.115 0.010 0.773 0.016 1.008 0.016 0.992 0.045 1.715 0.003 -0.461 Formal basic 0.002 0.326 0.008 -0.687 0.026 -1.279 0.002 -0.356 0.064 -2.055 0.019 -1.096 Formal advanced 0.003 0.435 0.013 0.892 <0.001 0.124 <0.001 -0.174 0.077 2.282 0.091 2.487 R 2 0.019 0.021 0.049 0.018 0.105 0.108 N = 66; p < .05 (two-tailed) in bold; η2ps represent effect sizes that can be considered small (0.01), medium (0.06) or large (0.14) [ 84 ]. 1 Zareki-R 2 WJ-III.” and “Parental advanced expectations 0.032 1.422 0.117 2.850 0.110 2.743”. The methods anchor reads “We then used scores on math subtests as outcomes of multiple regression analyses that included the predictors frequency of informal, formal basic and formal advanced practices.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Advanced calculation. The paper gives 2.282. The calculation gives 2.281826.
- Advanced fluency. The paper gives 2.487. The calculation gives 2.486726.
- Basic calculation. The paper gives -2.055. The calculation gives -2.055121.
- Basic fluency. The paper gives -1.096. The calculation gives -1.095672.
- Informal calculation. The paper gives 1.715. The calculation gives 1.715318.
- Informal fluency. The paper gives -0.461. The calculation gives -0.4608283.
- Model R squared calculation. The paper gives 0.105. The calculation gives 0.1047644.
- Model R squared fluency. The paper gives 0.108. The calculation gives 0.1083996.
- Expectations and informal practice. The paper gives 1.422. The calculation gives 1.421986.
- Expectations and basic practice. The paper gives 2.850. The calculation gives 2.84968.
- Expectations and advanced practice. The paper gives 2.743. The calculation gives 2.742632.

## Deterministic Forensic Verification

I used the standard score columns and all three types of home practice together with a constant. Each coefficient is divided by its residual standard error using 62 error degrees of freedom in the full sample. For the parental analyses I regressed each type of practice on parental arithmetic fluency, basic and advanced expectations and attitude toward mathematics. These fits have 61 residual degrees of freedom.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Advanced questions were sometimes skipped after a negative response to a simpler question. I therefore repeated the arithmetic models in the 58-row deposit with its own practice variables. The positive associations remain. A different pattern appears for basic practice. Its conditional association with calculation is negative, even though the paper gives a near-zero simple correlation of 0.02. The two formal practice measures correlate at 0.76. Their conditional coefficients should not be read as correlations in isolation.

## Falsification Checks & Alternative Explanations

The basic and advanced expectations rows are distinct. Advanced expectations predict reported basic and advanced practices more clearly than informal practices. The statistical evidence for one coefficient and the absence of evidence for another do not amount to a direct comparison of the coefficients. No specific causal benefit of replacing one kind of practice with another was tested.

## Limitations & Scope of Verdict

The deposit offered two datasets for this reconstruction. I did not locate the original fitting code. This analysis does not cover every adjusted model, individual questionnaire item, or the other mathematics subtests. Parent reporting, reverse direction of influence and unmeasured differences between households remain plausible.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
