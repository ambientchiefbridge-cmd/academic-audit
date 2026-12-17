# Does students' awareness of school-track-related stereotypes exacerbate inequalities in education?

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10721808/) in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00203-9](https://doi.org/10.1038/s41539-023-00203-9)) with the authors’ [public deposit](https://osf.io/uwjrm/). The files used here are `Replication_package.zip`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Do the engagement, achievement and self-concept tables carry the correct school tracks and adjust for the number of comparisons? I used the authors’ model output and syntax. The archive does not contain the pupil-level TRAIN input needed to fit the models again.

## Audited Claims & Verbatim Quotes

The selected passages include “RQ3: Intercept of stereotypes -0.360 0.092 -3.925 <0.001 -0.469 0.12 -3.909 <0.001 -0.594 0.100 -5.935 <0.001” and “RQ4: Intercept of stereotypes -0.034 0.109 -0.309 0.833 -0.068 0.127 -0.535 0.833 0.083 0.128 0.647 0.833”. The methods anchor reads “The Benjamini-Hochberg correction was applied to all p -values related to each research question, separately.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Engagement RQ3 lower slope. The paper gives -0.360. The calculation gives -0.36.
- Engagement RQ3 combined slope. The paper gives -0.469. The calculation gives -0.469.
- Engagement RQ3 higher slope. The paper gives -0.594. The calculation gives -0.594.
- Engagement RQ4 lower slope. The paper gives -0.034. The calculation gives -0.034.
- Engagement RQ4 lower adjusted p. The paper gives 0.833. The calculation gives 0.8328873.
- Engagement RQ4 combined slope. The paper gives -0.068. The calculation gives -0.068.
- Engagement RQ4 combined adjusted p. The paper gives 0.833. The calculation gives 0.8328873.
- Engagement RQ4 higher slope. The paper gives 0.083. The calculation gives 0.083.
- Engagement RQ4 higher adjusted p. The paper gives 0.833. The calculation gives 0.8328873.
- Engagement RQ5 lower slope. The paper gives -0.005. The calculation gives -0.005.
- Engagement RQ5 lower adjusted p. The paper gives 0.986. The calculation gives 0.9856389.
- Engagement RQ5 combined slope. The paper gives -0.011. The calculation gives -0.011.
- Engagement RQ5 combined adjusted p. The paper gives 0.986. The calculation gives 0.9856389.
- Engagement RQ5 higher slope. The paper gives -0.288. The calculation gives -0.288.
- Engagement RQ5 higher adjusted p. The paper gives 0.424. The calculation gives 0.4241201.
- Achievement RQ3 lower slope. The paper gives 0.647. The calculation gives 0.647.
- Achievement RQ3 combined slope. The paper gives 0.126. The calculation gives 0.126.
- Achievement RQ3 combined adjusted p. The paper gives 0.222. The calculation gives 0.2222775.
- Achievement RQ3 higher slope. The paper gives -0.090. The calculation gives -0.09.
- Achievement RQ3 higher adjusted p. The paper gives 0.405. The calculation gives 0.4054089.
- Achievement RQ4 lower slope. The paper gives -0.17. The calculation gives -0.17.
- Achievement RQ4 lower adjusted p. The paper gives 0.352. The calculation gives 0.3520459.
- Achievement RQ4 combined slope. The paper gives -0.314. The calculation gives -0.314.
- Achievement RQ4 combined adjusted p. The paper gives 0.046. The calculation gives 0.04613502.
- Achievement RQ4 higher slope. The paper gives -0.289. The calculation gives -0.289.
- Achievement RQ4 higher adjusted p. The paper gives 0.135. The calculation gives 0.1350308.
- Achievement RQ5 lower slope. The paper gives -0.201. The calculation gives -0.201.
- Achievement RQ5 lower adjusted p. The paper gives 0.572. The calculation gives 0.5723609.
- Achievement RQ5 combined slope. The paper gives 0.164. The calculation gives 0.164.
- Achievement RQ5 combined adjusted p. The paper gives 0.424. The calculation gives 0.4241201.
- Achievement RQ5 higher slope. The paper gives -0.315. The calculation gives -0.315.
- Achievement RQ5 higher adjusted p. The paper gives 0.288. The calculation gives 0.288296.
- Self-concept RQ3 lower slope. The paper gives -0.069. The calculation gives -0.069.
- Self-concept RQ3 lower adjusted p. The paper gives 0.348. The calculation gives 0.3483331.
- Self-concept RQ3 combined slope. The paper gives -0.137. The calculation gives -0.137.
- Self-concept RQ3 combined adjusted p. The paper gives 0.095. The calculation gives 0.09518034.
- Self-concept RQ3 higher slope. The paper gives -0.251. The calculation gives -0.251.
- Self-concept RQ3 higher adjusted p. The paper gives 0.001. The calculation gives 0.001031716.
- Self-concept RQ4 lower slope. The paper gives 0.018. The calculation gives 0.018.
- Self-concept RQ4 lower adjusted p. The paper gives 0.833. The calculation gives 0.8328873.
- Self-concept RQ4 combined slope. The paper gives 0.042. The calculation gives 0.042.
- Self-concept RQ4 combined adjusted p. The paper gives 0.833. The calculation gives 0.8328873.
- Self-concept RQ4 higher slope. The paper gives 0.019. The calculation gives 0.019.
- Self-concept RQ4 higher adjusted p. The paper gives 0.833. The calculation gives 0.8328873.
- Self-concept RQ5 lower slope. The paper gives -0.104. The calculation gives -0.104.
- Self-concept RQ5 lower adjusted p. The paper gives 0.636. The calculation gives 0.6359231.
- Self-concept RQ5 combined slope. The paper gives -0.102. The calculation gives -0.102.
- Self-concept RQ5 combined adjusted p. The paper gives 0.424. The calculation gives 0.4241201.
- Self-concept RQ5 higher slope. The paper gives -0.182. The calculation gives -0.182.
- Self-concept RQ5 higher adjusted p. The paper gives 0.424. The calculation gives 0.4235877.

## Deterministic Forensic Verification

I matched the unconstrained Mplus output for each outcome to the named school tracks. The output order places Realschule before Mittelschule, whereas the tables put the combined track in the middle. I compared unstandardized coefficients with the corresponding columns and used the reported estimate divided by standard error statistic from each output row. I calculated two-sided normal tail probabilities from that statistic and applied the Benjamini-Hochberg procedure across all nine comparisons per question.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The initial stereotype association with the achievement slope for the combined track has a statistic of −2.799. Its two-sided probability near 0.0051 becomes 0.0461 across nine comparisons. In contrast, the higher-track association between changes in stereotypes and changes in achievement has a statistic of −2.144. Its probability rises from about 0.032 to 0.288. Thus the distinction between initial values and changes matters for the interpretation.

## Falsification Checks & Alternative Explanations

Applying the correction to probabilities already printed to three places can shift the last digit and even turn small positive values into zeros. I used the archived test statistics throughout. In the first family the four entries printed as below 0.001 all remain below that threshold. The automated numeric comparisons cover the other 23 adjusted values and all 27 coefficients.

## Limitations & Scope of Verdict

This is a calculation from archived output. I did not regenerate the Mplus estimates or verify the handling of attrition, clustering, or exclusions. The within-track probabilities are distinct from formal tests comparing coefficients across tracks. Lack of significance cannot demonstrate equivalent relationships.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
