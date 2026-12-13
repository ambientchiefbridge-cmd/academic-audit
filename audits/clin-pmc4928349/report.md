# Audit Report: The effect of APOE genotype on the delivery of DHA to cerebrospinal fluid in Alzheimer's disease.

- Work ID: `clin-pmc4928349`
- Track: `clinical-trials`
- DOI: `10.1186/s13195-016-0194-x`
- PMCID: `PMC4928349`
- Journal: Alzheimer's research & therapy (2016)

## Target Work & Canonical Source Anchors

The target is a 2016 secondary analysis of cerebrospinal fluid (CSF) docosahexaenoic acid (DHA) in the ADCS-sponsored, randomized, double-blind, placebo-controlled DHA trial in probable Alzheimer's disease. The analysis compares CSF DHA by APOE epsilon 4 status and by baseline CSF amyloid-beta 42 (Abeta42) tertiles. The canonical text is the PMC JATS XML (`pmc_pmc4928349`, SHA-256 `51134802411c2a6db563da2211a3031c336cfff565e4643d040aa90a5aae6194`). The registry anchor is ClinicalTrials.gov record NCT00440050 (`ctgov_nct00440050`, SHA-256 `727059d868df5e6c4c70836bd59b29ba5b7084bb7e54c47a2b6f9e1a7baaeca4`), which lists an actual enrollment of 402 and primary outcomes of ADAS-cog 11 and CDR-SOB rate of change. The record contains no CSF or DHA outcome measure, so the CSF analysis is not a registered outcome. A registry-divergence comparison was not run.

The paper reports 402 trial participants, 384 with plasma DHA, 70 CSF substudy participants, and 44 with a second lumbar puncture (29 DHA, 15 placebo). Table 1 (DHA and CSF measures by genotype group, with n = 4, 4, 25, and 11) and the Results text supplied every audited value. No value in this report was read off a figure image. Figures 1 to 5 were not digitized.

## Audited Claims & Verbatim Quotes

Four correlation statements with printed r and p were audited:

1. "Baseline CSF Abeta42 was significantly associated with the change in CSF DHA after supplementation (r = 0.37, p = 0.05)" (Figure 4 legend, Spearman's test).
2. The same association after excluding "the two CSF Abeta42 values greater than 250 pg/ml" (r = 0.35, p = 0.07).
3. "In participants allocated to DHA (n = 29), the change in DHA levels from baseline to 18 months in CSF significantly correlated with the 18-month change in plasma (r = 0.61, p < 0.001)."
4. "Baseline CSF and plasma DHA levels were significantly correlated (r = 0.3, p = 0.01)."

Sample-size and percentage statements were also recomputed: the genotype counts in the 70-person CSF substudy, the treatment and genotype splits of the 44 completers, the 402 enrollment, and the percent changes in Table 1 and the Results text.

## Deterministic Forensic Verification

Two statistical checks are counted in this bundle (chk-3 and chk-4), and both returned REPRODUCED_CLEAN. Two Figure 4 correlations were also examined under an assumed sample size and are listed below as not counted, because the paper does not state their sample size.

- Not counted (correlation r = 0.37, two-sided, printed p = 0.05 at two decimals, df 42 for n = 44): the recomputed p is 0.0134, which does not round to 0.05. Under the kernel's strict comparison at alpha 0.05, the printed p = 0.05 is not significant while the recomputed p is significant.
- Not counted (correlation r = 0.35 after excluding two values, printed p = 0.07, df 40 for n = 42): the recomputed p is 0.0231. This does not round to 0.07.
- chk-3 (correlation r = 0.61, n = 29, printed p < 0.001): the recomputed p is 0.00044, which satisfies the printed bound.
- chk-4 (correlation r = 0.30, n = 70, printed p = 0.01): the recomputed p is 0.0116, which rounds to 0.01.

I also recomputed, outside the kernel, the sample-size statements. The genotype counts of the 70 CSF participants sum to 70 (2 + 1 + 16 + 32 + 19), with 52 carriers of the epsilon 4 allele (1 + 32 + 19). The DHA-group genotype counts from the text (4 + 17 + 7 + 1 = 29) match the Table 1 DHA column (4 + 25 = 29), and the placebo counts (15) match Table 1 (4 + 11). The registry enrollment of 402 matches the 402 in the text. The completers 171 and 124 sum to 295, as printed.

Values were classified as follows. Printed values are every r, p, n, mean, SD, and percentage quoted above. Derived values are the recomputed p-values, the genotype and treatment sums, and the percent changes below, all computed in Python. No value was read off a figure image.

Percent changes from printed means, with bounds from the two-decimal rounding of each mean, were computed as follows. The ε4-noncarrier CSF DHA rise from 2.21 to 3.71 is 67.9 percent (bounds 67.3 to 68.5), which contains the printed 68 percent. The ε4-carrier rise from 2.46 to 3.38 is 37.4 percent (bounds 36.9 to 37.9), which contains the printed 37 percent. These two statements reproduce. Two other percent-change statements do not reproduce, and no kernel check type covers percent change, so neither is counted in a verdict (see the next section).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the r = 0.37 correlation, the printed p = 0.05 is reproduced at n = 29 (recomputed p = 0.048), which is the DHA-allocated group named in the Figure 3 legend. Across n = 30 to 44, the recomputed two-sided p runs from 0.044 down to 0.013, and no value in that range rounds to 0.05. The printed value is therefore consistent with a population of about 28 to 29 participants, not with the 44 participants who had Abeta42 measurements.

For the r = 0.35 correlation, the printed p = 0.07 is reproduced at n = 27 (recomputed p = 0.0735) or n = 28 (0.0679), and n = 27 equals the 29 DHA-allocated participants less the two excluded values. Using 42 (the 44 less two) gives p = 0.0231.

The text also reports a plasma phospholipid DHA increase of "300 %" from 3.18 to 9.82 weight percent. The printed endpoints give a change of 208.8 percent (bounds 208.2 to 209.5) and a ratio of 3.09. The printed CSF DHA increase of "38 %" from 2.53 to 3.46 gives 36.8 percent (bounds 36.3 to 37.2), so 38 percent lies outside the bounds. Neither statement is counted because no check type in the kernel computes percent change from means.

## Falsification Checks & Alternative Explanations

- Population for the Abeta42 correlations: the printed p-values are reproduced by n of about 27 to 29, which matches the DHA-allocated subgroup. The Results state that 44 participants had CSF Abeta42 measurements, and the sample used for the Figure 4 correlation is not stated. The DHA-only explanation is the benign alternative and is not confirmed by the text.
- Adjustment: the text reports adjusted p-values (p = 0.037 after adjustment for baseline DHA and p = 0.1 after APOE adjustment). The unadjusted printed statistics are the values tested, so the adjusted values were not recomputed.
- Tailedness: a one-sided test at n = 44 gives p = 0.0067 for the r = 0.37 correlation and at n = 42 gives p = 0.0115 for the r = 0.35 correlation. Both remain further from the printed values than the two-sided results, so tailedness does not explain either mismatch.
- Correlation method: the Figure 4 legend states Spearman's test, while the Methods say "Pearson or Spearman." The kernel uses the Pearson t approximation. Exact Spearman p-values were not computed, so this remains an open point.
- Not counted: the text gives 195 DHA-treated participants with plasma phospholipid DHA at both baseline and 18 months, while the same paragraph of the Results gives 171 DHA participants who completed the trial on study medication. The text does not define the two populations, so the difference is not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the two counted checks. The two Figure 4 correlations depend on a sample size the paper does not state, and they reproduce under the DHA-only subgroup, so they are reported but not counted. The clean checks cover two correlations whose sample sizes the text does give or implies.

The audit covers arithmetic consistency of printed statistics. Percent-change statements are reported but not counted because the kernel has no check type for them; the 300 percent plasma statement and the 38 percent CSF statement do not reproduce from the printed endpoints. Table 1 means and SDs were not tested with GRIM or GRIMMER because the measured values are continuous, not integer-valued. No individual-level records were available, and the figures and supplementary material were not audited.
