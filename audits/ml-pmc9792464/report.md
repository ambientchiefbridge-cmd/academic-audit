# Audit Report: A large language model for electronic health records.

- Work ID: `ml-pmc9792464`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-022-00742-2`
- PMCID: `PMC9792464`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

The canonical source is the JATS full-text XML for PMC9792464 (`pmc_pmc9792464`, `jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9792464&retmode=xml` with SHA-256 `15fd2d3acc5b44be15a3d61737aeb6db29a210d8057d52b7015c39550097d45d`. The paper, published in NPJ digital medicine in 2022, describes GatorTron, a family of clinical transformer language models with 345 million, 3.9 billion and 8.9 billion parameters (Table 3). It evaluates them on five clinical NLP tasks drawn from six public benchmarks: clinical concept extraction (2010 i2b2, 2012 i2b2, 2018 n2c2), medical relation extraction (2018 n2c2), semantic textual similarity (2019 n2c2), natural language inference (MedNLI), and medical question answering (emrQA).

The precheck found three tables, four figures, two supplement files, and four linked code repositories. It found no retraction notices, no prior scrutiny, and no flagged fabrication or statistical leads. The study design is a model-development and benchmark-comparison study, not a trial, so there is no trial registry to compare against. This bundle was written from the JATS text and the three tables only.

## Audited Claims & Verbatim Quotes

The Methods state the metric used for the concept and relation tasks. Verified verbatim: "We used precision, recall, and F1 score for evaluation." This sentence is the basis for the F1 harmonic-mean checks.

The headline Table 1 row for the largest model, verified verbatim from the table: "GatorTron-large 0.8880 0.9116 0.8996 0.7862 0.8333 0.8091 0.8979 0.9021 0.9000 0.9776 0.9482 0.9627". The text states the same best F1 values: "achieved the best F1 scores of 0.8996, 0.8091, and 0.9000" and "the best F1 score of 0.9627".

Four text claims about Table 2 were compared with the printed table values. Verified verbatim: "the GatorTron-large model achieved the best accuracy of 0.9020, outperforming the BioBERT and ClinicalBERT by 9.6% and 7.5%, respectively." Verified verbatim: "GatorTron-large also achieved the best exact match score of 0.9301, outperforming BioBERT and ClinicalBERT by 9.5% and 7.77%, respectively." Verified verbatim from the abstract: "9.6% and 9.5% improvement in accuracy for NLI and MQA". Verified verbatim: "exact match score of 0.3155, outperforming the BioBERT and ClinicalBERT by 6.8% and 7.5%". Each of these is addressed in the verification section below.

## Deterministic Forensic Verification

Rows run: 26. Each Table 1 row that prints precision, recall and F1 (7 models across 4 task columns, minus the NA cells for ClinicalBERT) was recomputed as F1 = 2PR/(P+R) from the printed P and R. The two ClinicalBERT cells that print only F1 (2010 and 2012 i2b2) cannot be recomputed and were not used. For each row I also computed the feasible range of the true F1 when each printed P and R may differ by half a unit in the fourth decimal. All 26 rows are consistent with their printed F1 under that rounding model.

Rows sealed: 4. These are the four GatorTron-large rows, which carry the headline claims. Each was sealed as a `stem_metrics_forensics` classification_metric_algebra check at four decimals. The kernel's F1 tolerance at this setting is 0.008, which is coarse, so the rounding-interval calculation above is the tighter test, and it is reported here as my own computation.

| Task (Table 1 column) | Printed P | Printed R | Printed F1 | Derived F1 2PR/(P+R) | Feasible true F1 range | Printed minus derived (x 1e-4) |
|---|---|---|---|---|---|---|
| 2010 i2b2 concept | 0.8880 | 0.9116 | 0.8996 | 0.899645 | [0.899595, 0.899650] | -0.45 |
| 2012 i2b2 concept | 0.7862 | 0.8333 | 0.8091 | 0.809065 | [0.809050, 0.809115] | +0.35 |
| 2018 n2c2 concept | 0.8979 | 0.9021 | 0.9000 | 0.899995 | [0.899950, 0.900045] | +0.05 |
| 2018 n2c2 relation | 0.9776 | 0.9482 | 0.9627 | 0.962676 | [0.962650, 0.962726] | +0.24 |

All values in this table are printed (P, R, F1) or derived from printed values (the derived F1 and the feasible range). None were read from a figure image.

Rows near the rounding threshold, not sealed: BioBERT on the 2018 n2c2 relation task has a feasible true-F1 range of only 0.18 x 1e-4 width ([0.955532, 0.955550]), and the derived value 0.955582 lies above the printed value's rounding interval. The printed 0.9555 is reachable only when the true precision and recall both sit near the lower edge of their intervals. GatorTron-medium on the 2012 i2b2 task has a range of 0.34 x 1e-4 width ([0.802216, 0.802250]). BioBERT on the 2012 i2b2 task has a range of 0.57 x 1e-4 width. All three remain consistent under the rounding model, so none is counted as a discrepancy.

Text-to-table comparisons (not counted, reported only). The text states the NLI accuracy gain over BioBERT as 9.6 points. From the printed values, 0.9020 minus 0.8050 is 0.0970, or 9.70 points. Half-unit rounding on each input gives a range of 9.69 to 9.71 points, so the derived gain misses the 9.6 reading by about 0.05 point. That miss is below the 0.2-point threshold for counted discrepancies. The gain over ClinicalBERT (0.9020 minus 0.8270, or 7.50 points) matches the printed 7.5.

The relation exact-match score is printed as 0.9301 in the text but as 0.9310 in the table. The table value reproduces both printed percentages: 0.9310 minus 0.8361 is 9.49 points (printed 9.5), and 0.9310 minus 0.8533 is 7.77 points (printed 7.77). The text value 0.9301 would give 9.40 and 7.68. The difference is a single-digit transposition in the text, and it is not counted.

The abstract describes the 9.5-point gain as "improvement in accuracy for NLI and MQA", but the Methods state that the MQA evaluation uses F1 and exact match, and the 9.5 figure matches the relation exact-match comparison. This is a wording point and is not counted.

The medication exact-match claims reproduce: 0.3155 minus 0.2475 is 6.80 points (printed 6.8), and 0.3155 minus 0.2406 is 7.49 points (printed 7.5 after rounding).

The abstract states that the model was scaled "from 110 million to 8.9 billion parameters", while Table 3 and the Results give 345 million for the base model. This is a parameter-count difference, not a rounding difference. I did not seal it as a finding because no kernel check for it was run, and I flag it for review.

The stated ratio "~10 times of the base setting" for the 3.9 billion-parameter medium model is 11.3 when computed from the printed 345 million base count. This is an approximate phrase and is not counted.

Table 3 lists 1024, 2560 and 3584 hidden units with 16, 40 and 56 attention heads. The hidden size divided by the head count is 64 in all three rows. This is derived arithmetic and is not a kernel check.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The F1 score is a deterministic function of the printed precision and recall. Because the paper states that precision, recall and F1 were the evaluation scores, the recomputation uses the harmonic mean directly. If the printed F1 were instead a different aggregate, such as a macro-average over classes, it would generally not equal the harmonic mean of the printed P and R, but the paper does not state an averaging scheme, so this is a limit on what the test can show.

Sensitivity: allowing each printed P and R to move by half a unit in the fourth decimal moves the derived F1 by at most about 0.00005 in the rows sealed here. The sealed rows fall within these bounds. A printed F1 that lay outside the feasible range would have required an input value different from the one printed, and none of the 26 rows did.

Value that would reproduce the printed number: for each sealed row the derived F1 is already within 0.5 x 1e-4 of the printed value, so no alternative input value is needed.

## Falsification Checks & Alternative Explanations

Each sealed check cites the Methods sentence "We used precision, recall, and F1 score for evaluation." as its methods quote. The alternative that the table reports a different averaging scheme was tested by the consistency of the harmonic relation itself: if the printed F1 had been an aggregate other than the harmonic mean of the printed P and R, the four sealed rows would not all fall inside their rounding intervals, and they do.

Alternative explanation for the text-to-table differences: the 9.6 gain could reflect a different BioBERT accuracy that is not printed in the table. That value cannot be tested from this paper, so the difference is reported and not counted. The 0.9301 relation value is best explained as a transcription difference, since the table value reproduces the printed percentages.

Alternative explanation for the parameter-count statement: the 110 million figure in the abstract may refer to a starting architecture of a different size. The paper does not say so, so the statement is reported as an internal inconsistency for review rather than as a verified claim.

## Limitations & Scope of Verdict

The verdict covers only the printed Table 1 precision, recall and F1 values, recomputed for the four headline GatorTron-large rows and checked for all 26 printed rows. It does not cover the Table 2 scores, which print no precision or recall and so cannot be checked by the same algebra. The verdict is REPRODUCED_CLEAN because at least two substantive checks reproduced, and it does not assess the clinical validity of the models, the benchmark design, or the training corpus.

Not examined: the four figure images, the two supplement files, the linked code repositories, the training corpus, and any re-execution of the models or the benchmark tasks. The MedNLI and emrQA values in Table 2 were compared with text statements only, and no recomputation was possible from the printed summaries.

Rows run: 26. Rows sealed: 4. Discrepancies reported and not counted: the 9.6-point NLI gain (9.70 derived), the 0.9301 text value against the 0.9310 table value, the abstract's wording of the MQA metric, the 110 million abstract parameter count against 345 million in the table, and the approximate "~10 times" ratio (11.3 derived). The parameter-count point is flagged for review, not sealed.
