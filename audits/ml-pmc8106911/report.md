# Audit Report: BACPHLIP: predicting bacteriophage lifestyle from conserved protein domains.

- Work ID: `ml-pmc8106911`
- Track: `ml-compbio`
- DOI: `10.7717/peerj.11396`
- PMCID: `PMC8106911`
- Journal: PeerJ

## Target Work & Canonical Source Anchors

- `pmc_pmc8106911` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8106911&retmode=xml` (cached source used for every quotation in this bundle; the full-text XML was read as printed).

The paper describes BACPHLIP, a Random Forest classifier that predicts whether a bacteriophage genome is temperate or virulent from the presence of lysogeny-associated protein domains. The labelled set of 1,057 phages was split randomly 60:40 into a training set of 634 and a testing set of 423 (240 temperate and 183 virulent). The testing set was held out during model development. Tables 2 to 4 give the testing-set confusion matrices for BACPHLIP, the Mavrich and Hatfull (2017) method, and PHACTS. Table 1 gives accuracy, balanced accuracy, Matthews correlation coefficient (MCC) and F1 for the three methods. Table 5 gives search-term counts for the 371 starting domains and the 206 domains retained for the model. The paper also reports a 157-genome subset defined by sequence identity. The code repositories and the Zenodo archive named in the Data and code availability statement, and Figure 1, were not retrieved or downloaded; no figure value was read.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

- Table 1, F1-score row: "F1-score 0.985 0.939 0.837" (BACPHLIP, Mavrich and Hatfull, PHACTS).
- Table 1, accuracy row: "Accuracy 0.983 0.955 0.79".
- Results, Evaluating paragraph: "BACPHLIP achieved a low error rate of only 1.7% (equivalent to a 98.3% classification accuracy with 415/423 correct predictions, Fig. 1 )."
- Results, Phylogenetic paragraph: "BACPHLIP still achieved 96.5% accuracy (82% and 93% for PHACTS McNair, Bailey & Edwards (2012) and Mavrich & Hatfull (2017))."
- Abstract: "BACPHLIP has an accuracy of 98% greatly exceeding that of the previously existing tools (79%)."
- Table 3, Mavrich and Hatfull matrix: "Virulent 180 3 Temperate 16 224". Table 2, BACPHLIP matrix: "Virulent 182 1 Temperate 6 234".

## Deterministic Forensic Verification

Four checks are sealed. Two are FINDING_CONFIRMED and two are REPRODUCED_CLEAN.

Check chk-01 (stem_metrics_forensics, classification_metric_algebra) uses the Mavrich and Hatfull counts from Table 3, with the temperate class as positive (TP 224, FP 3, TN 180, FN 16) and the printed accuracy 0.955 and F1 0.939. The accuracy reproduces (derived 404/423 = 0.9551). The F1 does not: the derived value is 0.9593, a difference of 0.0203 against a kernel tolerance of 0.008. This is a FINDING_CONFIRMED.

Check chk-02 uses the BACPHLIP counts (TP 234, FP 1, TN 182, FN 6) with the same convention. The derived accuracy is 0.9835 (printed 0.983) and the derived F1 is 0.9853 (printed 0.985). REPRODUCED_CLEAN.

Check chk-03 uses the PHACTS counts (TP 229, FP 78, TN 105, FN 11). The derived accuracy is 0.7896 (printed 0.79) and the derived F1 is 0.8373 (printed 0.837). REPRODUCED_CLEAN.

Check chk-04 (claim_consistency, flow, unit observations, partition true) tests the Results count of 415 correct predictions against the Table 2 diagonal cells 182 and 234. The diagonal gives 416, so the check returns CLAIM_CONSISTENCY_MISMATCH. This is a FINDING_CONFIRMED.

Derived values outside the kernel: balanced accuracy (adjusted, as the Table 1 caption states) is 0.9695, 0.9169 and 0.5279 for BACPHLIP, Mavrich and Hatfull, and PHACTS, matching the printed 0.97, 0.917 and 0.528. MCC is 0.9667, 0.9110 and 0.5863, matching the printed 0.967, 0.911 and 0.586. Each confusion matrix row total is 183 or 240, and the matrix totals are 423 in every case. Error counts are 7, 19 and 89 (derived), giving 1.7, 4.5 and 21 percent error (derived).

Counts of checks: 4 checks were run and 4 were sealed. Of these, 2 are FINDING_CONFIRMED and 2 are REPRODUCED_CLEAN. One printed value could not be sealed (see below). The text also reports 96.5 percent accuracy on 157 genomes. Derived: no integer count over 157 gives a value that rounds to 96.5 percent, since 151 of 157 is 96.2 percent and 152 of 157 is 96.8 percent. The percent-to-proportion conversion needs the constant 100 printed in a passage to bind the value, and no passage of the source prints 100 in its body. This row is therefore not sealed and is listed as unsealed, with the derived arithmetic above.

## Counterfactual Mechanism & Sensitivity Analysis

For chk-01, the printed F1 of 0.939 would reproduce with a single digit changed from the derived 0.959 (the second decimal digit 5 would have to read 3). No other F1 convention in this paper reproduces 0.939 (derived): the virulent-positive F1 is 0.950, the unweighted average of the two class F1 values is 0.955, and the support-weighted average is 0.955. The gap cannot be closed by rounding, because the 3-decimal printed value would need to move by 0.020. The ranking of the three methods is unchanged at either value: BACPHLIP's 0.985 is above both.

For chk-04, the printed count of 415 would require 8 errors, an error rate of 1.89 percent (derived) and an accuracy of 98.11 percent (derived). The printed 1.7 percent error and 98.3 percent accuracy both match 416 correct predictions from the Table 2 diagonal (derived 416/423 = 98.35 percent, and 7 errors give 1.65 percent). Changing the count from 415 to 416 would close the gap, a one-digit change. The paper does not state the intended value. The headline accuracy of 98 percent in the abstract is unaffected by either value.

For the unsealed 96.5 percent value, a count of 151 or 152 would be needed; neither is printed, and the paper gives no other denominator for this sentence. The 82 and 93 percent values in the same sentence are consistent with 157 (128 or 129, and 146, respectively; derived), so 157 is the denominator the sentence uses.

![Mechanism diagram](diagrams/mechanism.svg)

## Falsification Checks & Alternative Explanations

Alternative for chk-01: the F1 uses a different positive class, a macro average or a support-weighted average. All three were computed and none gives 0.939 (virulent positive 0.950; macro 0.955; weighted 0.955; derived). The paper does not state which class is positive. The same temperate-positive convention reproduces the printed BACPHLIP and PHACTS F1 values, which supports it as the convention the table uses.

Alternative for chk-01: an alternative split or a reimplementation. The Methods describe one random 60:40 split and one Random Forest. The repositories and archive named in the Data and code availability statement were not retrieved, so no reimplementation was checked. This alternative is therefore neither confirmed nor excluded.

Alternative for chk-04: a denominator other than 423, or one excluded genome. The paper gives 423 testing genomes with no exclusion described, and the printed 1.7 percent error and 98.3 percent accuracy both match 416 correct, so these alternatives are not supported by the paper.

Alternative for chk-04: the 415 is a different quantity, such as correct predictions after a threshold. The Results sentence describes "415/423 correct predictions" for the same classifier and test set that Table 2 describes, so no other quantity is printed for this sentence.

Unsealed observations, with reasons. (a) The 96.5 percent accuracy on 157 genomes is arithmetically inconsistent with a count over 157 (derived), but it cannot be bound because the constant 100 is not printed in any passage. (b) The 157-genome subset is described only in prose; its membership is not listed, so no subset recount was possible. (c) Table 5 columns are not partitions because a domain description can contain several search terms, so the column sums (for example 420 against 371 starting domains) do not test anything; each row decreases monotonically from starting to model to top 50 to top 20, as printed. (d) The text says the other methods' accuracy was reported "82% and 93%" on 157 genomes; both values are consistent with 157 (derived) but not sealed, since they depend on the same unbound percentage sentence.

## Limitations & Scope of Verdict

The verdict covers the printed Tables 1 to 5, the abstract accuracy sentence, and the Results sentences on accuracy, error counts and the 157-genome subset. It does not cover the model's behaviour on new genomes, the training procedure (which was not re-run), or the repositories and archive, which were not retrieved. Figure 1 was not downloaded. Balanced accuracy and MCC were recomputed by hand from the matrices and are not kernel-checked. The two FINDING_CONFIRMED results are small, and the headline claim of 98 percent accuracy and superior performance is unaffected by either of them (headline impact does_not_affect_headline). The verdict describes printed values only and makes no statement about the authors' purpose or conduct.
