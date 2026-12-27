# Audit Report: Chronic alcohol exposure disrupts top-down control over basal ganglia action selection to produce habits

- Work ID: `psyc-pmc5768774`
- Track: `psych-behavior`
- Source: PMC JATS XML full text, `pmc_pmc5768774`

## Target Work & Canonical Source Anchors

The study reports behavioural, slice-electrophysiology and chemogenetic experiments in mice exposed to chronic intermittent ethanol vapour (CIE) or air, tested for goal-directed versus habitual control of lever pressing under random-interval and random-ratio schedules and after outcome devaluation. The canonical source is the PMC JATS XML full text (`pmc_pmc5768774`, retrieved for this audit). The publisher PDF was not retrieved. The source prints no tables. Its statistics appear in the Results text and in the figure legends, and it lists one supplementary item (a table and figure referenced in the Results), which was not downloaded and was not examined. The abstract prints no test statistic.

The audited statistics are the F and t tests printed in the Results text, each with its degrees of freedom and printed p value. The Methods describe the analyses: three-way repeated measures ANOVAs for acquisition and outcome devaluation, two-way ANOVAs with Bonferroni-corrected post hoc tests for the patch-clamp data, a two-way repeated measures ANOVA for the context shift, and two-tailed Student t tests for asynchronous release.

## Audited Claims & Verbatim Quotes

The primary claim is the three-way interaction on normalized lever pressing, F(1,32) = 10.83, p = 0.002. Other claims tested are the training-day main effect (F(8,112) = 30.61), the devaluation and context effects (F(1,32) = 10.57 and 5.20), the CIE effects on OFC excitability and on paired-pulse ratio (F(1,17) = 5.81, 16.96, and the CIE by interstimulus-interval interaction, F(4,68) = 3.53), the CNO effect (F(1,5) = 13.95), the group effects in the goal-directedness analysis (F(2,44) = 3.21, p = 0.04), and the asynchronous-release comparison (t(18) = 3.13, p < 0.01). Each quotation and its locator is stored in `proof.json`.

## Deterministic Forensic Verification

The precheck flagged ten test statistics for a p mismatch. Its default precision was one decimal place too fine for p values printed to two or three places, which produced false drift flags. Each test was rerun with the number of decimals actually printed for its p value (for example 0.002 is three decimals, 0.03 is two), and the statistic was rounded at its printed precision. Under that setting, all flags except one resolved.

The audit recomputed 27 distinct printed tests: 16 F tests and 11 t tests. Two F rows repeat the statistics of the three-way interaction and the devaluation by context interaction under a separate repeated measures analysis (F(1,32) = 10.83, p = 0.002 and F(1,32) = 10.57, p = 0.003). They were counted once. Twenty-six of the 27 reproduce at their printed precision. One fails.

Sealed as passing (ten, the limit for one check type): F(8,112) = 30.61 (p < 0.001); F(1,32) = 10.83 (p = 0.002); F(1,32) = 10.57 (p = 0.003); F(1,32) = 5.20 (p = 0.03); F(1,17) = 5.81 (p = 0.03); F(4,68) = 3.53 (p = 0.01); F(1,17) = 16.96 (p = 0.0007); F(1,5) = 13.95 (p = 0.01); F(2,46) = 1.29 (p = 0.28); and t(18) = 3.13 (p < 0.01). Recomputed values for F(2,46) = 1.29 give p between 0.2837 and 0.2864 under rounding of the statistic, which includes the printed 0.28.

Run and passing but not sealed, because the ten-row limit was reached: F(10,170) = 5.23 (p < 0.0001; recomputed p is about 1 x 10^-6), F(10,170) = 27.82 (p < 0.0001), F(4,40) = 37.69 (p < 0.0001), F(4,40) = 16.84 (p < 0.0001), F(14,70) = 7.52 (p < 0.0001), F(1,46) = 14.24 (p < 0.001; recomputed p is 0.00046), and t(18) = 0.20 (p = 0.84; recomputed p is 0.8437). The one-sample t tests in the behavioural sections were also run and pass: t(14) = 5.95 (p < 0.0001; recomputed 0.00004), t(14) = 0.86 (p = 0.40; 0.404), t(15) = 2.24 (p < 0.05; 0.041), t(15) = 1.12 (p = 0.28; 0.280), t(18) = 3.90 and 3.91 (p < 0.01; 0.0010), t(18) = 4.85 (p < 0.001; 0.0001), t(13) = 1.82 (p = 0.09; 0.092) and t(13) = 0.39 (p = 0.70; 0.703).

Sealed as the one failure: the main effect of group, F(2,44) = 3.21, printed p = 0.04. The recomputed p is 0.04997 (rounding interval 0.04975 to 0.05019 for the printed statistic). The printed p of 0.04 lies outside the 0.035 to 0.045 range the rounding of 0.04 permits. The significance decision at alpha = 0.05 is unchanged, so the verdict is MINOR_NHST_DRIFT, sealed as FINDING_CONFIRMED with severity tier 3 and no effect on the headline.

Count of checks sealed: 11 (ten passing and one failing). Rows run: 27 distinct tests, of which 26 passed and 1 failed.

Not testable: the inequality statements (F < 0.6, F < 0.66, F < 1.95, F(2,46) > 15, F(1,46) > 15), and Student t tests printed with p only (p = 0.96 for asynchronous-release frequency at OFC terminals onto D2 SPNs and p = 0.26 for amplitude). The D2 SPN ISI main effect, F(4,40), is not paired with a printed sample size that reproduces df2 = 40 (the D1 legend gives 6 + 6 = 12, which gives 40 for a two-group design; the D2 legends give 7 + 9 = 16 or 7 + 11 = 18, which give 56 or 64). The paper does not state which n underlies that test, so it is listed as unsealed and no sample-size check was run.

Degrees of freedom against printed group sizes, not sealed. Four error df are smaller than the legend group sizes imply. The D1 paired-pulse test F(1,17) needs 19 units, while Fig. 2f prints 7 + 15 = 22. The D2 electrical paired-pulse test F(4,40) needs 12 units, while Fig. 3d prints 7 + 11 = 18. The training-day test F(8,112) has 112 / 8 = 14 subject error df, while the acquisition groups are 15 + 19 = 34 mice, which would give 32. The goal-directedness test F(2,44) needs 47 mice, while Fig. 4e prints 16 + 14 + 19 = 49; its companion t(13) for Air mice points to 14 rather than 16 Air mice in that analysis, which accounts for the two. The paper does not print the number of incomplete recordings or excluded mice for each model, so the model df are unstated and these are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the failing test, the printed p of 0.04 would require an F of about 3.33 for p = 0.045 and about 3.62 for p = 0.035 at df (2, 44). The printed F of 3.21 gives 0.050 at that df. Reproducing the printed 0.04 would therefore need a statistic about 0.1 larger than the one printed, or a different df. Neither alternative is stated in the paper. Under the df2 values that a plausible sample size gives (40 to 49, corresponding to 43 to 52 mice), the recomputed p ranges from 0.0492 to 0.0509. No value in that range reproduces 0.04. The sensitivity of the verdict is therefore to the reported p value only, and the significance decision at alpha = 0.05 is the same under every value in that range that falls below 0.05.

## Falsification Checks & Alternative Explanations

The group main effect was rerun under the benign alternatives the paper does not rule out. Degrees of freedom: a df2 of 40 to 49 was tested, and every value gives a p between 0.0492 and 0.0509, so an unstated sample size does not reproduce the printed 0.04. The Methods state that mice which did not consume pellets or sucrose during prefeeding were excluded, but the number excluded is not printed, and the largest plausible exclusion (df2 from 40 upward) still fails. Sphericity: the group factor is between subjects, so no sphericity correction applies. As a further check, a repeated-measures correction multiplying both df by epsilon between 0.5 and 1 pushes p upward, to 0.087 at epsilon 0.5 and 0.066 at epsilon 0.75, so no correction brings the value to 0.04. Multiple comparisons: the Bonferroni notes in the Results refer to post hoc comparisons, not to this omnibus main effect, and a correction could only raise the printed p. Tailedness: an F test is an upper-tail probability, and the recomputed value is the upper tail. The failure therefore stands.

Two other notes that are not kernel defects. The same printed F and p appear for two different effects (F(1,32) = 10.83, p = 0.002 for the three-way interaction and for the context by CIE interaction in the repeated measures analysis; F(1,32) = 10.57, p = 0.003 for the devaluation by context interaction and for the main effect of context). The statistics are reproduced exactly, but the paper does not explain why two different effects share them. This is recorded in the inventory and was not sealed. Second, the Results state that some effects are F < 0.6, F < 0.66 or F < 1.95, which give bounds rather than point statistics; those were not testable.

## Limitations & Scope of Verdict

The verdict covers the printed F and t statistics in the Results text and the p values as printed. It does not cover figure values, which were not read from the images, the supplementary table and figure, or the raw data, none of which were available for this audit. The source prints no tables, so no table-level conservation or percentage checks were possible. The verdict is FINDING_CONFIRMED on one kernel failure, a minor p-value mismatch whose significance decision is unchanged. It does not establish whether the printed 0.04 or the recomputed 0.050 is the intended value, and it does not assess the biological interpretation of the experiments. The grouping of mice into the Air, CIE control and CIE H3 groups and the exclusion rule are described in the Methods, but the number of mice excluded is not printed, so sample-size-based checks were restricted to the printed degrees of freedom.
