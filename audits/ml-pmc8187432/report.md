# Repeated molecular profiles in the public MOGONET split

## Target Work & Canonical Source Anchors

Wang et al., Nature Communications (2021), DOI 10.1038/s41467-021-23774-w, PMC8187432. The Results describe the benchmark split and Tables 1–4 describe the data and scores. Methods equations 2 and 6 specify graph construction. The paper links to txWang/MOGONET. This audit pins commit 32d9066b7fe289b3f7cdb496a5668834079c274c. Its README describes example programs. All counts below apply to the public inputs unless explicitly attributed to a paper table.

## Audited Claims & Verbatim Quotes

The article describes “five different randomly generated training and testing splits”. The held-out unit matters for a model that links molecular profiles by similarity. Can the same vector be seen on both sides of an example split? Does the released prediction function implement the test graph described for a single new observation? A separate comparison asks whether the reported benchmark scores agree with the numerical data behind Figure 2.

## Deterministic Forensic Verification

For BRCA and ROSMAP, compare every test row with the set of training rows separately in each of the three views. The project's tabular reader consumes the first row as a header. Under that convention 41 of 262 BRCA rows match in each view. The authors' loader in train_test.py uses all rows. Taking the files as headerless, pair the three lines at each index, attach labels from the matching labels file and compare tuples of complete row strings. This recovers 612 training and 263 test rows. Their pooled class totals are 115, 131, 46, 436 and 147, matching Table 1.

The 875 rows form 778 distinct profiles, with 684 singletons, 91 pairs and three triples. Forty profiles cross the boundary, covering 41 training and 42 test rows. Each view separately gives the same grouping. Among all 94 repeated profiles, 80 have more than one class label. For 31 of the 42 shared test rows, no training copy carries the same class. All 351 ROSMAP profiles are distinct.

Table 2 through Table 4 agree with all 18 mean and standard deviation entries in Figure 2 Source Data, rows 4, 14 and 24, allowing for displayed precision. These checks concern the internal consistency of summary values.

![Test rows grouped by feature identity and training label compatibility](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For a separate sensitivity calculation, read tensor shapes and numeric buffers from the five public checkpoint directories per cohort without executing repository code. Apply the three graph convolutions and their leaky rectifiers, sigmoid view classifiers, outer product and final classifier. Across five passes on the same BRCA test set, the mismatched group scores 56/155, the compatible group 49/55 and the other rows 977/1105. These are repeated predictions. Removing the shared rows from scoring alone raises accuracy from 82.28% to 88.42%. The change mixes label quality and case mix. It cannot estimate the effect of deduplication before training.

Equation 6 adds one observation to a training graph. The implementation starts with an empty matrix, populates both cross-set blocks for the entire batch and adds self-loops. It omits off-diagonal training edges. Two test nodes can influence each other through a common training neighbor. The proof verifies the relevant code strings. Reading the index construction and the three successive convolutions supplies the interpretation. Recomputing one test query at a time with the same cross-edge rule changes 43 of 1,315 BRCA decisions and gives 83.12% accuracy. Restoring training edges as well changes 14 decisions relative to batch evaluation and gives 82.21%.

## Falsification Checks & Alternative Explanations

Every shared vector has 2,503 finite entries, at least 2,301 nonzeros and at least 1,804 distinct values. Every column varies across the 40 profiles. This rules out a common blank row. The raw CSV downloads agree with the commit archive. The release lacks a participant key for resolving duplicate cases, multiple specimens, imputation or a label join. Feature dependence across a test batch does not establish use of test labels during fitting.

## Limitations & Scope of Verdict

The findings concern example data and implementation. A score on supplied weights cannot reconstruct five independent training runs. Assessing the reported advantage requires the original sample mapping, per-split preprocessing, training indices and refitted baselines. Its direction and magnitude remain unresolved.
