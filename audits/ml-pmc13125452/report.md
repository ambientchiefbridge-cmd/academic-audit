# Audit Report: Synthetic data-driven deep learning for label-free autonomous atomic force microscopy.

- Work ID: `ml-pmc13125452`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-026-70421-3`
- PMCID: `PMC13125452`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc13125452` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13125452&retmode=xml` (SHA-256: `8e782c531c00e4704670cf5c8453da114087dd56d4caf44d9ea7cf2c762f39ba`)

The target is a 2026 Nature Communications research article. It introduces SimuScan, a framework that generates synthetic atomic force microscopy (AFM) images, trains three detection or segmentation models (YOLOv8, U-Net and Mask R-CNN) on those images, and evaluates the models on experimental AFM scans with manual annotations. The JATS metadata gives a received date of 2025-09-26, an acceptance date of 2026-02-26 and a publication date of 2026-03-10. Crossref links a Research Square preprint (10.21203/rs.3.rs-7724735/v1). Precheck found one table, seven figures and three supplement files. No retraction, expression of concern or published correction was flagged. The supplementary files were not parsed in this run.

## Audited Claims & Verbatim Quotes

Table 1 reports global precision, recall and F1 score for each model on two blocks, nanostructures and bacteria. The table footnote states: "Global object-level precision, recall, and F1-score summarize overall detection reliability and missed-object rates." The printed global rows used as inputs are:

- Nanostructures: "Global Precision 0.91 0.89 0.98 Recall 0.98 0.97 0.81 F1-score 0.94 0.93 0.89", with columns YOLOv8, U-Net and Mask R-CNN in that order.
- Bacteria: "Global Precision 0.81 0.86 0.80 Recall 0.93 0.88 0.79 F1-score 0.87 0.87 0.80", with the same column order.

The Results text states that a YOLOv8 model trained on synthetic AFM data achieved more than 90% classification accuracy on overview scans. Table 1 prints no accuracy value, so this statement has no printed counterpart in the table and was not compared with any cell. The global precision of 0.91 is a different quantity and was not treated as the same figure.

## Deterministic Forensic Verification

Rows run: 6 of 6. Each row is one precision, recall and F1 triplet from Table 1. Rows sealed: 6, as checks `chk-t1-nano-yolov8-prf1`, `chk-t1-nano-unet-prf1`, `chk-t1-nano-maskrcnn-prf1`, `chk-t1-bact-yolov8-prf1`, `chk-t1-bact-unet-prf1` and `chk-t1-bact-maskrcnn-prf1`. The kernel was `stem_metrics_forensics` in mode `classification_metric_algebra` with `decimals` 2 and `is_percent` false. The kernel tolerance is max(0.008, 0.6 x 0.01) = 0.008. Each check recomputes F1 = 2PR/(P+R) from the printed precision and recall and compares the result with the printed F1.

Printed values are from Table 1. The recomputed F1 values, rounding ranges and differences are derived by this audit. The rounding range takes each printed precision and recall plus or minus 0.005 and evaluates F1 at the four corners. F1 increases in both arguments, so the corners give the extremes. No value was read from a figure image.

| Block | Model | Printed P | Printed R | Printed F1 | Recomputed F1 | Rounding range of recomputed F1 | Recomputed minus printed |
|---|---|---|---|---|---|---|---|
| Nanostructures | YOLOv8 | 0.91 | 0.98 | 0.94 | 0.94370 | 0.93870 to 0.94871 | +0.00370 |
| Nanostructures | U-Net | 0.89 | 0.97 | 0.93 | 0.92828 | 0.92327 to 0.93329 | -0.00172 |
| Nanostructures | Mask R-CNN | 0.98 | 0.81 | 0.89 | 0.88693 | 0.88188 to 0.89197 | -0.00307 |
| Bacteria | YOLOv8 | 0.81 | 0.93 | 0.87 | 0.86586 | 0.86084 to 0.87089 | -0.00414 |
| Bacteria | U-Net | 0.86 | 0.88 | 0.87 | 0.86989 | 0.86488 to 0.87489 | -0.00011 |
| Bacteria | Mask R-CNN | 0.80 | 0.79 | 0.80 | 0.79497 | 0.78997 to 0.79997 | -0.00503 |

All six rows pass the kernel. In every row the rounding range of the recomputed F1 overlaps the printed F1 interval (printed value plus or minus 0.005). No row produced a discrepancy, so no FINDING_CONFIRMED check was sealed.

Rows that sit near a threshold:

- Bacteria, Mask R-CNN: the recomputed centre value 0.79497 would print as 0.79, not 0.80. The printed 0.80 is reached only at the upper corner of the rounding range (precision 0.805 and recall 0.795 give 0.79997). The row is consistent with the printed values, but only at the edge of the range.
- Bacteria, YOLOv8 (difference 0.00414) and Nanostructures, YOLOv8 (difference 0.00370): both differences are below the printed half-unit of 0.005 but close to it.

Discrepancies seen but not sealed: none. The following items were not tested, with reasons:

- AP@0.5 and IoU values for each feature class: no kernel mode tests detection AP or IoU against printed values.
- The 90% classification accuracy statement in the Results text: Table 1 prints no accuracy, so no kernel check applies.
- The 70%, 20% and 10% dataset split: percentages only, with no subset counts printed.
- Supplementary Figs. S11 and S12: supplementary files were not parsed in this run.
- The SimuScan-AFMtools code repository, the ultralytics dependency and the three Zenodo deposits: not executed or fetched.

Verdict: REPRODUCED_CLEAN, resting on six substantive checks. Each check recomputes a printed statistic from two other printed values, so I counted each as substantive. The kernel tolerance of 0.008 is wider than the printed half-unit, so these checks would not detect a printed F1 that differs from the implied value by less than about 0.008.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

F1 is the harmonic mean of precision and recall, so a printed F1 is fixed by the printed precision and recall up to rounding. For each row, the rounding bounds were derived by this audit as described above. Using the centre values, the largest absolute difference between recomputed and printed F1 is 0.00503 (Bacteria, Mask R-CNN). That difference is at the half-unit of the printed F1 and is the only row whose centre value would round to a different printed digit. Under the rounding bounds, it is still consistent.

No alternative value was needed to reproduce the printed F1 in any row, so no counterfactual value is proposed. The bounds are sensitivity limits for the printed numbers, not evidence that any printed number is wrong.

## Falsification Checks & Alternative Explanations

- Macro averaging: a per-class average of F1 scores would not in general satisfy the harmonic relation with global precision and recall. The footnote defines the printed F1 as a global object-level score, and all six rows satisfy the relation within rounding. This is consistent with the stated definition.
- Truncation instead of rounding: if the printed values were truncated, each true input could lie up to 0.01 above the printed value. That alternative was not run because it was not needed to clear any row, and no row failed under half-unit rounding.
- Different denominators or averaging across the two blocks: not applicable, since each check uses one model and one block.
- Table 1 AP and IoU values, text accuracy claim and split percentages: untested, as listed above. Their absence does not affect the six F1 checks.

Precheck raised no prior-scrutiny notice for this work, so none is recorded in `proof.json`.

## Limitations & Scope of Verdict

The verdict covers six printed precision, recall and F1 triplets from Table 1 and nothing else. It states that those printed values agree with one another within rounding. It does not assess whether the synthetic-data method generalizes, whether the experimental test set is independent of the training data, whether the figure panels match the table, or whether the AP and IoU values are correct. The kernel tolerance of 0.008 limits the power of these checks, as stated above. The supplementary files, code repositories and data deposits were not run. This audit executed no model and used no raw data.
