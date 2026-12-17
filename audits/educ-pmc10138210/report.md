# Effects of combining feedback and hypothesis-testing on the quality of simulated child sexual abuse interviews with avatars among Chinese university students

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10138210/) in PloS one (2023, [DOI 10.1371/journal.pone.0285114](https://doi.org/10.1371/journal.pone.0285114)) with the authors’ [public deposit](https://osf.io/7ytnh/). The files used here are `dat_long.completecorrectFinal_demo.xlsx`, `Avatar_Training_Analyses_03-20-2023.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How did trainees change their questions after receiving feedback while interviewing simulated children? I reconstructed the reported one-factor contrasts in Table 3 and separately assessed differences in prior experience. Several baseline probabilities look unusual if computed directly from the accompanying chi-square values. The original counts allow a more specific test.

## Audited Claims & Verbatim Quotes

The selected passages include “Feedback vs. Non-feedback 2 0.75” and “Feedback vs. Non-feedback 3 1.21”. The methods anchor reads “to test the effect of Avatar training on the types of questions,”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Recommended share, interview 2. The paper gives 0.75. The calculation gives 0.7510707.
- Recommended share, interview 3. The paper gives 1.21. The calculation gives 1.214451.
- Recommended share, interview 4. The paper gives 1.58. The calculation gives 1.58393.
- Recommended share, interview 5. The paper gives 1.90. The calculation gives 1.8985.
- Recommended, interview 3. The paper gives 0.58. The calculation gives 0.578619.
- Recommended, interview 4. The paper gives 0.83. The calculation gives 0.8272225.
- Recommended, interview 5. The paper gives 0.84. The calculation gives 0.836593.
- Non-recommended, interview 2. The paper gives -0.73. The calculation gives -0.7305747.
- Non-recommended, interview 3. The paper gives -1.06. The calculation gives -1.058396.
- Non-recommended, interview 4. The paper gives -1.41. The calculation gives -1.405024.
- Non-recommended, interview 5. The paper gives -1.63. The calculation gives -1.634111.
- HT recommended, interview 4. The paper gives -0.46. The calculation gives -0.46063.
- HT recommended, interview 5. The paper gives -0.47. The calculation gives -0.4720556.
- course Pearson statistic. The paper gives 13.45. The calculation gives 13.45029.
- course exact probability. The paper gives .002. The calculation gives 0.002299857.
- interview Pearson statistic. The paper gives 7.98. The calculation gives 7.977033.
- interview exact probability. The paper gives .046. The calculation gives 0.04603308.
- any Pearson statistic. The paper gives 4.98. The calculation gives 4.98135.
- any exact probability. The paper gives .187. The calculation gives 0.1870493.

## Deterministic Forensic Verification

I adapted the deposited R models to a CSV export, fitting the one-factor linear models by interview and dividing the difference in means by the residual spread specified in the script. The Python replay reads the original workbook. It uses 81 observations at each of five interviews and compares presence with absence of each intervention. Prior experience is recorded once per participant, with 80 complete records.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The ordinary chi-square reference would give .00376 and .17327 for the course and combined indicators. Several expected cell counts are small. I instead held the four condition totals and the number of yes responses fixed and summed the probabilities of all tables at most as likely as the observed one. This agrees with an independent R Fisher test. Each statistic describes the observed table, while the reported probability is consistent with exact inference.

## Falsification Checks & Alternative Explanations

The exact probabilities reproduce to the printed precision across all three tables. I found no basis to infer a probability error from the chi-square reference alone. Testing the prior experience variables separately also differs from combining them. The latter can obscure imbalances that run in different directions across conditions.

## Limitations & Scope of Verdict

This covers the displayed one-factor differences and three baseline comparisons. The model for repeated interviews, adjusted comparisons between individual arms, correctness of final conclusions and the quality of interviews with real children require separate assessment. A standardized mean difference above one does not mean the underlying proportion increased by more than one.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
