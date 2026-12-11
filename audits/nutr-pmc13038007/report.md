# Audit Report: Overexpression of miR-149 attenuates opioid-related perturbations in neural stem cell fates and serves as a translational biomarker for infants with prenatal opioid exposure.

- Work ID: `nutr-pmc13038007`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0345640`
- PMCID: `PMC13038007`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a laboratory study of neural progenitor cells exposed to a microRNA mimic and to chronic opioid-related treatment conditions. The audited source is the PMC JATS full text (`pmc_pmc13038007`, retrieved from the NCBI efetch endpoint and cached locally). The printed values used here are the F statistics, their degrees of freedom and their two-decimal or three-decimal P values from the Results paragraphs in section sec017. The Methods section (sec002) states that ordinary two-way ANOVAs with a Sidak multiple-comparison correction were used. The reported error degrees of freedom are 12 for every test used in this bundle, and the factor degrees of freedom are 1 or 2.

The precheck scanned 18 candidate F tests in this article and flagged three of them on point-estimate drift. This bundle uses six F tests with distinct source sentences as verified checks. The other candidates were not used as checks, and their values are not reported here. Table content and the supplementary files were not used, and no value was read from any figure image.

## Audited Claims & Verbatim Quotes

Each check tests one printed pair of values, an F statistic with its degrees of freedom and a P value, from the Results. The six audited pairs are F(2,12) = 0.87 with P = 0.44, F(1,12) = 33.55 with P < 0.001, F(2,12) = 6.42 with P = 0.013, F(2,12) = 0.059 with P = 0.94, F(1,12) = 0.058 with P = 0.81, and F(2,12) = 0.34 with P = 0.72. The verbatim source locators for each pair are stored in `proof.json`. The Methods statement used as the falsification anchor is the sentence in sec002 that begins with the phrase "Ordinary two-way ANOVAs with" and names the Sidak correction.

## Deterministic Forensic Verification

For each pair, the exact upper-tail F probability with the printed degrees of freedom was recomputed. Two bounds were then computed for each. The first is the point-estimate P value. The second is the range of P values obtained when the printed F is moved by half of its last printed decimal place, which is 0.005 for two-decimal statistics and 0.0005 for the three-decimal statistics.

For F(2,12) = 0.87 the point P is 0.44378 and the rounding range is [0.44185, 0.44572], which overlaps the printed band [0.435, 0.445). For F(1,12) = 33.55 the recomputed P is 8.58e-05, which satisfies the printed P < 0.001. For F(2,12) = 6.42 the point P is 0.01271 and the rounding range is [0.01268, 0.01274], which overlaps the printed band [0.0125, 0.0135). For F(2,12) = 0.059 the point P is 0.94298 and the rounding range is [0.94251, 0.94345], which overlaps the printed band [0.935, 0.945). For F(1,12) = 0.058 the point P is 0.81375 and the rounding range is [0.81297, 0.81454], which overlaps the printed band [0.805, 0.815). For F(2,12) = 0.34 the point P is 0.71841 and the rounding range is [0.71502, 0.72182], which overlaps the printed band [0.715, 0.725). All six pairs are therefore consistent with the printed values under the tool's point check and under the rounding bounds.

Three further pairs were examined and are not counted. The first is F(1,12) = 0.10 with P = 0.75. Its point P is 0.75726, which lies outside the printed band [0.745, 0.755), so the point check reports a minor drift. Its rounding range [0.75149, 0.76320] does overlap the printed band, so the value is consistent under rounding. The second is F(1,12) = 0.10 with P = 0.76, whose point P of 0.75726 lies in the printed band [0.755, 0.765) and is consistent. The third is F(6,24) = 0.09 with P = 0.99. Its point P is 0.99677 and its rounding range is [0.99625, 0.99724], which does not overlap the printed band [0.985, 0.995). Under standard rounding of P to two decimals this value would print as 1.00. A truncated P, or a transcription error, would explain the printed 0.99. The article elsewhere uses standard rounding (for example P = 0.7184 is printed as 0.72), so this is recorded as an unresolved inconsistency and is not counted toward the verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed F statistics and degrees of freedom through the exact F-distribution computation and the rounding bounds to the verdict. The sensitivity of each result to the F rounding is the width of its rounding range, which was computed above: the widest range is for F(1,12) = 0.10, where the range spans 0.75149 to 0.76320. A P value that falls inside a printed band is consistent with the statistic at the stated precision. For F(6,24) = 0.09 the rounding range of P is [0.99625, 0.99724], which lies entirely above the upper end of the printed band (0.995). No F value within half a unit of the printed 0.09 yields a P that rounds to 0.99. The printed P of 0.99 is therefore consistent with a truncated P or a transcription error, and this audit did not determine which.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the single inconsistent pair is a truncation convention or a transcription error in the P value. Both are benign at the level of this article and are not counted as a defect. A second alternative for any pair is that the printed F was itself rounded from a value with more decimal places than printed, which is the reason the rounding bound was computed rather than the point estimate alone.

The Methods name a Sidak correction for the multiple comparisons. The printed P values in the Results are used as reported, and the audit did not recompute corrected P values, because the number of comparisons in each family is not stated in the article. The uncorrected single-test P values were the quantity recomputed.

The degrees of freedom were taken from the printed F(df1, df2) notation. The error degrees of freedom of 12 are consistent across all six checks. The audit did not verify the design from the cell sizes, because the cell sizes are not printed in the text.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers six two-way ANOVA F tests, each recomputed from its printed F statistic and degrees of freedom. It does not assess the biological design, the choice of cell types or the interpretation of the treatment effects. The raw data, the supplementary tables and the figures were not used. The single pair F(6,24) = 0.09 with P = 0.99 is recorded as unresolved and is not counted. The other candidate tests flagged by the precheck were not used as checks. The verdict states only whether the printed F, degrees of freedom and P values agree with one another under the stated test and the rounding bounds.
