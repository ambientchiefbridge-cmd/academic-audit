# Audit Report: The effectiveness of virtual reality based interventions for symptoms of anxiety and depression: A meta-analysis.

- Work ID: `appl-pmc6037699`
- Track: `applied-econ`
- DOI: `10.1038/s41598-018-28113-6`
- PMCID: `PMC6037699`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record for PMC6037699, retrieved from the NCBI efetch endpoint and pinned by the SHA-256 digest recorded in the source snapshot. The article is a meta-analysis of randomised trials of virtual reality (VR) interventions for anxiety and depressive symptoms, with a secondary analysis of treatment attrition (drop-out). The Methods describe a PubMed, PsycInfo, EMBASE and Cochrane search through August 2017, pooled Hedges' g values with a DerSimonian and Laird random-effects model, and drop-out odds ratios pooled with both Mantel-Haenszel and Peto methods. The record contains four tables and five figures. Table 1 lists the coding variables, Table 2 lists the included studies, Table 3 reports post-treatment results of VR-enhanced therapy against passive controls, and Table 4 reports results against active comparators.

The precheck counted five figures, which are forest, funnel and Galbraith plots. Those figures are image files, and no value was read from any of them. Every number reported below is either printed in the Table or Results text of the JATS record, or derived from printed values as stated.

## Audited Claims & Verbatim Quotes

Four printed statistics were selected because they can be recomputed from other printed values in the Results text. The first is the Mantel-Haenszel drop-out odds ratio of 1.05 with a 95% CI of 0.77 to 1.43. The second is the heterogeneity chi-square of 14.06 with p = 0.66 reported alongside that odds ratio. Both come from one sentence of the Results, which is the locator used for those two checks. The third and fourth are the Egger regression intercept tests for anxiety (intercept 2.03, 95% CI 0.07 to 3.98, p = 0.04) and depression (intercept 3.24, 95% CI 0.10 to 6.39, p = 0.04).

The verbatim source locators for each check were produced with the `quote` command and are stored in `proof.json`. The Methods sentence used as the methods quote for the odds-ratio and heterogeneity checks reads that both fixed-effect Mantel-Haenszel and Peto methods were applied to dichotomous outcomes. The Methods sentence used for the Egger checks states that Egger's test was conducted for the asymmetry of the funnel plot in the case of continuous outcomes.

The Methods do not state the degrees of freedom used for the heterogeneity chi-square or for the Egger tests. The text does state that eighteen trials reported non-zero drop-outs in at least one arm, and Table 3 prints the number of post-treatment anxiety and depression estimates as 23 and 10. These printed counts were used to set the degrees of freedom, and the assumption is recorded in each check.

## Deterministic Forensic Verification

The odds-ratio check used the `table_ratio_and_subgroup` kernel in log-ratio mode. The log-scale midpoint of 0.77 and 1.43 is 1.0493, which rounds to the printed 1.05. The kernel returned no anomaly and a REPRODUCED_CLEAN verdict. The implied standard error of the log odds ratio is 0.1579, and the Wald z for an odds ratio of 1.05 is 0.309. These two values are derived, not printed.

The heterogeneity check used the `nhst` kernel with the chi-square test, the printed statistic 14.06 and 17 degrees of freedom. The recomputed upper-tail p-value is 0.6629, which rounds to the printed 0.66. Across the printed rounding of 14.06 (14.055 to 14.065) the p-value lies between 0.6625 and 0.6632, so the agreement does not depend on rounding. The kernel returned REPRODUCED_CLEAN.

The two Egger checks used the `nhst` kernel with a t statistic, which is derived from the printed intercept and CI rather than printed. For anxiety the CI half-width of 1.955 divided by t(0.975, 21) = 2.0796 gives a standard error of 0.9401, so t = 2.03 / 0.9401 = 2.1594 with 21 degrees of freedom (23 anxiety estimates minus 2). The recomputed two-sided p-value is 0.0425, with bounds of 0.0416 to 0.0435 under the printed rounding of the intercept and CI endpoints. For depression the same method gives t = 2.3757 with 8 degrees of freedom (10 estimates minus 2), a recomputed two-sided p-value of 0.0448, and bounds of 0.0443 to 0.0454. Both printed p-values round to 0.04.

A third derived check tested the NNT column against the printed Hedges' g values. The NNT that reproduces the printed values in the rows checked is 1 / (2 Φ(|g| / √2) − 1), where Φ is the standard normal distribution function. For the pooled anxiety estimate g = 0.79 this gives 2.361, which rounds to the printed 2.36. The formula was checked against 18 printed NNT values in Tables 3 and 4 spanning g from 0.001 to 1.80. Seventeen of the 18 agree with the printed NNT within the rounding bounds of their g values. The exception is the specific phobia row of Table 3 (g = 1.79, printed NNT 1.25). The formula gives 1.259, and the rounding bounds of g (1.785 to 1.795) give 1.257 to 1.261, which excludes the printed 1.25. This row is recorded as a discrepancy and was not counted as a verdict-level finding, because no kernel exists for NNT conversion.

A fourth derived observation concerns the Peto drop-out result. The printed Peto odds ratio and CI are identical to the Mantel-Haenszel values. Using the Wald relation between the printed CI and the printed odds ratio, the implied chi-square lies between 0.075 and 0.119 across the rounding box of the three printed numbers. The printed Peto chi-square of 0.12 has rounding bounds of 0.115 to 0.125, so the two intervals overlap only between 0.115 and 0.119. The Peto result was not included as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram summarises the procedure. Printed values were taken from the Results text, the kernels recomputed each statistic, and each recomputed value was compared with the printed value at the printed precision.

For the Egger tests the choice of reference distribution changes the result. Under a t distribution with k minus 2 degrees of freedom, the anxiety p-value is 0.0425, which rounds to the printed 0.04. Under a standard normal reference with the same t statistic, the two-sided p-value would be 0.0308, which rounds to 0.03 and would not match the printed value. For depression the normal reference gives 0.0175, which also does not match. The printed values are therefore consistent with the t-based reading and not with the normal reading. The depression agreement is at the edge of the rounding interval, because the upper bound of 0.0454 lies just above 0.045.

For the heterogeneity chi-square, the printed p-value depends on the degrees of freedom. With 16 degrees of freedom the p-value would be 0.5942, and with 18 it would be 0.7252, so the printed 0.66 is consistent only with 17. The count of 18 trials with non-zero drop-outs in the Results matches this value, but the Methods do not state the number of studies in the heterogeneity test directly.

For the odds ratio, the log-scale midpoint is 1.0493. Across the printed rounding box of the endpoints and the odds ratio, the midpoint ranges from 1.0441 to 1.0546, which contains the printed 1.05. For the NNT row, a printed NNT of 1.25 would require g between 1.7997 and 1.8254 under the same formula, and the table prints g = 1.79, which lies outside that range.

## Falsification Checks & Alternative Explanations

Each check carries a methods quote. The odds-ratio and heterogeneity checks reproduce under the stated use of the Mantel-Haenszel method for dichotomous outcomes. The identity of the odds ratio and CI between Mantel-Haenszel and Peto is unusual, because the two estimators generally differ. The text may repeat the Mantel-Haenszel values under the Peto label, or the two methods may have produced the same estimate in this data. The printed Peto chi-square of 0.12 is at the lower edge of what the printed CI allows, so the Peto row cannot be confirmed as a separate result from the printed values alone.

The Egger checks depend on two assumptions: that the printed intercept and CI come from a standard Egger regression with k minus 2 degrees of freedom, and that the anxiety and depression sets are the 23 and 10 post-treatment estimates printed in Table 3. An alternative software implementation, for example one that uses a normal reference or includes a different study set, would produce a different p-value. The t-based reading is the one that matches the printed values.

The text states that the odds-ratio result was similar under two methods and reports Mantel-Haenszel and Peto results with identical intervals. This is recorded as an observation about the printed values and was not treated as a defect. No value from a figure image was used.

## Limitations & Scope of Verdict

The verdict covers four recomputed statistics from the Results text and the NNT conversion check described above. The subgroup p-values in Tables 3 and 4 were not recomputed, because the mixed-effects weights require between-study variance estimates for each subgroup that the paper does not print. The I-squared confidence intervals were not recomputed for the same reason. Of the pooled Hedges' g rows, only the anxiety all-studies row (g 0.79, CI 0.57 to 1.02, midpoint 0.795) was checked for midpoint consistency, because per-study effect sizes are not printed in the tables reviewed.

The five figures, including the forest plots, funnel plot and Galbraith plots, were not read. The Egger t statistics are derived, so the verdict on those two checks depends on the degrees-of-freedom assumptions stated above. The supplementary table and figure referenced for drop-outs were not opened.

The verdict is REPRODUCED_CLEAN. It reports that the four recomputed statistics reproduce at their printed precision under the stated readings, and that one NNT value in Table 3 does not match the conversion that reproduces the other rows. It does not assess the validity of the included trials, the risk-of-bias ratings, the search strategy or the substantive conclusions of the meta-analysis.
