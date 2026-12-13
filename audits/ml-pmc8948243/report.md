# Audit Report: Automated multilabel diagnosis on electrocardiographic images and signals.

- Work ID: `ml-pmc8948243`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-022-29153-3`
- PMCID: `PMC8948243`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8948243` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8948243&retmode=xml` (SHA-256: `21bb2ac317a844b7654258edd49fcfad6c815bbd14672f924e995e19be238156`)

The target is a 2022 Nature Communications article that trains a convolutional network to flag six rhythm and conduction labels, plus a sex label, from printed electrocardiogram images and from raw signals. The canonical source is the PMC JATS XML listed above, read from the cached full text. The audit uses the Results and Methods text and the three printed tables. The supplementary tables and the figure images were not part of the cached source, so no value in this audit was read from a figure.

The scope of this audit is the real-world image block of Table 3, which the table labels LRH. The text states that this set contains 64 ECG images, and the Results section gives the source as a rural US hospital system. The web-based block of Table 3 is also in the table, but it is not counted here because its printed rates do not match the 42 images the text reports (see the discrepancy list below).

## Audited Claims & Verbatim Quotes

The Results section states the size of the real-world set in these words: "These data included 64 ECG images" (verified with the quote tool). The Results describe the web-based set as "representing 42 ECGs," and the Methods say the authors gathered images "until we had seven ECGs for each label of interest." The Methods also state that F1 is reported "for each label" and that "the threshold that maximized the F1 score was selected." The Methods say the threshold maximizing F1 was selected for the threshold-dependent measures. The reconstruction below therefore assumes one operating point for each label.

The printed LRH rows of Table 3 are used as the numeric source. Values are printed in the table, in the order accuracy, PPV, NPV, specificity, sensitivity, AUROC, F1 and AUPRC. Only accuracy, PPV, NPV, specificity, sensitivity and F1 are used here. The AUROC and AUPRC values cannot be recomputed from confusion-matrix counts, so they are not checked.

## Deterministic Forensic Verification

The paper does not print confusion-matrix counts. The four cell counts were therefore derived for each LRH row. For each label, the audit searched for non-negative integers TP, FP, TN and FN that sum to 64 and reproduce the printed accuracy, PPV, NPV, specificity, sensitivity and F1 at their three-decimal rounding bounds. The counts below are derived, not printed. Each row admits exactly one such solution at n = 64.

| Row | TP | FP | TN | FN | Derived by | Kernel verdict |
|---|---|---|---|---|---|---|
| Male (gender label) | 30 | 15 | 16 | 3 | integer search, n = 64 | REPRODUCED_CLEAN |
| 1dAVb | 10 | 2 | 51 | 1 | integer search, n = 64 | REPRODUCED_CLEAN |
| LBBB | 10 | 0 | 53 | 1 | integer search, n = 64 | REPRODUCED_CLEAN |
| SB | 7 | 1 | 53 | 3 | integer search, n = 64 | REPRODUCED_CLEAN |
| AF | 13 | 2 | 49 | 0 | integer search, n = 64 | REPRODUCED_CLEAN |
| ST | 9 | 1 | 53 | 1 | integer search, n = 64 | REPRODUCED_CLEAN |

The six checks were run through the repository's classification_metric_algebra mode. Each check passes the printed accuracy, PPV, specificity, sensitivity and F1 values against counts recomputed from the derived cells. Separately, the audit recomputed all six metrics for each row, including NPV, which the kernel mode does not take. Of the 36 recomputed values (six rows, six metrics), all 36 lie within the rounding bound of their printed value, meaning half a unit in the third decimal. For example, the derived AF precision is 13/15 = 0.8667, against a printed 0.867, and the derived LBBB NPV is 53/54 = 0.9815, against a printed 0.981.

The kernel's own tolerance is 0.008, which is wider than the rounding bound used here. The clean verdicts above do not depend on that wider tolerance, because each value was confirmed at the tighter bound.

Discrepancies seen but not counted:

1. Web-based block of Table 3. The printed rates for all six labels admit integer solutions only at n = 43, with seven positive cases per label. At n = 42 no integer solution matches the printed rates at rounding tolerance, while n = 43 gives exactly one solution per label, each with seven positive cases. Because the mismatch disappears under a denominator of 43, it is recorded here and not counted.
2. Discarded ECGs. The text states "94,277, or 4.1%" of 2,228,236 ECGs. The computed share is 94,277 / 2,228,236 = 4.231 percent. That lies 0.081 points above the upper rounding bound of 4.15 for a printed 4.1, which is under the 0.2-point threshold.
3. External set size. The abstract gives "21,785 ECGs from Germany," while the Results give "21,837 recordings from 18,885 patients." The Results text is used by the audit. The 52-recording gap reads as a typographical difference between two text passages, so it is not counted.
4. Threshold wording. The Results text says sensitivity was "above 0.82" for RBBB, LBBB, SB, AF and ST on the held-out image set. The printed SB value is 0.818, with a rounding bound of [0.8175, 0.8185]. The miss is 0.15 to 0.25 points, which sits at the threshold, so it is noted and not counted.
5. Weighted-mean F1 rows. The printed weighted-mean F1 differs from the harmonic mean of the printed weighted PPV and sensitivity by 0.0024 (held-out image block), 0.0054 (web-based block) and 0.0025 (LRH block). The averaging scheme is not stated, and the label counts needed to recompute the weights are not printed, so the gap is not counted.
6. Count consistency. The six label counts (sum 254,072) and the stated 231,704 ECGs with at least one label, split into 210,496 single-label and 21,208 multi-label ECGs, are arithmetically consistent: the 43,576 label occurrences in multi-label ECGs exceed the 42,416 minimum needed for 21,208 such ECGs. This is noted as consistent and is not a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed metric is a ratio of the four cell counts, so a change to one cell moves at least one printed value. In the LRH gender row, if TN were 17 instead of 16, specificity would be 17/32 = 0.531, against a printed 0.516, a shift of 1.5 points. If FP were 16 instead of 15, precision would be 30/46 = 0.652, against a printed 0.667. In the SB row, moving one case from TN to FN, with the other cells held fixed, gives sensitivity 7/11 = 0.636, against a printed 0.700.

At rounding tolerance, the integer solution at n = 64 is unique for each of the six rows. For the LBBB row, n = 62 and n = 63 also admit solutions, because that row's perfect PPV and specificity impose fewer constraints. This is why the LBBB row is the least tightly determined of the six.

The sensitivity analysis therefore supports the reconstruction in one direction. Small changes to the derived cells move printed values beyond their rounding bounds, so the counts are constrained, but the audit cannot establish that the paper's actual cells equal the derived cells. The verdict applies to internal consistency only.

## Falsification Checks & Alternative Explanations

Alternative 1: the printed rates use a different denominator. The audit tested n from 55 to 74. For five of the six rows (gender, 1dAVb, SB, AF and ST), n = 64 is the only value in that range that admits an integer solution. For LBBB, n = 62, 63 and 64 each admit one. The 64-image count stated in the text is therefore the value consistent with all six rows at once.

Alternative 2: the printed rates come from different operating points within a label. The Methods state that the threshold maximizing F1 was selected. Under the single-operating-point assumption, the printed F1, PPV and sensitivity values are mutually consistent for every row, and the solutions above were obtained under that assumption.

Alternative 3: rounding explains the mismatch. Each reconstructed value was checked against its three-decimal bound, and all 36 values fall within it, so no rounding explanation is needed for the six rows.

Alternative 4: the web-based block explains the 42-versus-43 discrepancy. This is not tested here as a finding. The web-based block was not reconstructed in full because the text's stated count is not matched by the printed rates, and the audit records the mismatch only.

The required falsification field for the REPRODUCED_CLEAN verdict is the Methods statement quoted in the bundle, which says F1 is reported "for each label."

## Limitations & Scope of Verdict

The verdict covers six LRH rows of Table 3, checked with confusion-matrix algebra. It does not cover the held-out test set (Table 1), the cardiologist-validated test set (Table 1), the PTB-XL external set (Table 2), or the web-based block of Table 3. Those blocks were not verified because the paper prints no counts for them that could be reconstructed with the same confidence, or because the printed rates do not match the stated size.

The AUROC, AUPRC, DeLong p-values and confidence intervals were not checked, since they need score-level data that the paper does not provide. The weighted-mean rows were not checked, because the averaging weights are not printed. The supplementary tables and figure images were not used.

The derived counts are inferences from printed rates. They are internally consistent with the printed values and with the stated n = 64. They are not the paper's data, and they do not establish the clinical accuracy or generalization of the model. The verdict is limited to the arithmetic consistency of the six printed rows checked here.
