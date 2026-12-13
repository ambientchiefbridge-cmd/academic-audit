# Audit Report: The precision of attention selection during reward learning influences the mechanisms of value-driven attention

- Work ID: `educ-pmc12311181`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00342-1`
- PMCID: `PMC12311181`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

The target is a behavioural visual-search study on reward learning by Jia O, Tan Q, Zhang S, Jia K and Gong M, published open access in NPJ Science of Learning. The only canonical source used is the PMC JATS full-text XML, retrieved from the NCBI eutils efetch endpoint and recorded in the bundle snapshot with SHA-256 `eb4ecd4744388f24cb5bc8301c452f49df6a5ac14e5a62e9861132b03032537e`. The precheck found no tables, four figures, and no clinical trial identifiers. Four figure images were not opened, and no figure values were read from them.

The design has five main experiments (Experiments 1a, 1b, 2a, 2b and 2c), each with 40 participants, plus two control experiments with 16 and 48 participants. Participants completed a training session and a test session on consecutive days. The statistical tools reported in the Results are one-way repeated-measures ANOVAs (degrees of freedom 2 and 78), mixed two-way ANOVAs (degrees of freedom 1 and 78), paired and planned t-tests (degrees of freedom 39), and two-way between-subject ANOVAs on reward difference scores (degrees of freedom 1 and 156). The Methods section states that analyses were run in MATLAB and JASP. Supplementary figures and the OSF deposit at `osf.io/q7dsm` were not part of the canonical source, so no raw trial data were examined.

## Audited Claims & Verbatim Quotes

The audit targets the printed inferential statistics in the Results text. Each check quotes one printed statistic string, extracted with the verified quote tool, and pairs it with a Methods sentence that describes the test family. The quotations used as anchors are:

- Experiment 1a pairwise comparison: "t(39) = 2.18, p = 0.035" and "t(39) = 4.45, p < 0.001".
- Experiment 1b pairwise comparison: "t(39) = 2.42, p = 0.020".
- Experiment 1 relation-match comparison: "t(39) = 2.53, p = 0.016" and "t(39) = 2.70, p = 0.010".
- Experiment 2c relation-match comparison: "t(39) = -1.58, p = 0.122".
- Experiment 2a training comparison: "t(39) = -3.60, p < 0.001" (the sign reflects the direction of the subtraction in the text).
- Reward main effects: "F(2, 78) = 10.54, p < 0.001" (Experiment 1a), "F(2, 78) = 3.98, p = 0.023" (Experiment 1b), "F(2, 78) = 16.20, p < 0.001" (Experiment 2a), and "F(2, 78) = 2.92, p = 0.060" (Experiment 2b).
- Mixed interaction and between-subject effects: "F(1, 78) = 7.92, p = 0.006", "F(1,156) = 5.40, p = 0.021", "F(1,156) = 4.35, p = 0.039", and "F(1,156) = 3.40, p = 0.067".

The Methods sentence used for the t-test family is "We compared search performance between high and low reward conditions during training using paired t-tests." The Methods sentence used for the ANOVA family is "Then, we examined the effect of reward history in the feature-match and relation-match conditions." Both were confirmed with the quote tool.

## Deterministic Forensic Verification

Each of the 15 printed statistics was passed to the `nhst` check with its test family, statistic, degrees of freedom and printed p value. Two-tailed p values were used for t statistics. Upper-tail p values were used for F statistics. The recomputed values below were calculated with SciPy 1.18.1 and are derived, not printed. The printed p values are listed as printed.

| Check | Printed p | Recomputed p (derived) | Printed precision agrees |
|---|---|---|---|
| t(39) = 2.18 | 0.035 | 0.035357 | yes |
| t(39) = 2.42 | 0.020 | 0.020280 | yes |
| t(39) = 4.45 | < 0.001 | 0.000070 | yes |
| t(39) = 2.53 | 0.016 | 0.015557 | yes |
| t(39) = 2.70 | 0.010 | 0.010202 | yes |
| t(39) = -1.58 | 0.122 | 0.122184 | yes |
| t(39) = -3.60 | < 0.001 | 0.000887 | yes |
| F(2, 78) = 10.54 | < 0.001 | 0.000089 | yes |
| F(2, 78) = 3.98 | 0.023 | 0.022601 | yes |
| F(2, 78) = 16.20 | < 0.001 | 0.000001 | yes |
| F(2, 78) = 2.92 | 0.060 | 0.059854 | yes |
| F(1, 78) = 7.92 | 0.006 | 0.006186 | yes |
| F(1,156) = 5.40 | 0.021 | 0.021427 | yes |
| F(1,156) = 4.35 | 0.039 | 0.038637 | yes |
| F(1,156) = 3.40 | 0.067 | 0.067093 | yes |

All 15 checks agree with the printed p value at the printed precision, and none crosses the alpha 0.05 threshold. The degrees of freedom are internally consistent with the stated sample sizes: 40 participants per experiment gives 39 paired-test degrees of freedom, 40 participants in three conditions gives 78 within-subject error degrees of freedom, and the four-group between-subject design with 40 participants each gives 156 error degrees of freedom.

Derived partial eta-squared values were also recomputed from F, df1 and df2 as a consistency read, but they are not counted as checks. For F(2, 78) = 10.54 the value is 0.2128, printed as 0.213. For F(2, 78) = 3.98 it is 0.0926, printed as 0.093. For F(2, 78) = 11.14 it is 0.2222, printed as 0.222 for Experiment 2c. For F(1, 78) = 7.92 it is 0.0922, printed as 0.092 in the same family.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation flow used for every check. A printed statistic is converted to a recomputed p value, and the result is compared with the printed p at the printed precision. The sensitivity analysis below concerns the one printed p value that did not match at three decimals.

The printed statement t(39) = 2.09, p = 0.044 recomputes to p = 0.043187 at the printed t. This is not counted as a finding. The printed p of 0.044 has a rounding interval of [0.0435, 0.0445]. The printed t of 2.09 can lie anywhere in [2.085, 2.095] under two-decimal rounding, and over that range the two-tailed p at 39 degrees of freedom lies in [0.042715, 0.043663] (derived). These two intervals overlap on [0.0435, 0.043663], so the printed values are compatible under joint rounding. The t value that would give exactly p = 0.0435 is about 2.0867, and the one that gives p = 0.0445 is about 2.0763 (derived). The distance from the printed 2.09 to the nearest edge of that exact range is 0.0033, which is within the stated rounding of the printed statistic. No counterfactual value other than rounding was needed to explain the printed p.

The counterfactual mechanism for this paper is the reported direction of the effect, not a statistic. For the relation-match contrast in Experiment 2c, the printed t of -1.58 with p = 0.122 is recomputed as 0.122184 and is not significant at alpha 0.05. This matches the text's description of an abolished bias in that condition. No sensitivity value is claimed beyond the rounding bounds above.

## Falsification Checks & Alternative Explanations

Each check carries a methods quote, which is the only field required for a REPRODUCED_CLEAN verdict on this check type. The tailedness of the t tests was tested directly. The recomputed one-tailed p for t(39) = 2.18 is 0.017679 (derived), which does not match the printed 0.035, while the two-tailed value 0.035357 matches. The same comparison for t(39) = 2.09 gives a one-tailed value of 0.021593 against a printed 0.044. Two-tailed tests are therefore the reading consistent with the printed values.

Alternative explanations were considered. A multiple-comparison correction was not recomputed. The Methods do not describe one, and the uncorrected recomputed values already match the printed p values at printed precision, so no correction is needed to reproduce them. A different denominator for the degrees of freedom would change the recomputed p values; the reported degrees of freedom match the stated sample sizes, so no alternative denominator was needed. An exclusion of trials would change the sample, but exclusions are described in the Methods as an RT window and a three-standard-deviation trimming rule, and the printed degrees of freedom do not show an exclusion-driven change. These checks were not run against raw trial data because the OSF deposit was not part of the canonical source.

The t test with p = 0.122 in Experiment 2c and the relation-match results are compatible with the text's account of differing Experiment 2c outcomes. The checks here establish only that the printed statistics are arithmetically consistent with their degrees of freedom. They do not establish that the experimental manipulation caused the effect.

## Limitations & Scope of Verdict

The verdict covers the 15 printed inferential statistics in the Results text that could be recomputed from a reported statistic and degrees of freedom. It does not cover the Bayes factors, which were not recomputed, the reaction-time and accuracy descriptive values, or the Supplementary Figures 1 and 2 used for control analyses. Four figure images were not read, so no value in this report was read off a figure. Values in this report are either printed in the text, derived by the recomputations stated above, or are rounding bounds derived from the printed precision.

The audit did not access the OSF data deposit, so the analyses were not repeated from trial-level data, and no reaction-time distribution, trimming or exclusion count was examined. The one printed p value that did not match at three decimals is recorded above as a discrepancy and is not counted. The audit makes no statement about the validity of the design, the appropriateness of the sample size or the interpretation of the results.
