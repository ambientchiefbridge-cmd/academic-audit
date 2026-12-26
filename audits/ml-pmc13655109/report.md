# Audit Report: Semi-automatic mask guidance enhances 3D tumor segmentation in medical imaging.

- Work ID: `ml-pmc13655109`
- Track: `ml-compbio`
- DOI: `10.1038/s43856-026-01735-y`
- PMCID: `PMC13655109`
- Journal: Communications medicine

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central full-text XML for PMC13655109. The paper reports a CNN-based semi-automatic segmentation model (SAMG) with guidance masks, evaluated on four CT cohorts (MSD-liver, BeOne-liver, Kidney from KiTS19, and MSD-pancreas), with comparisons to nnUNet, UNETR, U-Mamba, SAM-Med3D and Medical-SAM2. The source contains seven tables, five figures and supplementary material. Figures were not used for any number in this report. The supplementary files were not retrieved, so the supplementary tables and figures are not covered. Raw CT data and the trained models were not retrieved, so no re-execution was possible.

## Audited Claims & Verbatim Quotes

The audited claims are the annotation time saving stated in the Methods, Table 2 and the Discussion; the abstract's Dice and false-negative-rate statements against Table 4; the FNR and recall relation in Table 4; the five-fold Dice values in the Results text against Tables 4 and 5; the quoted Table 5 and Table 6 values; the Table 7 partitions and ratios; the dataset sizes against Table 1; and the percentages of failed interactions in the comparative analysis. Verbatim quotes for the sealed checks are stored in the proof file with their source locators.

## Deterministic Forensic Verification

Rows run: the Table 4 FNR-plus-recall identity for all 32 model, dataset and test-set pairs; the abstract's Dice and FNR statements against Table 4; the Table 2 ratio against its means with rounding bounds; the Table 1 scan totals; the Table 7 partition sums and error contrast ratios; the Table 5 and Table 6 values quoted in the text; and the percentages of failed interactions. Seven claim-consistency comparisons were sealed: four mismatches and three that reproduce.

Sealed results:

- Annotation time saving. The Methods report 69.7 percent (one decimal, matching Table 2). The Discussion reports 69.80 percent (two decimals) for the same 20-case comparison against full manual annotation. The allowed gap under the printed precisions is 0.05 plus 0.005, that is 0.055. The observed gap is 0.100. This is a sealed claim-consistency mismatch.
- MSD-liver Dice, text against Table 4. The Results sentence "Table 4 and Fig. 3A illustrate that SAMG achieved five-fold averaged Dice scores exceeding 0.7" gives 0.7764. Table 4 prints 0.778 for the independent test. The gap is 0.0016 and the printed precisions allow 0.00055. Mismatch.
- MSD-liver Dice, Table 4 against Table 5. Table 4 prints 0.778 and Table 5 prints 0.776. The gap is 0.002 and the printed precisions allow 0.001. Mismatch.
- Pancreas Dice, Table 4 against Table 5. Table 4 prints 0.705 and Table 5 prints 0.707. The gap is 0.002 and the printed precisions allow 0.001. Mismatch.
- The text values for BeOne-liver (0.7804), Kidney (0.7882) and pancreas (0.7054) round to the Table 4 independent-test values (0.780, 0.788 and 0.705). These three comparisons reproduce.

Rows not sealed, with reasons:

- Table 4 FNR and recall. Within each dataset, model and test set, FNR and recall are complements per case, so their means over one case set must sum to 1. Twenty-eight of 32 pairs do so within printed rounding. Four independent-test pairs do not: BeOne-liver UNETR 0.444 plus 0.558 equals 1.002; Kidney nnUNet 0.215 plus 0.781 equals 0.996; Kidney UNETR 0.275 plus 0.721 equals 0.996; Kidney U-Mamba 0.221 plus 0.776 equals 0.997. No kernel mode tests FNR against recall, so these are listed here.
- Abstract FNR range. Using the best fully automated model on each independent test set, the FNR reductions are 0.045 (MSD-liver, nnUNet 0.302 minus SAMG 0.257), 0.006 (BeOne-liver, U-Mamba 0.245 minus SAMG 0.239), 0.027 (Kidney, nnUNet 0.215 minus SAMG 0.188) and 0.346 (pancreas, nnUNet 0.647 minus SAMG 0.301). The stated range of 0.006 to 0.346 reproduces. The Kidney nnUNet cell is one of the four identity failures; correcting it to a sum of 1 would move that reduction by about 0.004 and would not change the range.
- Dice above 0.7. Independent-test Dice for SAMG is 0.778, 0.780, 0.788 and 0.705, so all exceed 0.7. This statement reproduces.
- Table 2 time saving. The ratio of the printed means is (35.2 minus 10.6) over 35.2, or 69.89 percent. Rounding bounds on the means give 69.70 to 70.07 percent, which contains the printed 69.7 at its lower edge.
- Table 1 totals. Train plus test counts give 117, 609, 210 and 281, summing to 1,217, which matches the abstract. The abstract's 726 patients cannot be recomputed, because per-dataset patient counts are not printed apart from 118 for BeOne-liver.
- Exclusions. The text reports 201 MSD-liver images, 300 Kidney cases and 420 pancreas scans, against 117, 210 and 281 in Table 1. The rules for exclusion are described but the numbers excluded per dataset are not printed.
- Table 5 and Table 6 values quoted in the text. Table 5 values 0.776, 0.780, 1.18, 1.10, 0.436, 0.406, 0.687, 0.611, 0.788 and 0.686 match the text. Table 6 gives SAMG GPU memory of 2.662 GB, against 2.66 in the text, and inference times of 35 s and 31 s, which match. All of these are hand checks.
- Table 7. Correct, aggressive and conservative rates sum to between 99.98 and 100.00 percent in every row, within rounding. The error contrast ratios reproduce within the rounding of their inputs. The confidence intervals contain their means. Under RECIST 1.1 the SAMG aggressive error rate (13.48) ties nnUNet (13.48), so the statement that SAMG has the lowest rate holds only under vRECIST.
- Failed interactions. The percentages 47.83, 20.00, 31.71 and 35.09 for SAM-Med3D, and 47.83, 66.45, 36.59 and 49.12 for Medical-SAM2, each equal an integer count divided by the Table 1 test-set size (23, 155, 41 and 57). The counts are not printed.
- Significance statements. The Wilcoxon and Bonferroni results are given only as threshold statements. No test statistics are printed, so nothing can be recomputed.

Count of rows: 32 Table 4 pairs, 4 abstract and Results statements, 1 Table 2 ratio, 5 Table 1 and exclusion statements, the quoted Table 5 and Table 6 values, and 4 failed-interaction percentages were examined. Seven comparisons were sealed, four of them as discrepancies. Rows that sit near a threshold: the Kidney nnUNet FNR cell, the Table 2 ratio at its lower edge, and the Table 7 aggressive-error tie.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The annotation-time discrepancy depends on the two printed precisions. The Methods value 69.7 has a rounding window of 69.65 to 69.75. The Discussion value 69.80 has a window of 69.795 to 69.805. These windows do not overlap, so no rounding of either printed value removes the gap. The minimum gap that rounding could produce is 0.045 percentage points, and the observed gap is 0.100. The computed ratio from the Table 2 means is 69.89 percent, with bounds of 69.70 to 70.07 percent. Both printed values lie inside those bounds, so the disagreement is between the two printed statements and not between either statement and the printed means.

If the Discussion value were read at one decimal, as 69.8, the gap would be exactly 0.1, which falls on the tolerance and would not be flagged. The paper prints two decimals for that value, so the two-decimal reading is used.

For the Dice values, a Table 4 MSD-liver cell of 0.776 would agree with both the text and Table 5, and a Table 5 pancreas cell of 0.705 would agree with both the text and Table 4. All values stay above 0.7 either way, so the abstract's statement holds.

For the Table 4 identity failures, the counterfactual is the value of the complementary metric that would make each pair sum to 1. For the Kidney nnUNet pair this is 0.219 for FNR, given recall 0.781. This changes the abstract's Kidney reduction from 0.027 to 0.031, and leaves the stated range of 0.006 to 0.346 unchanged.

## Falsification Checks & Alternative Explanations

For the annotation-time mismatch, the alternative tested is that the Discussion value is a mean of per-case savings while the Results value is a ratio of means. The paper uses the same label, average time saving, and the same table column for both, and it does not define either computation. The gap persists under this reading because both printed values are stated as the same average against full manual annotation in the same cohort. The alternative is therefore recorded as unstated, not as an explanation the paper supports.

For the Table 4 identity, the alternative is that recall and FNR were averaged over different case sets, for example because some cases have an undefined recall. The paper does not describe its averaging, and this possibility cannot be excluded from the printed values. For that reason these four pairs are listed but not sealed as findings.

For the Dice values, the alternative tested is that the numbers describe different evaluation sets. The Results sentence names Table 4 and Fig. 3A, and Fig. 3A is captioned as independent testing. Three of its four values agree with the independent-test column, and the validation column (0.677 for MSD-liver) does not fit. Fig. 4, which plots the Table 5 comparison, prints the same test-set sizes as Fig. 3 (23, 155, 41 and 57). A separate SAMG run for Table 5 is possible, but the paper does not describe one, and the BeOne-liver and Kidney values are identical in the two tables.

## Limitations & Scope of Verdict

The verdict rests on four sealed claim-consistency mismatches: one of 0.1 percentage points in a time-saving figure and three of about 0.002 in Dice values. None changes the segmentation headline, so the headline impact is recorded as not affecting the headline. The table identity failures are listed but not sealed, because no kernel mode tests them.

The scope excludes the supplementary tables and figures (not retrieved), the per-case metric data, the trained models, and the raw imaging data, which is private to the BeOne-liver cohort. The patient totals and the exclusion counts cannot be reconciled from the printed content. Statistical significance statements cannot be recomputed without test statistics. The verdict makes no claim about the clinical value of the method.
