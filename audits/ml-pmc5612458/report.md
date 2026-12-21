# Audit Report: MRIQC: Advancing the automatic prediction of image quality in MRI from unseen sites.

- Work ID: `ml-pmc5612458`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pone.0184661`
- PMCID: `PMC5612458`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5612458` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5612458&retmode=xml` (SHA-256: `88a7de8034635a210b70a51eced33483fbed94f7e5f6e2414cbd176887e9515f`)

The paper (Esteban et al., PLoS ONE, 2017) trains a random forests classifier to label T1-weighted MRI scans as exclude, doubtful or accept. Training uses the ABIDE dataset (17 sites, 1102 listed images, of which 1101 were used according to the Results text). The held-out test set is DS030 (265 images). The paper's precheck found 4 tables, 7 figures and one supplement file. No retraction, Expression of Concern or PubPeer notice was flagged by precheck. Every quoted passage and table cell in this report comes from the cached canonical JATS XML, checked by `desk.py quote`.

## Audited Claims & Verbatim Quotes

The main quantitative claim is the held-out evaluation in Table 4. The Results text states: "The evaluation on DS030 is summarized on Table 4 , and shows an AUC of 0.707, and ACC = 76% ( p = 0.001)." The Table 4 body reads: "accept 0.77 0.95 0.85 180 10 190 exclude 0.68 0.28 0.40 54 21 75 avg / total 0.74 0.76 0.72 234 31 265" (column order: precision, recall, F1, support, predicted accept, predicted exclude; the support column and the predicted-column totals are read together with the printed class balances).

A second text claim gives the class balance of DS030: "Balances for DS030 are 75/145/45 (28%/55%/17%)." The methods paragraph used as the falsification anchor reads: "Additionally, we report the classification accuracy (ACC) as implemented in scikit-learn."

The audited claims are therefore: (a) the precision, recall and F1 for each label in Table 4; (b) the overall accuracy of 76 percent; (c) the support and predicted-column totals (190, 75, 234, 31, 265); and (d) the DS030 balance percentages, which were checked by hand arithmetic and not run as a kernel check.

## Deterministic Forensic Verification

Three substantive kernel checks were run and are listed in `proof.json` as chk-1, chk-2 and chk-3. All three return REPRODUCED_CLEAN.

- chk-1 (`stem_metrics_forensics`, `classification_metric_algebra`, accept as positive class): counts TP 180, FP 54, TN 21, FN 10 from Table 4. Printed accuracy 0.76, precision 0.77, recall 0.95, F1 0.85, decimals 2. Recomputed values are accuracy 0.7585, precision 0.7692, recall 0.9474 and F1 0.8491. All four match within the kernel tolerance.
- chk-2 (`stem_metrics_forensics`, `classification_metric_algebra`, exclude as positive class): counts TP 21, FP 10, TN 180, FN 54. Printed precision 0.68, recall 0.28, F1 0.40. Recomputed values are precision 0.6774, recall 0.2800 and F1 0.3962. All three match.
- chk-3 (`contingency`): table [[180, 10], [54, 21]] with printed row totals 190 and 75, printed column totals 234 and 31, and stated N 265. Computed margins are 190, 75, 234, 31 and grand total 265. All match.

Rows run: 3. Rows sealed: 3 (routine verify ok: true). Rows released: 0.

Values I derived but did not count as separate checks: the weighted averages in the Table 4 avg/total row recompute to precision 0.7432 (printed 0.74), recall 0.7585 (printed 0.76) and F1 0.7209 (printed 0.72). The naive all-accept baseline accuracy is 190/265 = 0.717, which matches the text's "72%". The DS030 balance 75 + 145 + 45 = 265 with percentages 28.3, 54.7 and 17.0 (printed 28, 55, 17), which matches. The ABIDE rating balance 337 + 352 + 412 = 1101 with percentages 30.6, 32.0 and 37.4 (printed 31, 32, 37) also matches. These are arithmetic on printed or derived counts and were not counted toward the verdict.

Discrepancy recorded but not counted: Table 3, row 1 (outer 10-Fold, inner 5-Fold). The printed ABIDE ACC is 83.75 and the printed DS030 ACC is 75.7, so the derived bias is 83.75 - 75.7 = 8.05 (rounding bounds 8.00 to 8.10). The printed bias cell is 7.0. The mismatch is about 1.0 point. Under the 2 x half-unit rule for a one-decimal column (0.1 point), this row would be flagged. Because the other cells of the same row contradict this single cell, it is treated as a single-cell discrepancy, so it is recorded here and not placed in `checks`. The AUC bias in the same row (0.87 - 0.68 = 0.19) matches.

Rows near a threshold: Table 3 row 2 ACC bias derives to 4.93 against a printed 5.0 (difference 0.07, under 0.1). Table 3 row 3 derives to -0.24 against a printed -0.2 (difference 0.04). Table 3 row 4 derives to -1.39 against a printed -1.4 (difference 0.01). Table 4 exclude-class F1 derives to 0.3962 against a printed 0.40 (difference 0.0038, within the 0.005 half-unit). Those rows were not sealed as findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 3 row 1 bias cell, the printed value 7.0 would be consistent with the printed DS030 ACC if the ABIDE ACC were about 82.7 (75.7 + 7.0), or with the printed ABIDE ACC if the DS030 ACC were about 76.75 (83.75 - 7.0). Neither value is printed. These are derived values; no alternative aggregation in the paper was found that produces 7.0 from the printed cells.

For the Table 4 counts, each single held-out image changes the accuracy by 100/265 = 0.38 percentage points. The printed 76 percent accuracy is consistent with the counts (201 of 265 correct, 75.85 percent). Each single image changes the accuracy by 0.38 points, so a one-image reading error would not change the rounded 76 percent. The accuracy of the Table 3 configuration LoSo / 10-Fold (DS030 ACC 77.0) differs from the Table 4 model accuracy (75.85 percent). The paper does not state which Table 3 configuration produced the Table 4 model, so this is noted as a cross-table difference of about 1.2 points and was not counted.

Values in this report are labelled as follows. Printed values are those read directly from the JATS table cells or text. Derived values are those computed by me from printed counts. No value was read off a figure image. The text values for the ghost-artifact-removed subset (AUC/ACC 0.83/87 percent, exclude sensitivity 0.46) appear only in the Results text without a table, so they could not be recomputed and were not tested.

## Falsification Checks & Alternative Explanations

For chk-1 through chk-3, the alternative reading considered was that the Table 4 rows might be a three-class matrix rather than the binarized one. The text states that the "doubtful" and "accept" labels were merged into one "good" label for the binarized analysis, and the support totals 190 and 75 equal 145 + 45 and 75 from the DS030 balance sentence. The binary reading therefore reconciles, and it is the one tested.

Whole-row duplication was checked for Table 3 and Table 4 and none was found. The positive class was varied (accept and exclude), and both were tested. No alternative denominator changes the Table 4 margins.

For the Table 3 bias cell, the alternatives considered were a different ACC definition, a different aggregation across folds, and a rounding of the source values. None of these was disclosed by the paper, and none reproduces the printed 7.0 from the printed ABIDE and DS030 ACC values in the same row. The cell was therefore left as an uncounted discrepancy, consistent with treating a single cell that its own row contradicts as a non-finding.

The ghosting-artifact paragraph states that the artifact appears in "∼18%" of test images, while the Figure 7 caption describes ghosting as present in "more than 20%" of images shown in the red boxes. These statements may refer to different subsets, and the difference was not counted.

## Limitations & Scope of Verdict

The verdict covers only the printed contents of Table 4, the printed contents of Table 3, and the text sentences quoted above. The per-image predictions, the labels in the supplementary S1 File, and the released code were not retrieved, so no check on individual predictions or the full labelled dataset was possible. The Table 3 row 1 bias cell is an uncounted discrepancy, and this verdict does not treat it as a finding. The verdict REPRODUCED_CLEAN means that the three checks listed above passed within the kernel tolerance. It does not assess the validity of the study design, the labelling protocol, or the generalization claims beyond what the printed numbers can test.
