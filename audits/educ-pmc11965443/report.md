# Long-term cognitive and neurophysiological effects of mental rotation training

## Target Work & Canonical Source Anchors

I checked the [published text in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11965443/) for this 2025 paper in NPJ science of learning ([DOI 10.1038/s41539-025-00309-2](https://doi.org/10.1038/s41539-025-00309-2)). The source snapshot records the digest of the XML used for the comparisons. The proof pairs each displayed value with its original passage. It also records the denominator, reference group or other context needed to interpret that value.

The authors examine changes in the ability to rotate objects mentally over four assessments. I compared the two participant partitions in the article and the visit labels in the public behavior and global field power files. I also recalculated six time effects using the deposited measurements from Dong, Ke, Zhu, Liu and Ming. The article links the [OSF data](https://osf.io/u8bvr/) and [analysis code](https://osf.io/dk34q/).

## Audited Claims & Verbatim Quotes

One anchor for the comparison of 75 degrees, sham visit labels is “sham,post1,17,0.963768116,2.726553444”. The following list gives the first 6 comparisons in the proof. Several checks can describe different aspects of the same observation. I have kept them separate so that a correction to a single printed number can be assessed against each relationship that uses it.

- 75 degrees, sham visit labels. The last participant in the first follow-up block has post1 in the behavioral file and post2 in the signal file. The next block already contains post2 for this participant. Outside tolerance.
- 75 degrees, active visit labels. The last participant in the first follow-up block has post1 in the behavioral file and post2 in the signal file. The next block already contains post2 for this participant. Outside tolerance.
- 150 degrees, sham visit labels. The last participant in the first follow-up block has post1 in the behavioral file and post2 in the signal file. The next block already contains post2 for this participant. Outside tolerance.
- 150 degrees, active visit labels. The last participant in the first follow-up block has post1 in the behavioral file and post2 in the signal file. The next block already contains post2 for this participant. Outside tolerance.
- Gender grouping. The sum of 17 + 17 gives 34, compared with 34 stated. Compatible.
- Baseline performance groups. The sum of 20 + 14 gives 34, compared with 34 stated. Compatible.

## Deterministic Forensic Verification

For each angle I matched the 136 rows by position after confirming identical group and participant order. The behavioral data have four different visit labels per person. In each signal CSV, 32 rows carry the first follow-up label and 36 carry the second. There are 34 each at baseline and the final follow-up. This is a repeated labeling problem, not four independent sample losses.

![Selected values and arithmetic](diagrams/mechanism.svg)

The supplied one-way analysis script pools the two study arms by visit. I followed that ordering and centered the four measurements within each person. I divided the between-visit mean square by the remaining within-person mean square. The resulting reference degrees of freedom are three and 99. The accompanying replay uses the four source files from OSF with SHA-256 verification. It reports time statistics, effect sizes, counts of distinct keys and discrepancies in visit names.

Six additional checks run the attached script on the downloaded tables. For the four behavioral outcomes I compared partial eta squared at the reported three decimals. I also give the raw F comparison so the small differences remain visible. For the two signal outcomes I compared F itself at two decimals.

- Accuracy, 75 degrees. F = 175.81469 versus 175.80 reported. Partial eta squared = 0.841965 versus 0.842 reported.
- Response time, 75 degrees. F = 196.06903 versus 196.04 reported. Partial eta squared = 0.855939 versus 0.856 reported.
- Accuracy, 150 degrees. F = 178.71885 versus 178.73 reported. Partial eta squared = 0.844133 versus 0.844 reported.
- Response time, 150 degrees. F = 40.08547 versus 40.08 reported. Partial eta squared = 0.548474 versus 0.548 reported.
- Global field power, 75 degrees. F = 8.93379 versus 8.93 reported. Partial eta squared = 0.213045 versus 0.213 reported.
- Global field power, 150 degrees. F = 16.38868 versus 16.39 reported. Partial eta squared = 0.331831 versus 0.332 reported.

The four behavioral F values differ beyond simple two-decimal rounding, by less than 0.03 each. The effect sizes agree at their printed precision. I could not determine the source of the last-digit differences. The MATLAB behavior arrays give the same recalculated F values as the CSV files. The mean accuracies at baseline and the last visit rise from 0.667 to 0.921 at 75 degrees and from 0.546 to 0.786 at 150 degrees. Mean response times fall from 4.218 to 3.321 and from 4.477 to 3.976 respectively.

## Counterfactual Mechanism & Sensitivity Analysis

Using the 200 to 300 millisecond window specified in the deposited one-way code reproduces the two reported signal statistics. I also recalculated from the archived time series with a 210 to 290 millisecond window, a range mentioned in the methods. The statistics change to about 9.47 and 16.77. Both trajectories still peak at the second follow-up. A narrower interval or a pointwise significance window need not represent the same analysis as a fixed averaging window.

The archived visit labels conflict with the schedule. Replaying the four blocks preserves the time effects. The discrepancy affects reuse of the spreadsheets without reversing the improvement over time.

## Falsification Checks & Alternative Explanations

The 34 participants are observed before training and at three follow-up visits. I compared the visit sequence by participant across two archived tables for each angle, without assuming that the signal header was correct. The published one-way script constructs four visit blocks before pooling the arms. The alternate interpretation of two observations at the second follow-up and none at the first does not fit the four complete blocks of the MATLAB arrays. I checked the original arrays separately. I did not silently replace values or discard repeated keys. The paper reports bootstrap probabilities. A conventional F tail for 8.93 cannot be substituted for the reported resampling probability of 0.005.

## Limitations & Scope of Verdict

The data replay concerns pooled changes over visits. It does not establish a difference between stimulation conditions, attribute gains to a single cause, regenerate the EEG preprocessing or reproduce the random bootstrap draws. The interval sensitivity analysis uses the archived arrays outside the automated replay. The screening tool also reads the exponent of chi-square as a possible degree of freedom. For the split of 20 and 14 the ordinary two-category calculation gives 1.059 on one degree of freedom, consistent with 0.303.

These calculations use the values available to a reader. They cannot reveal which entry, if any, would change after comparison with the authors’ original analysis files. A rounded value that fits the printed inputs establishes compatibility at that precision. It provides no independent evidence about data collection, the representativeness of the sample or the accuracy of individual responses.
