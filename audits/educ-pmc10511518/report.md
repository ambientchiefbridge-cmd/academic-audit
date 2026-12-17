# Children perpetuate competence-based inequality when they help peers

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10511518/) in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00192-9](https://doi.org/10.1038/s41539-023-00192-9)) with the authors’ [public deposit](https://osf.io/397tc/). The files used here are `DataStudy1.xlsx`, `DataStudy2.xlsx`, `DataStudy3.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Do children who expect hints to help learning also tend to give more hints to peers described as competent? I compared the initial judgments with two sets of repeated choices and checked which participants could be identified from the public workbooks.

## Audited Claims & Verbatim Quotes

The selected passages include “answer) when asked who was smarter ( t (133) = 5.21, p < .001, d = 0.45, 95% CI = [0.27,” and “0.63]) or which group would learn more ( t (118) = 9.78, p < .001, d = 0.90, 95% CI = [0.68,”. The methods anchor reads “A mean score was computed across the three videos for each dependent variable.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Who was smarter t. The paper gives 5.21. The calculation gives 5.205138.
- Who was smarter d. The paper gives 0.45. The calculation gives 0.4496554.
- Who would learn t. The paper gives 9.78. The calculation gives 9.783922.
- Who would learn d. The paper gives 0.90. The calculation gives 0.8968907.
- Study 3 final sample. The paper gives 41. The calculation gives 41.
- Hints in study 3. The paper gives 62. The calculation gives 61.95122.
- Kindness t. The paper gives -0.64. The calculation gives -0.6442402.
- Kindness competent. The paper gives 3.76. The calculation gives 3.756098.
- Kindness less competent. The paper gives 3.85. The calculation gives 3.853659.
- The listed locations account for 42 participants, three fewer than 45 recruits and one more than the 41 analyzed. The four stated exclusions do not reconcile those numbers.
- Smarter. t (133) = 5.21, p < .001 gives p = 7.0181e-07. Rounding permits 6.8628e-07 to 7.1768e-07.
- Learning. t (118) = 9.78, p < .001 gives p = 6.6679e-17. Rounding permits 6.4885e-17 to 6.8523e-17.
- Study 2 mindset. t (78) = 6.06, p < .001 gives p = 4.5313e-08. Rounding permits 4.4365e-08 to 4.628e-08.
- Study 2 kindness. t (79) = 0.96, p = .34 gives p = 0.33998. Rounding permits 0.33749 to 0.34249.
- Study 3 stability. t (40) = 2.59, p = .013 gives p = 0.013325. Rounding permits 0.01316 to 0.013491.
- Study 3 change. t (40) = −3.40, p = .002 gives p = 0.0015391. Rounding permits 0.0015175 to 0.001561.
- Study 3 kindness. t (40) = −0.64, p = .52 gives p = 0.52582. Rounding permits 0.52261 to 0.52904.

## Deterministic Forensic Verification

I took one average per response row in the first study and compared the two conditions separately against one half. In the third study the successful memory check leaves 41 children. They offered 146 hints on 205 trials with competent targets and 108 on 205 trials with less competent targets. The random intercept and slope logistic model fitted in R gives a competency coefficient of 0.42497 with a standard error of 0.11062, very close to 0.43 and 0.11. The replay also pairs the kindness ratings once per participant.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

In the second workbook I required a passed manipulation check and no age exclusion. The remaining 84 children gave 322 hints on 420 trials with competent targets and 252 on 420 trials with less competent targets. This makes 68.33% overall versus the reported 68.4%. Fitting the stated random intercept model gives a boundary variance estimate and a slope of 0.392 against 0.37. I did not select an arbitrary four additional children for removal.

## Falsification Checks & Alternative Explanations

The recruitment paragraph lists three settings for Study 3 and does not identify a fourth. The location counts might refer to an intermediate group, for example one after the three memory failures. The paragraph gives no such definition. The test therefore concerns the apparent recruitment partition. The final analytic sample is independently supported by the workbook.

## Limitations & Scope of Verdict

The second sample cannot be recovered exactly from these fields. The first workbook contains repeated identifier values across some records. The initial t tests follow the published row counts. Agreement of the printed probabilities with the t values is a separate arithmetic check, independent of reproducing sample selection.

The location accounting gap leaves the third study’s analytic sample intact. The direction of the difference in hints holds in both reconstructed samples.
