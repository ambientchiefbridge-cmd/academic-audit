# Audit Report: PSD-95 deficiency disrupts PFC-associated function and behavior during neurodevelopment.

- Work ID: `psyc-pmc6602948`
- Track: `psychology`
- DOI: `10.1186/s12891-015-0715-y`
- PMCID: `PMC6602948`

## Target Work & Canonical Source Anchors

- `pmc_pmc6602948` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6602948&retmode=xml` (SHA-256: `cf3c102e4dcba37b001569795e59068603e2328b3ca5ef4442e3719e382a5a60`)

The article reports western blot protein levels, whole-cell patch clamp recordings, and behavior in a PSD-95 knockout mouse model, comparing knockout mice with control mice at postnatal days 21 to 39. The article has no numbered data table. Its statistics appear in the Results text and in six figure legends, with group sizes printed in the legends. The supplemental files were not retrieved into the cache.

## Audited Claims & Verbatim Quotes

The statistics audited are the printed F and t values that carry degrees of freedom and a p value. Eleven such statistics appear in the article. Nine were sealed as checks. Two are described below as unsealed because of how their p value is printed.

Two sealed statistics show the most important results. The sociability section states "sniffing, ANOVA, F = 3.413, p = 0.012" for the second session with a novel mouse and a familiar or intruder mouse, and the Figure 5G legend states "F(1, 38) = 3.413, p = 0.012". The temporal summation section states "F(1, 24) = 0.34, p = 0.86" in the Figure 4E legend, with the Results describing no change in temporal summation.

The Figure 6 legend for the days-to-criterion analysis states "F(1,54) = 25.85, p = 5 × 10 -6" and the Results state "F = 25.85, p < 0.0001". The working-memory analysis states "repeated measures ANOVA, F = 9.04, p = 0.015" in the Results and "F(1,9) = 9.04, p < 0.05" in the legend.

## Deterministic Forensic Verification

Ten checks were sealed: nine nhst checks and one comparison of a p value printed in two places. Each nhst check recomputes a two-sided p value from the printed statistic and its printed degrees of freedom, and compares it with the printed p value. Seven nhst checks pass and two do not. The p-value comparison also fails.

Passing checks (p recomputed exactly and consistent with the printed value at the printed decimals):
- One-sample t(6) = 0.896, p = 0.405 (Figure 6B, KO n = 7): recomputed p = 0.4048.
- F(1, 9) = 9.04, p = 0.015 (Figure 6E working memory): recomputed p = 0.0148.
- F(1, 26) = 8.23, p = 0.008 (Figure 4C): recomputed p = 0.0081. See the degrees-of-freedom note below.
- F(2, 57) = 6.694, p = 0.002 (Figure 5B first-session chamber): recomputed p = 0.0024.
- F(2, 57) = 6.556, p = 0.003 (Figure 5F second-session chamber): recomputed p = 0.0027.
- F(1, 38) = 6.192, p = 0.017 (Figure 5C-D first-session sniffing): recomputed p = 0.0173.
- F(1, 54) = 25.85, p < 0.0001 (Figure 6D): recomputed p = 4.75 × 10 -6.

Failing checks:
- F(1, 24) = 0.34 printed with p = 0.86 (Figure 4E). The recomputed p is 0.565. The printed p is 0.29 above the recomputed value. The printed decision (not significant) is unchanged. The value 0.86 would be reproduced if the statistic were 0.034 (p = 0.855), which suggests a possible transposed or dropped digit. The printed statistic was sealed as printed.
- F(1, 38) = 3.413 printed with p = 0.012 (Figure 5G). The recomputed p is 0.0725. Significance at 0.05 is reversed. The printed p would require F between 6.876 and 7.053 (p between 0.0115 and 0.0125), so the statistic and the p value cannot both be as printed. The sniffing analysis from the first session, F(1, 38) = 6.192, reproduces, as do both chamber ANOVAs.
- NMDAR-eEPSC peak amplitude in juvenile mice (P21-25). The Results text prints p = 0.16 and the Figure 2 legend prints p = 0.31 for the same comparison. The gap of 0.15 is far beyond the 0.01 allowed for two values printed to two decimals. The other three juvenile p values agree between text and legend. Both values are above 0.05, so the conclusion of no difference is unchanged (chk-claim-nmdar-p21, tier 2).

Rows run: 11 printed statistics with degrees of freedom. Rows sealed: 9 (7 passing, 2 failing), plus the text-against-legend comparison. Unsealed rows are listed below.

Unsealed rows, with the reason for each:
- t(7) = 8.140, p = 8 × 10 -5 (Figure 6B control group). The p is printed with a multiplication sign and exponent, which the binding format cannot bind. The recomputed p is 8.16 × 10 -5, which is consistent at one significant figure.
- F(1, 46) = 23.457, p = 1 × 10 -5 (Figure 2L). The p is printed with a multiplication sign and exponent, so it cannot be bound. The recomputed p is 1.48 × 10 -5, which is consistent at one significant figure.
- Figure 2 comparisons printed as mean ± s.e.m. with p values and no test statistic (Figures 2C, 2D, 2H, 2I, 2K). A t value can be derived from the printed means and s.e.m. under the stated Student t-test. For P35 the legend group sizes are 16 and 14 (df 28). The legend gives n = 10 for P21-25 without a group split, so df 18 assumes 10 per group. The derived values differ from the printed p in some cases: for the NMDAR eEPSC amplitude at P35 the derived p is 0.041 (printed 0.03), for the NMDAR decay at P35 it is 0.050 (printed 0.04), for the AMPAR eEPSC amplitude at P35 it is 0.028 (printed 0.03), for the AMPAR eEPSC amplitude at P21-25 it is 0.86 (printed 0.77, df 18), and for the NMDAR eEPSC amplitude at P21-25 it is 0.19 (printed 0.16, df 18). The kernel cannot bind a statistic that the article does not print. The result also depends on the test variant (paired or unpaired, Student or Welch) and on the exact group sizes, which the legends do not fully state. These rows are reported, not sealed.
- Paired t-tests and post hoc comparisons (Results, Figure 4D, Figure 5 and Figure 6 legends, T-maze delay tasks, and the Figure 6D day-by-day comparisons). These print p values without a test statistic.
- ANOVA statistics printed without degrees of freedom: F = 2.47 (spike number), F = 0.90 (locomotor activity). The supplemental figures that would give the degrees of freedom were not retrieved.
- The rheobase comparison (p = 0.008, Supplemental Table 1) and the sociability preference comparisons printed as percentages with s.e.m. (Results, p = 0.048 and p = 0.036). The supplemental table was not retrieved, and the group sizes for the sociability comparisons are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values, derived values and values read from figures are kept separate. The F and t statistics, degrees of freedom and p values are printed in the text and legends. The recomputed p values, the derived t values from means and s.e.m., and the rounding bounds are derived. No value was read off a figure image.

For the F(1, 38) = 3.413 failure, the printed p value of 0.012 is consistent with a statistic between 6.876 and 7.053 at these degrees of freedom. The printed statistic of 3.413 gives p = 0.0725, which rounds to 0.073 at three decimals. The two single-digit changes tested here do not close the gap: 6.413 gives p = 0.0156 and 3.143 gives p = 0.0843 (values from the same df).

For the F(1, 24) = 0.34 failure, the printed p of 0.86 is consistent with a statistic of 0.034 (p = 0.855). The printed statistic of 0.34 gives p = 0.565.

For the degrees of freedom of the F(1, 26) statistic, two groups of 12 and 14 give 26 observations and an error degrees of freedom of 24 for a between-group test. The printed df of 26 and the printed df of 24 in Figure 4E for the same groups differ. Both values reproduce the printed p of 0.008 (0.0081 and 0.0085), so the p value does not discriminate between them.

## Falsification Checks & Alternative Explanations

For the F(1, 38) = 3.413 failure, the Methods state that ANOVA was followed by a paired t-test for these comparisons. The omnibus ANOVA is reported without a multiple-comparison correction, so no adjusted p value is printed. The chamber ANOVA from the same session, F(2, 57) = 6.556 with p = 0.003, reproduces, so the sociability claim does not rest on this sniffing value alone. The headline impact is recorded as unclear for this reason.

For the F(1, 24) = 0.34 failure, the Methods state that repeated-measures ANOVA was used. The article does not describe whether a repeated-measures error term or a between-subject error term was used. The mismatch is recorded as a p-value discrepancy. It does not change the non-significant conclusion.

For the F(1, 26) statistic, the repeated-measures structure is not described, so the error degrees of freedom cannot be assigned from the printed group sizes with certainty. The p value reproduces with both candidate values. This check is reported as passing with the printed degrees of freedom, and the degrees-of-freedom question is recorded here.

The working-memory ANOVA, F(1, 9) = 9.04, is stated as repeated measures with a Tukey-Kramer post hoc test in the Methods. The omnibus p value reproduces, so no adjustment was applied to it. The day-by-day paired comparisons in that analysis are not reproduced because they print p values without statistics.

One printed text value was not tested by a kernel check. The text prints "GluA2, Con, 0.72 ± 0.04, KO, 62 ± 0.08," and the value 62 appears without a decimal point. No percentage, total or test statistic is printed that would recompute it, so it is reported here and not sealed.

For the juvenile NMDAR comparison, the value 0.31 is also the printed p for AMPAR decay in the same group, so one of the two may have been copied. A t value derived from the printed means and s.e.m. gives p of about 0.19 with 10 cells per group, which matches neither value exactly. The paper does not say which printed value is correct.

## Limitations & Scope of Verdict

This audit covers the cached full-text JATS XML of the article. The supplemental files, including Supplementary Figs 1 to 4, Supplemental Table 1 and the uncropped blots in Supplementary Fig. 2, were not retrieved and were not tested. Raw blot images, recording data and the sociability video data are not available in the cache.

The verdict is limited to the printed F and t statistics with degrees of freedom that could be sealed as checks. It does not evaluate the experimental design, the choice of a whole-brain knockout as a model of prefrontal function, the group sizes, the blinding, or the biological interpretation of the protein and electrophysiology results.

Ten checks were sealed. Their overall result is a finding that two printed p values do not reproduce from their statistics, and that a third p value is printed with two different values. One of the three reverses significance at the 0.05 level. The other two do not change a decision. Other printed p values in the article could not be tested for the reasons listed above.
