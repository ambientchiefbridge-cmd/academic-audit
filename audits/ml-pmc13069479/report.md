# Audit Report: GRNFormer: accurate gene regulatory network inference using graph transformer.

- Work ID: `ml-pmc13069479`
- Track: `ml-compbio`
- DOI: `10.1093/bioinformatics/btag144`
- PMCID: `PMC13069479`
- Journal: Bioinformatics (Oxford, England)

## Target Work & Canonical Source Anchors

- `pmc_pmc13069479` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13069479&retmode=xml` (SHA-256: `d84c9dd2903aa740d30eb78fc5d0ffa30e5f77764de2c416f7a22dd3208c7e59`)

The target is GRNFormer, a graph transformer that infers gene regulatory networks from single-cell and bulk transcriptomic data. The article was published in Bioinformatics in 2026 by Hegde and Cheng (DOI 10.1093/bioinformatics/btag144). The canonical source is the PMC JATS full-text XML listed above, which was read from its cached copy.

Two printed tables were read from that XML. Table 1 lists architectural and training settings and contains no counts, percentages or statistics. Table 2 reports sampled and full-matrix evaluation metrics for 24 combinations of two held-out cell types, three reference networks and four gene-set configurations. Each Table 2 row prints a count of true positives, sampled AUROC and AUPRC, precision, recall, F1 score and accuracy.

The automated pre-screening counted two tables and four figures, found no printed test statistics and recorded one supplement. The count and percentage leads check and the estimate-versus-interval leads check each returned zero leads, so every row was checked directly against the source. The supplementary Methods, Results, Tables S1 to S6 and Figures S1 to S16 were not retrieved. The GitHub repository and the Zenodo archive named in the availability statement were not downloaded.

## Audited Claims & Verbatim Quotes

Three textual statements were compared with the printed values. The first is the Results 3.1 sentence on sampled metric ranges, quoted verbatim from the source:

> "High Sampled_AUROC and Sampled_AUPRC scores between ∼0.90 and 0.98 as well as high Sampled F 1 scores between 0.87 and 0.98"

The printed F1 values in Table 2 span 0.872 to 0.980, which matches the stated F1 range. The printed sampled AUROC values span 0.942 to 0.991 and the printed sampled AUPRC values span 0.898 to 0.982. Five AUROC rows (0.981 twice, 0.982, 0.984 and 0.991) and one AUPRC row (0.982) therefore lie above the stated upper bound of about 0.98. The sentence refers to average performance, and Table 2 prints only per-setting values, so no printed quantity matches the sentence one-to-one. It was not sealed as a check.

The second statement is the Methods sentence on score aggregation, quoted verbatim from the source:

> "Final scores were averaged across all iterations."

The Methods also describe 100 bootstrap iterations with 1:1 negative sampling. Because the printed scores are averages, a metric computed from printed averages need not reproduce exactly, and this shapes which identities can be tested.

The third statement concerns the encoder. Section 2.8 reads "The encoder comprises four Transformer Convolution (TransConv) blocks, each with four attention heads", while Table 1 prints "3 TransConv blocks (encoder) + 3 TransConv blocks (decoder)". The other Table 1 settings that also appear in the text agree with it: 64-dimensional embeddings, latent dimension 16, batch size 8, 100 epochs and learning rate 0.001.

The F1 definition used for the Table 2 checks is quoted verbatim from the Methods: "F 1 score, precision, recall, accuracy and early precision (EPR)". A representative Table 2 row, quoted verbatim, is "mESC 1000 1000 852 0.965 0.938 0.925 0.998 0.96 0.959".

## Deterministic Forensic Verification

The stem_metrics_forensics check in classification_metric_algebra mode was run on each of the 24 Table 2 rows that print precision, recall and F1. The check recomputes F1 as 2PR/(P+R) and flags a mismatch only when the printed F1 differs from that value by more than 0.008 at three printed decimals. All 24 rows passed. Each check binds its three printed values to the quoted row, and all 24 are sealed as REPRODUCED_CLEAN checks.

The largest difference between a printed F1 and its harmonic mean is 0.00103, in the row for the STRING network, mHSC-L, 500 genes (printed precision 0.957, recall 1, F1 0.977; harmonic mean 0.97803). The next largest differences are 0.00097 (non-cell-type-specific network, mHSC-L, 1000 genes, and cell-type-specific network, mHSC-L, 1000 genes), followed by 0.00089 (cell-type-specific network, mHSC-L, 500 genes), and all others are 0.00075 or less.

Read against the printed rounding, the three printed values in 23 of the 24 rows are consistent with each other when each printed value is allowed ±0.0005. This reading treats the values as three-decimal figures with trailing zeros dropped, for example 0.96 beside 0.965. A printed 1 was read as 0.9995 to 1.0. Under a two-decimal reading of the short values the bounds widen to ±0.005, and all 24 rows are consistent. The one row outside the three-decimal bounds is the STRING, mHSC-L, 500-gene row. Its lowest admissible harmonic mean is 0.97753, against a printed F1 whose upper limit is 0.9775, a gap of 0.00003. Because the scores are averages over bootstrap iterations, this gap is consistent with the printed F1 not equalling the harmonic mean of the printed averaged precision and recall. The paper does not state the aggregation in enough detail to make this deterministic, so the row is reported here and not treated as a finding.

Accuracy was not sealed. Under the stated 1:1 balanced sampling, accuracy equals (1 + 2R − R/P)/2 and can be computed from printed precision and recall alone. This identity reproduces the printed accuracy within 0.00066 in 23 rows. The STRING, mHSC-L, 500-gene row differs by 0.00153, where the printed value is 0.976 and the identity gives 0.97753. The identity depends on per-iteration positive and negative counts and on the averaging scheme, neither of which the paper prints, so no accuracy check was sealed.

Table 1 contains settings only and is marked untested. No leads were reported by either automated lead check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three steps used for every row: the printed precision, recall and F1 values; the harmonic-mean recomputation with the 0.008 tolerance; and the rounding-bound comparison that separates the 23 rows inside the printed rounding from the one row outside it.

For the STRING, mHSC-L, 500-gene row, the printed recall of 1 gives F1 = 2P/(P+1). A printed F1 of 0.977 is reproduced only if precision is 0.95599 or lower; printed precision 0.955 gives 0.97698, while the printed 0.957 gives 0.97803, which rounds to 0.978. The check would flag this row only if its printed F1 were 0.969 or lower, or 0.987 or higher, because the tolerance is 0.008 around the harmonic mean of 0.97803.

For every other row, the check flags a printed F1 only when it lies more than 0.008 from the harmonic mean of its printed precision and recall. The printed F1 values lie within 0.00103 of that value, so each would need an error about eight times the largest observed deviation before it was flagged. The tolerance does not depend on the decimal setting here, because 0.6 times 10 to the minus three is below 0.008.

## Falsification Checks & Alternative Explanations

Alternative one: the clean F1 results arise because the tolerance is wide. This is partly true. A row could hide an arithmetic slip of up to 0.008 in F1 and still pass. The rounding-bound comparison narrows this for each row, since 23 of 24 rows fall inside the printed rounding and the largest deviation is 0.00103. The REPRODUCED_CLEAN checks therefore show that the printed row values are arithmetically consistent with one another. They do not validate the method.

Alternative two: the one row outside printed rounding reflects a numerical discrepancy in the table. The paper states that scores were averaged over bootstrap iterations, which would produce this kind of small gap, so the row is not treated as a finding. A reviewer with the per-iteration output could settle the question.

Alternative three: the accuracy values are inconsistent with the stated 1:1 sampling. The balanced identity matches 23 rows to within 0.00066, which supports the stated sampling. The larger gap in the STRING, mHSC-L, 500-gene row (14 positive pairs) is what small-sample averaging would be expected to produce, so no finding was recorded.

Alternative four: the encoder block count mismatch is a typographical error or a difference in what the table counts. The paper does not state which. The matched-value tolerance for integers is one unit, and the gap between four and three is exactly one, so no kernel check fails. The two statements still disagree as printed. The difference is reported here as an open item outside the sealed checks, and it does not affect any Table 2 value.

Alternative five: the abstract's upper bound of about 0.98 is a rounded average, while the printed rows are individual settings. The paper does not state how the averages were formed, so the comparison is inconclusive. Five AUROC rows and one AUPRC row exceed 0.98 in the printed table.

Figure 3 full-matrix AUROC and AUPRC values were not read from the figure image, and the Table S1 to S6 supplementary values were not retrieved.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN means only that the 24 F1 values in Table 2 are arithmetically consistent with the precision and recall printed beside them, within the check's stated tolerance. Twenty-three rows fall inside the printed rounding bounds, and one row lies 0.00003 outside them.

Not verified: the sampled AUROC and AUPRC values; the precision, recall and accuracy values as computed quantities; the full-matrix metrics in Figure 3; the ablation, DREAM5, PBMC, hESC and runtime figures reported in the text; the supplementary Tables S1 to S6; the GitHub repository and the Zenodo archive; and any re-run of training or inference. Accuracy cannot be recomputed from the printed values without per-iteration counts that the paper does not print.

The sealed checks describe printed numbers and nothing else. They say nothing about whether the inferred networks are biologically valid, whether the benchmark comparisons with the nine competing methods are fair, or whether the reported gains would hold on other data. The two textual discrepancies recorded above, the upper bound of the sampled ranges and the encoder block count, are open items for the authors and are not included in the verdict.
