# A randomized controlled trial on the digital socio-emotional competence training Zirkus Empathico for preschoolers

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10279671/) in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00169-8](https://doi.org/10.1038/s41539-023-00169-8)) with the authors’ [public deposit](https://osf.io/vzgtb/). The files used here are `qn_data_itt.RData`, `Script_2_Conf_Analysis.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Did the training produce the same pattern on parent ratings and direct child assessments? I tested the eight immediate changes in Table 1 for the full assigned sample and compared the annotations for the parent recognition effect across the article.

## Audited Claims & Verbatim Quotes

The selected passages include “3.67 (4.78) 7.98 0.006 0.57” and “0.25 (0.84) 2.13 0.14 0.04”. The methods anchor reads “F and p -values refer to the training main effect from the ANCOVAs without training time.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Child recognition F. The paper gives 7.98. The calculation gives 7.979358.
- Child recognition training gain. The paper gives 3.67. The calculation gives 3.666667.
- Parent recognition F. The paper gives 2.13. The calculation gives 2.132489.
- Parent recognition training gain. The paper gives 0.25. The calculation gives 0.25.
- Parent empathy GEM F. The paper gives 0.99. The calculation gives 0.9932934.
- Parent empathy GEM training gain. The paper gives 1.44. The calculation gives 1.444444.
- Parent empathy EMK F. The paper gives 4.14. The calculation gives 4.136354.
- Parent empathy EMK training gain. The paper gives 0.75. The calculation gives 0.75.
- Parent prosocial F. The paper gives 7.50. The calculation gives 7.499598.
- Parent prosocial training gain. The paper gives 2.94. The calculation gives 2.944444.
- Problem reduction F. The paper gives 7.01. The calculation gives 7.01117.
- Problem reduction training gain. The paper gives 8.53. The calculation gives 8.527778.
- Child empathy F. The paper gives 3.50. The calculation gives 3.49769.
- Child empathy training gain. The paper gives 1.78. The calculation gives 1.777778.
- Child prosocial F. The paper gives 0.33. The calculation gives 0.3343289.
- Child prosocial training gain. The paper gives 1.64. The calculation gives 1.638889.
- Parent recognition p in text. The paper gives 0.15. The calculation gives 0.1486175.
- Child recognition p. The paper gives 0.006. The calculation gives 0.006137848.
- The same effect of 0.04 carries distinct two-place probability labels, 0.14 in Table 1 and 0.15 in the results. The model yields 0.148618, supporting the text.

## Deterministic Forensic Verification

I ran the archived change definitions in R and refit the eight models with base R. The Python replay reads the serialized vectors, reverses the subtraction for problem behavior and uses a constant, the initial score and the training indicator. With 74 observations and three coefficients this leaves 71 residual degrees of freedom. Squaring the coefficient test gives the one degree of freedom group F. The training gains are raw group means, distinct from these adjusted tests.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The paper labels these probabilities uncorrected. If all eight tests were treated as one family and the threshold divided equally, only the direct recognition test, at 0.006138, would fall below 0.00625. That is an illustrative sensitivity analysis. The direct and parent recognition tests differ under either convention.

## Falsification Checks & Alternative Explanations

I compared the printed probability annotations at identical precision for the same effect and interval. The per-protocol result is separately labeled. Truncation can explain 0.14, and could also explain the table entries 0.045 for parent empathy and 0.009 for problem behavior, which recalculate to 0.045709 and 0.009973. Child prosocial behavior gives 0.564951 against 0.57, consistent with rounding first to three places. None crosses 0.05.

## Limitations & Scope of Verdict

The available intention-to-treat file fixes the imputed observations. I did not repeat the imputation, assess the per-protocol or follow-up samples, or verify change at home outside the reported measures.

The two labels refer to the same nonsignificant parent result. The significant direct recognition result is independently recovered.
