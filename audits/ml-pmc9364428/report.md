# Audit Report: Unified classification of mouse retinal ganglion cells by functional, morphological and molecular features.

- Work ID: `ml-pmc9364428`
- Track: `ml-compbio`
- PMCID: `PMC9364428`

## Target Work & Canonical Source Anchors

- `pmc_pmc9364428` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9364428&retmode=xml`

The paper reports light-response recordings from 1,859 mouse retinal ganglion cells (RGCs), their assignment to 34 functional types for classification, morphological reconstructions, and transcriptomic matches. A machine learning classifier was trained on 883 cells, calibrated on 500 and tested on 476. The audited printed content is the Results text that reports counts and percentages, the data split, and the two printed tables: the key resources table and the hyperparameter table for the automated classifier. The supplementary tables and figures were not downloaded, so no check depends on them.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited statements are the percentages and counts that the Results state in the same sentence. They include "we identified 78% (42/54) of the putative RGCs in this sample", "A total of 634 of the RGCs in our dataset (34%) were validated", "DS and OS RGCs represent a substantial fraction of the RGCs in the mouse retina (14/42; 33% of types)", and the split "a training set (n = 883), a calibration set (n = 500), and a test set for model evaluation (n = 476)". The validation comparison "65% correct, n = 221 cells" and "59% correct, n = 255 cells" was also audited. The hyperparameter table row "Probability of ensemble membership" was audited for arithmetic.

## Deterministic Forensic Verification

Seven checks were sealed: two findings and five that reproduce.

Finding 1, overall accuracy (chk-t3-overall-accuracy). The paper states that "the performance of the classifier was evaluated on the test set" and that "classification accuracy was 59% overall". The next paragraph splits the same test set into 221 validated cells (65% correct) and 255 unvalidated cells (59% correct). The two groups add to the full 476 test cells, so the overall accuracy must be their weighted mean: (221 x 65 + 255 x 59) / 476 = 61.8%. With both subgroup values at their rounding limits the range is 61.3% to 62.3%. The printed 59% is 2.8 points below the weighted mean, and the kernel tolerance is 1.0 point. Tier 2, does not affect the headline.

Finding 2, transcriptome count (chk-t4-transcriptome-count). One STAR Methods paragraph maps "each of the 103 RGC transcriptomes" to a molecular cluster and then assigns a label to "each of the 105 transcriptomes profiled in this study". The Results give 103. Tier 3, does not affect the headline.

The five reproducing checks are as follows. Three are percentage checks: 42 of 54 (78%), 634 of 1,859 (34%) and 14 of 42 (33%). Each printed percentage reproduces at integer precision from its count and printed denominator. Two are partition checks: 883 + 500 + 476 = 1,859 cells, and 221 + 255 = 476 test cells.

Counting the checks after the final seal: 7 checks were run, 5 verified clean (3 contingency and 2 flow partition checks) and 2 were sealed as findings. Percentage cells run: 3, all passing. Partition sums run: 2, both passing.

Other arithmetic was compared by reading and matches the printed values: 42 + 6 = 48 identified spiking cells, 10 + 12 = 22 identified non-spiking cells, 37 of 42 types illustrated, and 1 / 34 = 2.9% chance accuracy.

## Counterfactual Mechanism & Sensitivity Analysis

The sealed percentage checks have no alternative denominator that the paper leaves open: 54 is printed as the denominator, 1,859 is the printed dataset size and 42 is the printed type count. The threshold for a miss is half a unit in the last printed digit, which is 0.5 percentage points at integer precision. All three printed percentages lie within that threshold of their exact values.

The accuracy finding would disappear if the overall figure were about 62%, or if the validated-cell accuracy were about 59%. A subgroup pair of 65% and 59% cannot average to 59% unless almost all cells are unvalidated, and the paper prints 221 validated cells. The finding concerns the size of one summary figure: the overall value understates, rather than overstates, the performance implied by the subgroups.

## Falsification Checks & Alternative Explanations

For the 59% overall figure, three alternatives were tested. A different population is not supported, because the text says performance was evaluated on the test set and the two subgroups cover all 476 test cells. Thresholding does not explain it, because the sentence says the figure is without thresholding and no cells are missing from the subgroups. An accuracy averaged over types would be a different quantity, but the paper does not describe one. For the 105 transcriptomes, a count before quality filtering is possible, but the sentence says each of the 105 received a label.

For the per-type statement, 9 types with 0% sensitivity and 24 other types give 33, while the dataset has 34 types. A type absent from the 476 test cells would explain this; the paper does not say so, so the item stays open. For the ECOC membership row, the three printed probabilities (22.2%, 38.2%, 60.4%) sum to 120.8%. Because 22.2 + 38.2 = 60.4, the value labelled null equals the share of the other two together, and the null share would then be 39.6%. The paper does not state that the three are exclusive, so the row is reported and not sealed.

The split percentages given as about 50% and about 25% are approximate and were not sealed. The printed counts give 47.5% and 26.9% of the 1,859 cells. The 80% accuracy at a margin of 0.205 and the 49% unclassified fraction have no printed denominators. The 89% coverage estimate and the 75% top-three accuracy have no printed counts. These statements were compared with the printed values but not tested.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two items: an overall accuracy that the paper's own subgroup accuracies do not allow, and two different transcriptome counts in one Methods paragraph. Neither changes the cell typology. The per-type accuracies and the accuracy at the 0.205 margin are not tested, because their denominators are not printed. Two items are open for the authors to confirm: the per-type count of 9 plus 24 against 34 types, and the ECOC membership probabilities. The supplementary tables and figures were not downloaded. The verdict does not evaluate the classifier design, the choice of features, or the external validation.
