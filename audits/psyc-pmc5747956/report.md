# Audit Report: Epigenetic suppression of hippocampal calbindin-D28k by ΔFosB drives seizure-related cognitive deficits.

- Work ID: `psyc-pmc5747956`
- Track: `psych-behavior`
- DOI: `10.1038/nm.4413`
- PMCID: `PMC5747956`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is a Nature Medicine research article published online on 16 October 2017 (DOI 10.1038/nm.4413). The audit uses one canonical source, `pmc_pmc5747956`, a JATS XML file retrieved from PubMed Central. The source snapshot records the SHA-256 digest 38987b916b3e4026b3d83b8b29bd113abca2432ec10b8c3d4c77725e81d71d5b. The PMC record is the NIH author-manuscript version (NIHMS902929), so the audit covers the author-manuscript text and not the typeset publisher version.

The study reports experiments in APP transgenic mice aged 2 to 4 months, in pilocarpine-treated wild-type mice, and in viral overexpression and rescue experiments in the dentate gyrus. It also reports postmortem hippocampal immunoreactivity in control, mild cognitive impairment, Alzheimer's disease, and temporal lobe epilepsy tissue. The XML contains four figures and no parsed data tables. The precheck found no clinical trial identifiers, no linked code repository, and no funding-group flags. Its reference-retraction lookup returned an HTTP 400 error and checked zero references, so reference integrity was not assessed.

## Audited Claims & Verbatim Quotes

The audited claims are the inferential statistics printed in the figure legends and in the two-way ANOVA sentence of the Results. Each statistic was located with `desk.py quote`. One example, from the Figure 1 legend: "n=16 mice/genotype, t 30 =3.72, *** p =8.3×10 -4". The inline spacing is an artifact of JATS flattening and is preserved as returned by the quote tool.

The Methods describe the tests used. The verbatim methods quote for the t-tests reads: "Differences between experimental groups were assessed by Student's t-test (two-tailed except where indicated as one-tailed) when comparing means between two groups". The verbatim methods quote for the ANOVA tests reads: "two-way ANOVA when performing multifactorial analyses". Both quotes are stored in each check's falsification field.

Each legend prints the degrees of freedom as a subscript (for example t30 or F1,20). The group sizes printed in the same legends were used to check them. For independent comparisons the df should equal n1 + n2 - 2, for paired comparisons n - 1, and for the 2 by 2 two-way ANOVA the residual df should equal N - 4. Every printed df matched the rule for its design.

## Deterministic Forensic Verification

The `nhst` check type was run on 28 statistics: 22 t-tests and 6 two-way ANOVA F-tests. For each row, the printed statistic and derived df were passed to the kernel, which recomputes the p-value with SciPy's survival functions. The table below lists every row. Printed values are the statistic, its df subscript, the reported p, and the group sizes. Derived values are the df check against the group sizes, the recomputed p, and the recomputed p range. No value was read from a figure image.

The recomputed p range is the interval of p-values produced when the printed statistic is varied by half of its last printed decimal place. The p_decimals column is the precision passed to the kernel. It is the largest integer for which the kernel tolerance covers the gap between the nominal recomputed p and the printed p. Where that value is 2, the kernel tolerance is plus or minus 0.005, so the row resolves p only to about two decimal places.

| Check | Printed statistic | df (printed subscript, matches n) | Printed p | Recomputed p | Recomputed p over statistic rounding | p_decimals |
|---|---|---|---|---|---|---|
| Fig1d-Calb1-binding | t=+3.72 (two-tailed) | 30 | 0.00083 | 0.0008192 | 0.0008082 to 0.0008303 | 4 |
| Fig1e-H4ac | t=-2.46 (two-tailed) | 15 | 0.026 | 0.02652 | 0.02626 to 0.02678 | 2 |
| Fig1e-H3ac | t=+0.21 (two-tailed) | 14 | 0.84 | 0.8367 | 0.8329 to 0.8405 | 2 |
| Fig1f-H4K20me3 | t=+2.09 (two-tailed) | 20 | 0.049 | 0.0496 | 0.04911 to 0.0501 | 2 |
| Fig1f-H3K9me2 | t=+0.31 (two-tailed) | 12 | 0.76 | 0.7619 | 0.7582 to 0.7656 | 2 |
| Fig1f-H3K9me3 | t=-1.38 (two-tailed) | 13 | 0.19 | 0.1909 | 0.1894 to 0.1924 | 2 |
| Fig1g-dFosB-bound | t=+3.4 (two-tailed) | 6 | 0.015 | 0.0145 | 0.01363 to 0.01542 | 2 |
| Fig1h-H4ac-one-tailed | t=-1.94 (one-tailed) | 6 | 0.05 | 0.05022 | 0.04987 to 0.05057 | 3 |
| Fig2a-dFosB-IR | t=+8.23 (two-tailed) | 16 | 3.83e-07 | 3.832e-07 | 3.801e-07 to 3.862e-07 | 9 |
| Fig2c-dFosB-binding | t=+2.36 (two-tailed) | 12 | 0.036 | 0.03605 | 0.03572 to 0.03638 | 3 |
| Fig2d-H4ac | t=-2.21 (two-tailed) | 12 | 0.047 | 0.04728 | 0.04686 to 0.04771 | 3 |
| Fig2e-Calb1-mRNA | t=-5.94 (two-tailed) | 8 | 0.000344 | 0.0003458 | 0.0003439 to 0.0003478 | 5 |
| Fig2g-calbindin-IR | t=-4.46 (two-tailed) | 16 | 0.0004 | 0.0003949 | 0.0003908 to 0.000399 | 4 |
| Fig2-OLT-eGFP-paired | t=+4.6 (two-tailed) | 9 | 0.0013 | 0.001291 | 0.001202 to 0.001386 | 4 |
| Fig2-OLT-dFosB-paired | t=+1.24 (two-tailed) | 7 | 0.25 | 0.2549 | 0.2532 to 0.2567 | 2 |
| Fig3a-OLT-eGFP-NTG | t=+2.9 (two-tailed) | 7 | 0.023 | 0.02299 | 0.02141 to 0.02469 | 4 |
| Fig3a-OLT-eGFP-APP | t=+0.55 (two-tailed) | 8 | 0.6 | 0.5973 | 0.5941 to 0.6006 | 2 |
| Fig3a-OLT-dJunD-NTG | t=+3.63 (two-tailed) | 6 | 0.01 | 0.01097 | 0.0109 to 0.01103 | 2 |
| Fig3a-OLT-dJunD-APP | t=+5.84 (two-tailed) | 8 | 0.000386 | 0.0003871 | 0.000385 to 0.0003893 | 5 |
| Fig3e-calbindin-IR | t=+3.36 (two-tailed) | 14 | 0.0046 | 0.00467 | 0.004624 to 0.004717 | 3 |
| Fig3g-OLT-eGFP-APP | t=-0.45 (two-tailed) | 7 | 0.67 | 0.6663 | 0.6629 to 0.6698 | 2 |
| Fig3g-OLT-Calb1-APP | t=+3.89 (two-tailed) | 7 | 0.0059 | 0.005975 | 0.005937 to 0.006014 | 3 |
| Fig3b-genotype-F | F=3.07 (1, 20) | 20 (residual) | 0.095 | 0.09507 | 0.09482 to 0.09532 | 3 |
| Fig3b-treatment-F | F=2.98 (1, 20) | 20 (residual) | 0.1 | 0.09972 | 0.09945 to 0.09998 | 3 |
| Fig3b-interaction-F | F=7.73 (1, 20) | 20 (residual) | 0.012 | 0.01155 | 0.01153 to 0.01157 | 3 |
| Fig3c-genotype-F | F=13.82 (1, 19) | 19 (residual) | 0.0015 | 0.00146 | 0.001458 to 0.001462 | 4 |
| Fig3c-treatment-F | F=0.58 (1, 19) | 19 (residual) | 0.46 | 0.4557 | 0.4538 to 0.4576 | 2 |
| Fig3c-interaction-F | F=3.45 (1, 19) | 19 (residual) | 0.079 | 0.07882 | 0.07862 to 0.07902 | 3 |

All 28 rows reproduce within the printed rounding of the statistic. For each row, the printed p-value lies inside the recomputed p range, widened by half a unit of the printed p. Several rows, including Figure 1e (histone 4 acetylation) and Figure 2e (Calb1 mRNA), reproduce only over part of the printed t interval. For example, the printed p of 0.026 for t(15) = -2.46 is consistent only for |t| between about 2.460 and 2.465, inside the printed interval of 2.455 to 2.465. For Figure 2e, the printed p of 0.000344 for t(8) = -5.94 is consistent for |t| between about 5.943 and 5.945, inside the printed interval of 5.935 to 5.945. These sub-intervals are computed, not asserted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each row: the printed statistic and group sizes feed the df, the df and statistic feed the recomputed p, and the recomputed p is compared with the printed p at the printed precision. The width of each recomputed p interval depends on how many decimal places the statistic is printed with. Across the 22 t-tests, the interval width relative to the nominal p ranges from about 0.9 percent (Figure 1e, histone 3, t(14)=0.21) to about 14 percent (Figure 3a, t(7)=2.90, one decimal). The one-decimal statistics give the widest intervals.

The df choice matters for the result. Using df = 28 in place of 30 for the Figure 1d statistic gives a two-tailed p of 0.000886 at t = 3.72, and the range over the printed statistic rounding is 0.000874 to 0.000897. That range excludes the printed 0.00083, while df = 30 gives 0.000819 with a range of 0.000808 to 0.000830 that includes it. For the paired rows the printed df equal n - 1, so the paired design is consistent with the printed values.

The one-tailed row is the only row where the tail label changes the result. For Figure 1h, t(6) = -1.94 gives a one-tailed p of 0.0502, consistent with the printed 0.05. The two-tailed value for the same statistic would be 0.1004, which is not consistent with the printed value. The printed label therefore matches the recomputation.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested against the printed values. First, the printed p-values could have been computed with a Welch correction, which would produce non-integer df. All printed df were recovered as integers from the group sizes, and the recomputed p-values under integer df match the printed values. Second, the printed tails could be wrong. The one-tailed label on Figure 1h is consistent with the printed p, and the two-tailed alternative for that row is not. Third, the group sizes in the legends could differ from the sizes used in analysis. A different df would have changed the recomputed p for the rows tested. The sensitivity example above shows that df = 28 would not reproduce the Figure 1d value at printed precision, so the printed group sizes are consistent with the printed p-values for every row checked.

The falsification field for each check is the verbatim Methods sentence for that test family. The field records the test named in the Methods and does not establish that the named test was the one run for every panel. Each paired label was checked only against its printed df (n - 1); the check does not test whether the pairing is appropriate for the design. The check does not verify any analysis beyond the printed statistic, the group sizes, and the test family.

## Limitations & Scope of Verdict

The verdict covers only the 28 inferential statistics printed in the four figure legends and the two-way ANOVA sentence. It does not cover the regression values and correlation coefficients that appear only in the figure images of Figures 1a, 1c, and 4, the immunohistochemistry and ChIP quantities shown only as plotted values, the sex-stratified two-way ANOVA values in the Results text (for example F1,55 = 24.41), or the MMSE associations described in the Supplementary Figures. Those values were not recomputed because they are read from figure images or are absent from the XML. The supplementary files (two were found by the precheck) were not available in the source XML, so no supplementary statistic was checked.

The printed statistics reproduce within rounding, but several rows resolve p only to two decimal places because of the statistic rounding and the kernel tolerance. The verdict does not evaluate experimental design, sample size justification, blinding, randomization, the appropriateness of the chosen tests, or the biological interpretation. The verdict also depends on the author-manuscript version in PMC, which may differ from the publisher version of record.
