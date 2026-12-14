# Audit Report: Toward federated large language models in medicine: a parameter-efficient framework for privacy-preserving, multi-institutional adaptation.

- Work ID: `ml-pmc13816988`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-026-03064-9`
- PMCID: `PMC13816988`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13816988` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13816988&retmode=xml` (SHA-256: `36f92509ee5ce545cfcc0e2724f3cc29fbd202ef90c895fb2f9a19968a39fd24`)

The target paper proposes Fed-MedLoRA and Fed-MedLoRA+, federated low-rank adapter training for large language models used for clinical information extraction. Named entity recognition (NER) and relation extraction (RE) are evaluated on five clinical note corpora: MIMIC-III, MTSamples, UTP, I2B2, and a Yale New Haven Health (YNHH) case study of 291 sentences. The main text contains eleven tables and three figures. The cached source is the main-text PMC JATS XML record listed above, and its hash matches the snapshot.

This audit uses Table 7 (the YNHH new-site evaluation, with precision, recall and F1 for each model) and Table 8 (the error-category counts from 200 sampled NER errors). No figure image was read. The supplementary material (S2.1 and S3.1) was not retrieved, so no supplementary value is used. Table 1 totals were used only for a derived consistency note, and no check depends on them.

## Audited Claims & Verbatim Quotes

The evaluation definition for strict matching is stated in the Methods: "Strict match: for NER, a true positive requires exact span and entity type match; for RE, this further requires the correct entity pair and relation type." The lenient definition follows it: "Lenient match: for NER, a true positive requires overlapping spans and correct entity type."

Table 7 prints the YNHH results. The rows used are: "Fed-MedLoRA + (ours) 0.720 0.764 0.681 0.809 0.867 0.758" (two-site, Fed-MedLoRA+), "Centralized (upper bound) 0.733 0.755 0.711 0.858 0.858 0.859" (three-site, Llama-3.1-8B-Instruct), and "Centralized (upper bound) 0.732 0.778 0.690 0.823 0.881 0.772" (two-site, Llama-3.1-8B-Instruct).

The Table 8 caption and text state that "a single instance may contain multiple error types, the categories are not mutually exclusive, and the reported frequencies do not sum to 100%". The text reports "boundary/span errors were the most common failure mode (90/200, 45.0%), followed by false negatives (72/200, 36.0%), type confusion (34/200, 17.0%)".

## Deterministic Forensic Verification

Four substantive checks were run. Precision and recall were taken as printed. F1 was recomputed as 2PR / (P + R). The rounding bounds for each F1 value were computed by taking P and R each within half a unit of the third decimal place and evaluating F1 at the corners of that box.

Check chk-1 (stem_metrics_forensics, classification_metric_algebra) covers the two-site Fed-MedLoRA+ strict row. With P = 0.764 and R = 0.681, the derived F1 is 0.7201, and its rounding bounds are 0.7196 to 0.7206. The printed F1 of 0.720 has a rounding interval of 0.7195 to 0.7205, and the two intervals overlap.

Check chk-2 (stem_metrics_forensics, classification_metric_algebra) covers the three-site Llama-3.1-8B-Instruct centralized strict row. With P = 0.755 and R = 0.711, the derived F1 is 0.7323, and its rounding bounds are 0.7318 to 0.7328. The printed F1 of 0.733 has a rounding interval of 0.7325 to 0.7335, and the two intervals overlap over 0.7325 to 0.7328. The centre of the derived value is 0.066 point below the printed value, which is below the 0.2 point threshold.

Check chk-3 (stem_metrics_forensics, classification_metric_algebra) covers the two-site Llama-3.1-8B-Instruct centralized lenient row. With P = 0.881 and R = 0.772, the derived F1 is 0.8229, with rounding bounds of 0.8224 to 0.8234. The printed F1 of 0.823 has a rounding interval of 0.8225 to 0.8235, and the intervals overlap.

Check chk-4 (contingency) tests the seven percentages in Table 8 against their counts out of 200. The derived percentages are 90/200 = 45.0%, 72/200 = 36.0%, 34/200 = 17.0%, 18/200 = 9.0%, 16/200 = 8.0%, 9/200 = 4.5%, and 5/200 = 2.5%. Each matches the printed value exactly at the printed precision. Because the categories are declared non-exclusive, the counts were not required to sum to 200. The counts sum to 244, which is consistent with the stated multi-label coding.

Two derived consistency notes were computed but not counted as checks. The entity-count total rows in Table 1 reconcile by column. Summed by corpus over training and testing splits, the entity totals are 12,586 (MIMIC-III), 10,802 (MTSamples), 14,473 (UTP), 3,849 (I2B2) and 488 (YNHH), which sum to 42,198, the total printed in the text. The printed relation totals for the three training columns and three testing columns, plus the I2B2 column, sum to 41,570, also matching the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the evaluation path that the printed results describe: each site trains locally, only adapter parameters are exchanged, and the resulting model is scored on external test sets and on the YNHH case study. It is a schematic and does not model a counterfactual.

No defect check was confirmed, so no counterfactual summary is written. The sensitivity statements here are the rounding bounds stated above. A printed F1 is treated as reproduced when the interval recomputed from the printed precision and recall overlaps the printed rounding interval. Under that rule, all three F1 checks pass. The largest centre deviation among the three F1 checks is 0.066 point, which is below the 0.2 point threshold that separates a counted discrepancy from a note.

## Falsification Checks & Alternative Explanations

Table 4 does not agree with Table 3 or Table 10 for the Llama-3.1-8B-Instruct three-site RE values. Table 4 prints Fed-MedLoRA RE strict F1 of 0.737, 0.739 and 0.890 for MIMIC-III, MTSamples and UTP, and Fed-MedLoRA+ values of 0.752, 0.736 and 0.894. Table 3 and Table 10 print the Llama-3.1-8B-Instruct values as 0.744, 0.759 and 0.916 (Fed-MedLoRA) and 0.771, 0.762 and 0.913 (Fed-MedLoRA+). The Table 4 values instead match the DeepSeek-R1-Distill-Llama-8B rows in Table 3. This is a cross-table mismatch and is not a within-table duplicate row, so it is recorded here as a discrepancy and not counted.

The Discussion describes the DeepSeek-R1-Distill-Llama-8B single-site baseline as 0.589 and Fed-MedLoRA+ as 0.831 on NER. In Table 2 those two values are the RE strict MIMIC-III entries. The corresponding NER entries are 0.797 and 0.845. This is a label discrepancy in the text and is not counted.

The zero-shot rows in Table 7 are identical for the two-site and three-site experiments. Zero-shot inference involves no federated training, so identical values are an expected consequence of the design and are not treated as a copied row. The Table 1 relation row for Temporal has seven printed values for eight columns, so its column alignment cannot be fixed from the extracted text. No value from that row was used.

Alternative explanations for the reproduced F1 values are limited to arithmetic. The printed precision and recall are internally consistent with the printed F1 values, so the reported summaries cannot be explained by a transcription error in the F1 column. Whether the external-site gains reflect the federated method itself, the choice of baselines, or the annotation differences among sites is outside what a recomputation can test.

## Limitations & Scope of Verdict

The verdict covers four checks: three F1 recomputations from printed precision and recall in Table 7, and one percentage reproduction in Table 8. Predictions, gold labels, and model checkpoints were not available, so the precision and recall values were not recomputed from predictions. Bootstrap means with standard deviations in Tables 2 to 6 and 9 to 11 were not recomputed, and no Wilcoxon p-value was recomputed. The supplementary material was not retrieved, and the three figures were not read as images. The verdict is limited to the four checks listed above.
