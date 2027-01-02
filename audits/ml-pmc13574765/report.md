# Audit Report: CholBindNet as an interpretable neural network for cholesterol-binding site classification.

- Work ID: `ml-pmc13574765`
- Track: `ml-compbio`
- DOI: `10.1038/s42004-026-02064-w`
- PMCID: `PMC13574765`
- Journal: Communications chemistry

## Target Work & Canonical Source Anchors

- `pmc_pmc13574765` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13574765&retmode=xml` (SHA-256: `61d3ecdd67347e00fac1518461e90c7c58750d95446cb7169cb09afd4f9b2980`)

The audited article is a 2026 Communications Chemistry paper that describes CholBindNet, an atom-based graph neural network trained with positive-unlabeled learning to classify protein atoms lying within 5 Å of cholesterol in membrane-protein structures. The paper reports a curated set of 770 positive binding pockets from the Protein Data Bank (resolution at or below 3 Å, data until January 2025), 2762 unlabeled pockets, a 57-structure external validation set, a set of 109 PIEZO2 binding sites scored against all-atom molecular dynamics, and comparisons with P2Rank, DiffDock, Chai-1, LABind and AlphaFold3. The canonical source is the JATS XML for the article, retrieved from the NCBI PMC efetch endpoint with the hash above. The supplementary PDF was not retrieved, and the supplementary figures and tables were not downloaded; statements that refer only to them are listed as not retrieved below.

## Audited Claims & Verbatim Quotes

The audit tested the numerical claims in the Results text that print a count, a denominator and a percentage together, plus the percentages that print only a denominator. Each claim was extracted with the verified quote tool, so that every quoted passage is the source text of the article. The ten sealed checks cover these passages:

- The original P2Rank model: "identified at least one cholesterol-binding site in 20 of 57 proteins, corresponding to a positive recovery success rate of 35.1%".
- The retrained P2Rank range: "ranged from 42.1% to 47.4%", with the denominator of 57 taken from the external validation sentence.
- DiffDock: a performance score of 5.3%, over the same 57-structure external set.
- AlphaFold3: "evaluated on 55 targets", with "29 structures, corresponding to a performance score of 52.7%".
- Chai-1: "a subset of 23 structures", with a performance score of 13%.
- Chol-GNN on the same 23 samples: a success rate of 60.9% without pseudo-positives and 87.0% with pseudo-positives.
- The overlap analysis: "among the 369 unlabeled samples with overlap score above 0.2, 130 (35.2%) were classified as positive and 33 (8.9%) were classified as pseudo-positive".

The claims taken from the Methods and Table 1 and Table 2 were read and compared with each other, as described in the verification section, but only the percentages above were checked against a computed value.

## Deterministic Forensic Verification

Ten checks were sealed: four `contingency` checks and six `grim` checks. In each case the printed percentage was recomputed from the printed count and denominator, or, where the count is printed only as a word or is not printed, from the denominator alone. The checks are listed here with the values that were computed.

- P2Rank original: 20/57 = 35.088, which rounds to the printed 35.1. Printed values: 20, 57, 35.1.
- P2Rank retrained, low end: the printed 42.1% at n = 57 is reproduced by k = 24 (24/57 = 42.105). The count 24 is derived, not printed.
- P2Rank retrained, high end: the printed 47.4% at n = 57 is reproduced by k = 27 (27/57 = 47.368). The count 27 is derived.
- DiffDock: the printed 5.3% at n = 57 is reproduced by k = 3 (3/57 = 5.263). The count three is printed as a word, and the digit 3 is derived.
- AlphaFold3: 29/55 = 52.727, which rounds to the printed 52.7. Printed values: 29, 55, 52.7.
- Chai-1: the printed 13% at n = 23 is reproduced by k = 3 (3/23 = 13.043). The count is printed as a word, and the digit 3 is derived.
- Chol-GNN, without pseudo-positives: the printed 60.9% at n = 23 is reproduced by k = 14 (14/23 = 60.870). The count 14 is derived.
- Chol-GNN, with pseudo-positives: the printed 87.0% at n = 23 is reproduced by k = 20 (20/23 = 86.957). The count 20 is derived.
- Overlap positives: 130/369 = 35.230, which rounds to the printed 35.2. Printed values: 130, 369, 35.2.
- Overlap pseudo-positives: 33/369 = 8.943, which rounds to the printed 8.9. Printed values: 33, 369, 8.9.

Result of the sealed checks: 10 run, 10 passed, 10 sealed. Every recomputed value reproduces at the printed number of decimals, and no kernel check failed.

The following statements were read and compared but not sealed, with the reason for each:

- LABind: "one of the five evaluated structures, yielding a performance score of 20.0%". By hand, 1/5 = 20.0, which matches. The counts are printed as words ("one", "five"), and a word cannot be bound to a numeric input, so no check was sealed for this value.
- Unlabeled test share: the text says the 369 moved samples bring "the unlabeled test set to 33.3% of the entire unlabeled samples". Of 2762 unlabeled samples, 33.3% is between 919 and 921 samples (919/2762 = 33.27%, 921/2762 = 33.35%). Subtracting 369 leaves 550 to 552 samples from the remaining 2393, which is 22.98% to 23.07%. The text does not print the test fraction used for the remaining 2393 (the split is described only in Figure 2, which is an image), so the split cannot be tested. Not sealed.
- Positive split: 770 positives with 20% spies, and the remaining 80% split as 50/10/20%. Read as percentages of 770, these give 154 spies, 385 training, 77 validation and 154 test samples, which sum to 770. This is a count-only partition with no printed total, so it is not counted as a substantive check.
- Table 1: the atom subtype counts 17 + 8 + 9 + 2 + 1 = 37 match the "37 input channels" stated in the Methods. This is a count sum with no printed percentage and is not counted as substantive.
- Table 2: the loss, learning rate, epoch, batch size and dropout values match the Methods text for the GNN, GCN, GAT and 3DCNN models. This is a text-to-table comparison and is not counted as substantive.
- PIEZO2 sites: 109 + 23 = 132, which matches the "132 binding sites" in the text. Count only, not counted.
- P2Rank top five: 5 + 15 = 20, which matches the twenty proteins recovered. Count only, not counted.
- Retrained P2Rank mean (44.6 ± 2.4%) and top-five mean (13.7 ± 2.3%): the per-run counts are not printed, only the range 42.1% to 47.4%. The range is consistent with counts of 24 to 27 of 57, but a mean and standard deviation cannot be tested without the five run values. Not sealed.
- Median spy scores "exceeded 0.997" are in a supplementary figure; not retrieved, not tested.
- Figures 3, 8 and 9 show bar and box values that are printed only as images. They were not read as numbers and were not tested.
- Molecular dynamics totals: three replicas totalling 28.3 µs, while the GROMACS production run is stated as 310 ns. The longer Anton 3 runs are not itemized in the text, so the total cannot be reconciled from the printed values. Not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed check was tested for the count that reproduces the printed percentage at the printed decimals. The rounding interval for each printed percentage was computed as half a unit of the last printed decimal on either side. At n = 57, the printed 35.1% admits only k = 20 (the interval is [35.05, 35.15), and 20/57 = 35.088). At n = 57, the printed 42.1% admits only k = 24, and the printed 47.4% admits only k = 27. At n = 57, the printed 5.3% admits only k = 3. At n = 55, the printed 52.7% admits only k = 29. At n = 23, the printed 13% admits only k = 3, the printed 60.9% admits only k = 14, and the printed 87.0% admits only k = 20. At n = 369, the printed 35.2% admits only k = 130, and the printed 8.9% admits only k = 33.

The sensitivity to the denominator was also tested for the two values whose denominators are not self-evident. AlphaFold3 was evaluated on 55 targets, while the external set has 57 structures. With 57 as the denominator, 29/57 = 50.877, which would print as 50.9, so the printed 52.7% is consistent only with the denominator of 55. For the overlap analysis, the whole unlabeled set of 2762 would give 130/2762 = 4.707% and 33/2762 = 1.195%, which do not match the printed values. The overlap percentages therefore require the 369 overlap samples as their denominator, as the text states.

The mechanism in the diagram is arithmetic only. A printed count and its printed denominator give a percentage, which is compared with the printed percentage at the printed precision. No model output, no figure value and no supplementary value enters any sealed check.

## Falsification Checks & Alternative Explanations

For each sealed check, the paper's own definition of success was tested as the method. For P2Rank, a protein counts as recovered when at least one predicted pocket matches a ground truth site within the distance cutoff. For AlphaFold3, DiffDock and Chai-1, a prediction counts as successful when at least one predicted cholesterol molecule is within 5 Å of the experimental pose or the experimentally observed cholesterol. For the Chol-GNN and overlap percentages, the performance score is defined in the Figure 8 legend as the proportion of correctly predicted sites relative to the total number evaluated, and the overlap classes are set by percentile mapping of the score ranks at the 25th, 50th and 75th percentiles.

The alternative explanations considered were these. First, a different denominator: the AlphaFold3 value was tested against 57, which fails, and the overlap values were tested against 2762, which fails. Second, a different count for the derived values: in every case the interval of the printed percentage admits exactly one count, so no alternative count reproduces the printed value. Third, the word-form counts: the counts "one", "three" and "five" are printed as words, and the sealed checks use only the digit denominators and the derived counts, so the words were not bound. Fourth, a rounding difference: each recomputed value lies within half a unit of the printed decimal, so the rounding tolerance was not exceeded in any sealed check.

Two text-level discrepancies were also examined and are not sealed. The introduction and discussion describe more than 800 (about 800) high-resolution cholesterol-bound structures, while the Methods state 770 positive samples from the PDB and a separate external set of 57 structures. The sum 770 + 57 = 827 would satisfy "more than 800", but the text does not say that the two sets are combined, so the two values cannot be reconciled from the printed text. The Methods also state a resolution cut of below 3.5 Å for the docking inputs and at or below 3 Å for the positive set; these are different steps, so no count conflict is asserted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the ten sealed checks only. It does not cover model performance figures, bar and box values in Figures 3, 8 and 9, the supplementary figures and tables (not retrieved), the mean and standard deviation values for the retrained P2Rank models, the test fraction of the remaining unlabeled samples, the molecular dynamics totals, or the code and trained weights. The source code repository was not cloned and no model was rerun. The three sample sums and the one unreconciled total listed above are not findings, because the printed text does not state the relationship that would make them a defect.

The audit is limited to deterministic arithmetic on printed numbers. It cannot establish that the models perform as described, that the external validation is independent, or that the chosen definitions are appropriate for the biology. Those questions are outside the scope of this verdict.
