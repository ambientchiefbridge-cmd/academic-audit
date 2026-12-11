# Audit Report: Phosphorylation of the Translation Initiation Factor eIF2α Increases BACE1 Levels and Promotes Amyloidogenesis

- Work ID: `alzh-pmc2667382`
- Track: `alzheimers-neuro`
- DOI: `10.1016/j.neuron.2008.10.047`
- PMCID: `PMC2667382`
- Journal: Neuron

## Target Work & Canonical Source Anchors

- `pmc_pmc2667382` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2667382&retmode=xml` (SHA-256: `eadf69cf3cd1e3ec56b6bc1192d59eca1f869bb90b6e1e81330072c00a88997a`)

The target is a 2008 Neuron article (DOI 10.1016/j.neuron.2008.10.047; PMCID PMC2667382) reporting that phosphorylation of eIF2 alpha increases BACE1 levels and amyloidogenic processing in cultured cells, primary neurons, Tg2576 and C57/BL6 mice, and human post-mortem cortex. The cached JATS XML contains eight figures, all with legends, no tables, and no supplementary files in the S3 manifest. Figure images were not cached, so all immunoblot densitometry, percent-of-control values, and figure-only p-values are outside what this audit could read. The article date is recorded as 2008-12-01 in the bundle metadata and as 2008-12-26 in the precheck editorial metadata; that difference is noted and not counted.

## Audited Claims & Verbatim Quotes

The text reports primary neuron Abeta40 values from the ELISA in Figure 4F: "CON = 13.25 ± 0.33 ng Aβ40/mg protein; 50μM Sal = 15.88 ± 0.63, p < 0.05; 80μM Sal = 27.19 ± 1.61, p < 0.01." The Figure 4F legend gives the group size as "(CON; n=4; *, p<0.05; **, p<0.01; mean ± SEM)". The Methods state the test: "Statistical significance between means of experimental and control groups was determined using the two-tailed t-test" and that data are "means ± standard errors of the mean (SEMs...)".

The Tg2576 brain comparisons in Figure 5D are reported as "VEH = 9.10 ± 1.30 ng Aβ40/mg protein, 2DG = 13.15 ± 1.94, 3NP = 15.56 ± 3.75" with the statement that the values "did not reach statistical significance" in the Figure 5D legend. The legend gives the group size as "8-9 mice/group" for Figure 5. The immunoblot increases (for example, "~150% of control, p < 0.05" for Figure 4) are reported as relative values with p-values and were not verified.

## Deterministic Forensic Verification

Two checks were run, and both returned REPRODUCED_CLEAN. Each check recomputes a two-tailed Student t statistic from the printed means and SEMs and compares the resulting p-value with the printed significance threshold. The inputs are printed values, the group size of four is read from the Figure 4F legend, and the t statistic and degrees of freedom are derived.

The derivation is as follows. With equal group sizes of four, the pooled Student t reduces to the difference of means divided by the square root of the sum of the squared SEMs, because the standard deviation is the SEM multiplied by the square root of four and the pooled variance cancels that factor. For the 50 μM comparison, the difference is 15.88 minus 13.25, which is 2.63, and the square root of 0.33 squared plus 0.63 squared is 0.7112, giving a derived t of 3.698 on 6 degrees of freedom. The derived two-tailed p-value is 0.0101, and its range under two-decimal rounding of the printed means and SEMs is 0.0095 to 0.0107. The printed threshold p < 0.05 is reproduced.

For the 80 μM comparison, the difference is 27.19 minus 13.25, which is 13.94, and the square root of 0.33 squared plus 1.61 squared is 1.6430, giving a derived t of 8.482 on 6 degrees of freedom. The derived two-tailed p-value is 0.00015, with a rounding range of 0.00014 to 0.00015. The printed threshold p < 0.01 is reproduced.

The Welch and Student statistics coincide here because the two groups have equal size. The Figure 5D comparisons were not counted as checks because the legend gives a group size of 8 or 9 without a fixed value, and the text gives no p-value to compare. For reference, a Student t computed on the Figure 5D vehicle and 3NP values gives t of 1.628 and p of 0.126 at n = 8 and 0.123 at n = 9, consistent with the printed statement that the difference did not reach significance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two dependencies of the verdict. The printed means and SEMs and the Figure 4F legend group size feed the derived t statistics, and the derived p-values are compared with the printed thresholds.

The first sensitivity question is the group size. The legend states n = 4, and the audit treats that value as the number of independent units in each group. Recomputed p-values for the 50 μM comparison are 0.0209 at n = 3, 0.0101 at n = 4, and 0.0061 at n = 5. For the 80 μM comparison they are 0.00106 at n = 3, 0.00015 at n = 4, and 0.00003 at n = 5. The printed decisions hold across that range.

The second sensitivity question is the meaning of the plus-minus symbol. The Methods state that the values are SEMs. If the values were instead standard deviations, the SEMs would be the printed values divided by the square root of four, and the derived t statistics would double. Under that reading the 50 μM comparison gives t of 7.396 (p of 0.0003), and the 80 μM comparison gives t of 16.964 (p below 0.000003). The decisions would be unchanged, and both printed thresholds would be met with more margin, so the reported conclusion does not depend on the choice.

The fold-change statements in the Discussion are recomputed from the printed means for reference. The 80 μM value is 2.05 times the control value, which matches the text's "~2-fold over control". The 50 μM value is 1.20 times control. The Figure 5D means give a 3NP to vehicle ratio of 1.71 for Abeta40, and the Figure 5E plaque means give a 3NP to vehicle ratio of 1.73, which the text describes as nearly two-fold. These ratios are derived and were not counted as checks.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the test was a paired or non-Student test. The Methods state a two-tailed t-test, and with equal group sizes a Welch test yields the same statistic, so the alternative does not change the result. A paired test would require pairing information that the paper does not describe, so the verdict is restricted to the two-sample reading.

The second alternative explanation is that the printed values are SD rather than SEM. This is addressed in the sensitivity analysis above. The reading in the Methods is SEM, and the SD reading would only strengthen the printed significance.

The third alternative explanation is that the replicate unit is a culture well or a culture preparation rather than an independent experiment. The legend does not specify that unit, so the derived p-values are conditional on the stated group size of four being independent units. If the effective unit were smaller, the p-values would be larger; the printed thresholds would then be at risk, and that is the reason the n = 3 sensitivity values are reported.

The paper does not report a multiple-comparison adjustment across the control comparisons in Figure 4F. The two checks use the per-comparison threshold printed in the text and do not apply any adjustment.

The automated citation-integrity lookup returned an HTTP 400 error with zero references checked, so no citation finding is made. The automated NHST scan reported zero candidate statistics because the printed statistics are in running text rather than tables; the two checks above were selected by reading that text directly.

## Limitations & Scope of Verdict

The verdict is restricted to two printed significance statements for Abeta40 in the Figure 4F panel, recomputed from printed means, SEMs, and the legend group size. It does not verify the immunoblot densitometry, the percent-of-control values, the mRNA results, the Tg2576 or C57/BL6 brain results, the 5XFAD results, the human post-mortem comparisons, or the correlation p-values in Figure 7. The figure images and raw data for those panels are not in the cached material, and the Figure 7 correlation p-values cannot be recomputed because the correlation coefficients are not printed in the text. The Figure 5D comparisons were not counted as checks because their group sizes are given only as a range. The verdict meets the two-check minimum for a clean reproduction, and it should be read as narrow in scope: two comparisons from one panel, with the group size taken from the legend. No statement is made about the biological interpretation, the mechanism of eIF2 alpha phosphorylation, or the relevance of the 2008 findings to current work.
