# Children consider changes in performance over time when reasoning about academic achievements.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12923749/) in npj Science of Learning (2026, [DOI 10.1038/s41539-026-00401-1](https://doi.org/10.1038/s41539-026-00401-1)) with the authors’ [public deposit](https://osf.io/sxpha/). The files used here are `study2_children.xlsx`, `study2_adults.xlsx`, `study3.xlsx`, `study2.R`, `study3.R`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

This audit focuses on how children judge a character who improves over time. In Study 3, when the improving character finishes ahead, do young children favor that character more than when the two finish together? I also checked selected child and adult responses from Study 2.

## Audited Claims & Verbatim Quotes

The selected passages include “M = 0.65, SD = 0.38)” and “M = 0.41, SD = 0.39).”. The methods anchor reads “children evaluated the improving character more favorably”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Outperformed, evaluation. The paper gives 0.65. The calculation gives 0.6460417.
- Matched, evaluation. The paper gives 0.41. The calculation gives 0.4077551.
- Outperformed, hardworking. The paper gives 0.63. The calculation gives 0.6326531.
- Matched, hardworking. The paper gives 0.43. The calculation gives 0.4285714.
- Outperformed, smart. The paper gives 0.55. The calculation gives 0.5510204.
- Matched, smart. The paper gives 0.45. The calculation gives 0.4489796.
- Study 2, child smart. The paper gives 0.37. The calculation gives 0.3653846.
- Study 2, adult smart. The paper gives 0.19. The calculation gives 0.1886792.
- Study 2, child change. The paper gives 0.91. The calculation gives 0.9126214.
- Study 2, adult change. The paper gives 0.95. The calculation gives 0.9528302.

## Deterministic Forensic Verification

I extracted the numeric entries from the first sheets of the deposited workbooks. The replay reads the named column positions without shifting cells across gaps. I separately exported the sheets to R and ran the archived one-sample comparisons. For Study 3 I also fit the published final logistic mixed model for individual evaluation questions with condition and centered age, plus random intercepts for child and measure. The condition coefficient is 1.562 with standard error 0.339, reproducing 1.56 and 0.34. I used the bobyqa optimizer in place of the optimx wrapper.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The averaged evaluations give t = 2.665 with 47 degrees of freedom against one half when the improving character finishes ahead. In the matched condition the corresponding test gives −1.643 on 48 degrees of freedom. These are the alternative tests in the supplied code. They are not interchangeable with the intercept-only binary mixed models in the text. My separate condition-only mixed fits were sensitive to the random effects specification, and I could not verify their exact probabilities.

## Falsification Checks & Alternative Explanations

The study uses repeated responses and a missing preference entry in one condition. I kept 48 numerical averages in that condition and 49 in the other. Treating all evaluations as independent children would give misleading precision. The two individual questions on perceived ability and effort favor the same condition as the composite.

## Limitations & Scope of Verdict

The automated comparisons cover worksheet averages. The R mixed fit was a separate analysis and did not reproduce every secondary parameter. I did not rerun Study 1, derive developmental transition ages or verify the registered model selection sequence.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
