# Audit Report: Pre-trained convolutional neural networks as feature extractors toward improved malaria parasite detection in thin blood smear images

- Work ID: `psyc-pmc5907772`
- Track: `psych-behavior`
- DOI: `10.7717/peerj.4568`
- PMCID: `PMC5907772`
- Journal: PeerJ

## Target Work & Canonical Source Anchors

- `pmc_pmc5907772` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5907772&retmode=xml` (SHA-256: `6cc9b085c290754246c3fb52d1652b51225629c41d935292e954ee31ff6b742d`)

The study compares six pre-trained convolutional networks (AlexNet, VGG-16, ResNet-50, Xception, DenseNet-121, and a customized network) for classifying parasitized and uninfected cells in thin blood-smear images. The cross-validation dataset holds 27,558 cell images, split into five folds. Table 1 prints the fold counts: 13,779 parasitized and 13,779 uninfected cells in total. The column sums reproduce those totals, and the total matches the 27,558 printed in the text. Those count sums are not substantive checks, because no percentage or statistic depends on them.

## Audited Claims & Verbatim Quotes

The audited claims are the six Kruskal-Wallis chi-square statistics in Table 5, each with its printed p-value, and the ResNet-50 specificity standard deviation printed in the Results text and in Table 4. The Table 5 rows are quoted in the sealed checks. The text claim reads: "pre-trained ResNet-50 outperformed the other models by achieving 0.947 ± 0.015 sensitivity and 0.972 ± 0.10 specificity." Table 4 prints the ResNet-50 row as "0.947 ± 0.015 | 0.972 ± 0.010" for sensitivity and specificity. The paper also states the three-sigma ranges "[0.902 0.992] and [0.942 1.00] respectively", which follow from the Table 4 values and an SD of 0.010.

## Deterministic Forensic Verification

Precheck reported one table with no scanned NHST statements, so the tables were read directly. The paper is a machine-learning study with five-fold cross-validation, and it prints means and standard deviations, Kruskal-Wallis statistics, and fold counts.

Seven checks were sealed. Six are `nhst` checks with test type chi-square, 5 degrees of freedom (six models minus one), and three-decimal p-values. Each recomputed p-value matches its printed value: accuracy 0.00840 (printed 0.008), AUC 0.00196 (printed 0.002), sensitivity 0.35598 (printed 0.356), specificity 0.24890 (printed 0.249), F1 0.01126 (printed 0.011), and MCC 0.01279 (printed 0.013). These values are derived from the printed chi-square statistics, not read from a figure.

One `claim_consistency` check in matched mode is sealed as a mismatch. The Results text prints the ResNet-50 specificity SD as 0.10, while Table 4 prints 0.010. The matched tolerance is one half-unit of each printed value added together, 0.0005 + 0.005 = 0.0055. The observed gap is 0.090. The paper's own three-sigma range, 0.972 - 3 x 0.010 = 0.942, supports 0.010, and 0.972 - 3 x 0.10 would be 0.672, which the paper does not print.

Mean ranks in Table 5 sum to 93.00 for every metric, as expected for six groups of five folds (N = 30, rank sum 465). Recomputing H from these mean ranks without a tie correction gives 15.5045 (accuracy), 18.9458 (AUC), 5.5045 (sensitivity), 6.6361 (specificity), 14.7652 (F1), and 14.4774 (MCC). The printed values are higher, which is consistent with a tie correction. The implied tie sums, derived as the printed-to-uncorrected ratio, are 6.1, 17.3, 65.9, 11.7, 59.8, and 17.8. Each is close to a sum of valid tie-group terms (6 per pair, 24 per triple, 60 per group of four), so no mismatch is claimed. The tie structure is not printed, so the H values are not sealed.

Fold-level accuracy in Table 2 was tested against its own sensitivity and specificity. Fold sizes from Table 1 give fold weights w = P/N of 0.49991, 0.50000, 0.50126, 0.50644, and 0.49213. The mean of fold accuracies equals the mean of (sensitivity + specificity)/2 plus the mean of (w - 0.5)(sensitivity - specificity). That second term is at most 0.01566 / 5 = 0.00313 in absolute value. For most rows the gap sits within this bound. The Xception row does not: printed accuracy 0.890 against (0.931 + 0.835)/2 = 0.883 gives a gap of 0.007, and the rounding of the printed values cannot reduce that gap below 0.006 (0.8895 against 0.8835). The classification-metric kernel compares accuracy with prevalence-weighted sensitivity and specificity at a fixed tolerance of 0.008, so the 0.007 gap passes that kernel. No kernel check fails on this row, and it is reported here as a hand calculation.

The Xception accuracy SD in Table 4 was also compared with its neighbours by hand. The printed SDs are 0.005 for accuracy, 0.039 for sensitivity and 0.120 for specificity. With nearly balanced folds, accuracy is close to the average of sensitivity and specificity, so its SD across folds should be at least about 0.03 (derived: (0.1195 - 0.0395)/2 = 0.040, less at most 0.009 for fold imbalance). The printed 0.005 is below that. No kernel mode tests SDs of linked metrics, so this is a hand calculation outside the sealed checks.

The F1-score 0.952 for cell detection is consistent with its inputs. Printed PPV 0.944 and sensitivity 0.962 give F1 = 0.95292 exactly, and the rounding box of the inputs spans 0.95241 to 0.95342. The printed 0.952 lies inside that box, so no check is claimed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the Results text value were 0.010, as Table 4 prints, the sentence would reproduce the table and the three-sigma range. The text value 0.10 is the only printed figure that does not reproduce. Read as an SD, 0.10 would also imply a three-sigma lower bound of 0.672, which the paper does not print. Read as standard errors across five folds, the two values also fail to reconcile: converting either printed value by a factor of the square root of five gives 0.0045, 0.0224, 0.0447, or 0.2236, and none of these lies within tolerance of the other printed value. The counterfactual reading that reproduces the printed text is therefore a text typo for 0.010, but that reading is an inference and the sealed check records only the mismatch.

For the Xception row in Table 2, the weighted term can reach at most 0.00313 for any sensitivity and specificity values in [0, 1]. The printed gap of 0.007 needs a weighted term of about 0.006 or more after rounding, which would require per-fold differences of magnitude above 1. The printed accuracy therefore cannot be the mean of per-fold accuracies computed from the sensitivity and specificity printed beside it, under the Table 1 fold sizes. Whether accuracy or one of the other two printed means is the error cannot be decided from printed values. The implied accuracy would be about 0.883 to 0.884 if the sensitivity and specificity are correct.

## Falsification Checks & Alternative Explanations

Each sealed nhst check ran under the methods statement that Kruskal-Wallis H is used when normality or variance assumptions fail, and the paper reports that Shapiro-Wilk tests were significant for all metrics. The two-sided versus one-sided question does not arise for the chi-square tail. The tie correction is not printed, but the printed p-values reproduce from the printed statistics, so the test-decision check does not depend on it.

For the SD check, the alternatives considered were a standard error across folds, a different scale, and a different subgroup. None reproduces 0.10 from the printed table values. The paper does not state any other quantity that would yield 0.10.

Two other places in the paper were not sealed. First, the sentence "the patient-level cross-validation studies (Table 2)" refers to Table 2, while Table 6 labels its ResNet-50 entry "patient level" with accuracy 0.959, which equals the Table 4 row (0.959) and not the Table 2 row (0.957). Table 6 does not state which table feeds it, so the two values are reported and not compared. Second, the statement that "11 RBCs need to be tested to return 10 positive results" at a 0.95 confidence level has no stated formula or inputs, and cannot be recomputed.

Rows run: 6 Table 5 chi-square rows and 1 text-to-table SD row, which are the sealed checks, plus the derived-only comparisons described above (Table 2 and Table 4 accuracy against the mean of sensitivity and specificity for six models each, the F1 rounding box, the Table 5 mean-rank sums, and the tie-corrected H values). Rows sealed: 7. Rows near a threshold but not sealed: Table 2 DenseNet-121 accuracy (gap -0.003 against a theoretical bound of 0.00313), and Table 4 ResNet-50 accuracy (gap -0.0005, which is inside rounding). The Xception row in Table 2 exceeds the bound and is listed above as unsealed.

## Limitations & Scope of Verdict

The audit used only the printed JATS XML text and tables. Per-fold accuracy, sensitivity, specificity, and the post-hoc Dunn-type comparisons were not printed, so they cannot be recomputed. The Kruskal-Wallis tie structure is not printed. Figures, including the ROC curves and the confusion-matrix images, were not read, and no figure value is used in any sealed check. Pre-trained network results depend on training details, such as the 25% validation split and the learning-rate choices, that are not recomputable from the paper. The verdict covers only the sealed checks and the derived bounds reported above. It does not assess the scientific merit of the method.
