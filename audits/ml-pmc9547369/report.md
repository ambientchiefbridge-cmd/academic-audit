# Audit Report: Improving protein succinylation sites prediction using embeddings from protein language model.

- Work ID: `ml-pmc9547369`
- Track: `ml-compbio`
- DOI: `10.1038/s41598-022-21366-2`
- PMCID: `PMC9547369`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The target article (Scientific Reports, published 2022-10-08 according to the editorial metadata) describes LMSuccSite, a predictor of protein succinylation sites. The model combines a supervised word-embedding branch (a 2D convolutional network over a 33-residue window) with ProtT5 protein language model embeddings (a two-layer neural network over the 1024-dimensional lysine embedding), joined by a neural meta-classifier. The canonical source for this audit is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and pinned in the source snapshot by SHA-256 under the source identifier `pmc_pmc9547369` (`jats_xml`).

The benchmark dataset is the one used to develop DeepSuccinylSite. The article reports 4755 positive training sites and 254 positive test sites, with 50,565 negative training sites and 2977 negative test sites. The training negatives were randomly under-sampled to 4750. The independent test set was not resampled. The precheck found four tables and six figures in the XML and one linked repository (`KCLabMTU/LMSuccSite`). The repository was not retrieved for this audit. Every number used below comes from the article text or from Table 4 of the article, and no value was read from a figure image.

## Audited Claims & Verbatim Quotes

Three verbatim passages were used. The first fixes the size of the independent test set.

> "The training and test set sequences contain 4755 and 254 succinylation sites, respectively."

The second is the sentence that describes how the comparator rows were obtained and the statement that the test set was shared across models.

> "Importantly, the same training and test sets were used for all of the models tested. The results for other predictors were obtained from the respective articles."

The third is the Table 4 caption note on precision, followed by the LMSuccSite row and the GPSuc comparator row as printed in the source.

> "The numbers are rounded to two significant digits after the decimal."

Printed Table 4 row for LMSuccSite (ACC 0.79, MCC 0.36, Sn 0.79, Sp 0.79, g-mean 0.79). Printed Table 4 row for GPSuc (ACC 0.85, MCC 0.30, Sn 0.50, Sp 0.88, g-mean 0.66).

Quotations in the source file are flattened from JATS markup, so the spacing inside the table rows follows the source text. Each locator was verified with `desk.py quote`.

## Deterministic Forensic Verification

Two checks were run with the `stem_metrics_forensics` kernel in `classification_metric_algebra` mode. In this mode the kernel tests whether a reported accuracy equals the prevalence-weighted combination of sensitivity (recall) and specificity, with prevalence set by the printed test-set counts. The printed counts are 254 positive and 2977 negative test sites. The derived prevalence is p = 254 / 3231 = 0.0786. The kernel's tolerance is 0.008 on the proportion scale, which is wider than the half-unit rounding bound of 0.005 for two-decimal printed values. A pass therefore shows consistency only at that looser tolerance.

Check chk-1 (LMSuccSite). Printed accuracy, sensitivity and specificity are each 0.79. The derived expected accuracy is p x 0.79 + (1 - p) x 0.79 = 0.79, a difference of 0.00 from the printed value. The verdict is REPRODUCED_CLEAN.

Check chk-2 (GPSuc). Printed accuracy is 0.85, sensitivity 0.50 and specificity 0.88. The derived expected accuracy is 0.0786 x 0.50 + 0.9214 x 0.88 = 0.8501, a difference of 0.0001 from the printed value. The verdict is REPRODUCED_CLEAN.

A further derived search was run and is not counted as a check. For LMSuccSite, the search enumerated integer confusion matrices with 254 positives and 2977 negatives and kept those whose accuracy, MCC, sensitivity and specificity each round to the printed two-decimal values under the half-unit bound. Forty-four integer pairs (TP, TN) satisfy all four printed values. One example is TP = 201 and TN = 2366, which gives accuracy 0.7945, MCC 0.3636, sensitivity 0.7913 and specificity 0.7948, all of which round to the printed values. For the geometric mean, sqrt(Sn x Sp) with the printed Sn and Sp has bounds of 0.7850 to 0.7950, which contain the printed 0.79. For GPSuc, the same search found three integer pairs consistent with the printed ACC, MCC, Sn and Sp, and the g-mean bounds of 0.6581 to 0.6685 contain the printed 0.66.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism shown in the diagram is the chain used by the checks: printed test-set counts and printed metrics go in, a prevalence-weighted identity is evaluated, and the result is compared with the printed accuracy. Because the printed values are rounded to two decimals, each printed proportion can differ from its true value by up to 0.005. Under those bounds the expected accuracy can differ from the printed accuracy by up to 0.01, which is wider than the kernel tolerance of 0.008. The computed differences at the printed values (0.00 for chk-1 and 0.0001 for chk-2) are far inside both limits, so the outcome does not depend on the rounding bounds.

The integer-pair search gives the counterfactual sense in which the printed LMSuccSite and GPSuc rows are consistent with the stated test set. For LMSuccSite, the derived search found 44 consistent (TP, TN) pairs, so the printed row does not force a unique confusion matrix. For the comparator rows SuccineSite2.0 and PSuccE, the same search with 254 positives and 2977 negatives found no integer pair that reproduces all printed values together. Those two rows are discussed under discrepancies below. No counterfactual value is asserted for them, because the article states that these rows came from other publications and does not give the test set used there.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the identity checks are self-consistency tests and cannot detect an error in the test-set counts themselves. The counts used (254 and 2977) are printed in the Methods text and were not independently confirmed against the GitHub repository. A different count would shift the derived prevalence and therefore the expected accuracy. The size of that shift was not tested separately.

The second alternative is that the comparator rows were copied from other articles, as the paper states. Under that explanation, the comparator values were computed on each original article's own test set, and a mismatch with the 254 and 2977 counts would be expected. The paper also states that the same test set was used for all models. These two statements do not agree with each other, and this audit cannot tell which description is correct for each comparator row.

The third alternative concerns the geometric mean. In the table, the printed g-mean for SuccineSite2.0 is 0.63, while the square root of its printed sensitivity and specificity is about 0.59. This single printed value is contradicted by the other cells in its own row, so it is recorded as a typesetting or transcription discrepancy rather than a finding.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the two checks listed in proof.json, both of which are identity checks on the printed Table 4 values for LMSuccSite and GPSuc, using the printed independent test-set counts. It does not assess whether the model is valid, whether the cross-validation results in Tables 2 and 3 are correct, or whether the comparison with other predictors is fair. Tables 2 and 3 report fold means and standard deviations, the fold balance is not stated, and no check was run on them. Supplementary Tables A1, B1 to B5, C1, D1 and D3 are referenced in the text but were not in the source file, so their values were not used. The GitHub repository was not fetched, so the code and the exact data split were not examined. No figure values were used.

Discrepancies seen but not counted as findings, in line with the exclusion rules:

- SuccineSite2.0 g-mean printed as 0.63, while sqrt(0.40 x 0.88) = 0.59 and the rounding bounds give 0.5879 to 0.5987. This is a single printed cell contradicted by the other cells in its row.
- SuccineSite2.0 (ACC 0.85, MCC 0.26, Sn 0.40, Sp 0.88) and PSuccE (ACC 0.85, MCC 0.20, Sn 0.38, Sp 0.89) cannot both be reproduced with integer confusion matrices on the stated 254 and 2977 test sites. The article states that these rows were taken from the original publications, which may have used a different test set, so the mismatch disappears under a plausible alternative denominator that the paper does not rule out.
- Table 3 ANN row (ACC 0.77, Sn 0.80, Sp 0.76) is 0.78 under the balanced-fold identity, but the printed values are fold means and the fold composition is not stated, so no check was run.
