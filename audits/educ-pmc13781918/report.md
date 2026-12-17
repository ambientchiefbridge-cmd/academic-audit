# The association between socioeconomic status and career preparation of Sino-Kazakh college students: multiple psychological mechanisms of perceived university support and career adaptability

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13781918/) in Frontiers in psychology (2026, [DOI 10.3389/fpsyg.2026.1964491](https://doi.org/10.3389/fpsyg.2026.1964491)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC13781918/). The files used here are `Supplementary_file_1.zip`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Can the public survey recover the proposed links between family circumstances, university support and career exploration? I examined the codebook, computed the scales and checked the convention behind the cross-country fit indices. The replay returns the additional scale, correlation and sensitivity results discussed here.

## Audited Claims & Verbatim Quotes

The selected passages include “China ( n = 436) Kazakhstan ( n = 434) Total ( N = 870)” and “Career Adaptability 3.19 0.48 -0.13 -0.30 0.15** 0.27** 0.32**”. The methods anchor reads “Multi-Group Confirmatory Factor Analysis (MGCFA) was implemented”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- China. The paper gives 436. The calculation gives 436.
- Kazakhstan. The paper gives 434. The calculation gives 434.
- Full sample. The paper gives 870. The calculation gives 870.
- Support and adaptability. The paper gives 0.32. The calculation gives 0.3150701.
- Male. The paper gives 368. The calculation gives 368.
- Female. The paper gives 502. The calculation gives 502.
- Junior. The paper gives 293. The calculation gives 293.
- Senior. The paper gives 577. The calculation gives 577.
- STEM. The paper gives 301. The calculation gives 301.
- Business. The paper gives 175. The calculation gives 175.
- Humanities. The paper gives 180. The calculation gives 180.
- Social sciences. The paper gives 125. The calculation gives 125.
- Medicine. The paper gives 89. The calculation gives 89.
- Configural model. With two groups the adjusted RMSEA is 0.05866 versus 0.041 reported. Using the pooled convention without the group multiplier gives 0.04145.
- Metric model. With two groups the adjusted RMSEA is 0.05768 versus 0.041 reported. Using the pooled convention without the group multiplier gives 0.04076.
- Scalar model. With two groups the adjusted RMSEA is 0.05732 versus 0.041 reported. Using the pooled convention without the group multiplier gives 0.04051.

## Deterministic Forensic Verification

I standardized each parent education variable and income within country and averaged the three scores as in Equation 1. I averaged each of the four item sets using the codebook. The full sample gives mean support 2.985 versus 3.17 and exploration 3.015 versus 3.20. Support reliability is 0.479 versus 0.70. Efficacy correlates 0.658 with exploration versus 0.50. A maximum likelihood four-factor model with separate residual variances and freely correlated factors gives a chi-square near 347.86 on 344 degrees of freedom, compared with 842.80 in Table 3.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

I standardized the observed scales separately by country. Each regression includes preceding measures, subjective status and indicator controls for gender, grade, institution type, major and program participation. The resources to support slopes are 0.178 for China and 0.258 for Kazakhstan. The efficacy to exploration slopes are 0.526 and 0.523, close together compared with the published latent paths of 0.43 and 0.56. This observed-score sensitivity analysis preserves one ordering and gives little support for the other.

## Falsification Checks & Alternative Explanations

The two-group fit checks use the group multiplier and allow either N or N minus two in the denominator. A pooled convention explains the approximate scale of the reported values. That choice cannot explain why the unadjusted correlations in Table 2 differ from the file. Even separately the two countries give resource to exploration correlations of 0.303 and 0.368. A different export or transformation remains possible.

## Limitations & Scope of Verdict

The archived CSV permits checks of raw survey conclusions. I could not identify original AMOS project files. Observed-score regressions do not substitute for latent group comparisons, and I did not reproduce the bootstrap mediation intervals. The precise cross-national path differences remain unverified.

Rescaling the fit statistic alone leaves the relative fit pattern intact. The separate data discrepancies weaken confidence in the exact country differences. They do not establish a reversed latent effect.
