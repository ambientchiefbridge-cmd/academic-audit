# Audit Report: Increased excitatory to inhibitory synaptic ratio in parietal cortex samples from individuals with Alzheimer's disease.

- Work ID: `ml-pmc8110554`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-021-22742-8`
- PMCID: `PMC8110554`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8110554` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8110554&retmode=xml` (SHA-256: `43e2e454f66bffb34a5eb8315752aa871eb38aa546665275044b29e447339195`)

The canonical source is the PMC JATS XML snapshot listed above. The paper is a post-mortem parietal cortex study that combines immunolabeling of PSD-95 and gephyrin, synaptosome flow cytometry, and oocyte microtransplantation of synaptic membranes. Table 1 and the Figure 1 legend give the group sizes as 5 control, 5 Alzheimer's disease (AD), and 6 Down syndrome (DS) subjects. The Table 1 sex counts (4 M and 1 F; 2 M and 3 F; 3 M and 3 F) sum to those group sizes, and the one-way F tests with degrees of freedom (2, 13) correspond to N = 16, which is the same total. The JATS metadata lists received 2019-09-27, accepted 2021-03-24, and published 2021-05-10. The linked GitHub deposit is named in the metadata but was not examined, and the supplementary data files were not opened.

## Audited Claims & Verbatim Quotes

The audited claims are the printed inferential statistics that can be recomputed from a printed test statistic and its degrees of freedom. Seven one-way ANOVA F statistics with df (2, 13) appear in the Results and figure legends. They are: F = 12.04 for the particle count effect of diagnosis (P = 0.0011); F = 21.5 for total protein in the P2 fractions (P < 0.0001); F = 37.54 for the GPHN layer 2 high-to-low intensity ratio (P < 0.0001); F = 29.83 for the large-to-small particle size ratio (P = 1.4e-5); F = 29.00 for large particles (P = 1.61e-5); F = 24.30 for small particles (P = 4.06e-5); and F = 4.3 for the oocyte microtransplantation response (P = 0.037). Each claim is anchored to a source locator in proof.json that was generated with the quote tool. The Table 2 counts, reported as mean and SEM with one-way ANOVA P values, are treated as a derived cross-check and are not counted as checks.

## Deterministic Forensic Verification

Seven `nhst` checks were run with test_type f, two-sided tails, and df (2, 13). For each, the exact p-value was recomputed from the printed F and degrees of freedom with the F survival function (scipy 1.18.1). The table lists the recomputed value and the range obtained by moving the printed F by its half-unit of printed precision. All values in the table are computed; the F and P values are printed in the source.

| Printed F | Printed P | Recomputed p (computed) | Range over F +/- half-unit (computed) | Result |
|---|---|---|---|---|
| 12.04 | 0.0011 | 0.00109957 | 0.001098 to 0.001102 | agrees at printed precision |
| 21.5 | < 0.0001 | 7.541e-05 | 7.454e-05 to 7.629e-05 | agrees (below 0.0001) |
| 37.54 | < 0.0001 | 3.971e-06 | 3.968e-06 to 3.974e-06 | agrees (below 0.0001) |
| 29.83 | 1.4e-5 | 1.387e-05 | 1.386e-05 to 1.389e-05 | agrees at printed precision |
| 29.00 | 1.61e-5 | 1.612e-05 | 1.611e-05 to 1.614e-05 | agrees at printed precision |
| 24.30 | 4.06e-5 | 4.058e-05 | 4.054e-05 to 4.063e-05 | agrees at printed precision |
| 4.3 | 0.037 | 0.03687 | 0.03578 to 0.03800 | agrees at printed precision |

Derived cross-check (not counted). Table 2 prints mean and SEM for three groups and a one-way ANOVA P value per row, but no sample size. The group sizes 5, 5, and 6 were taken from the Figure 1 legend, so this is an assumption. Standard deviations were derived as SEM multiplied by the square root of n, and F and p were computed from the sums of squares. The bounds were obtained by moving each printed integer mean and SEM by +/-0.5 (a corner search over 64 combinations per row, not an exhaustive search). PSD-95 layer 1: derived F 2.134, p 0.1580, bounds 0.1575 to 0.1585, printed 0.1581, consistent. PSD-95 layer 2: derived F 0.180, p 0.8377, bounds 0.8369 to 0.8385, printed 0.8382, consistent. GPHN layer 1: derived F 1.018, p 0.3884, bounds 0.3877 to 0.3891, printed 0.3885, consistent. GPHN layer 2: derived F 1.610, p 0.2373, bounds 0.2368 to 0.2379, printed 0.8499, not consistent. Both the printed and derived values are above 0.05, so the significance decision is unchanged.

Discrepancies seen but not counted. (1) F (2,11) = 0.66, P = 0.5 for the kainate experiment with 5 control, 5 DS, and 4 AD subjects. The recomputed p is 0.5362 (range 0.5338 to 0.5386), which lies inside the rounding interval of a value printed to one decimal place. The screening kernel labelled this MINOR_NHST_DRIFT; it is not counted. (2) F (2,13) = 14.17, P < 0.0005. The recomputed p is 0.000542 (range 0.000541 to 0.000543), which exceeds the printed bound by 0.000042, far below 0.2 percentage points. (3) F (2,13) = 8.4, P = 0.0045. The recomputed p is 0.0045523, which exceeds the upper rounding limit of 0.00455 by about 0.0000023. (4) The GPHN layer 2 Table 2 mismatch described above, which does not change the significance decision. (5) The statement R2(16) = 0.68 with P < 0.0001 was not recomputed, because the test family and the degrees-of-freedom convention are not stated. (6) The Table 1 count sums reconcile, but Table 1 prints no percentages, so the reconciliation is not a counted check. (7) The F (2,13) = 12.04 statistic appears identically in the Results and in the Figure 4 legend; this restates the same test and is not a cloned value tuple. No whole-row duplication was found in Table 2.

Printed values are the F statistics, df, P values, group sizes, means, and SEMs. Derived values are the recomputed p-values, the derived F values in the Table 2 cross-check, and the rounding ranges. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is simple. A printed F statistic and its two degrees of freedom determine one p-value. The check passes when that p-value, rounded to the printed precision, matches the printed P. The diagram shows the flow for the seven F tests and the derived Table 2 cross-check. The recomputation depends only on the printed F, the df, and the two-sided tail; it does not depend on the sample values, which are not in the paper's printed text.

Sensitivity. Varying each printed F by its half-unit of printed precision moves the recomputed p-value across the ranges listed in the table above. In every one of the seven tests, the printed P lies inside or on the correct side of that range. For the Table 2 cross-check, the bounds come from moving each printed integer mean and SEM by +/-0.5 under the assumed group sizes.

Counterfactual summary (computed). For the GPHN layer 2 row of Table 2, a derived F of 0.165 at df (2, 13) would give the printed p of 0.8499. The derived F from the printed means and SEMs is 1.610, and its bounds give a p-value between 0.2368 and 0.2379. The counterfactual F is not a value the paper prints; it is the F that the printed P would require.

Would-be-flagged thresholds. The rule used here compares derived and printed values by rounding bounds. A point-only comparison at two half-units of the four-decimal printed p (0.0001) would flag the PSD-95 layer 2 row, because the point estimates differ by 0.0005. Its printed value lies inside the bounds, so the row is not counted.

## Falsification Checks & Alternative Explanations

Test family. The Methods state that group comparisons used the per-subject mean of each metric in a one-way ANOVA, followed by two-sided Dunnett comparisons against control. The Figure 1 legend states that the P values shown for the F (2,13) ratio tests come from the two-sided Dunnett post hoc test. The omnibus F-test p-values recompute exactly from the printed F statistics, which indicates that the printed P values are omnibus values. If the printed values were post hoc Dunnett values, the omnibus recomputation would not be expected to match them. The methods quote used in each check is the Methods sentence above, which is the source of the one-way ANOVA specification.

Alternative families. The Methods also describe Newman-Keuls comparisons, Welch and Kruskal-Wallis tests, and repeated-measures ANOVA for other analyses. Those analyses print no F statistic in the seven checked tests, so they could not be recomputed from the printed values. The seven checked tests are all stated as one-way ANOVA, which is the family that produces the printed p-values.

Degrees of freedom. The df2 of 13 matches N = 16 across the one-way tests and the Table 1 group sizes. The kainate test with df2 of 11 matches its stated N = 14, which is 5 + 5 + 4. Neither df value suggests a sample-size mismatch.

Discrepancy at GPHN layer 2. The printed P of 0.8499 is not reproduced from the printed means and SEMs under the assumed group sizes, and the derived p-value is far from it. Summary-level rounding does not account for that difference. The paper does not state which cell or analysis step produced the printed value, and the data files were not opened. The discrepancy is recorded and does not change the significance decision.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN states only that seven printed one-way F statistics reproduce their printed p-values at the printed precision. It makes no finding about the biology, the excitatory to inhibitory ratio measurements, the immunolabeling intensity distributions, or the Welch, Kruskal-Wallis, repeated-measures, and Dunn comparisons. Those analyses print only P values or no statistic, so they cannot be recomputed deterministically from the paper. The Table 2 cross-check is reported but not counted, and it relies on an assumed group size of 5, 5, and 6 that the Table 2 caption does not state.

Supplementary Data 1, supplementary figures S1 and S2, the source data files, the linked GitHub repository, and the figure images were not opened. Figure values were taken only from printed legends and text. The R-squared statement was not checked. The sixteen supplementary files listed in the precheck were not retrieved.
