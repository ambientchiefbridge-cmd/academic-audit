# Audit Report: Machine learning in medicine: a practical introduction.

- Work ID: `psyc-pmc6425557`
- Track: `psych-behavior`
- DOI: `10.1186/s12874-019-0681-4`
- PMCID: `PMC6425557`
- Journal: BMC Medical Research Methodology (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6425557` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6425557&retmode=xml` (cached full text)

The article is a tutorial that trains three classifiers (a regularised general linear model, a support vector machine with a radial basis kernel, and a single-layer neural network) on the public Breast Cancer Wisconsin dataset. The dataset has 699 rows; the authors remove the 16 rows with missing values, leaving N = 683, and split these randomly into an evaluation sample of 456 and a validation sample of 227. The audited results are the confusion matrices and performance summaries for the validation sample, printed in Table 3, together with the ensemble results described in the Results text. Precheck found five tables and 23 figures. No prior correction or public scrutiny notice was recorded for this article.

## Audited Claims & Verbatim Quotes

The Results state that the three algorithms classify cell nuclei with accuracy of .94 to .96, sensitivity of .97 to .99 and specificity of .85 to .94. They state that the SVM has the highest accuracy (.96) and an area under the curve of .97, and that a voting ensemble reaches accuracy .97, sensitivity .99 and specificity .95.

The printed matrices in Table 3 read, for the GLM, Benign row 148 and 10, Malignant row 2 and 67, with printed sensitivity .99, specificity .87 and accuracy .95. For the SVM the rows read 146 and 5, then 4 and 72, with .97, .94 and .96. For the ANN the rows read 148 and 11, then 2 and 66, with .99, .86 and .94. Each printed row was extracted from the cached JATS table and is stored in the source locator of the corresponding check. The methods sentence used as the methods quotation is "compared the predictions made on the validation datasets with the real-world diagnostic decisions to calculate the accuracy, sensitivity, and specificity of the three models."

## Deterministic Forensic Verification

Each of the three matrices in Table 3 was tested with the classification metric algebra mode. The four cells of each matrix were taken as true positive, false positive, true negative and false negative, with the benign class as the positive class, as explained in the falsification section. The printed accuracy, sensitivity and specificity were compared with the values recomputed from the cells at two decimal places, using the kernel's tolerance of 0.008.

Rows run: three matrices, each with three printed metrics (nine values). Sealed: three checks, all reproducing. Results: GLM accuracy (148 + 67) / 227 = .9515 (printed .95), sensitivity 148 / 150 = .9867 (printed .99), specificity 67 / 77 = .8701 (printed .87). SVM: accuracy (146 + 72) / 227 = .9604 (printed .96), sensitivity 146 / 150 = .9733 (printed .97), specificity 72 / 77 = .9351 (printed .94). ANN: accuracy (148 + 66) / 227 = .9427 (printed .94), sensitivity 148 / 150 = .9867 (printed .99), specificity 66 / 77 = .8571 (printed .86). All values in this paragraph are derived from the printed cells, and all nine printed values reproduce within the tolerance.

Each matrix totals 227, the validation sample size printed in the Abstract and Methods. The benign column totals 150 and the malignant column totals 77 in all three matrices, so the three matrices describe the same validation sample. These are count-only sums and were not sealed as checks.

The Results ranges were compared with the printed values. The accuracy range .94 to .96 and the sensitivity range .97 to .99 match the printed values exactly. The specificity range lower limit of .85 is 0.01 below the printed ANN value of .86 (derived from 66 of 77). That gap equals two half-units at two decimal places, so it lies inside the rounding tolerance and was not sealed as a finding. The upper limit of .94 matches the SVM value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No printed value fails under the reading used for the sealed checks, so no counterfactual value is needed. The main sensitivity of the verdict is the positive-class convention. The article codes the benign class as 0 and the malignant class as 1 (Methods, Table 3 labels). Under the standard convention, in which the class coded 1 is the positive class, sensitivity is the malignant recall and specificity is the benign recall. Those values would be 67 of 77 (.87) for the GLM, 72 of 77 (.94) for the SVM and 66 of 77 (.86) for the ANN, and the benign recalls would be 148 of 150 (.99), 146 of 150 (.97) and 148 of 150 (.99). Under that reading the printed sensitivity and specificity labels are interchanged in each row. One further detail favours that standard reading: the Table 2 template lists the negative class first and the positive class second, and Table 3 lists Benign (0) first and Malignant (1) second. The article never states in words which class is positive when it names sensitivity and specificity, so the labelling depends on an unstated convention and was not sealed as a finding. In either reading the printed counts show that 87%, 94% and 86% of malignant samples were classified correctly by the GLM, SVM and ANN (derived), so the printed .97 to .99 should not be read as the detection rate for malignant samples. The sealed checks use the benign class as positive, which is the reading under which the printed labels are internally consistent.

## Falsification Checks & Alternative Explanations

The article states that 16 rows with missing values were removed, so the denominator of N = 683 is explained by the paper. The printed matrices total 227 each, consistent with the validation split. No undisclosed exclusion was found.

Alternative explanations were considered for the specificity lower limit of .85. The only printed ANN specificity is .86, and no other printed value is .85. The gap is a rounding-scale difference of two half-units, which is the kernel's tolerance for a matched comparison, so it is not a finding.

Two labelling issues do not involve numbers and were not sealed. The Table 2 confusion matrix template labels its lower-right cell "False Negative (TN)", which should read false negative (FN) under the layout shown. Table 1 reports the dataset as 699 rows, and the 683 used in the analysis follows from the removal stated in the Methods.

The ensemble accuracy (.97), sensitivity (.99) and specificity (.95) are not supported by any printed matrix, so they were not recomputed. The area under the curve (.97) is not supported by printed ROC data. Both are reported as untested.

## Limitations & Scope of Verdict

The verdict covers the three matrices printed in Table 3 and the Results text that summarises them. It does not cover the ensemble, the area under the curve, the example tables (Tables 1, 2, 4 and 5), which contain illustrative rows or coefficients without standard errors, or the R code in Additional file 2, which was not retrieved. The verdict depends on the benign-as-positive reading described above. If the authors intended the malignant class as positive, the sensitivity and specificity labels in Table 3, the Results and the Abstract would need to be interchanged. The three checks are the only substantive checks in this bundle, and together they meet the two-check minimum for a clean verdict.
