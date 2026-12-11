# Audit Report: Non-linear dimensionality reduction on extracellular waveforms reveals cell type diversity in premotor cortex.

- Work ID: `ml-pmc8452311`
- Track: `ml-compbio`
- DOI: `10.7554/elife.67490`
- PMCID: `PMC8452311`
- Journal: eLife (2021)

## Target Work & Canonical Source Anchors

The target article introduces WaveMAP, a three-step pipeline that applies UMAP to normalized, trough-aligned extracellular action-potential waveforms, clusters the resulting graph with Louvain community detection, and projects the clusters back to two dimensions. The authors apply it to 625 single units recorded in caudal dorsal premotor cortex of two male rhesus macaques during a red-green reaction-time discrimination task. The article reports eight waveform clusters, grouped into five narrow-spiking and three broad-spiking clusters. The canonical source is the PMC JATS XML record `pmc_pmc8452311`, cached locally with the digest shown in the scaffold anchor list.

Printed values used in this audit are the cluster counts given in parentheses in the Results text (n = 72, 78, 113, 43, 116, 80, 29, 94), the Gaussian mixture counts (n = 208, 269, 55, 93), the stated total of 625 neurons in the Figure 1E caption, and the printed percentages that accompany each count. The narrow-spiking subtotal (422) and broad-spiking subtotal (203) are derived by addition from the printed counts and are not printed in the article. The classifier accuracies of 91% and about 78% are printed in the text and were not recomputed, because the confusion matrices appear only as figure images, which were not read for this audit.

## Audited Claims & Verbatim Quotes

The audit tested the arithmetic linking the printed cluster counts to their printed percentages. The narrow-spiking set is described as "comprised ∼12%, ∼12%, ∼18%, ∼7%, and ∼19% (n = 72, 78, 113, 43, and 116) respectively of the total waveforms, for ∼68% of total waveforms." The broad-spiking set is described as "comprising ∼13%, ∼5%, and ∼15% (n = 80, 29, and 94) respectively and collectively ∼32% of total waveforms." The Gaussian mixture comparison is described as "broad-spiking (BS, ∼33%, n = 208), narrow-spiking (NS, ∼43%, n = 269), broad-spiking triphasic (BST, ∼9%, n = 55), and narrow-spiking triphasic (NST, ∼15%, n = 93)." The model selection sentence is "Louvain clustering with this resolution parameter of 1.5 identified eight clusters in total," which the audit used as the methods anchor for the cluster count.

## Deterministic Forensic Verification

Three contingency-kernel checks were run. Each check took the printed counts as cells, the stated total of 625 as the subject count, and the printed whole percentages with zero decimals as reported shares.

Check chk-1 covered the eight WaveMAP clusters. The counts sum to 625, matching the printed total. The derived shares are 11.52%, 12.48%, 18.08%, 6.88%, 18.56%, 12.80%, 4.64%, and 15.04%. Each rounds to the printed value (12, 12, 18, 7, 19, 13, 5, 15). The derived shares sum to 101 when rounded, which is the rounding effect the Figure 3 caption describes.

Check chk-2 covered the four Gaussian mixture classes. The counts sum to 625. The derived shares are 33.28%, 43.04%, 8.80%, and 14.88%, which round to 33, 43, 9, and 15. The printed shares sum to 100.

Check chk-3 covered the narrow-spiking and broad-spiking subtotals. The derived sums are 422 and 203, which total 625. The derived shares are 67.52% and 32.48%, which round to the printed 68% and 32%.

All three checks verified with no discrepancy at the printed precision. The methods anchor for each check is the sentence quoted above that fixes the eight-cluster solution. No p-value was recomputed. The Mann-Whitney U and Kolmogorov-Smirnov p-values in the Results text are printed without their test statistics, so they cannot be recomputed from the article.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram draws the printed cluster counts to one scale. The counts are printed; the percentages and subtotals are derived by division over 625. The diagram is a visual check of the arithmetic and makes no claim about cell types.

For the counterfactual, the Results text states that a resolution parameter of 2.0 produced seven clusters, with the two broad-spiking clusters 6 and 7 merged. Under that solution the merged broad cluster would contain 80 + 29 = 109 waveforms, which is 17.44% of 625 (derived). The text reports that this change did not materially alter the downstream analyses, but the counts for the alternative solution were not printed and so no further arithmetic was run on it.

The Gaussian mixture classes differ in composition from the WaveMAP clusters, with 208 and 269 waveforms in the broad and narrow classes against 203 and 422 in WaveMAP. The reported classifier accuracy for the four-class solution, about 78%, is printed in the text and was not recomputed. A sensitivity recomputation of the cluster percentages was therefore possible only for the printed counts.

## Falsification Checks & Alternative Explanations

For each check, the falsification field is the methods sentence that fixes the eight-cluster solution. A rounding explanation for any mismatch was tested first. None was needed, because every derived share lies within half a unit of its printed whole percentage.

A transcription explanation was tested by summing the counts. The counts sum exactly to the printed total of 625 in both the WaveMAP and Gaussian mixture solutions, so a single mistyped count would have to be offset by another mistyped count to leave the totals intact. This was not tested further.

A subset explanation was considered. The Results text says the stability analysis used random subsets of 10% to 90% of the data, and that the clusters reported were from the full dataset. The counts in the Results text refer to the full dataset, which the audit therefore assumed.

Other printed patterns were noted and not counted. The Results text gives both 625 neurons and 490 U-probe waveforms, and the article does not explain how the 490 relates to the 625. The Results text also reports that the authors pooled recordings across two monkeys, and per-animal counts were not printed, so the audit could not check the balance of the clusters across animals.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, and its scope is narrow. The three verified checks confirm that the printed cluster counts and percentages agree with one another at printed precision. They do not test the central scientific claims, which concern whether the clusters reflect cell types and how they relate to physiology, decision-related dynamics, and laminar position. Those claims depend on figure data, on the statistical tests whose statistics are not printed, and on expert judgment about cell classes.

The audit did not use the figure images, the supplementary information, the code repositories cited in the article, or the underlying recordings. The classifier accuracies and the confusion matrices were not recomputed. The Mann-Whitney U and Kolmogorov-Smirnov p-values in the Results text were not recomputed because their test statistics are not printed. No statement in this report concerns the investigators' intent or conduct, and the verdict should not be read as an assessment of the biological interpretation.
