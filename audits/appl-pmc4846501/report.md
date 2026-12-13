# Audit Report: Agouti-related peptide neural circuits mediate adaptive behaviors in the starved state

- Work ID: `appl-pmc4846501`
- Track: `applied-econ` (scaffold value; see Limitations)
- DOI: `10.1038/nn.4274`
- PMCID: `PMC4846501`
- Journal: Nature Neuroscience (2016)

## Target Work & Canonical Source Anchors

The target is a 2016 Nature Neuroscience article on hypothalamic AgRP neurons and a disynaptic route to the medial amygdala and the bed nucleus of the stria terminalis. The canonical source is the PMC JATS XML record `pmc_pmc4846501`, fetched from the NCBI efetch endpoint and hashed in `source_snapshot.json`. The article body contains no data tables; all printed inferential statistics appear in the figure legends and the Statistics paragraph of the methods. The legends give group sizes (n), group means with standard deviations (M, SD), test names, test statistics, degrees of freedom and p-values. Those printed values are the only inputs to the recomputation in this bundle. No figure image was examined, and no value was read off a figure.

The Statistics paragraph states that analysis used GraphPad Prism and that P < 0.05 was the threshold for significance. The scaffold metadata records a subfield of Economics and a track of applied-econ. Neither matches the paper, which is a neuroscience circuit-mapping study, and the mismatch is recorded here rather than corrected.

## Audited Claims & Verbatim Quotes

The audit covers the inferential statistics printed in the legends of Figures 1, 2 and 3 and in the Supplementary Figure legends. Six were selected for deterministic recomputation, chosen to span one-way ANOVA and paired and unpaired Student's t-tests with different group sizes. Each selected passage was extracted with the quote tool, and the locator text is reproduced exactly from the JATS source.

The Figure 1d legend reads: "1-Way ANOVA: F (5, 49) = 10.35, *** P < 0.0001." The Figure 2h legend reads: "1-Way ANOVA: F (2, 33) = 58.68, *** P < 0.0001." The Figure 3f legend reads: "Unpaired two-tailed Student's t -test: YFP + CNO ( M = 57.88, SD = 16.42) versus hM3Dq +CNO ( M = 140.0, SD = 54.23): t (16) = 4.11, *** P = 0.0008." The Figure 3g legend reads: "t (14) = 8.15, *** P < 0.0001." The Figure 1f legend reads: "t (11) = 2.87, * P = 0.015" for the paired ad lib versus fasted comparison, and the same legend reads "t (9) = 5.16, *** P = 0.0006" for the paired hM3Dq comparison, as located by the quote tool.

The Statistics paragraph reads: "Statistical analysis was performed with GraphPad's Prism software." That sentence is the methods quote recorded for every check.

## Deterministic Forensic Verification

Each test was recomputed with the nhst check of the forensic kernel. The recomputed p-value uses the printed statistic and the printed degrees of freedom, with two-tailed t and upper-tail F. The table below lists the printed values, the recomputed values and the group-size arithmetic. All recomputed values are derived; the statistics, degrees of freedom, group sizes and reported p-values are printed.

| Check | Test | Printed p | Recomputed p (derived) | Stated n | Expected df (derived) | Verdict |
|---|---|---|---|---|---|---|
| chk-1 | F(5, 49) = 10.35 | < 0.0001 | 8.18e-7 | 55 | 55 - 6 = 49 | clean |
| chk-2 | F(2, 33) = 58.68 | < 0.0001 | 1.36e-11 | 36 | 36 - 3 = 33 | clean |
| chk-3 | t(11) = 2.87, paired | 0.015 | 0.01524 | 12 | 12 - 1 = 11 | clean |
| chk-4 | t(16) = 4.11, unpaired | 0.0008 | 0.000819 | 18 | 18 - 2 = 16 | clean |
| chk-5 | t(14) = 8.15, unpaired | < 0.0001 | 1.10e-6 | 16 | 16 - 2 = 14 | clean |
| chk-6 | t(9) = 5.16, paired | 0.0006 | 0.000595 | 10 | 10 - 1 = 9 | clean |

For chk-1 through chk-6 the recomputed p-value lies inside the interval implied by the printed rounding of the p-value and the printed statistic. Among the three checks whose printed p-value is an equality, the largest absolute difference between the recomputed and printed p-value is 0.00024 (chk-3), which is below the half-unit of the third decimal place used for the printed 0.015. The other three printed p-values are inequalities, and their recomputed values satisfy those inequalities.

A second deterministic step tested whether the unpaired t-statistics follow from the printed means, standard deviations and group sizes. Using the pooled-variance Student formula, the derived t-values are 4.112 for Figure 3f, 4.207 for Figure 3i, 1.103 for Figure 3k, 0.032 for Supplementary Figure 2a and 0.747 for Supplementary Figure 6. The printed values are 4.11, 4.21, 1.10, 0.03 and 0.75. For Figure 3g the derived value is 8.213 against a printed 8.15. Propagating a plus or minus 0.005 rounding interval on each printed mean and standard deviation gives an envelope of 7.892 to 8.552 for Figure 3g, which contains the printed value. All six summary-based values fall within their rounding envelopes. These are derived values and are not counted as checks.

Group-size arithmetic was also tested. Figure 1d lists 15, 7, 7, 13, 6 and 7 animals, summing to 55, and the printed denominator of F is 49, which equals 55 minus 6 groups. Figure 1e lists 8, 7, 12 and 8, summing to 35, against a denominator of 31, which equals 35 minus 4. Figure 2h lists 18, 8 and 10, summing to 36, against a denominator of 33. Supplementary Figure 2b lists 23, 12 and 12, summing to 47, against a denominator of 44. Each of these agrees with the number of groups. Supplementary Figure 3a is the exception: its legend lists 10 and 7 animals, summing to 17, while its printed denominator of 24 implies 27 animals in three groups. The legend text is ambiguous about whether the saline and no-food groups share the n of 10, so this is recorded as an unresolved caption ambiguity and not as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the six checks sit on the three statistical paths of the legends: one-way ANOVA with denominators fixed by group count, paired t-tests with denominators fixed by pair count, and unpaired t-tests with denominators fixed by the sum of two group sizes. Each path was tested for internal agreement between printed size and printed degrees of freedom.

For sensitivity, the printed F of 10.35 with df (5, 49) gives a recomputed p-value of about 8.2e-7 (derived). The printed P < 0.0001 would stop holding only if the statistic fell to about 6.53 (derived), which is far below the printed value. For the paired t of 2.87 with 11 degrees of freedom, the recomputed p-value of 0.01524 (derived) lies between 0.01511 and 0.01538 (derived, from plus or minus 0.005 on the printed statistic), and the printed 0.015 lies inside that interval. The statistic would have to reach about 2.201 (derived) before the two-tailed p-value crossed 0.05, so the significance decision at alpha 0.05 is not sensitive to rounding of the printed statistic.

## Falsification Checks & Alternative Explanations

The required falsification field for a REPRODUCED_CLEAN verdict is the methods quote, which is recorded for every check. Two alternatives were considered for the discrepancies that were observed but not counted. First, the Supplementary Figure 6 test (t(6) = 0.75, P = 0.479) gives an exact recomputed p-value of 0.4816 (derived), which is outside the printed 0.479 when the statistic is used exactly as printed. The printed statistic is rounded to two decimals, and the rounding envelope of its p-value is 0.4788 to 0.4844 (derived), which contains 0.479. The summary-based t of 0.747 (derived) also lies in its rounding envelope. This is therefore not a counted discrepancy. Second, the Figure 2g comparison of t(5) = 2.02 with a printed P of 0.0999 gives a recomputed value of 0.09937 (derived), against a rounding envelope of 0.0987 to 0.1000 (derived). It is within bounds, and no decision changes at alpha 0.05.

Benign explanations for a df mismatch, such as an unreported exclusion or a different pairing, were tested against the group sizes printed in each legend and were not needed to explain any of the six checks. The Supplementary Figure 3a caption ambiguity is recorded in the verification section and is not a check.

## Limitations & Scope of Verdict

The verdict covers six printed tests, not every statistic in the paper. Several legend statistics in the supplement were not recomputed, and the paper cites a separate methods checklist that was not reviewed. Supplementary material and raw data were not available to this bundle, so no check relies on them. The verdict makes no claim about the biological interpretation, the choice of statistical model or the multiple-comparison procedure, which the legends describe as Bonferroni corrections without listing adjusted values. The scaffold track and subfield metadata do not match the paper, and that record is left as found for the orchestrator to correct.
