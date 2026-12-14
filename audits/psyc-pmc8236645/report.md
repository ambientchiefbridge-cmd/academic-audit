# Audit Report: The Differential Impact of Acute Exercise and Mindfulness Meditation on Executive Functioning and Psycho-Emotional Well-Being in Children and Youth With ADHD.

- Work ID: `psyc-pmc8236645`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2021.660845`
- PMCID: `PMC8236645`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The target is a 2021 Frontiers in Psychology article by Bigelow, Gottlieb, Ogrodnik, Graham and Fenesi. It reports a pre-test, post-test, counterbalanced within-subjects study. Sixteen children and youth with ADHD aged 10 to 14 completed three 10-minute conditions on separate days: moderate-intensity exercise, mindfulness meditation, and silent reading as a control. Outcomes were incongruent Stroop, Leiter-3 Reverse Memory, Trail Making Task B, positive and negative mood, and general self-efficacy. The Participants section prints 11 males and 5 females, which sums to the stated sample of 16.

The canonical source is the PMC JATS XML at the anchor `pmc_pmc8236645` (`jats_xml`, SHA-256 `f8f8e1efc49463115f31986cbb40e1ffd45f23527359cdba1f6f66cfdfd8c474`). Every quote in this report was extracted from the cached full text with `desk.py quote`. The printed publication dates are received 2021-01-29, accepted 2021-05-11, and published 2021-06-14, which matches the 102-day turnaround recorded in the cached editorial metadata. Figure 1 is a study-flow diagram, so no value was read from any figure image. Supplementary Tables 1 to 3 are cited in the text but are not part of the cached source.

## Audited Claims & Verbatim Quotes

The audited claims are the inferential statistics printed in the Results. The precheck scanned 32 candidate statistics and flagged 5 p-value mismatches. Eleven printed test statistics were recomputed and are counted as checks. Each one was taken from the Results text exactly as printed. Representative verbatim quotes, each extracted and verified with `desk.py quote`, are the following. The inhibitory-control immediate gain reads "[ t (15) = -3.04, p = 0.01, d = 0.86]". The inhibitory-control sustained gain reads "[ t (15) = -2.24, p = 0.04, d = 0.57]". The working-memory delayed gain reads "[ t (15) = -6.22, p < 0.001, d = 0.78]". The exercise mood change reads "t (15) = -2.700, p = 0.02, d = 0.35". The time-by-condition interaction for inhibitory control reads "F (6, 60) = 3.97, p = 0.01". The working-memory time effect reads "F (2, 30) = 7.87, p = 0.004".

Table 1 and Table 2 print means and standard deviations for n = 16 per cell. The Leiter-3 "Number Complete" row is a count of integer sequences. Its delayed post-test mindfulness mean of 16.89 is discussed under the discrepancies below.

## Deterministic Forensic Verification

Method. For each printed test, the two-tailed p-value was recomputed from the t distribution (df 15) or the F distribution (df as printed) using the survival function in scipy. The recomputed value was compared with the printed p at the printed number of decimals. Results for the 11 counted checks are as follows. Printed values are taken from the text. Recomputed p-values are derived.

| Printed statistic | Recomputed two-tailed p (derived) | Printed p | Consistent after rounding |
|---|---|---|---|
| t(15) = -3.04 | 0.00827 | 0.01 | yes |
| t(15) = -2.24 | 0.04066 | 0.04 | yes |
| t(15) = -3.02 | 0.00862 | 0.01 | yes |
| t(15) = -6.22 | 0.000016 | <0.001 | yes |
| t(15) = 2.26 | 0.03913 | 0.04 | yes |
| t(15) = 1.99 | 0.06514 | 0.07 | yes |
| t(15) = -2.70 | 0.01646 | 0.02 | yes |
| t(15) = -2.29 | 0.03693 | 0.04 | yes |
| F(4, 60) = 1.52 | 0.20781 | 0.21 | yes |
| F(2, 30) = 2.30 | 0.11767 | 0.12 | yes |
| F(2, 30) = 0.87 | 0.42925 | 0.43 | yes |

Rounding bounds. The printed t value of -3.04 can lie anywhere in [-3.045, -3.035] at two decimals. Over that interval the two-tailed p runs from 0.00819 to 0.00836 (derived), and every value in that range rounds to 0.01. The same check for t = -2.24 over [-2.245, -2.235] gives p from 0.04027 to 0.04105 (derived), which rounds to 0.04 throughout. The t = 1.99 interval gives p from 0.06454 to 0.06574 (derived), which rounds to 0.06 or 0.07 depending on the end of the interval, so the printed 0.07 is consistent only in the upper part of the range. This is noted as a bound, not as a finding.

Partial eta squared. For the working-memory time effect, the partial eta squared implied by F(2, 30) = 7.87 is F times df1 divided by (F times df1 plus df2), which gives 0.344 (derived). The printed value is 0.34, so it is consistent.

Discrepancies not counted. These are recorded here and are not counted as checks. The working-memory time effect printed as F(2, 30) = 7.87, p = 0.004 recomputes to p = 0.00179 (derived, which rounds to 0.002). The decision at alpha 0.05 is unchanged. Three of the six pre-test one-way ANOVAs, all printed with df 47 (F(2, 47) = 0.27, p = 0.77; F(2, 47) = 0.05, p = 0.96; F(2, 47) = 0.08, p = 0.93), recompute to p = 0.7646, 0.9513 and 0.9232 (derived). Each differs from the printed value in the second decimal and none changes a decision. The mood condition effect printed as F(1, 15) = 1.10, p = 0.35 recomputes to 0.3109 with df (1, 15) and to 0.3459 with df (2, 30) (derived). The printed p matches only the three-level condition df, so the printed df label is inconsistent with a three-level factor. The inhibitory-control interaction printed as F(6, 60) = 3.97, p = 0.01 recomputes to 0.00208 with df (6, 60) (derived). The paper describes a three-level condition factor crossed with a three-level time factor, so the interaction numerator df should be 4. With df (4, 60) the recomputed p is 0.00635 (derived), which rounds to the printed 0.01. The printed p therefore matches under a different df than the one printed, and it is not counted. The task-switching partial eta squared for the time effect is printed as 0.06, while F(2, 30) = 0.87 gives 0.0548 (derived), a difference of 0.0052 that is smaller than 0.2 point and is not counted.

The GRIM check on Table 1 is also not counted. The Leiter-3 delayed post-test mindfulness mean is printed as 16.89 with n = 16. Because the score is an integer count, the attainable means near that value are 16.875 (sum 270) and 16.9375 (sum 271), derived by dividing candidate sums by 16. The printed value misses the nearest attainable rounding bound by 0.01 scale units, which is less than 0.2 point, so it is recorded as a discrepancy only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each check: a printed statistic and its printed degrees of freedom are converted to a two-tailed p-value, that p-value is compared with the printed p at the printed decimals, and the significance decision is compared with the decision the paper draws. For the eleven counted checks, the recomputed p-values round to the printed values and every decision matches.

Counterfactual values were computed for the discrepancies. To reproduce the printed p = 0.004 for the working-memory time effect with df (2, 30), the F statistic would have to be 6.675 (derived), not the printed 7.87. To reproduce the printed p = 0.35 for the mood condition effect with df (1, 15), the F statistic would have to be 0.931 (derived), not the printed 1.10. To reproduce the printed p = 0.77 for the first pre-test ANOVA with df (2, 47), the F statistic would have to be 0.263 (derived), close to the printed 0.27. For the inhibitory-control interaction, the printed p = 0.01 is reproduced by df (4, 60) and not by the printed df (6, 60). These counterfactuals are arithmetic only. They do not establish which value the authors intended.

Sensitivity to the stated correction. The Statistical Analyses section states that Bonferroni corrections were applied to account for multiple comparisons among the exploratory paired t-tests. The eleven checked p-values match the uncorrected two-tailed values, not any corrected family. The family size is not stated, so no single corrected value can be derived. For illustration only, with a family of 2, the printed p = 0.04 for the sustained inhibitory-control gain (raw 0.04066, derived) would correspond to a corrected value of about 0.081 (derived), and the printed p = 0.04 for the task-switching immediate gain (raw 0.03913, derived) would correspond to about 0.078 (derived). This sensitivity is reported as an unresolved methods question and is not counted as a finding.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: a different numerator df. The inhibitory-control interaction and the mood condition effect are both reproduced by a df that differs from the printed label. This is the most direct explanation for the df discrepancies. The text names a three-level condition factor and a three-level time factor for the executive-function analyses, which supports df (4, 60) for the interaction and df (2, 30) for the mood condition effect.

Alternative explanation 2: sphericity corrections. The Results report Greenhouse-Geisser corrected fractional df, for example F(2.08, 60) and F(1.45, 21.77), and the Methods state that Greenhouse-Geisser was used when Mauchly's test was violated. A corrected df could explain some p-value differences. The epsilon values and the Mauchly statistics are not printed, so this explanation was not tested beyond the correction statement.

Alternative explanation 3: rounding of printed p-values. Several printed p-values are given at two decimals, so differences of up to 0.005 can arise from rounding alone. The F(2, 47) discrepancies differ from the printed values by 0.005 to 0.009, which is near that range.

Alternative explanation 4: the one-way ANOVA degrees of freedom. The pre-test one-way ANOVAs are printed with df2 = 47, which implies 50 observations across three conditions. The stated sample is 16 participants who each completed every condition. For 16 observations per condition the between-groups df2 would be 45, and for a within-subjects analysis the df would differ again. The printed df2 cannot be reconciled with the stated sample from the cached text. This is recorded as an ambiguous-methods question and not counted.

Whole-row duplication. Tables 1 and 2 were inspected for duplicated rows and test statistics. No whole row is repeated, so no cloned-tuple concern was raised.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that eleven printed t and F statistics, with their printed degrees of freedom, agree with their printed p-values after rounding. It does not assess the study design, the choice of one-way ANOVA on repeated pre-test data, the exploratory status of the paired t-tests, or whether the Bonferroni correction stated in the Methods was applied in the way the printed p-values suggest. The family size for that correction is not stated, so the corrected values could not be derived deterministically and the question is left open.

Of the 32 candidate statistics scanned by the precheck, 11 were counted. The remaining candidates were not recomputed, and the five precheck flags are recorded above as discrepancies rather than findings. Effect sizes were not recomputed. The d formula is not stated, and the pre-post correlation needed for a repeated-measures d_z is not printed. The figure images were not used as a source of values. The supplementary tables were not available, so demographic and questionnaire values in those tables were not checked. Sample-size and df reconciliation is limited to what the cached text prints.

Descriptive values in Tables 1 and 2 were not used as checks apart from the single GRIM observation above, because the rules exclude GRIM checks at one decimal for these sample sizes and because the remaining cell means are not sufficient to test a printed test statistic. All numbers in this report are printed in the source, derived from printed values by the stated arithmetic, or recomputed by the tool. None was read from a figure image.
