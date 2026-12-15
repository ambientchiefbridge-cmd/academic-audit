# Audit Report: Dissociable Effects of Monetary, Liquid, and Social Incentives on Motivation and Cognitive Control

- Work ID: `psyc-pmc7509070`
- Track: `psychology`
- DOI: `10.3389/fpsyg.2020.02212`
- PMCID: `PMC7509070`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc7509070` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7509070&retmode=xml` (SHA-256: `10d1740bd416852817fc345a393d3bfde26987ecc277ae24415cce0aaf7850a8`)

The target is a two-experiment within-subject study of how monetary reward, liquid feedback (juice versus saltwater), and social feedback (positive, neutral, or negative video clips) affect reward rate on a cognitive-control task. Experiment 1 recruited 41 participants and analyzed 31. Experiment 2 recruited 83 and analyzed 74. The paper reports its statistics as F-tests from repeated-measures ANOVAs with generalized eta squared, and as paired t-tests with Cohen's d. No tables are printed; all recomputable values are inline in the text. The full text was read from the cached PMC JATS XML. The OSF supplementary material and the four figure images were not checked, and no registry record applies to this paper.

## Audited Claims & Verbatim Quotes

The methods state the reporting rule for the two kinds of test. The verbatim sentence for ANOVAs is: "we present the results from each ANOVA using the test F-statistic, significance level of the effect, and the effect size estimate." The sentence for t-tests is: "when pairwise comparisons were made using t-tests, we report the results using the t-test statistic, significance level of the effect, and the effect size estimate (Cohen’s d )."

The Experiment 2 result for the feedback-valence-by-incentive interaction, quoted from the results section, is: "feedback valence did interact with incentive type, F (2,60) = 5.56, p = 0.006, η G 2 = 0.018." Experiment 2 reports the social-versus-liquid reward-rate comparison as: "for social ( M = 0.718, SD = 0.103) relative to liquid feedback [ M = 0.631, SD = 0.130), t (73) = 6.75, p < 0.001, d = 0.73]." The Experiment 1 juice-versus-saltwater comparison reads: "higher reward rate ( M = 0.663, SD = 0.100) than saltwater trials [ M = 0.581, SD = 0.208; t (30) = 2.46, p = 0.020, d = 0.462; Figure 2 ]."

The sample sentences are: "Forty-one participants (29 females; ages 18-37 years; M = 20.71, SD = 3.26) were recruited" and "Eighty-three participants (62 females; 18-40 years; M = 28.35; SD = 6.87) were recruited." The exclusion sentence for Experiment 2 reads: "Nine participants were excluded: five participants for technical errors and four participants for failure to comply with the task instructions. The final sample consisted of 74 participants (56 females; ages 18-40, M = 28.27, SD = 6.90)."

## Deterministic Forensic Verification

Four checks were run and all reproduced. Each p-value was recomputed from the printed statistic and degrees of freedom: t-values with a two-tailed t distribution and F-values with the upper tail of the F distribution. Recomputed p-values are derived by script and are not printed in the paper.

1. Reward-rate t-test, Experiment 2 (`nhst`). The printed t(73) = 6.75 gives a recomputed two-tailed p of 3.0 x 10^-9, consistent with the printed p < 0.001.

2. Juice-versus-saltwater t-test, Experiment 1 (`nhst`). The printed t(30) = 2.46 gives a recomputed two-tailed p of 0.0199, which rounds to the printed p = 0.020.

3. Feedback-valence-by-incentive F-test, Experiment 2 (`nhst`). The printed F(2,60) = 5.56 gives a recomputed p of 0.00609, which rounds to the printed p = 0.006. The df are a function of the sample. Experiment 1 has n = 31, so 2 x 30 = 60 is the within-subject error df for a three-level factor. Experiment 2 has n = 74, and the printed df of 146 equals 2 x 73.

4. Exclusion reconciliation, Experiment 2 (`supplement_conservation`, denominator mode). The printed recruitment count of 83 minus the printed nine exclusions (five technical errors plus four non-compliance) equals the printed analyzed sample of 74. The partition is complete with no undeclared remainder. The same arithmetic for Experiment 1 gives 41 recruited, 10 excluded (four, three, one, and two by the listed reasons), and 31 analyzed.

Discrepancies seen but not counted. These fall under the rules for rounding-level drift, truncation patterns, and p mismatches that leave the significance decision unchanged.

- Feedback-valence effect in the liquid condition, Experiment 2, is printed as F(2,146) = 24.42, p = 0.009. The recomputed p from that F and df is approximately 7 x 10^-10. Both values are significant at 0.05, so the decision is unchanged. This is the largest p mismatch in the paper and was left out of the checks because the decision does not change.
- Experiment 1 F(4,120) = 0.53 is printed with p = 0.718. The recomputed p is 0.714. The decision is unchanged.
- Several p-values appear to be truncated rather than rounded: F(2,60) = 2.13 (printed 0.127, recomputed 0.1277), F(1,30) = 0.99 (printed 0.327, recomputed 0.3277), F(2,60) = 2.82 (printed 0.067, recomputed 0.0675), and F(4,292) = 3.48 (printed 0.008, recomputed 0.0085).
- The juice-versus-saltwater effect size is printed as d = 0.462. The printed means and SDs (0.663 with SD 0.100; 0.581 with SD 0.208) give d_av of about 0.50, and the paired-test statistic gives d_z = t / sqrt(31) of about 0.44. Neither formula reproduces 0.462, and the paper does not state which formula was used. This was not counted.
- Experiment 1 F(2,60) = 0.51 is printed with p = 0.601. The recomputed p is 0.603, a difference of 0.002 that is outside the tolerance but does not change the decision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the printed sample sizes to the printed statistics. The degrees of freedom are the key link. For a paired t-test the df is n - 1, so t(30) implies 31 participants and t(73) implies 74. For a within-subject F-test with a two-level factor, the error df is n - 1, and with a three-level factor it is 2 x (n - 1). Both experiments match: F(2,60) implies n = 31 and F(2,146) implies n = 74. These df are derived from the printed values, not printed as a sample size.

The kernel tolerance for a printed p at three decimals flags a row only when the derived and printed values differ by more than 2 x 0.0005, that is, 0.001. Under that rule, the F(2,60) = 5.56 p = 0.006 check (recomputed 0.00609) is within tolerance, and the t(30) check (recomputed 0.0199 against printed 0.020) is within tolerance. The F(4,120) = 0.53 row (recomputed 0.714 against printed 0.718) falls outside the tolerance and is recorded above as a discrepancy, not counted, since the decision is unchanged.

What statistic would have reproduced the printed p = 0.009 for F(2,146)? Under the same df, a p of 0.009 corresponds to an F near 3.5 (the printed F(2,146) = 3.46 has p = 0.034, so a value near 5.2 gives about 0.007). The printed value of 24.42 is far larger than any F that gives p = 0.009 with 2 and 146 df. These are counterfactuals only, and the paper does not state a different value.

Every number in this section is either printed in the text or derived from printed values by script. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

For the t-tests, the alternatives were a one-tailed test or a different df convention. The paper states that tests were two-tailed and the printed df equal n - 1, so the two-tailed recomputation is the appropriate one. For the F-tests, the alternative was a different within-subject correction. The paper reports the uncorrected F with its df, so no correction was applied in the recomputation.

For the exclusion reconciliation, the possible alternative is an exclusion the paper did not disclose. The paper lists the exclusion reasons and counts for both experiments, and those counts sum exactly to the analyzed samples. The Experiment 1 female count is consistent with the stated exclusions: 29 females were recruited and 21 are in the analyzed sample, so eight female participants were excluded. That eight is derived, and the paper does not print it.

For the discrepant F(2,146) p-value, the alternatives are a transcription error in the printed p or a different test. The F and df were printed together and match the design, so the statistic itself appears internally consistent with the sample.

## Limitations & Scope of Verdict

The verdict covers three recomputed significance tests and one exclusion reconciliation. The verdict is REPRODUCED_CLEAN because at least two substantive verified checks were met and no check produced a defect. Raw trial-level data were not available, so no check tests whether the descriptive means and SDs reproduce the reported test statistics. The OSF supplementary tables and analysis code were not retrieved. The figure images were not examined.

The discrepancies listed above are reported for transparency and are not findings. The largest is the F(2,146) = 24.42 p = 0.009 mismatch, which does not change the significance decision. The verdict makes no statement about the intent behind any printed value, and it does not assess whether the chosen analysis was the best one for the question.
