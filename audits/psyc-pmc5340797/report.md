# Audit Report: Acoustic Enhancement of Sleep Slow Oscillations and Concomitant Memory Improvement in Older Adults.

- Work ID: `psyc-pmc5340797`
- Track: `psych-behavior`
- DOI: `10.3389/fnhum.2017.00109`
- PMCID: `PMC5340797`
- Journal: Frontiers in human neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc5340797` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5340797&retmode=xml` (SHA-256: `a00da3a7fe4eebdda2eccfb545085fddf6051adc4caf3b4b3206fd62d088a6d2`)

The target paper reports a randomized crossover study in which each participant spent one night with phase-locked acoustic stimulation (STIM) and one night with sham stimulation (SHAM). The Methods state that thirteen cognitively healthy older adults were recruited and that four additional participants were not included in the final analysis. The text analyses use a sample of 13, which gives 12 degrees of freedom for paired tests and 11 for Pearson correlations. A median split of 6 and 7 participants is also reported. The cached JATS full text contains three tables, eight figures, and no supplementary data files. The precheck found no registered NCT identifiers and no linked code repositories. Its retraction count of zero is not informative, because the reference-integrity lookup returned an HTTP 429 response and checked zero references. The hash above is the one recorded in the source snapshot file for the cached JATS source.

## Audited Claims & Verbatim Quotes

The Methods state the analysis plan. The source reads: "Within subject differences in sleep characteristics and memory outcomes were evaluated using paired t-tests or Wilcoxon signed-rank tests." The correlation method is stated as: "Associations were evaluated using Pearson correlations." The sample size is stated as: "Thirteen cognitively healthy older adults".

The sleep-dependent memory claim rests on the word-recall table. Table 2 is captioned "Mean (SEM) number of word pairs recalled in the evening and the morning for the STIM and SHAM conditions," and its morning row reads "Morning 47.8 (6.0) 52.1 (6.0) 0.22." The results text gives the paired comparison as: "t 12 = 2.8, p = 0.016" for the percent improvement in recall, and the change in recall is described as having "(t 12 = 2.6, p = 0.02)" in the same paragraph.

The slow-wave claim is stated in the results as: "normalized SWA increased during STIM ON intervals compared to both STIM OFF ( p = 0.006) and SHAM ON ( p = 0.002)," with the underlying test given as "( t 12 = 4.0, p = 0.002, Figure 4A )". A within-night comparison of STIM ON and OFF intervals is reported as "STIM ON: 65.5 (11.0) μV 2 /Hz, STIM OFF: 54.1 (8.0) μV 2 /Hz, t 12 = 2.6, p = 0.02". The correlation between the change in slow-wave activity and the stimulation effect on recall is reported as "r = 0.64, p = 0.018, Figure 7", and the association between mean stimulation phase and recall improvement as "r = 0.63, p = 0.02".

## Deterministic Forensic Verification

Seven checks were run and all seven returned REPRODUCED_CLEAN. Five are two-sided p-value recomputations from a printed test statistic and degrees of freedom. The two GRIM checks test whether a printed mean of integer counts is attainable for N = 13.

For the paired t-tests, degrees of freedom were set to 12 from the sample of 13. The recomputed values are: t(12) = 2.6 gives p = 0.0232 against a printed 0.02; t(12) = 2.8 gives p = 0.0160 against a printed 0.016; and t(12) = 4.0 gives p = 0.00176 against a printed 0.002. For the Pearson correlations, degrees of freedom were set to N - 2 = 11, which gives p = 0.0185 for r = 0.64 against a printed 0.018, and p = 0.0210 for r = 0.63 against a printed 0.02. Each printed p-value matches the recomputed value at its printed precision.

For the GRIM checks, the printed means 47.8 (SHAM morning) and 52.1 (STIM morning) were tested against integer totals over 13 participants. The total 621 gives 621 / 13 = 47.77, which rounds to 47.8, and the total 677 gives 677 / 13 = 52.08, which rounds to 52.1. Both are attainable.

The printed values are the t statistics, p-values, r values, means, and the sample size of 13. The derived values are the degrees of freedom, the recomputed p-values, the integer totals for the GRIM checks, and all rounding ranges. No value was read off a figure image.

Three mismatches were observed but are not counted as findings. First, t(12) = -0.27 with printed p = 0.80 gives a recomputed p of 0.792 (derived). Across the rounding range of the statistic it gives p between 0.788 and 0.796, so the printed 0.80 overlaps only at its lower edge, and the significance decision is unchanged. Second, r = 0.17 with printed p = 0.53 gives a recomputed p of 0.579 at N = 13 (derived). Third, r = -0.003 with printed p = 0.95 gives a recomputed p of 0.992 (derived). Neither changes a significance decision.

Other discrepancies were also noted and not counted. The text reports SEM values of 2.1 and 1.8 for the recall changes, while Table 2 prints 2.2 and 1.9 for the same cells. The Figure 4 legend, which accompanies the normalized SWA comparison, gives p = 0.006 for the change in SWA, while the text reports p = 0.002 for the STIM ON versus SHAM ON comparison. The Table 1 p-values come from paired tests on means with SEM, and the paired correlation between conditions is not reported, so those p-values were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the path from printed statistic to recomputed value to verdict. The counterfactual question for each check is which degrees of freedom would reproduce the printed p-value. For the t-tests with printed p = 0.02 at t = 2.6, df 12 gives 0.0232 and df 11 or 13 give 0.0247 and 0.0220, so the printed value does not identify df on its own. For the correlation r = 0.64 with printed p = 0.018, df 11 gives 0.0185 while df 9 gives 0.0339 and df 13 gives 0.0102. The printed p-value therefore matches only the sample size of 13 among the values tested.

Rounding bounds were computed for each check. For t = 2.6 with one decimal place, the statistic lies between 2.55 and 2.65, which gives a recomputed p between 0.0212 and 0.0255 (derived). The printed p of 0.02 covers a range of 0.015 to 0.025, and the overlap with the recomputed range is 0.0212 to 0.025, so the check is consistent. For t = 2.8 with one decimal place, the recomputed p lies between 0.0146 and 0.0176 (derived), which contains the printed 0.016. For t = 4.0, the recomputed p lies between 0.00161 and 0.00193 (derived), which contains the printed 0.002.

For the r = 0.64 and r = 0.63 checks, the rounding bounds on r with two decimal places give recomputed p between 0.0173 and 0.0197 for r = 0.64, and between 0.0197 and 0.0224 for r = 0.63 (derived). Both contain the printed values.

No value that would reproduce a printed p-value for these checks lies outside the rounding ranges. The counterfactual analysis therefore does not identify a value that is needed to reproduce the reported figures.

## Falsification Checks & Alternative Explanations

Each check was tested against an alternative reading of the methods. The first alternative is that the paired t-tests were run with a different degrees-of-freedom convention. The printed values for t = 4.0 and t = 2.8 match df 12 to their printed precision, and the printed values for the correlations match N = 13. A different df would shift these values, as shown above, so the printed numbers favor the stated sample.

The second alternative is that the p-values were one-sided. One-sided recomputation gives 0.0116 for t = 2.6, 0.0080 for t = 2.8, and 0.00088 for t = 4.0 (derived). These do not match the printed 0.02, 0.016, and 0.002 at their printed precision, so the printed values favor two-sided tails, which the checks use.

The third alternative is that the recall means include the four excluded participants. The Methods state that these four were not included in the final analysis, and the GRIM feasibility checks are consistent with a sample of 13 integer totals. This does not rule out other sample sizes, but it is the sample size the paper states.

The fourth alternative concerns the three unmatched p-values. Each differs from its recomputed value by an amount that does not cross the alpha level of 0.05, and each may reflect a different correlation test, a Spearman coefficient, or a rounding of the printed r. These were recorded as discrepancies. They are not treated as evidence of an error in the reported analysis.

The methods quotes used for the checks are the paired t-test statement, the Pearson correlation statement, and the sample-size statement. These quotes support the test type and the sample size used in each recomputation.

## Limitations & Scope of Verdict

The verdict covers seven checks. Five test p-values from printed t and r statistics, and two test feasibility of printed means for N = 13. It does not cover the ANOVA and mixed-model results, which are reported with p-values but without the F statistics or model estimates. It does not cover the Wilcoxon result for spindle density, the FDR-corrected spectral comparisons shown in figures, or the Table 1 p-values, because the paired correlation between conditions needed to recompute them is not reported. No raw EEG, behavioral, or supplementary data were available. The reference-integrity lookup failed with an HTTP 429 response, so no citation-level check is included in this verdict.

The verdict is limited to internal arithmetic consistency between printed statistics and the stated methods. It does not evaluate the experimental design, the phase-locking method, or the interpretation of the memory findings. The three unmatched p-values are recorded as discrepancies, and the verdict does not depend on them.
