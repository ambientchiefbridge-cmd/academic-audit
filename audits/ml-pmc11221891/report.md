# Audit Report: Integrating spatial transcriptomics and bulk RNA-seq: predicting gene expression with enhanced resolution through graph attention networks.

- Work ID: `ml-pmc11221891`
- Track: `ml-compbio`
- PMCID: `PMC11221891`

## Target Work & Canonical Source Anchors

- `pmc_pmc11221891` (`jats_xml`): cached PMC full text for PMC11221891 (SHA-256 recorded in `source_snapshot.json`).

The paper introduces STGAT, a graph attention network that estimates spot-level gene expression from whole-slide images. It is evaluated on a breast cancer spatial transcriptomics dataset (68 spatial images, 42 used for training and 26 for testing), a HER2-positive dataset (36 samples, test only), and TCGA breast cancer data (349 patients used for the subtype, stage and survival analyses, with 60 patients used to train the expression predictor). The supplementary document, the released code and the figure images were not retrieved, so no value below was read from a figure.

## Audited Claims & Verbatim Quotes

The count claims audited are the receptor-status split of the 349-patient TCGA cohort. The paper states: "There are 280 Estrogen Receptor positive (ER+) and 69 ER negative (ER-) samples, 239 Progesterone Receptor positive (PR+) and 110 PR negative (PR-) samples, and 110 Triple-negative (TN) and 294 non-TN samples in the dataset." The cohort total is stated as "using 349 patient samples from the TCGA breast cancer dataset."

The gene-number claim audited is: "When 10% of the genes (approximately 1000 genes) are used, the model achieves optimum performance."

The performance claims audited are the AUROC comparisons in Tables 2 and 3, where the tumor-only expression is reported as the best of three inputs for each subtype and stage task.

## Deterministic Forensic Verification

Three count checks were run as partition (flow) checks, each requiring the parts to sum to the stated total. Three rows were run and three were sealed. The triple-negative check fails. Printed counts 110 and 294 sum to 404, while the cohort total printed for the same dataset is 349, a gap of 55 patients (15.8 percent of 349). The ER split (280 and 69, sum 349) and the PR split (239 and 110, sum 349) both reproduce.

Count-only sums are not substantive, so the two passing checks do not count toward a reproduction verdict. They are recorded because they show which parts of the cohort description are internally consistent.

The stage counts reproduce as an arithmetic partition: 93 + 199 + 43 + 12 = 347 staged patients, plus two patients without stage, gives 349. The two unstaged patients are printed as the word "two", which the gate cannot bind to a numeric input, so this sum is listed here and not sealed.

Table 2 and Table 3 were compared with the claim in the text that tumor-only expression performs best in every comparison. As printed, the claim holds in every row. Table 2: ER 0.9302 against 0.8973 (all spots) and 0.8776 (bulk); PR 0.8514 against 0.8125 and 0.8064; TN 0.9211 against 0.9179 and 0.8962. Table 3: Random Forest 0.6262 against 0.6023 and 0.5686; SVM 0.6211 against 0.5850 and 0.5971. The asterisks in Table 2 are consistent with the stated footnote for each starred comparison. These are comparisons of printed values and are not sealed as kernel checks.

The gene-number claim was not sealed. The text says 10 percent of genes is "approximately 1000 genes". Ten percent of the 13,776 genes per breast cancer spot is 1,378, and ten percent of the 10,397 overlapping genes is 1,040. The paper does not state which total the percentage applies to, and the word "approximately" leaves the expected count undefined, so the statement is listed as unsealed.

The p-values printed beside Tables 2 and 3 ("< 0.0001" and "< 0.001") could not be recomputed. The test is not named, the splitting scheme (100 random 80/20 splits) is not described as paired or unpaired, and no per-split values are printed. The standard deviations are printed but cannot be combined into a test without the test statistic. These comparisons are listed as unsealed.

Table 1 values were not checked. In the cached XML the exponent of each p-value is split from its mantissa, so those entries cannot be read reliably.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy is a gap of 55 patients in the triple-negative partition. Two single-value changes would close it: a non-TN count of 239 in place of 294 (which would match the PR-positive count of 239 printed elsewhere), or a TN count of 55 in place of 110. Neither change is a one-digit transposition of the printed number. Changing 294 to 239 alters two digits, and 110 to 55 is not a single-digit edit of the printed value. The paper does not identify either change.

The effect on the headline result is not determined. The triple-negative count is the group size for the triple-negative classification in Table 2, but the AUROC values were not recomputed, so the size of the effect on those values is unknown. The headline impact is therefore recorded as unclear.

## Falsification Checks & Alternative Explanations

Rerunning the partition check with a denominator of 404 passes by construction, because 110 + 294 = 404. That rerun is not a benign alternative here, because the paper states that the three subtype tasks use 349 patient samples, and the ER and PR splits in the same paragraph also sum to 349. The rerun is therefore reported, and it does not clear the finding.

The first alternative is missing receptor status. The paper does not state any missing or excluded status for the triple-negative or other receptor groups. Missing status would not produce a total of 404 for a cohort the same paragraph describes as 349 patients, because the ER and PR splits both sum to 349 from the same cohort.

The second alternative is a different cohort for the triple-negative split. The paper describes the triple-negative and non-triple-negative groups as a split of the dataset in the same sentence, and no other cohort is named.

The third alternative is a typographical error in one of the four printed counts. A one-digit change does not close the sum, as shown above, so this reading requires more than one digit to be wrong.

A further observation was not sealed. The triple-negative count (110) is larger than the ER-negative count (69). Triple-negative tumors are usually defined as lacking ER, PR and HER2, which would make the triple-negative count no larger than the ER-negative count. The paper does not define the triple-negative group, so this inconsistency depends on a definition the paper does not state, and it is reported here only as a note.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. It rests on one count check that fails, the triple-negative partition of the 349-patient cohort. The AUROC values, their standard deviations and their p-values were not recomputed, because the classifier inputs, the splitting procedure and the comparison test are not described well enough for a deterministic recomputation. The supplementary document, the code and the figure images were not retrieved, so the audit covers printed text and printed tables only.

The unsealed items are the 10 percent gene count, the stage sum with its worded count, the AUROC p-values, and the Table 1 p-values. Each is listed above with its reason. No pass in this report establishes that the classifier results are correct, and no count check here tests the model itself.
