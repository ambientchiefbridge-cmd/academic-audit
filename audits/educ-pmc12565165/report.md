# The Interplay of Vocabulary, Working Memory, and Math Anxiety in Predicting Early Math Performance

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12565165/) in Journal of Intelligence (2025, [DOI 10.3390/jintelligence13100125](https://doi.org/10.3390/jintelligence13100125)) with the authors’ [public deposit](https://osf.io/vcjhy/). The files used here are `data.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Are vocabulary and working memory associated with mathematics performance among these 467 children? I examined the observed scores and separately reconstructed the model of indirect relationships. The confirmed arithmetic issue concerns the participant description.

## Audited Claims & Verbatim Quotes

The selected passages include “General Vocabulary (GVoc) 12.18 3.64” and “Vocabulary (GVoc) 12.18 3.64 — 2. Math Vocabulary (MVoc) 30.51 4.45 .19 *** — 3. Working”. The methods anchor reads “Working memory was modelled as a latent construct composed of three indicators:”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- General vocabulary mean. The paper gives 12.18. The calculation gives 12.18415.
- General vocabulary SD. The paper gives 3.64. The calculation gives 3.641282.
- Math vocabulary mean. The paper gives 30.51. The calculation gives 30.50964.
- Math vocabulary SD. The paper gives 4.45. The calculation gives 4.445837.
- Math vocabulary with general vocabulary. The paper gives .19. The calculation gives 0.1883215.
- Working memory mean. The paper gives 3.01. The calculation gives 3.010707.
- Working memory SD. The paper gives 1.23. The calculation gives 1.230525.
- Working memory with general vocabulary. The paper gives .16. The calculation gives 0.1603189.
- Working memory with math vocabulary. The paper gives .26. The calculation gives 0.2608971.
- Anxiety mean. The paper gives 2.35. The calculation gives 2.345958.
- Math performance mean. The paper gives 2.33. The calculation gives 2.334761.
- Math performance SD. The paper gives 1.62. The calculation gives 1.62318.
- Math performance with general vocabulary. The paper gives .25. The calculation gives 0.2464815.
- Math performance with math vocabulary. The paper gives .28. The calculation gives 0.2843807.
- Math performance with memory. The paper gives .41. The calculation gives 0.4138665.
- Anxiety reliability. The paper gives 0.86. The calculation gives 0.8575213.
- Weighting the school-type means by 35, 382 and 50 children gives 64.36274, outside rounding of 64.33. Even lowering both positive means by 0.005 and keeping the third at the lower bound of zero gives 64.3583.

## Deterministic Forensic Verification

I averaged both fluency measures, the three memory scores and the three mathematics scores within child, keeping the math vocabulary score as supplied. The simple mean of the sixteen anxiety items gives the published mean and its internal consistency is 0.858. The sample deviation of that average is 0.760 against 0.68. Its correlation with math performance is −0.395 versus −0.27. Correlations with the two vocabulary scores and memory are −0.163, −0.219 and −0.220 compared with −0.14, −0.19 and −0.17. The replay returns these additional results. The precise scoring behind this column is uncertain.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

I also fit an ordinal WLSMV model in lavaan using the loadings pattern in Table A1 and regressions in Table 2. With 264 degrees of freedom this reconstruction gave a negative latent variance. Allowing the three mediator residuals to covary produced a different model with 261 degrees of freedom. Its standardized memory and numerical anxiety paths to performance were about 0.410 and −0.389. The directions agree, but this does not validate the relative sizes of the indirect effects.

## Falsification Checks & Alternative Explanations

School vulnerability is a school-level measure. Weighting schools equally instead of weighting by pupils could produce a different overall value. The methods give the category counts as numbers of children and supply no separate weights. The discrepancy is specific to a pupil-weighted reading. It persists even if the private school value is rounded because the stated scale has a lower bound of zero.

## Limitations & Scope of Verdict

The repository provides a workbook without the original model syntax. The model reconstructions are exploratory and separate from the automated observed-score checks. Different estimator settings or residual constraints may matter. Direct associations cannot establish mediation or its temporal ordering.

The vulnerability mean is descriptive and is not a predictor in the reported paths. Both positive vocabulary correlations reproduce. The small ranking difference between the two total effects is unverified.
