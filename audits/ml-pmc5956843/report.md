# Audit Report: Optimizing taxonomic classification of marker-gene amplicon sequences with QIIME 2's q2-feature-classifier plugin.

- Work ID: `ml-pmc5956843`
- Track: `ml-compbio`
- DOI: `10.1186/s40168-018-0470-z`
- PMCID: `PMC5956843`
- Journal: Microbiome

## Target Work & Canonical Source Anchors

- `pmc_pmc5956843` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5956843&retmode=xml` (SHA-256: `a048bee30f9153d22bcfdbac09ad15a14f73c14da59173838b3abeb112fd26a9`)

The target is a 2018 methods paper in Microbiome that introduces the q2-feature-classifier plugin for QIIME 2 and benchmarks several taxonomy classifiers for marker-gene amplicon sequences. The benchmark uses three evaluations: mock communities, cross-validated simulated reads and novel-taxa simulations. The paper's main results are summarised in Table 2, which lists F-measure, precision and recall for each optimised configuration under the three evaluations. Table 1 lists 19 mock communities, 15 bacterial 16S rRNA gene studies and 4 fungal ITS studies, which matches the text.

The audit used the canonical PMC JATS XML, cached and hashed as recorded in the snapshot above. Sequence data, reference databases and the tax-credit notebooks were not available in the cache, so no classifier run was repeated. The checks below therefore test only the arithmetic that links the printed numbers in Table 2.

## Audited Claims & Verbatim Quotes

The Methods define the F-measure. The verified quote reads: "F-measure = 2 × precision × recall/(precision+recall), or the harmonic mean of precision and recall."

Table 2, balanced 16S rRNA gene block, NB-bespoke [6,6]:0.9 row. The verified table row reads: "NB-bespoke [6,6]:0.9 0.705 0.98 0.582 0.827 0.931 0.744 0.165 0.243 0.125". The three triplets are the mock, cross-validated and novel-taxa F, P and R values, in that order.

Table 2, balanced 16S rRNA gene block, [7,7]:0.92 row. The verified table row reads: "[7,7]:0.92 0.712 0.978 0.592 0.831 0.931 0.751 0.151 0.221 0.115".

The results text describes the optimised naive Bayes bespoke configuration as achieving significantly higher F-measure, with a paired t test P below 0.05. No test statistic is printed for that comparison, so it was not recomputed.

## Deterministic Forensic Verification

The printed values are the F-measure, precision and recall in Table 2. The derived values are the F1 computed from the printed precision and recall using the formula in the Methods. Each check uses the kernel check type stem_metrics_forensics in classification_metric_algebra mode with three decimal places. The kernel tolerance for F1 is 0.008.

Check 1, cross-validated [6,6]:0.9 row. Printed P 0.931 and R 0.744 give a derived F1 of 0.82706. The printed F1 is 0.827. The difference is 0.00006. Verdict REPRODUCED_CLEAN.

Check 2, novel-taxa [6,6]:0.9 row. Printed P 0.243 and R 0.125 give a derived F1 of 0.16508. The printed F1 is 0.165. The difference is 0.00008. Verdict REPRODUCED_CLEAN.

Check 3, cross-validated [7,7]:0.92 row. Printed P 0.931 and R 0.751 give a derived F1 of 0.83137. The printed F1 is 0.831. The difference is 0.00037. Verdict REPRODUCED_CLEAN.

Check 4, novel-taxa [7,7]:0.92 row. Printed P 0.221 and R 0.115 give a derived F1 of 0.15128. The printed F1 is 0.151. The difference is 0.00028. Verdict REPRODUCED_CLEAN.

The four substantive checks therefore reproduce. Their maximum difference between derived and printed F1 is 0.00037.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed precision and recall to the derived F1, and the rows that were not counted. The diagram does not use values read from a figure image. Figures 1 to 5 were not used for any value.

The sensitivity threshold follows the half-unit rule. At three decimal places the half-unit is 0.0005, so a row would be flagged only when the derived and printed F1 differ by more than 0.001. The four checked rows differ by at most 0.00037 and would not be flagged.

Two groups of printed F1 values would be flagged at that threshold and were not counted. In the mock-community block, the printed F1 for NB-bespoke [6,6]:0.9 is 0.705, while the derived F1 from the printed mock precision 0.980 and recall 0.582 is 0.7303. The difference is 0.0253. For NB-bespoke [7,7]:0.92 the printed mock F1 is 0.712 against a derived 0.7375, a difference of 0.0255. In the fungal cross-validated block, NB-bespoke [6,6]:0.94 prints an F1 of 0.874, while the derived value from printed precision 0.935 and recall 0.827 is 0.8777, a difference of 0.0037.

The mock-block difference is consistent with an F1 averaged over mock communities, because the average of per-sample F1 values is not generally equal to the harmonic mean of averaged precision and recall. The paper states that the mock F1 is averaged across mock communities. The paper does not state the averaging method for the fungal block, and the cross-validated 16S rows match the harmonic mean exactly, so the cause of the fungal difference is not established.

## Falsification Checks & Alternative Explanations

Averaging. The printed mock F1 values are described as averages across mock communities. An average of per-community F1 values can sit below the harmonic mean of the averaged precision and recall, which is the pattern seen in the mock rows. This alternative is not ruled out by the paper, so the mock differences were not counted as findings.

Rounding. The four checked rows match to three decimals, so a rounding explanation cannot account for the mock or fungal differences, which are far larger than the half-unit of 0.0005.

Discrepancies seen but not counted. These were recorded and left out of the checks.

1. The mock-block F1 differences of about 0.025 described above. Not counted because averaging is not ruled out.
2. The fungal cross-validated F1 difference of 0.0037 described above. Not counted because the averaging method for that block is not stated and the difference is small.
3. The runtime slopes in seconds per sequence are printed in the text without the underlying counts, and the Pearson R squared values appear only in the Figure 2c inset, which was not read. Not checked.
4. The paired t test P values for the comparisons of F-measure between optimised classifiers are stated without test statistics or degrees of freedom. Not recomputed.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of four F1 values in Table 2 and nothing else. No classifier was run, no reference database was used, and no raw mock or simulated data were available. The verdict therefore does not assess whether the classifier rankings, the optimised configurations or the runtime claims are correct.

The four checks are identities between printed values. They verify internal consistency of those printed numbers and cannot detect errors that are carried consistently through precision, recall and F1. The mock and fungal F1 values that did not reproduce are reported above as discrepancies, and their status as either averaging artefacts or errors is not determined by this audit.
