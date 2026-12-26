# Audit Report: Accelerating antimicrobial peptide design: Leveraging deep learning for rapid discovery.

- Work ID: `ml-pmc11661626`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pone.0315477`
- PMCID: `PMC11661626`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc11661626` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11661626&retmode=xml` (SHA-256: `bc71b4ddf94d58dbcd41f0aedf9741fe5457d3c1448cfba3f4819137058dcc8b`)

The paper is a 2024 computational study that classifies 1,360 peptides from the DBAASP database as active or inactive against E. coli. Two models are reported: conventional classifiers (AdaBoost, Random Forest, a neural network and K-nearest neighbors) on 34 physicochemical descriptors, and a residual network (ResNet101) applied to short-time Fourier transform images of the descriptor sequences. The headline result is 92.9% accuracy for the second model on a 170-peptide test set. The published article carries a PLOS One publication date of 2024-12-20. The figshare data deposit (10.6084/m9.figshare.27015307.v1) and the two supplementary files were not retrieved, so every check below uses only the printed tables and text of the cached full-text XML.

## Audited Claims & Verbatim Quotes

The audit covered the performance tables (Tables 5, 6 and 7), the count statements in Sections III-1, III-6 and the Introduction, and the Results text that compares the models. Verbatim quotes come from the cached JATS XML. The Table 5 quote begins with "AdaBoost 1 46 15 16 44 0.75" and covers the AdaBoost and Random Forest rows; a second quote covers the Neural Network and K-Nearest Neighbor rows. Table 6 is quoted as a single block. The Results sentence stating "the Random Forest algorithm achieved the lowest number of false positives (4)" is quoted in full in the matched claim check. The Introduction sentence "utilizing 34 peptide physicochemical parameters" was compared with the Methods sentence "equals 24 out of the initial 34 features after feature reduction". That comparison is unsealed, for the reason given below. The Results sentence "a sensitivity of 95.3%, which means that 81 out of 89 images were accurately classified" is quoted in a percentage check.

## Deterministic Forensic Verification

Twelve checks were run. Ten use the `classification_metric_algebra` mode of the stem-metrics kernel on one printed confusion matrix each: the eight rows of Table 5 (class 1 and class 0 for four models) and the two rows of Table 6. The kernel recomputes accuracy, precision, recall, specificity and F1 from the printed counts and compares them with the printed values, using a tolerance of 0.008 on the fraction scale for proportions and percentages. The MCC column was recomputed by hand and is not a kernel input. All ten matrix checks reproduce. One claim-consistency check and one percentage check run on text statements; both fail.

Every count in the matrices reconciles. Each Table 5 model has 121 peptides in its test partition (TP + FP + FN + TN), and the class 0 row of each model is the transpose of the class 1 row. Table 6 has 170 peptides per class pair (81 + 8 + 4 + 77 = 170 and 77 + 4 + 8 + 81 = 170). Recomputed values are as follows. AdaBoost class 1: precision 0.7541, recall 0.7419, specificity 0.7458, F1 0.7480, accuracy 0.7438. Random Forest class 1: precision 0.8298, recall 0.6290, specificity 0.8644, F1 0.7156, accuracy 0.7438. Neural Network class 1: precision 0.6452, recall 0.6452, specificity 0.6271, F1 0.6452, accuracy 0.6364. K-Nearest Neighbor class 1: precision 0.7213, recall 0.7097, specificity 0.7119, F1 0.7154, accuracy 0.7107. Table 6 effective class: precision 91.01%, recall 95.29%, specificity 90.59%, F1 93.10%, accuracy 92.94%. Table 6 noneffective class: precision 95.06%, recall 90.59%, specificity 95.29%, F1 92.77%.

Printed values, derived values and figure-read values are distinguished here. Printed values are every number in Tables 5 to 7 and in the text. Derived values are the metrics recomputed from the printed counts, and the rounding comparison uses those derived values. No value was read from a figure image; the confusion matrices in Figures 8 to 10 were not used.

Two text statements were checked. The first check compares the Results statement that Random Forest had the lowest false positives (4) with Table 5, which prints 8 false positives for Random Forest in the active class. These are integer counts, so no rounding tolerance applies, and the check is sealed as CLAIM_CONSISTENCY_MISMATCH. The second check takes the Results sentence that explains a sensitivity of 95.3% as 81 out of 89 images. The exact value of 81/89 is 91.01%, so the printed percentage does not follow from the printed count and denominator. This check is sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the false-positive statement, the value that would reproduce the text is a Random Forest class 1 false-positive count of 4. The printed table gives 8 with TP 39, FN 23 and TN 51, and a count of 4 would give a specificity of 51 / 55 = 0.93 rather than the printed 0.86 (51 / 59). The printed specificity therefore agrees with 8 false positives, not with the text value. The ranking sentence still holds for the printed value. Among the four models in Table 5, the class 1 false-positive counts are AdaBoost 15, Random Forest 8, K-Nearest Neighbor 17 and Neural Network 22, so 8 is the lowest.

For the sensitivity statement, the denominator that reproduces 95.3% is 85, the Table 6 sum of true positives and false negatives (81 + 4). The printed 89 is the sum of true positives and false positives (81 + 8), which is the denominator of the precision, and 81/89 gives the printed precision of 91.0%. The sensitivity of 95.3% itself is correct.

Rounding bounds were checked for the rows that sit close to a rounding boundary. Neural Network class 1 precision is 0.6452, which rounds to the printed 0.65 with a margin of 0.0002. Random Forest class 1 F1 is 0.7156 against a printed 0.72, a margin of 0.0006 above the 0.715 boundary. AdaBoost class 1 specificity is 0.7458 against a printed 0.75, a margin of 0.0008 above the 0.745 boundary. All three agree with their printed values. No printed proportion falls outside its rounding bound.

## Falsification Checks & Alternative Explanations

For the Random Forest false-positive statement, a different test partition or a different classifier run could give a count of 4. The paper prints neither, so this reading cannot be tested, and the printed Table 5 count stands. The matched context shows that both sides concern the same classifier and the same class.

For the sensitivity statement, the alternative tested is that 89 is the number of effective peptides in the test set. Table 6 gives 85 in that class, and no printed count gives 89 as a class total.

The Introduction says the 92.9% accuracy was reached "utilizing 34 peptide physicochemical parameters". The Methods say the signal model uses 24 out of the initial 34 features after feature reduction, and Table 3 lists 24. The Introduction may count the initial set, which the reduction step also used, so the two numbers may describe different quantities. The difference is listed as unsealed.

The 92.9% accuracy, the 95.3% recall and the 91.0% precision of the STFT model are not in dispute. They reproduce from Table 6, and the Table 7 proposed-model row repeats them.

Other statements were examined and not sealed. The paragraph with the 95.3% sentence also says that eight of 89 images were incorrectly identified, "resulting in a sensitivity of 90.6%". Eight errors among 89 would leave 91.0%, while Table 6 gives 77 of 85 (90.6%) for the noneffective class. The percentage of correct images is not printed beside its own count in that sentence, so it is listed as unsealed. The Introduction's statement that DBAASP "contains 21743 AMP" and the Section III-1 statement that it has "around 15 700 peptides" give two different counts for one database. The second is worded as approximate, so it is not a deterministic total and is not sealed. The machine-learning test partition of 121 peptides per model cannot be tied to a stated dataset size, because the paper gives an 80/20 split but no total.

Table 7 attributes its Random Forest and AdaBoost rows to reference 28 and its CNN, attention-based, SAMP and StackDPPred rows to other papers. The Random Forest and AdaBoost rows repeat the paper's own Table 5 class 1 values, and the source of those rows is not stated. The external rows were checked only for internal F1 consistency. Printed precision and recall give F1 bounds of 82.85 to 83.85 for the CNN row (printed 83.0), 86.94 to 87.93 for the attention-based row (printed 87.5), 88.44 for SAMP (printed 88.4) and 90.14 for StackDPPred (printed 90.1). All of these fall within the printed-value rounding bounds.

## Limitations & Scope of Verdict

The audit covers the cached full-text JATS XML only. The figshare data deposit and the two supplementary files were not retrieved, so no check could compare the reported counts with the underlying peptide data. Figures 1 to 11, including the confusion-matrix and ROC figures, were not used, so the AUC values of 0.95, 0.91, 0.90 and 0.92 were not checked. The MCC column of Tables 5 and 6 was recomputed by hand and agrees with the printed values, but the kernel does not test MCC, so those values are not among the sealed checks.

The verdict is FINDING_CONFIRMED. Both confirmed discrepancies are in text statements that describe the tables, and neither changes the reported accuracy of the headline model, so both are recorded as not affecting the headline. The verdict does not address whether the models would perform the same on a different sample, the choice of MIC threshold, or the appropriateness of the methods.
