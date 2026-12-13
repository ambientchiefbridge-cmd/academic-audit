# Audit Report: Microstructural organization of human insula is linked to its macrofunctional circuitry and predicts cognitive control.

- Work ID: `ml-pmc7308087`
- Track: `ml-compbio`
- DOI: `10.7554/elife.53470`
- PMCID: `PMC7308087`
- Journal: eLife

## Target Work & Canonical Source Anchors

The target is a 2020 eLife research article on regional microstructure of the human insular cortex. The paper reports diffusion MRI measures (RTOP) in six insular subdivisions drawn from the Human Connectome Project cohort, with a printed sample of N = 413 adults, and links those measures to cognitive control scores through canonical correlation. The canonical source anchor is the JATS XML full text, `pmc_pmc7308087`, fetched from the NCBI E-utilities endpoint and cached under the desk cache. The bundle's source snapshot records its SHA-256 hash.

The audit scope was limited to the Results statements of ANOVA F statistics with printed degrees of freedom. Those statements appear in the Results section under the heading describing RTOP values across insular subdivisions. The precheck summary reported one table, ten figures, and two NHST expressions scanned, with no flagged values. The precheck reported no flagged NHST expressions.

## Audited Claims & Verbatim Quotes

The three audited statistics are quoted from the verified source locators generated with `desk.py quote`:

1. "significant main effects of subdivision ANOVA, (F(2,824) = 1102, p<2E-16) and hemisphere (ANOVA, F(1,412) = 50.2, p<6.1E-12)." This sentence supplies the F(1,412) = 50.2 check and the F(2,824) = 1102 check.
2. "Here again, we found a significant interaction between hemisphere and subdivision (ANOVA, F(2,824) = 207.3, p<2E-16)." This sentence supplies the F(2,824) = 207.3 check.
3. "determine whether RTOP values differed among the three insular subdivisions, we conducted an ANOVA with factors subdivision (vAI, dAI and PI) and hemisphere (left vs. right)." This sentence is the methods statement used as the `methods_quote` field for every check.

The same paragraph also prints F(2,824) = 33.7 with p<8.2E-15. That statistic is discussed in the falsification section, not counted as a check.

## Deterministic Forensic Verification

Each check uses the `nhst` check type with `test_type` set to `f`, the printed F statistic, `df1` and `df2` as printed in the text, and the printed p bound with operator `<`. The verifier evaluates the exact F survival function and compares the result with the printed bound.

Printed values: F(2,824) = 1102 with p<2E-16; F(1,412) = 50.2 with p<6.1E-12; F(2,824) = 207.3 with p<2E-16.

Derived values, computed with SciPy 1.18.1 `stats.f.sf`: for F(2,824) = 1102 the p-value is 1.336e-233; for F(1,412) = 50.2 it is 6.052e-12; for F(2,824) = 207.3 it is 1.187e-73. Each is below its printed bound. The F(1,412) = 50.2 value lies inside the printed bound with a margin of 0.048e-12 under the point estimate.

Rounding bounds: the printed F value 50.2 rounds from an interval of 50.15 to 50.25. Over that interval the p-value ranges from 5.917e-12 to 6.191e-12. The printed bound of 6.1e-12 is satisfied for any unrounded F above 50.1828, which is most of the rounding interval, so the statistic is consistent with its printed bound. The F(2,824) = 207.3 and F(2,824) = 1102 bounds are far from the rounding interval edges, and the printed p<2E-16 bound is satisfied across the whole rounding interval.

The verifier's tolerance for `=` and `<` comparisons includes an absolute term of 1e-9. At p-values near 1e-12 and smaller, that tolerance is larger than the p-values themselves, so the tool result alone cannot discriminate between candidate values in this range. The rounding-bound computation above was run separately for that reason.

The paper prints degrees of freedom F(2,824) and F(1,412). These equal 2 x (413 - 1) and 413 - 1, which is consistent with the printed N = 413 under a within-subject layout. The paper does not state the layout, so this is recorded as a consistency observation and was not used as a check parameter.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the figure is a deterministic recomputation. A printed F statistic and its two degrees of freedom define an exact F distribution. The survival function of that distribution gives a p-value that can be compared with the printed bound. A mismatch would appear only if the recomputed p-value exceeded the printed bound by more than the rounding interval of the F statistic.

Sensitivity to rounding: for F(2,824) = 33.7 with printed p<8.2E-15, the point estimate gives p = 8.552e-15, which is above the printed bound. The rounding interval of the F value is 33.65 to 33.75, which gives p between 8.166e-15 and 8.957e-15. The printed bound is reachable only when the unrounded F is at least 33.7455, a sliver of width 0.0045 inside the rounding interval. This statistic is therefore compatible with its printed bound but only at the upper edge of its rounding range. It is excluded from the checks and recorded as a compatible edge case.

For F(1,412) = 10.9 with printed p<0.001, the point estimate is p = 1.046e-3. Over the rounding interval 10.85 to 10.95 the p-value ranges from 1.018e-3 to 1.073e-3, which is above 0.001 across the whole interval. The printed bound would be satisfied by a true F of at least 10.9846, which lies above the top of the rounding interval for 10.9, so no rounded value of F reproduces it at these degrees of freedom. The significance decision at alpha 0.05 is unchanged, so this item is recorded as a discrepancy and not counted.

Values read from figures: none of the values used in this audit were read from a figure image. The mechanism diagram was drawn for illustration and contains no numbers.

## Falsification Checks & Alternative Explanations

Three alternative explanations were considered for the one item that did not reproduce, F(1,412) = 10.9 with printed p<0.001. First, a truncated rather than rounded printed F would lie in the interval 10.9 to 11.0. A true F of at least 10.9846 would then satisfy the printed bound, so truncation of the printed value is a candidate explanation, and the item is recorded under the printed-truncation pattern rather than counted. Second, a one-unit change in the denominator degrees of freedom does not reconcile the value: with df2 = 413 the point p-value is 1.045e-3, essentially unchanged. Third, no correction for multiple comparisons is involved in this statistic as printed, and a correction would raise the p-value and widen the gap, so it cannot account for the item.

Further items were recorded as discrepancies and not counted. Several printed p=2E-16 values, including F(2,824) = 1014, F(2,824) = 245.7, F(2,824) = 1151 and F(1,412) = 248.9, correspond to exact p-values of about 6.9e-223, 2.0e-84, 2.7e-239 and 3.4e-44 respectively, which indicates a printed-truncation pattern at the reporting floor. The two Pillai's trace results, 0.21 with p<0.05 and 0.20 with p=0.08, come from different parcellations and require the degrees of freedom of the multivariate test, which the paper does not print, so they were not recomputed.

Pearson correlations r = 0.32, 0.31, 0.19 and 0.17 are printed with Cohen's d values of 0.67, 0.65, 0.39 and 0.35. Applying d = 2r / sqrt(1 - r^2) gives 0.676, 0.652, 0.387 and 0.345. Once the rounding of r is included, each printed d value is reachable, but the paper does not state the sample size behind those correlations, so their p-values were not recomputed and they are not counted as checks.

## Limitations & Scope of Verdict

The verdict covers three printed ANOVA F statistics and their printed p-value bounds. It does not cover the paired t-test p-values, the Rayleigh statistics for the anterior-to-posterior gradient, the canonical correlation results, the leave-one-out prediction correlations, or the macaque analyses, because the paper does not print the degrees of freedom or sample sizes needed to recompute them deterministically. The supplementary tables, which the paper cites for detailed statistics, were not part of the cached source, so their values were not checked.

The verdict does not assess the validity of the diffusion model, the parcellation, the choice of ANOVA design, or the interpretation of the findings. It states only that the three counted p-values agree with their printed F statistics and degrees of freedom under exact recomputation and rounding bounds. Two items were recorded as discrepancies and excluded from the checks, so the verdict is not affected by them. The check results are deterministic outputs of the verifier and the SciPy F distribution, and they would change only if the printed source text changed.
