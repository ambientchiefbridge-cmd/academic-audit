# Audit Report: Conserved cell types with divergent features in human versus mouse cortex.

- Work ID: `ml-pmc6919571`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-019-1506-7`
- PMCID: `PMC6919571`
- Journal: Nature

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6919571, retrieved from the NCBI E-utilities efetch endpoint and pinned by SHA-256 in the source snapshot (`e384d76dcc2272a2be527d7b3cbe5686289a2646bf9b59666f57ffad38b5a0da`). The snapshot lists this single JATS source. Precheck counted one table (Extended Data Table 1, donor information), 19 figures, and 8 supplement files. Only the JATS text and the printed table were used as checked sources. The supplement files and the figure images were not opened for this audit.

The paper is a single-nucleus RNA-seq atlas of the middle temporal gyrus of human cortex, compared against mouse cortex datasets. Nuclei were collected from eight donor brains. Of these, four are postmortem donors and four are neurosurgical donors, as listed in Extended Data Table 1. The editorial metadata gives a published date of 2019-08-21, and the version links point to a bioRxiv preprint (10.1101/384826).

The numeric content this audit could recompute is the set of nuclei totals: the quality-control total, its split by broad cell class, and its split by donor group. Those totals are the only inputs to the two checks in this bundle. The cell-type, marker, and cross-species results are not recomputable from the text and were not checked.

## Audited Claims & Verbatim Quotes

Claim A (Results, printed in text): the quality-control total and its split by broad class. The verbatim passage is "In total, 15,928 nuclei passed quality control, including 10,708 excitatory neurons, 4,297 inhibitory neurons, and 923 non-neuronal cells." The 15,928 total is printed in the text and again in figure legends.

Claim B (Results, printed in text): the split by donor group. The verbatim passage is "most from postmortem donors (n=15,206) and a minority (n=722)." The donor-level counts are also printed as a column ("Number of nuclei sampled") in Extended Data Table 1. The eight printed values are 6170, 1334, 7331, and 371 for the four postmortem donors, and 97, 197, 220, and 208 for the four neurosurgical donors.

Claim C (Results, printed in text): the core and intermediate nuclei from the reliability analysis. The verbatim passage is "We define 14,204 core nuclei and 1,399 intermediate nuclei." This claim is not counted as a check; it is discussed under the falsification section because its sum does not equal the QC total.

## Deterministic Forensic Verification

Two checks were run with the `supplement_conservation` kernel in `denominator_conservation` mode. Both are count-sum conservation checks with no printed percentages involved.

- chk-1 (class split): main total 15,928; subgroup counts 10,708 + 4,297 + 923; declared missing or excluded 0. The subgroup counts are printed in the text. Their sum, 15,928, is derived and matches the printed total exactly. Result: consistent.
- chk-2 (donor split): main total 15,928; subgroup counts 15,206 + 722; declared missing or excluded 0. The subgroup totals are printed in the text. The Extended Data Table 1 row sums are derived: postmortem rows give 6,170 + 1,334 + 7,331 + 371 = 15,206, and neurosurgical rows give 97 + 197 + 220 + 208 = 722. Result: consistent.

Integer counts carry no rounding, so the bounds for these two checks are zero: any change of one nucleus in any printed count would make the sum differ from the printed total.

Printed percentages were checked by hand and are not counted as checks. The paper states 1,345 of 1,399 intermediate nuclei (96.1%) and 1,220 of 1,399 (87.2%). Derived values are 96.14% and 87.21%. The printed rounding bound for 96.1% is [96.05, 96.15), which contains 96.14. The printed rounding bound for 87.2% is [87.15, 87.25), which contains 87.21. Both reproduce at printed precision. Two further ratios, 3,382 of 14,551 (printed as 23%) and 9,748 of 14,551 (printed as 67%), derive to 23.24% and 66.99%, which also reproduce at printed precision. The denominator 14,551 is printed in a figure legend and was read from the legend text, not from the figure image.

Derived shares from the chk-1 and chk-2 counts are not printed in the paper and were not counted: excitatory 67.23%, inhibitory 26.98%, non-neuronal 5.79%, postmortem 95.47%, and neurosurgical 4.53%.

The type-count arithmetic also reproduces: 45 inhibitory, 24 excitatory, and 6 non-neuronal types sum to 75, and 45 + 24 = 69 neuronal types. These are category counts rather than nucleus counts and are not counted.

Result: two substantive checks, both consistent. The verdict meets the two-check minimum for a clean verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the class split, a change of a single class count by one nucleus, with the other two unchanged, would make the subgroup sum 15,927 or 15,929 against the printed total of 15,928. For the donor split, a change of the 722 neurosurgical total to 721 or 723 would break chk-2 in the same way. Because the counts are integers and no rounding is applied, the sensitivity bound is exactly one nucleus.

The core and intermediate counts do not reconcile to the QC total. The printed values 14,204 and 1,399 sum to 15,603 (derived), which is 325 fewer than 15,928 (derived gap, about 2.0 percent of the total). The text does not state where the 325 nuclei are assigned. This gap is written here as a discrepancy and is not counted as a check, because the reliability analysis may use a different analysed set and the text does not say so either way.

The text also reports three donor-specific clusters from neurosurgical donors (n=95 nuclei), and the methods describe donor-specific clusters as excluded. The text does not say whether those 95 nuclei are inside or outside the 15,928 total, so the exclusion is noted here and is not part of chk-1 or chk-2. No figure images were read for any count, so no value in this report comes from a figure image. The 14,551 denominator used in the ratio checks came from a figure legend.

## Falsification Checks & Alternative Explanations

Alternative one: the 15,928 total could describe nuclei before a later exclusion, so the analysed set would differ from the QC set. The class split and the donor split both sum to 15,928 exactly, so the two splits describe the same set. This alternative is not excluded for the analysed set, which the text does not state.

Alternative two: a transcription error in Extended Data Table 1. The eight donor rows are distinct in ID and count, and no row is duplicated. Their sums reproduce the donor-group totals printed in the text, which makes a single-cell transcription error in the counts unlikely.

Alternative three: the 325-nucleus gap between the core plus intermediate nuclei and the QC total is a set of unassigned nuclei. The text does not say so. This is not resolved by the available text.

Reading the donor table row by row found no repeated rows or copied value tuples.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two count-conservation checks. It is limited to the arithmetic of the quality-control total and its splits. It does not assess the clustering, the marker genes, the cross-species matching, the expression-divergence results, or the validation experiments.

The paper does report inferential tests: the methods describe unpaired two-tailed t-tests with Holm-Sidak correction for the human versus mouse in situ comparisons, and one figure legend gives df = 20 with significance stars. No t statistic or exact p-value is printed, so none of these tests could be recomputed, and no t, F, or chi-square test was checked. A single two-sample comparison with n = 3 specimens per group would have df = 4 (derived). The printed df = 20 equals five comparisons of 4 df each (derived), which is what a t-test using a variance pooled across comparisons would give; the paper does not state the pooling, so the df is noted and not counted.

The eight supplement files and the 19 figure images were not used. The GitHub repositories listed in the editorial metadata were not fetched. The verdict therefore reflects only what the JATS text and the donor table state.
