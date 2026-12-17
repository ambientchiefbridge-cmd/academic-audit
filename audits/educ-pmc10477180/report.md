# Shared and distinct neural correlates of first and second language morphological processing in bilingual brain

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10477180/) in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00184-9](https://doi.org/10.1038/s41539-023-00184-9)) with the authors’ [public deposit](https://osf.io/29e3j/). The files used here are `lme.csv`, `lme_2factor.R`, `Read me.txt`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

When bilingual participants recognized words, was their speed related to language and the type of word preceding the target? I checked the response-time model and then checked whether the printed brain-response test statistics and their degrees of freedom recover the reported probabilities. Only the behavioral models were refitted. The electrophysiology and optical signals are separate evidence.

## Audited Claims & Verbatim Quotes

The selected passages include “(estimate = 126.029, t = 3.721” and “(estimate = 20.666, t = 2.864,”. The methods anchor reads “language and priming type were treated as fixed factors,”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Language term, t. Printed 3.721. Selecting the language row gives 17.4562. Selecting the intercept row gives 3.720648.
- Language difference, ms. The paper gives 126.029. The calculation gives 126.0286.
- Priming difference, ms. The paper gives 20.666. The calculation gives 20.66606.
- Priming term, t. The paper gives 2.864. The calculation gives 2.86379.
- Interaction estimate, ms. The paper gives -18.977. The calculation gives -18.97693.
- Interaction term, t. The paper gives -1.841. The calculation gives -1.841326.
- Channel 1. F (1,29) = 6.9019, p = 0.0136 gives p = 0.013615. Rounding permits 0.013614 to 0.013615.
- Channel 3. F (1,29) = 8.382909, p = 0.007128 gives p = 0.0071279. Rounding permits 0.0071279 to 0.0071279.
- Channel 19. F(1,29) = 8.982393, p = 0.00554 gives p = 0.0055396. Rounding permits 0.0055396 to 0.0055396.
- Channel 9. F (1, 29) = 4.941975, p = 0.034166 gives p = 0.034166. Rounding permits 0.034166 to 0.034166.
- Channel 15. F (1, 29) = 7.842814, p = 0.008987 gives p = 0.0089874. Rounding permits 0.0089874 to 0.0089874.
- Channel 16. F (1,29) = 8.410107, p = 0.007046 gives p = 0.007046. Rounding permits 0.007046 to 0.007046.
- Channel 10. t (29) = 1.88, p = 0.07 gives p = 0.070188. Rounding permits 0.069486 to 0.070896.
- Early potential, language. F (1,29) = 41.362, p < 0.001 gives p = 4.9134e-07. Rounding permits 4.9129e-07 to 4.9139e-07.
- Early potential, secondary F. F (1,29) = 3.849, p = 0.059 gives p = 0.059437. Rounding permits 0.059422 to 0.059453.
- P250, region. F (1,29) = 10.631, p = 0.003 gives p = 0.0028417. Rounding permits 0.0028411 to 0.0028422.
- P250, region by language. F (1,29) = 4.997, p = 0.033 gives p = 0.033255. Rounding permits 0.033247 to 0.033264.
- P250, laterality by priming. F (2,58) = 5.597, p = 0.011 gives p = 0.00599. Rounding permits 0.0059875 to 0.0059925. The printed probability lies outside this range.
- Later negativity, three-way effect. F (2,58) = 9.99, p = 0.002 gives p = 0.00018702. Rounding permits 0.00018633 to 0.00018772. The printed probability lies outside this range.

## Deterministic Forensic Verification

I used the archived R script to rerun the linear and logistic mixed models with lme4. The deposited file contains 7,064 trials from 30 participants after cleaning. The speed regression uses an intercept for each participant, the language and priming factors, their interaction, and five covariates. The Python replay independently estimates the random intercept and residual variances by restricted maximum likelihood. The language coefficient divided by its standard error of 7.21970 gives 17.4562. The intercept is 750.057 with standard error 201.593, giving 3.72065. Both R and Python recover this distinction.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Chinese and morphological trials are the reference categories. The model estimates a semantic delay of 20.666 milliseconds in Chinese and 1.689 in English. The interaction has t = −1.841, so the data leave uncertainty about the difference between those effects. In the separate accuracy fit the English coefficient is −0.57843 with z = −3.5344. The reversed contrast is positive, consistent with the direction described in the text. The accuracy paragraph also contains conflicting language about whether there is a language effect. The cleaned accuracy proportion of 0.95215 cannot directly test a pre-cleaning percentage.

## Falsification Checks & Alternative Explanations

I checked factor coding, the order of fixed effects and the interaction. Reversing a contrast changes the sign and cannot explain the gap in magnitude. The reported statistic matches a different row of the same model. For the two repeated-measures tests, an unstated correction for dependence could change probabilities. No adjusted degrees of freedom or correction factor accompany these entries. Both differences concern the published pairings, without an inference about which adjustment was used.

## Limitations & Scope of Verdict

The supplied table contains behavioral trials after preprocessing. I cannot reconstruct the rejected trials from this file. The neural probability checks assume the printed reference degrees of freedom. They do not rerun the original signal processing, verify multiple-comparison decisions for all channels, or establish whether the same neural resources process the two languages.

The language effect remains clear. Both brain-response tests still meet 0.05 using the displayed degrees of freedom. The discrepancies do not reverse the reported patterns.
