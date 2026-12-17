# The effects of declarative learning on early and late motor skill learning.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12789694/) in npj Science of Learning (2025, [DOI 10.1038/s41539-025-00386-3](https://doi.org/10.1038/s41539-025-00386-3)) with the authors’ [public deposit](https://osf.io/yfreh/). The files used here are `interRT.csv`, `vowelRT.csv`, `vowelRT.csv`, `interRT.csv`, `interRT.csv`, `vowelRT.csv`, `analysis_EXP1_OSF.Rmd`, `analysis_EXP2_OSF.Rmd`, `analysis_EXP3_OSF.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does a word task change motor performance after a rest? The key comparison is the difference between groups in the change from training to test. I checked that comparison and its standardized magnitude separately. The reported statistics allow an additional check of two error-rate probabilities and an ambiguous training entry.

## Audited Claims & Verbatim Quotes

The selected passages include “t (103) = -2.06, p = 0.042, d = -0.28.” and “t (103) = -2.15, p = 0.03, d = -0.3,”. The methods anchor reads “We found a significant group difference in the post-rest gain, based on the difference between the three training trials and the first three test trials,”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Exp 3 gain standardized difference. Printed -0.28. Using each arm’s own row count gives -0.4013798. Using the entire sample as each arm size gives -0.2838055.
- Exp 3 gain t. The paper gives -2.06. The calculation gives -2.056366.
- Exp 3 gain probability. The paper gives 0.042. The calculation gives 0.04227543.
- Exp 3 training standardized difference. Printed -0.3. Using each arm’s own row count gives -0.4201787. Using the entire sample as each arm size gives -0.2970978.
- Exp 3 training t. The paper gives -2.15. The calculation gives -2.152678.
- Exp 3 training probability. The paper gives 0.03. The calculation gives 0.03367886.
- Exp 2 training standardized difference. Printed 0.21. Using each arm’s own row count gives 0.2933242. Using the entire sample as each arm size gives 0.2074021.
- Exp 2 training t. The paper gives 1.5. The calculation gives 1.502771.
- Exp 2 training probability. The paper gives 0.14. The calculation gives 0.135958.
- Exp 2 gain standardized difference. Printed -0.075. Using each arm’s own row count gives -0.1064263. Using the entire sample as each arm size gives -0.07525138.
- Exp 2 gain t. The paper gives -0.55. The calculation gives -0.545248.
- Exp 2 gain probability. The paper gives 0.59. The calculation gives 0.5867617.
- Experiment one error rate. t (96) = −0.651, p = 0.51 gives p = 0.5166. Rounding permits 0.51628 to 0.51692. The printed probability lies outside this range.
- Experiment one literal training entry. t (96) = 089, p = 0.37 gives p = 4.6632e-94. Rounding permits 2.7407e-94 to 7.9574e-94. The printed probability lies outside this range.
- Experiment two error rate. t (103) = 1.24, p = 0.21 gives p = 0.21779. Rounding permits 0.21596 to 0.21964. The printed probability lies outside this range.

## Deterministic Forensic Verification

I ran the deposited equal-variance test formulas in R with base aggregation and independently reconstructed the scores in Python. I omitted the first sequence, averaged log response times within sequences, transformed back and averaged within each participant and phase. A zero latency gives its sequence a geometric mean of zero as in R. The windows follow the scripts. The second experiment uses trials 16 through 18 and then trials from 19 onward. The third uses 2 through 4 and 6 through 8. I matched phases by participant identifier.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

For two independent groups the pooled standard deviation difference equals t times the square root of the sum of the reciprocal arm sizes. The R code uses the square root of two divided by the total rows instead. With 53 and 52 participants the multipliers are 0.1952 and 0.1380. The latter reduces every magnitude by about 29 percent. It does not change the original two-sample test. The third experiment already showed a difference during training, limiting the interpretation of subsequent gains.

## Falsification Checks & Alternative Explanations

I compared the arm sizes, participant matching, score sign, and the exact scaling expressions in the three scripts. The total-count multiplier reproduces the printed differences. The error-rate probabilities in experiments one and two are consistent with truncation instead of nearest rounding. Reading 089 literally as 89 fails the printed probability check. A missing decimal giving 0.89 would make the pairing plausible. There is no evidence here for a statistic of that magnitude in the raw data.

## Limitations & Scope of Verdict

In experiment one I found only 46 cued-recall participants in the response-time deposit, against 50 described in the methods, alongside 48 vowel participants. The resulting training t is 0.907 with 92 degrees of freedom. I cannot reconstruct the original 96 degrees or resolve the four absent records. The formal check on the printed 089 is a formatting check only.

The corrected standardized magnitudes increase. Neither gain test switches sides of .05 and the tentative interpretation of an early disruption remains appropriate.
