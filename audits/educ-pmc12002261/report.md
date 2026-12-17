# A national megastudy shows that email nudges to elementary school teachers boost student math achievement, particularly when personalized

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12002261/) in Proceedings of the National Academy of Sciences of the United States of America (2025, [DOI 10.1073/pnas.2418616122](https://doi.org/10.1073/pnas.2418616122)) with the authors’ [public deposit](https://osf.io/gyhw2/). The files used here are `OSF.zip`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How many additional math lessons did students complete when their teachers received weekly email prompts? I tested whether the two prominent percentage increases can be recovered from the deidentified teacher records, including the comparison levels used as denominators. I also checked whether the leading intervention survived correction for testing 15 messages.

## Audited Claims & Verbatim Quotes

The selected passages include “intervention increased students’ math progress by 5.06% during the 4-wk intervention (3.30% after” and “(vs. those without) boosted progress by 2.26%, with effects lasting 8-wk post-intervention.”. The methods anchor reads “weighted proportionally to the total number of students in their Zearn Math classroom(s).”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Weekly prompts, percent. The paper gives 5.06. The calculation gives 5.059751.
- Personalization, percent. The paper gives 2.26. The calculation gives 2.257635.
- Weekly prompts, lessons. The paper gives 0.090. The calculation gives 0.09004792.
- Weekly prompts, adjusted p. The paper gives 0.029. The calculation gives 0.02904564.
- Personalization, lessons. The paper gives 0.040. The calculation gives 0.04012056.
- All messages, lessons. The paper gives 0.034. The calculation gives 0.03371136.
- Teachers. The paper gives 140,461. The calculation gives 140461.

## Deterministic Forensic Verification

I reran the archived R model formulas with an equivalent weighted projection in place of the fixed-effects package. Python independently extracts the archive’s 15 indicators and 18 controls and reads the cleaned teacher file. I removed the student-weighted mean within each of 14,942 school categories, then fitted least squares with the square root of class enrollment as a row multiplier. The three fits compare pooled messages, individual messages and personalization. The fixed effects and predictors are counted in the residual degrees of freedom.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The R document supplies three constants copied from a separate analysis. As an independent check I reconstructed them by evaluating each fit at the mean covariates of its comparison group. The first two use reminder-only teachers and the third uses all teachers without personalization. These give 1.779758, 1.779691 and 1.777106 lessons. Dividing by an unadjusted control average would change the percentages. The weekly effect has the smallest raw probability, 0.0019364. Applying Benjamini–Hochberg to the 15 scores gives 0.029046.

## Falsification Checks & Alternative Explanations

All 15 intervention coefficients were estimated together with the same school controls. Weekly prompts rank first by point estimate, which does not demonstrate superiority to every other message in direct tests. The personalization analysis pools conditions and was exploratory. Its percentage describes the contrast in the paper and does not isolate a randomly assigned personal detail within otherwise identical emails.

## Limitations & Scope of Verdict

These are model estimates for platform progress during four weeks. I did not independently reconstruct cleaning from platform logs, rerun the winner’s curse correction to 3.30%, or test the persistence claims after the intervention. A pre-existing public comment was located and recorded in the proof. No inference about its content enters these calculations.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
