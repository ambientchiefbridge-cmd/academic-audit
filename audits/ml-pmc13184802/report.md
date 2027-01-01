# Audit Report: Molecular arms race classifier for decrypting venom peptide and ion channel interactions.

- Work ID: `ml-pmc13184802`
- Track: `ml-compbio`
- DOI: `10.1039/d5dd00498e`
- PMCID: `PMC13184802`
- Journal: Digital discovery

## Target Work & Canonical Source Anchors

The source is the JATS XML of the article, `pmc_pmc13184802` (`jats_xml`), retrieved from the NCBI efetch endpoint (SHA-256 recorded in `source_snapshot.json`). The paper introduces the Molecular Arms Race Classifier (MARC), a random forest classifier over ESM-2 and ProtLearn features that predicts the ion channel class targeted by venom peptides. The Methods state that 4007 venom compounds from more than 500 species were used for training and testing. Those compounds were divided into a training set (80%) and a testing set (20%) with stratified sampling, and the training set was balanced with SMOTE. The Results apply the classifier to 1158 putative teretoxins and report framework counts for the K+ channel targeting teretoxins.

The audit covers the printed counts and percentages in the article text and the figure legends that the XML carries. Table 1 is supplied in the XML as a graphic. The image was not retrieved, so its cell values were not read. Its sums are not tested here. Figures 2 and 3 are also graphics. Their plotted accuracy, precision, recall and F1 values were not read from the images, and the only values tested are those printed in the text and legends.

## Audited Claims & Verbatim Quotes

Five quantities were tested against their printed denominators. Each is quoted from the source.

1. Framework 9 of the K+ channel targeting teretoxins: "representing 61% of the K + channel targeting teretoxins (17 out of 28)". Recomputed: 17/28 = 60.71%, which rounds to 61%. Reproduces.
2. Frameworks 33 and a novel framework: "framework 33 (29%, 8 out of 28)" and "a novel framework (7%, 2 out of 28)". Recomputed: 8/28 = 28.57%, which rounds to 29%; 2/28 = 7.14%, which rounds to 7%. Both reproduce.
3. Framework 22: "framework 22 (3%, 1 out of 28)". Recomputed: 1/28 = 3.571%, which rounds to 4% at whole-number precision. The printed 3% does not reproduce.
4. K+ channel targeting compounds: "48% of the total K + channel targeting compounds (263 out of 544)". Recomputed: 263/544 = 48.35%, which rounds to 48%. Reproduces.
5. Dataset split: "sequences of 3205 (out of 4007; 80%) and tested on 801 (out of 4007; 20%)". The two printed counts sum to 4006. The Methods and Results state the dataset size as 4007 ("we examined 4007 venom compounds"), and the four class totals printed in the Methods (sodium 696, potassium 544, calcium 220, non-ion channel 2547) also sum to 4007. The printed percentages reproduce on either total: 3205/4007 = 79.98% and 801/4007 = 19.99%.

Other printed figures were checked against the text and the figure legends. The AUC for the panel with the cone snail peptides removed is "average AUC score of 0.98" in the Results and "micro-average AUC value of ... 0.99 (right - without cone dataset)" in the Figure 2 legend. The gap is 0.01, which equals the sum of the two half-units of the printed precision, so it is within tolerance and is not treated as a finding. The 0.80 value with cone peptides is printed identically in both places. The introduction gives 810 (about 6%) of 13,267 scorpion toxin entries, which recomputes to 6.10%, and 368 (about 35%) of 1037 scorpion venom peptide results, which recomputes to 35.49%. Both round to the printed values.

## Deterministic Forensic Verification

Rows run by the kernel: 5 percentage cells across three `contingency` checks (chk-1, 3 cells; chk-2, 1 cell; chk-4, 1 cell) and one `supplement_conservation` denominator check (chk-3, one partition with two subgroup counts). Rows that passed: 4 of the 5 percentage cells (17/28 to 61%, 8/28 to 29%, 2/28 to 7%, 263/544 to 48%). Rows that failed and were sealed: 1 (framework 22, 1/28 printed as 3%). Sealed failing checks: 2 (chk-2 and chk-3). Sealed passing checks: 2 (chk-1 and chk-4). Total sealed checks: 4.

Sums and ratios recomputed by hand, not sealed because they reproduce: 696 + 544 + 220 + 2547 = 4007; 17 + 8 + 1 + 2 = 28; 20% of 4007 = 801.4 and 80% of 4007 = 3205.6, consistent with the printed 801 and 3205 individually. The failing sum is chk-3, where the printed parts total 4006 against a printed total of 4007.

The kernel outputs are as follows. chk-2 returns CONTINGENCY_MARGIN_IMPOSSIBILITY on the percentage_mismatch anomaly for count 1 of denominator 28 at 0 decimals. chk-3 returns SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY with a discrepancy of -1 (subgroup sum 4006 against 4007). The two passing contingency checks return REPRODUCED_CLEAN.

Severity. The framework 22 rounding miss (chk-2) is tier3_minor_rounding and does not affect the headline results, which concern classifier accuracy and AUC. The one-sample gap in the split (chk-3) is tier2_table_arithmetic and is not expected to change the reported metrics materially. This audit did not recompute the classifier metrics, so that expectation is not tested here.

Benign alternatives tested before sealing. For chk-2, rerunning the percentage under every denominator the printed 3% would accept gives denominators 29 to 40, since 100/d must lie in [2.5, 3.5). Those denominators are not adopted. The paper prints 28 as the K+ teretoxin total in the same paragraph, and the framework counts 17, 8, 1 and 2 sum to that 28. No count out of 28 rounds to 3%. The count implied by the printed percentage is 0.84 out of 28, which is nearest to the printed count of 1 and gives 4%. For chk-3, rerunning with a total of 4006 makes 3205 and 801 both round to 80% and 20%. That alternative is not adopted, because the paper prints 4007 three times in the split and Methods sentences and the class totals sum to 4007. No missing-data footnote, excluded-sample count or exclusion rule is printed for the split. Shifting the training count from 3205 to 3206 would close the gap, which the report states for the reader.

The check count follows the `checks` list printed by the bundle verifier after the final seal. The four sealed checks are chk-1 (REPRODUCED_CLEAN), chk-2 (FINDING_CONFIRMED, tier3), chk-3 (FINDING_CONFIRMED, tier2) and chk-4 (REPRODUCED_CLEAN).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the counts 17, 8, 1, 2, 263, 3205, 801, 4007 and the percentages 61%, 29%, 3%, 7%, 48%. Derived values are 28 and 544 (from the printed totals "out of 28" and "out of 544"), the exact percentages 60.71%, 28.57%, 3.57%, 7.14% and 48.35%, and the subgroup sum 4006.

For the framework 22 row, the rounding window for the printed 3% at denominator 28 is [2.5%, 3.5%). The exact value 3.571% lies outside that window by 0.071 percentage points, so the failure is not within the half-unit tolerance. The printed percentage would reproduce at denominator 29 to 40, and it would reproduce if the printed count were 1 with any total from 29 to 40. The text states 28, so those values are not the paper's denominator.

For the split, the printed value that would reproduce the total is a training count of 3206 (3206 + 801 = 4007). Alternatively, a test count of 802 would close the gap. Either one-digit change would reconcile the counts. The paper's printed 80% and 20% are consistent with either reading.

## Falsification Checks & Alternative Explanations

The framework 22 check was tested under alternative denominators (29 to 40). The paper's explicit total of 28 in the same sentence and the paragraph, together with the framework counts summing to 28, rules those alternatives out. No missing-data footnote applies to these counts.

The split check was tested under a total of 4006. The printed counts then match the printed percentages, but the paper states 4007 in three places and prints class totals summing to 4007. No exclusion, missing-data statement or supplementary count is printed that would explain the one-sample gap. The supplementary archive named in the article (Zenodo record) was not retrieved, so any explanation it might contain is unknown to this audit.

Text-to-table agreement was not sufficient alone. The AUC pair (0.98 and 0.99) differs by exactly the sum of the two half-units and passes. The remaining checks are recomputations from printed counts, not text-against-table matches.

The classifier metrics (accuracy, precision, recall and F1 in Figure 2A) are plotted in a graphic that was not retrieved, so they were not checked. The claim that the random forest performs about 10% better on F1, precision and recall than XGBoost cannot be tested from printed values in the text. No p values are printed in the article, so no nhst checks were run.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages in the article XML. It does not cover Table 1, Figure 2A or any other graphic, because the images were not retrieved. The supplementary dataset and code archive were not retrieved. The verdict is FINDING_CONFIRMED on two deterministic failures of small size: one framework percentage that rounds differently from its printed count, and a training and test pair whose counts sum to one less than the printed total. Neither failure is stated to change the headline classifier results. The audit does not assess whether the classifier is valid, and it does not evaluate the docking or dynamics results.
