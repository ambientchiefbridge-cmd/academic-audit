# Audit Report: Interpretable machine learning with tree-based Shapley additive explanations: Application to metabolomics datasets for binary classification.

- Work ID: `ml-pmc10159207`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pone.0284315`
- PMCID: `PMC10159207`

## Target Work & Canonical Source Anchors

- `pmc_pmc10159207` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10159207&retmode=xml` (SHA-256: `66e8d31d4a00045ba664065d0cbf0ba228fbb8415f85b642f9973e245159f2d6`)

The article compares partial least squares discriminant analysis, random forests, gradient boosting and XGBoost on three published metabolomics datasets: MTBLS404 (urine, sex classification, 184 samples), MTBLS547 (caecal, high-fat diet, 97 samples) and ST000369 (serum, adenocarcinoma, 80 samples). Performance is reported as ROC AUC under 10-fold cross-validation, with test-set values in brackets. One random forest model is then explained with Tree SHAP. The raw datasets, the supplementary hyperparameter tables (S1 to S3) and the linked code repository were not retrieved, so no value below depends on them.

## Audited Claims & Verbatim Quotes

The Materials and methods state: "The sample size ranges from 80 to 184, and the metabolic features range from 69 to 184." Table 1 prints the sample sizes 184, 97 and 80, which reproduces the stated sample-size range. The printed metabolomic feature numbers are 184, 42 and 69 for MTBLS404, MTBLS547 and ST000369 respectively. The printed minimum (42, MTBLS547) is below the stated minimum (69).

Table 2 reports ROC AUC values for five models on three datasets, with baseline and tuned variants. The abstract states that one of the best-performing models, a random forest, was interpreted with Tree SHAP.

## Deterministic Forensic Verification

One substantive check was run and sealed. It is a matched comparison of the minimum feature count stated in the Materials and methods (69) with the minimum of the feature numbers printed in Table 1 (42, MTBLS547). The gap is 27 features. The check records a discrepancy.

Table 1 sample-size rows were also hand-checked. Each class pair sums to its printed sample size: 101 + 83 = 184, 46 + 51 = 97 and 49 + 31 = 80. These are count-only sums with no printed percentages, so they were not counted as substantive checks. The stated sample-size range (80 to 184) matches Table 1.

Table 2 was not recomputed. Its entries are ROC AUC means and standard deviations from 10-fold cross-validation, with test-set AUC values in brackets. The paper prints no fold assignments or prediction scores, so the values cannot be rebuilt from the printed content, and the raw datasets were not downloaded. Two observations are recorded without a check: for PLS-DA on MTBLS404 and MTBLS547, the baseline and tuned training scores are identical (0.80 plus or minus 0.09 and 0.83 plus or minus 0.11), and the printed test values for those rows are also identical (0.83 and 0.82). The article states that the tuned models underwent hyperparameter tuning, so identical values are possible but could not be tested.

The abstract's statement that one of the best-performing models is a random forest, interpreted with Tree SHAP, was not checked against Table 2. The table marks the highest test-set score for each dataset in bold, and that marking does not survive in the cached text, so the best model per dataset cannot be read from the printed content alone. No deterministic rule for choosing the best model is stated in the paper, so this statement was not sealed.

The test-set confusion matrix percentages in the Results (35.48, 9.68, 6.45 and 48.39) reproduce as 11, 3, 2 and 15 of 31 samples (derived), and 31 is one sixth of 184. The counts are not printed, so this was not sealed. The mean of the two class accuracies from those counts is 0.834 (derived), the same as the tuned random forest test value of 0.83 that Table 2 labels as an AUC. The paper does not say whether its test AUC uses predicted classes or probabilities.

Rows run: 1 substantive check (matched claim comparison). Rows sealed: 1. Checks that record a discrepancy: 1. Hand checks not sealed: the Table 1 class-size sums and the sample-size range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the Materials and methods statement were correct, the MTBLS547 feature count would be at least 69. The printed value is 42, a gap of 27 features. The printed 69 is the feature count for ST000369, which suggests the range may have been taken from a different column of Table 1. The counterfactual is stated only for the printed values; no rounding bound applies, because both numbers are integers printed without decimals.

The text range is a statement about the three datasets as a set, so the comparison does not depend on how the features were filtered for the classifiers. The Results say the classifiers used selected subsets of 32, 17 and 10 features. The Table 1 row describes the datasets, not those model inputs.

## Falsification Checks & Alternative Explanations

Feature filtering was tested as a benign explanation. The Table 1 row for MTBLS547 could report features after a filter that the text does not mention. The Results do describe a feature selection step, which keeps 32 features for MTBLS404, 17 for MTBLS547 and 10 for ST000369. The Table 1 value of 42 is not the selected count, and no other filter is described, so this reading does not resolve the gap.

A transposition in the text was tested. The stated lower bound of 69 equals the printed ST000369 value, so the text may have copied a value from the wrong row. This is an explanation for the mismatch, not a confirmed cause.

The sample-size statement was tested against Table 1 and matches. The mismatch is specific to the feature-count range.

## Limitations & Scope of Verdict

The verdict covers the Abstract, the Materials and methods text as cached, and Table 1 and Table 2 as cached. The raw datasets (MTBLS404, MTBLS547 and ST000369), the supplementary tables and the code repository were not retrieved. The ROC AUC values in Table 2 were not recomputed, so the paper's model comparisons and its claim about the best-performing model are not verified. The verdict FINDING_CONFIRMED rests only on the matched feature-count comparison between the Materials and methods and Table 1, and it does not assess the model results.

Printed values are every entry of Tables 1 and 2 and each number quoted from the Abstract and Materials and methods. Derived values are the class-size sums and the 27-feature gap. No value was read off a figure image.
