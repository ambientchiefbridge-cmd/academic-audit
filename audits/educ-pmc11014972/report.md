# Evidence for a competitive relationship between executive functions and statistical learning

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11014972/) in NPJ science of learning (2024, [DOI 10.1038/s41539-024-00243-9](https://doi.org/10.1038/s41539-024-00243-9)) with the authors’ [public deposit](https://osf.io/2asnb/). The files used here are `Study1_masterdata_fa.csv`, `Study2_masterdata_fa.csv`, `Study1_main_analysis.R`, `Study2_main_analysis.R`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

The paper tests whether individual differences in executive function are associated with learning patterns in a reaction time task. I compared the primary correlations in two studies and examined the printed tests from the block-level models separately.

## Audited Claims & Verbatim Quotes

The selected passages include “-0.012], p = 0.034,” and “-0.014], p = 0.033,”. The methods anchor reads “Block wise median reaction time was used as the outcome variable”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- First factor, study 1 p. The paper gives 0.034. The calculation gives 0.03429233.
- First factor, study 2 p. The paper gives 0.033. The calculation gives 0.03280276.
- First factor, study 2 r. The paper gives -0.170. The calculation gives -0.1704641.
- Second factor, study 2 r. The paper gives -0.034. The calculation gives -0.03404068.
- Second factor, study 2 p. The paper gives 0.672. The calculation gives 0.6721182.
- Action fluency, study 1 r. The paper gives -0.165. The calculation gives -0.164771.
- Semantic fluency, study 2 r. The paper gives -0.167. The calculation gives -0.1669817.
- First factor main effect. F (1,184.01) = 7.99, p = 0.004 gives p = 0.0052239. Rounding permits 0.0052101 to 0.0052378. The printed probability lies outside this range.
- Triplet by factor interaction. F (1,8924) = 4.54, p = 0.031 gives p = 0.033139. Rounding permits 0.033042 to 0.033236. The printed probability lies outside this range.

## Deterministic Forensic Verification

I reran the correlation calls from the public R scripts using the saved factor and learning scores. Python independently calculated the Pearson and rank correlations. As a separate check outside the automated replay, I also reconstructed learning scores from the two trial files. I followed the script filters for practice trials, correct responses, and latencies above 100 milliseconds. I took medians within participant, epoch and triplet type and subtracted the average high-probability time from the average low-probability time. All 186 and 157 participant scores agree with the saved learning column to within a millionth of a millisecond.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Rank correlation using the archived first factor yields approximately −0.152 and −0.150. In the second sample the rank probability is about 0.061. The second factor in that sample gives a Pearson correlation near zero. These associations are small and depend in part on the summary statistic. They do not show that greater executive ability directly interferes with learning.

## Falsification Checks & Alternative Explanations

The two reported F probabilities were evaluated using the printed denominator degrees of freedom, including the fractional denominator in the first test. Varying the displayed F statistics within rounding does not reconcile either probability. Correlation probabilities and mixed-model interaction tests address different estimates.

## Limitations & Scope of Verdict

I did not refit the factor extraction or the block-level mixed models. The first Pearson estimate from the saved scores is −0.155302 and the paper gives −0.156. The small difference exceeds strict final-digit rounding. Recomputing the factor scores in the original environment could help resolve it. The automated comparisons on the first factor target its reported probabilities in both samples.

The probability discrepancies in the block model preserve both decisions at 0.05. The two sample correlations remain negative and nominally significant.
