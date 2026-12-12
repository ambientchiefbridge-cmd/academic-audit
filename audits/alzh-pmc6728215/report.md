# Audit Report: TREM2 Acts Downstream of CD33 in Modulating Microglial Pathology in Alzheimer's Disease

- Work ID: `alzh-pmc6728215`
- Track: `alzheimers-neuro`
- DOI: `10.1016/j.neuron.2019.06.010`
- PMCID: `PMC6728215`
- Journal: Neuron

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6728215, cached at `.desk/cache/alzh-pmc6728215/PMC6728215_fullText.xml` and recorded as source `pmc_pmc6728215` (`jats_xml`). The paper is a mouse study of the 5xFAD Alzheimer's model crossed with CD33 and TREM2 knockouts. The audited statistics appear in the Results section on Morris water maze behavior (Figure 1C to 1E) and in the Figure 1 legend, which prints group sizes for eight genotypes at seven months of age. The article has no data tables (precheck table count 0) and seven figures. The first author is listed as Ana Griciuc and the corresponding author as Rudolph E. Tanzi. The published date recorded in the metadata is 2019-07-10.

The Figure 1 legend lists these group sizes: WT 5M/4F (n=9), CD33 -/- 4M/4F (n=8), TREM2 -/- 4M/4F (n=8), CD33 -/- ;TREM2 -/- 4M/4F (n=8), 5xFAD 5M/4F (n=9), 5xFAD;CD33 -/- 4M/4F (n=8), 5xFAD;TREM2 -/- 4M/4F (n=8), and 5xFAD;CD33 -/- ;TREM2 -/- 5M/5F (n=10). Summing these gives 68 mice, which is a derived value. The figure images were examined for the image-duplication lead only and no numbers were read from them.

## Audited Claims & Verbatim Quotes

The Results text reports a two-way repeated-measures ANOVA for training trials with a main effect of days, F (6,360) = 71.24, p<0.0001; a main effect of groups, F (7,60) = 5.781, p<0.0001; and no interaction, F (42,360) = 1.407, p=0.0539. The same paragraph reports a one-way ANOVA on platform-plus crossovers, F (7,60) = 9.134, p<0.0001. These four F statistics and their degrees of freedom are the only printed test statistics in the text that can be recomputed deterministically. Kruskal-Wallis, Dunn, and Tukey results are reported as p-values only, without test statistics, and were not recomputed.

Each quote was extracted with `desk.py quote` and is recorded verbatim in `proof.json` under the matching check. The printed values are the source of all inputs to the checks. The methods sentence "Data from behavioral studies were analyzed by two-way ANOVA followed by Tukey's post-hoc test" is recorded as the methods quote for the repeated-measures and two-way checks, and the sentence on one-way ANOVA is recorded for the Figure 1E check.

## Deterministic Forensic Verification

Four `nhst` checks were run through the kernel with two-tailed F tests. The verifier computes the upper-tail F probability with SciPy. For `chk-1`, the printed interaction test (F 1.407 with df 42 and 360, reported p = 0.0539) gives a point-estimate recomputed p of 0.054086. The verifier's own tolerance is half a unit in the fourth decimal place, so the point estimate is outside that tolerance, and the verifier returns REPRODUCED_CLEAN only because its drift threshold is 0.005. Rounding the printed F to three decimals gives a range of F from 1.4065 to 1.4075, and over that range the recomputed p runs from 0.053902 to 0.054271. The printed p of 0.0539 is reachable only for F between 1.40737 and 1.4075, which lies inside the rounding range, so the printed value is consistent with the printed F after rounding.

For `chk-2`, F (6,360) = 71.24 gives a recomputed p of about 3.2e-58, which satisfies p<0.0001. For `chk-3`, F (7,60) = 5.781 gives p of about 3.81e-05 across its rounding range (3.8107e-05 to 3.8178e-05), which satisfies p<0.0001. For `chk-4`, F (7,60) = 9.134 gives p of about 1.2456e-07 (range 1.2446e-07 to 1.2466e-07), which satisfies p<0.0001. The three p<0.0001 checks are one-sided consistency bounds and do not test the exact value.

The degrees of freedom were also checked. The one-way and main-group checks use `stated_total_n` 68 and 8 groups, which gives an expected error df of 60, matching the printed df2 of 60. The repeated-measures error df of 360 equals 60 multiplied by 6 (days minus one), and the interaction numerator df of 42 equals 7 multiplied by 6. These df relations are derived and were not contradicted by any printed value. No decision flip was found at alpha 0.05 in any check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is the mapping from a printed F statistic and its df to a printed p-value. For the interaction term, the printed F of 1.407 is a rounded value. The recomputed p at the point value is 0.054086, and at the two ends of the rounding interval it is 0.054271 (F = 1.4065) and 0.053902 (F = 1.4075). The printed p of 0.0539 would be reproduced exactly at F values between about 1.40737 and 1.40764, and only the part of that interval below 1.4075 is compatible with the printed F rounding. The reconciliation is therefore narrow but present. The point-estimate difference of 0.000186 is smaller than the width of the rounding interval for p, which is about 0.00037.

For the three p<0.0001 checks the sensitivity is small. The rounding interval of F (7,60) = 5.781 gives p between 3.8107e-05 and 3.8178e-05, and the interval of F (7,60) = 9.134 gives p between 1.24463e-07 and 1.24658e-07. Neither changes the inequality against 0.0001 or the decision at 0.05.

The sensitivity analysis is printed in the diagram and in `proof.json`. No value in this section was read from a figure image. Each recomputed p is a derived value from the printed F and df, and the rounding bounds are derived from the printed decimal places.

## Falsification Checks & Alternative Explanations

The main benign explanation for the interaction discrepancy is printed-value rounding, and the rounding analysis above accounts for it. A second explanation is a different denominator df, such as a Greenhouse-Geisser or Huynh-Feldt correction applied to the repeated-measures term. The cached text contains no mention of sphericity, a Greenhouse-Geisser, or a Huynh-Feldt correction, and the printed df of 360 matches the uncorrected value, so the correction explanation is not supported by the printed values. A third explanation is that the reported p-value comes from a different test than the F statistic beside it. The methods text names two-way ANOVA with Tukey's test for behavior, which supports the use of the F distribution in these checks.

The automated image-screening stage flagged two candidate matches. The first pairs file f0003 with file f0004, which are Figures 3 and 4 by sequence. On visual inspection of the flagged regions, both contain the same genotype legend block with identical colored keys, which is expected in a figure series, so the match is not evidence of duplicated data. The second pairs two volcano plots within file f0006, which is Figure 6 by sequence that show different comparisons: 5xFAD;TREM2 -/- versus 5xFAD with 125 down and 9 up genes, and 5xFAD;CD33 -/- ;TREM2 -/- versus 5xFAD;CD33 -/- with 238 down and 30 up genes. Those two plots share axes and a scatter background, which explains the similarity score. Neither candidate was counted, and neither was analyzed at the pixel level beyond these visual checks.

## Limitations & Scope of Verdict

The verdict covers only the four printed F statistics and the Figure 1 legend sample sizes. The Kruskal-Wallis, Dunn, Tukey, and Student-type tests are reported as p-values without test statistics, so they could not be recomputed. Supplementary Figure S1 is not part of the cached JATS text, so its values were not checked. The probe-trial latency and time results in Figure S1 are reported without test statistics in the main text. The RNA-seq and ELISA results were outside the scope of these checks.

Three of the four checks are p<0.0001 bounds, so they confirm consistency with the threshold but not the exact p-value. The exact check is the interaction term, and its agreement depends on the rounding reconciliation above. A REPRODUCED_CLEAN verdict here means only that the printed F-tests and df are consistent with the printed p-values and sample sizes under the stated assumptions. It is not a statement about the biological conclusions, the choice of model, or the correctness of the multiple-comparison procedures.
