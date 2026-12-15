# Audit Report: Generalization of procedural motor sequence learning after a single practice trial

- Work ID: `educ-pmc10558563`
- Track: `education-policy`
- DOI: `10.1038/s41539-023-00194-7`
- PMCID: `PMC10558563`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC10558563, recorded as source `pmc_pmc10558563` with SHA-256 `a6a2e5be6b5bc5c5341fdb616e94ae0c56452ff6e740de1044a8f63792654526` in `source_snapshot.json`. The paper reports four online experiments run on Amazon Mechanical Turk with a five-item keyboard sequence task. Experiment 1 has n = 551, Experiment 2 has n = 795, Experiment 3 has n = 537 and Experiment 4 has n = 212. The paper states a total of N = 2095 after excluding subjects who did not follow the task instructions. The central claim is that one practice trial of one keyboard sequence (skill A) produces measurable generalization to a second sequence (skill B) when the two sequences share a parsing cue, meaning the same first and last keypress.

The main text prints no data tables. Supplementary Tables 1 to 4 (demographics) and the supplementary figures are not part of the cached canonical source, so no check in this bundle depends on them. The record includes five figures. No figure image was opened, and no value in this report was read off a figure.

## Audited Claims & Verbatim Quotes

The audit covers the printed test statistics and the printed sample sizes. Each quote below was extracted with `desk.py quote` and matches the JATS text.

Experiment 3 onset comparison, Kruskal-Wallis: "Performance at the onset of skill B was significantly different between groups (Kruskal-Wallis test: X 2 (3, 533) = 25.305, p < 0.001; Fig. 3c )".

Experiment 4 onset comparison, Kruskal-Wallis: "showed a between-group difference in performance at the onset of skill B (Kruskal-Wallis test: X 2 (5, 759) = 36.813, p < 0.001; Fig. 4b )".

PARSING RULE versus RANDOM onset comparison, independent-samples t-test: "Independent-samples t -test: t (250) = 3.577, p < 0.001; Fig. 4c".

Sample sizes: "the total sample size for all experiments in this study was N = 2095. Experiment 1 included 551 participants". The Methods also state Experiment 2 n = 795, Experiment 3 n = 537 and Experiment 4 n = 212.

The statistics, degrees of freedom and sample sizes above are printed in the paper. The p-values recomputed below are derived. The reported percentages in the text (19%, 20%, 46%, 81%, 76%, 66%) are printed but were not recomputed, because their denominators are group means that appear only in figures and supplements.

## Deterministic Forensic Verification

Four checks were run through the kernel. Each has the verdict REPRODUCED_CLEAN, and all four are substantive.

1. Kruskal-Wallis, Experiment 3 (`nhst`, chi-square, df = 3, statistic 25.305, reported p < 0.001). The upper-tail chi-square probability recomputed from the statistic is 1.33 x 10^-5. This is consistent with p < 0.001. The df of 3 matches the four groups in that comparison (PARSING RULE, TRANSITION, O + T, SAME A).
2. Kruskal-Wallis, Experiment 4 combined (`nhst`, chi-square, df = 5, statistic 36.813, reported p < 0.001). The recomputed probability is 6.53 x 10^-7. This is consistent with p < 0.001. The df of 5 matches six groups (the four above plus RANDOM and SAME B).
3. Independent-samples t-test, PARSING RULE versus RANDOM (`nhst`, t, df = 250, statistic 3.577, reported p < 0.001). The recomputed two-tailed p is 4.17 x 10^-4 and the one-tailed p is 2.09 x 10^-4. Both are consistent with p < 0.001. The text does not state tailedness, and neither reading changes the significance decision.
4. Sample-size conservation (`supplement_conservation`, denominator_conservation). The printed experiment sizes 551 + 795 + 537 + 212 sum to 2095, which equals the printed total N = 2095. No additional missing or excluded count is declared beyond the exclusions the paper applies before the stated total. The sum reconciles exactly.

All values in this section are either printed (the statistics, df values and sample sizes) or derived (the recomputed p-values and the sums).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces how the printed sample sizes feed the three omnibus and pairwise statistics and the total N. The total-N check is exact. The four experiment sizes sum to 2095 with zero residual, so any change to a single printed experiment size would break the reconciliation against the stated total. Rounding bounds on the printed statistics were computed. Rounding 3.577 anywhere within plus or minus 0.0005 moves the two-tailed p only between 4.165 x 10^-4 and 4.180 x 10^-4. Rounding 25.305 and 36.813 within plus or minus 0.0005 moves the chi-square p values only in the fourth significant digit (1.3328 to 1.3335 x 10^-5 for df 3, and 6.5278 to 6.5308 x 10^-7 for df 5). Every bound stays below 0.001, so no rounding of the printed statistics changes the significance decision.

The following discrepancies were seen but not counted as findings:

- The Experiment 4 Kruskal-Wallis test reports N = 759. The printed group sizes for the same six groups (Experiment 3 n = 537 plus Experiment 4 n = 212) sum to 749. The difference is 10. The pattern looks like a digit-level typo (749 versus 759), but the main text does not settle it, so it is reported here and not counted.
- The Experiment 3 Kruskal-Wallis test reports N = 533 for four groups whose printed sizes sum to 537. The difference is 4. The main text describes no exclusion for this comparison, so the cause is unknown.
- The Experiment 1 sex counts (216 women, 330 men, 4 other) sum to 550, while n = 551 is printed. The difference of one is consistent with an unreported response. The other three experiments reconcile exactly.
- The t-test degrees of freedom of 250 imply group sizes summing to 252 for PARSING RULE and RANDOM. Those group sizes are not printed in the main text, so this value could not be reconciled.
- The SAME A versus O + T comparison is printed at p = 0.050, which sits on the alpha boundary. No test statistic is printed for it, so it was not recomputed.
- The percentages in the text (about 19%, about 20%, 46% and 81%, 76% and 66%) depend on group means shown only in figures or supplements. They were not recomputed.

## Falsification Checks & Alternative Explanations

The Methods state that independent t-tests or ANOVA were used for normally distributed between-group data and Mann-Whitney or Kruskal-Wallis tests for non-normal data. The Kruskal-Wallis tests and the t-test reproduce under that stated rule, so the printed test family is consistent with the printed statistics. The printed statistics also reproduce under two-tailed and one-tailed readings of the t-test, so the significance decisions do not depend on tailedness.

An alternative explanation for the Experiment 3 and Experiment 4 sample-size differences is an exclusion that the main text does not describe. Participants were excluded for non-adherence before the stated total, but the text does not say whether further exclusions were made for individual comparisons. That explanation cannot be confirmed or excluded from the main text, so the differences remain open. Likewise, the Experiment 4 difference of 10 could reflect a transcription error in the printed value rather than a data issue. The four checks above do not depend on either resolution, because each reproduces with the printed values.

No retraction flag, registry entry or external citation check was triggered for this paper in precheck.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four printed statistics: three test statistics and one sample-size total. It does not assess the effect sizes, the pairwise p-values reported without statistics, the exponential learning-curve fits, the tapping-speed measures, or the group-level means. The supplementary tables and figures, which hold the demographic breakdowns and group sizes, were not in the canonical source, and the paper states that the behavioral data are available on request, so the raw data were not examined.

The five figures were not opened for values, so no figure-derived number appears in this report. The percentages in the text were not recomputed, for the reason given above. The verdict is about arithmetic consistency of the printed numbers only. It makes no claim about the design, the sample recruitment on Amazon Mechanical Turk, or the interpretation of the generalization effect. The discrepancies listed above are described as they appear in the text and are not treated as findings.
