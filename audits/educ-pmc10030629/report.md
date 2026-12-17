# Does anxiety explain why math-anxious people underperform in math?

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10030629/) in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00156-z](https://doi.org/10.1038/s41539-023-00156-z)) with the authors’ [public deposit](https://osf.io/jru7k/). The files used here are `AnxietyandMathAnxiousUnderperformance_Data.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

The study links mathematics anxiety with performance and asks if the strength of this association varies with physiological measures. I examined the underlying association and the interaction with heart rate variability measured at baseline. I compared the same model against the results reported for two other measurement periods.

## Audited Claims & Verbatim Quotes

The selected passages include “r (81) = -0.469,” and “(79) = -0.432,”. The methods anchor reads “trait anxiety and word performance were included in the model as covariates).”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Math anxiety and performance. The paper gives -0.469. The calculation gives -0.4690579.
- Partial correlation. The paper gives -0.432. The calculation gives -0.4316715.
- Baseline interaction, t. The paper gives -0.400. The calculation gives -0.3996105.
- Baseline interaction, p. The paper gives 0.691. The calculation gives 0.6906103.
- Math anxiety, mean. The paper gives 31.13. The calculation gives 31.13253.
- Math performance, mean. The paper gives 0.74. The calculation gives 0.7372729.
- Word performance, mean. The paper gives 0.83. The calculation gives 0.8285171.
- Baseline. t (73) = −0.400, p = 0.691 gives p = 0.69032. Rounding permits 0.68996 to 0.69069.
- Anticipation. t (70) = 0.557, p = 0.579 gives p = 0.5793. Rounding permits 0.57896 to 0.57964.
- Task period. t (67) = −0.400, p = 0.515 gives p = 0.69043. Rounding permits 0.69006 to 0.6908. The printed probability lies outside this range.

## Deterministic Forensic Verification

I independently fit the models in R and Python using the public data. I calculated Pearson correlation before and after removing the linear contribution of general anxiety and word performance from both variables. I then fit performance on those controls, math anxiety, the heart rate variability measure and its product with math anxiety. For the baseline measure, 79 complete observations leave 73 degrees of freedom. The coefficient test gives −0.39961 and p = 0.69061.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Switching the physiological measure to the anticipatory and task columns in the same model gives 69 and 72 residual degrees of freedom with p = 0.536 and 0.587. These do not recover the printed specifications with 70 and 67 degrees of freedom. I also tried the corresponding word measure and baseline as additional controls. None of these fits established a significant interaction or resolved the reported combination of values.

## Falsification Checks & Alternative Explanations

The task-period coefficient is positive at 0.061 while its printed test statistic is negative. The statistic repeats the baseline result to three decimals. The task probability does not agree with that statistic even if its sign is reversed. A different analysis output could resolve which number belongs in that row.

## Limitations & Scope of Verdict

The public deposit has a data table. I did not have a full executable analysis pipeline. This replay does not establish the proposed indirect causal pathways or recreate the physiological signal processing. Different inclusion rules for particular time windows remain possible.

The main anxiety association and the baseline interaction reproduce. The task-period discrepancy needs clarification but does not change the decision at 0.05.
