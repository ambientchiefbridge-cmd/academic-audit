# Smartphone-based study reminders can be a double-edged sword

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11192903/) in NPJ science of learning (2024, [DOI 10.1038/s41539-024-00253-7](https://doi.org/10.1038/s41539-024-00253-7)) with the authors’ [public deposit](https://osf.io/6yn4u/). The files used here are `dp.xlsx`, `data.csv`, `group.csv`, `Smartphone Reminders to Study_allcycles.R`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Do prompts become increasingly important for students to start studying over time? The key distinction is between a positive association on days with a reminder and evidence that the association grows across study cycles. I linked the retained student list to the group and questionnaire files and checked the inferential statements against the reported model comparisons.

## Audited Claims & Verbatim Quotes

The selected passages include “N = 85 students remained ( n = 42 in the Control Group, n = 43 in the Reminder Group).” and “50.59% of the students were female.”. The methods anchor reads “P-values reported refer to a likelihood-ratio test comparing the model including the predictor of interest to a model not including said predictor.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Students. The paper gives 85. The calculation gives 85.
- Control group. The paper gives 42. The calculation gives 42.
- Reminder group. The paper gives 43. The calculation gives 43.
- Female students, percent. The paper gives 50.59. The calculation gives 50.58824.
- Gymnasium, percent. The paper gives 71.76. The calculation gives 71.76471.
- New to the app, percent. The paper gives 85.88. The calculation gives 85.88235.
- Study app use. t (82) = 0.04, p = 0.972 gives p = 0.96819. Rounding permits 0.96422 to 0.97216.
- Within-student reminder effect. χ 2 (1) = 14.39, p < 0.001 gives p = 0.00014859. Rounding permits 0.0001482 to 0.00014898.
- Reminder by cycle. χ 2 (1) = 3.78, p = 0.046 gives p = 0.051869. Rounding permits 0.051714 to 0.052024. The printed probability lies outside this range.
- Between-group difference. χ 2 (1) = 2.56, p = 0.106 gives p = 0.1096. Rounding permits 0.10925 to 0.10995. The printed probability lies outside this range.
- Secondary comparison. χ 2 (1) = 0.05, p = 0.829 gives p = 0.82306. Rounding permits 0.81458 to 0.832.
- Reminder day comparison. χ 2 (1) = 0.00, p = 0.960 gives p = 1. Rounding permits 0.94363 to 1.
- No reminder day comparison. χ 2 (1) = 4.23, p = 0.037 gives p = 0.039715. Rounding permits 0.039599 to 0.039833. The printed probability lies outside this range.
- Day by no reminder. χ 2 (2) = 6.86, p = 0.061 gives p = 0.032387. Rounding permits 0.032306 to 0.032468. The printed probability lies outside this range.
- Day by reminder. χ 2 (2) = 6.86, p = 0.815 gives p = 0.032387. Rounding permits 0.032306 to 0.032468. The printed probability lies outside this range.

## Deterministic Forensic Verification

The sealed script reconstructs the sample from the workbook and verifies group membership against two files. The probability checks use the stated likelihood-ratio reference. Separately, I reconstructed 2,825 student-days from the calendar, assessments and learning logs using the first 36 days, excluding vocabulary assessment days and comparing local prompt times with UTC study times. I ran the deposited R mixed-model formulas with lme4. In 1,435 reminder-group days the immediate coefficient was 0.570 and the likelihood-ratio statistic was 14.389. The overall group fit gave −0.638, likelihood ratio 2.561 and Wald p = .106.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The reminder by cycle coefficient was 0.31455 with standard error 0.15781. Its Wald probability was .04624. The nested-model comparison instead yielded 3.7822 with p = .0518. For the three day types the unscaled random-slope fit was numerically sensitive. Centering day at 18 and measuring it in nine-day units yielded an omnibus statistic of 6.81 and separate slope probabilities of .0611 and .8152. Neither individual slope meets .05. A joint test cannot identify which contrast differs.

## Falsification Checks & Alternative Explanations

The methods specify likelihood-ratio tests. The R script also produces coefficient-level Wald tests. These have different reference statistics. Two contrasts report a shared two-degree omnibus statistic. The reported .046 can be recovered without changing the records. It belongs to a different test from the named one. Likewise, 6.86 on two degrees gives one joint probability near .032, and cannot simultaneously produce both individual probabilities. The discrepancy is in the labeling of the evidence.

## Limitations & Scope of Verdict

The sealed checks verify student counts, demographics and probability pairings. The additional mixed models used a local reconstruction from the larger logs. Differences in clocks, optimizer convergence and random-effect scaling can affect that reconstruction. The results concern vocabulary study activity and cannot establish a longer-term change in study habits.

The evidence for increasing reliance weakens because the specified test crosses the .05 threshold. The immediate reminder association survives. There is no reversal of direction.
