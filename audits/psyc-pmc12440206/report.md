# Audit report: psyc-pmc12440206

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The audited work is "Basal forebrain cholinergic input mediates adaptive attention allocation to enhance olfactory discrimination", published in PLoS Biology in 2025 (DOI 10.1371/journal.pbio.3003374; PMC12440206). The canonical source is the PMC JATS XML full text, retrieved on 2026-12-27 (source identifier pmc_pmc12440206). The paper prints no tables in its main text, so the audit used the Results text, the figure legends and the statistics printed inside them. Supplementary material was not retrieved, and supplementary statistics were not tested. Figures themselves were not read for values; every number below comes from printed text or was derived from printed text.

## Audited Claims & Verbatim Quotes

The paper reports behavioral discrimination in mice performing a cued odor task, with widefield imaging of glomeruli, chemogenetic and optogenetic manipulations of septal cholinergic and short-axon cell inputs, and a computational model. The statistics checked are two-tailed t statistics with printed degrees of freedom. The main quoted statements are the following.

In the behavioral test at the 0.5 s odor window, the cue shortened reaction time and lowered error rate: "RT: t (18) = -3.77, p = 0.001; error rate: t (18) = -4.02, p = 7.94 × 10⁻⁴" (Fig 1E).

For the sniffing-interval statistics, the text prints "pre-proficient: t (18) = 4.21, p = 5.84 × 10⁻⁴; proficient (81%-90%): t (15) = 2.77, p = 0.01" (Fig 4B).

For the Fig 6 optogenetic comparisons, the text prints "Hit rate: t (11) = -0.45, p = 0.65; CR rate: t (11) = 0.6, p = 0.55" (Fig 6N) and "t (11) = -2.53, p = 0.027" for the reaction-time comparison (Fig 6O).

The figure legends state that the comparisons in Fig 6E to 6H used a "Two sample t test (two-tailed)" with 6 GFP and 8 Arch animals, and that panels M to P repeat that design with 6 control and 7 ChR2 animals. The Methods section also says that a Wilcoxon rank-sum test (two-tailed) was used in two-group comparisons. That sentence conflicts with the legends, because the Fig 6 statistics are printed as t statistics with degrees of freedom.

## Deterministic Forensic Verification

Eleven printed t tests in the main text and legends were recomputed with the two-tailed Student t distribution at the printed degrees of freedom. Each derived p value was compared with the printed p at the printed decimal precision, allowing for half a unit of rounding in the printed t statistic. Eleven rows were run. Eight were sealed: six reproduced within rounding and two were sealed as findings. Three rows print p values in E notation (for example 5.84 × 10⁻⁴). The kernel could not bind an E-notation p value to an input, so those three rows were checked by hand and are listed as unsealed. Two of them reproduce within rounding and one does not.

Sealed and reproduced within rounding (derived two-tailed p in parentheses): RT t(18) = -3.77, printed p 0.001 (derived 0.0014); proficient-group t(15) = 2.77, printed p 0.01 (derived 0.0143); pre-proficient RCS t(18) = 8.59, printed p below 0.0001 (derived below 10⁻⁷); decoding t(18) = 3.43, printed p 0.003 (derived 0.0030); reinstatement model t(15) = 3.78, printed p 0.0018 (derived 0.0018); correct-rejection t(11) = 0.6, printed p 0.55 (derived 0.561; the printed t has one decimal, so its rounding range is 0.55 to 0.65 and the derived p range is 0.529 to 0.593).

Reproduced by hand but unsealed (E notation): error rate t(18) = -4.02, printed p 7.94 × 10⁻⁴ (derived 8.03 × 10⁻⁴, range 7.94 × 10⁻⁴ to 8.12 × 10⁻⁴ over the rounding of t); pre-stimulus model t(15) = 4.31, printed p 6.18 × 10⁻⁴ (derived 6.19 × 10⁻⁴, range 6.13 × 10⁻⁴ to 6.25 × 10⁻⁴).

Sealed as findings (all values derived):

1. Fig 6N hit rate, t(11) = -0.45. The printed p is 0.65. The derived two-tailed p is 0.661, with a range of 0.658 to 0.665 over the rounding of t. The printed p would need 17 or more degrees of freedom. The stated design (6 control and 7 ChR2 animals, pooled df 11) fixes df at 11, and a Welch correction would lower the df and raise p further. Tier 3, minor rounding-scale difference. Significance is unchanged.

2. Fig 6O reaction time, t(11) = -2.53. The printed p is 0.027. The derived two-tailed p is 0.0280, with a range of 0.0277 to 0.0282 over the rounding of t. Degrees of freedom 12 would reproduce the printed value, but the stated design gives 11 (6 + 7 - 2). Tier 3. Significance is unchanged.

Unsealed discrepancy, not bindable: Fig 4B pre-proficient sniffing, t(18) = 4.21, printed p 5.84 × 10⁻⁴. The derived two-tailed p is 5.26 × 10⁻⁴, with a range of 5.21 × 10⁻⁴ to 5.32 × 10⁻⁴. The printed value falls outside that range by about 11 percent relative. Neither the one-tailed p (2.6 × 10⁻⁴) nor the two-tailed p reproduces the printed value. Degrees of freedom 17 (one fewer animal than the 19 printed for this group) would reproduce it. The paper states no exclusion for this comparison. This is a real discrepancy in the text, reported here because the kernel cannot bind the E-notation p value. Its significance decision is unchanged.

Not sealed, with the reason for each: the two Fig 6 comparisons between GFP (n = 6) and Arch (n = 8) animals (hit rate t(11) = 2.28, correct rejection t(11) = 1.91, reaction time t(11) = -3.24). A pooled two-sample test on these group sizes has df 12. The printed df 11 reproduces the hit-rate and reaction-time p values, and df 12 reproduces the correct-rejection p value, so the test form (pooled, Welch, or the Wilcoxon named in the Methods) cannot be fixed from the text. The correct-rejection value would be a discrepancy under df 11 (derived p 0.0825, printed 0.081), but a Welch test, whose fractional df (for example 11.4) would print as 11, gives p values that round to 0.081, and the paper does not say whether the test was pooled or Welch. The mismatch is therefore an unstated test form, not a deterministic failure. The supplementary statistic t(12) = 3.15, p = 0.0083 is consistent with its printed df, but its legend gives both one-sample and two-sample tests and no group sizes, so it is not sealed. The S2N legend statistic t(18) = 2.33, p = 0.031 also fits its printed df (derived 0.0316, range 0.0313 to 0.0320) and is not sealed. The Tukey q statistics printed throughout the paper (for example q(18) = 4.43 and q(33) = 8.66) have no kernel mode and were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

The two sealed findings and the unsealed Fig 4B discrepancy each change a printed p by less than 0.011 in absolute terms, and none moves a result across the 0.05 threshold. Using the printed t statistics, the recomputed p values for the three rows would be 0.661, 0.0280 and 5.26 × 10⁻⁴. The counterfactual summary therefore concerns reporting precision, not the direction of any effect.

The degrees-of-freedom sensitivity was tested for each of the three discrepancies. Pooled df 11 is fixed by the stated group sizes for Fig 6N and Fig 6O, and a Welch correction only lowers df, which raises p. Degrees of freedom 12 would reproduce Fig 6O but contradicts the stated sizes. Degrees of freedom 17 reproduces Fig 4B and is one fewer than the group size printed. The printed values are therefore not reproduced under any df consistent with the paper's stated sample sizes, while the one-tailed alternative does not reproduce any of the three.

For the six sealed passing rows and the two hand-checked E-notation rows, the printed p values hold under the printed degrees of freedom. The check does not extend to the unsealed Fig 6F and 6G values, whose result depends on a test form the paper does not state.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the three discrepancies is a rounding or transcription error in the printed p value. For the two sealed rows, cutting off the extra digits instead of rounding would give the printed values (0.658 to 0.65 at the edge of the rounding range of t, and 0.0277 to 0.027). The paper does not say that p values were truncated, so both stay sealed at tier 3. That explanation cannot account for the Fig 4B difference (5.84 versus 5.26 in units of 10⁻⁴, about 11 percent relative), so it is recorded as a printed-value discrepancy rather than as rounding. The second alternative is a different test (Welch, Wilcoxon, or a one-tailed test). Each alternative was recomputed as stated above; none reproduces the printed p for the three findings while also matching the printed df and stated group sizes. The third alternative is an unstated exclusion of one animal in the Fig 4B comparison. The paper does not describe any exclusion for this comparison, so this explanation is not supported by the text, but it cannot be ruled out from the text alone.

The Methods sentence naming the Wilcoxon rank-sum test for two-group comparisons conflicts with the figure legends, which name two-sample t tests for the Fig 6 comparisons. The printed statistics are t values with degrees of freedom, so the legend reading is used for the recomputation. The conflict itself is recorded here and was not resolved.

No claim in the abstract depends on the three findings. The abstract was not tested beyond its qualitative statements.

## Limitations & Scope of Verdict

This verdict covers the printed t statistics, degrees of freedom and p values in the main text and figure legends, as recomputed from the printed values. It does not cover the raw behavioral, imaging or electrophysiological data, which were not retrieved; the figure legends refer to S1 Data, which was not retrieved. Supplementary figures and the supplementary statistics table were not retrieved, so statistics that appear only there were not tested. Figures were not read for values. The Tukey post hoc q statistics have no kernel mode in this audit and were not recomputed. Model-based statistics in Fig 7 were checked only for internal consistency of the printed t and p, not for the model itself. The verdict is FINDING_CONFIRMED on two sealed printed p values at tier 3 severity. A third printed p value (Fig 4B) is a discrepancy that is not sealed because the kernel cannot bind its E-notation form. None of the three affects the significance decision or the abstract. It does not assess whether the biological conclusions follow from the experiments.
