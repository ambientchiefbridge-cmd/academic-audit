# Audit Report: P2MAT: A machine learning (ML) driven software for Property Prediction of MATerial.

- Work ID: `ml-pmc13679253`
- Track: `ml-compbio`
- DOI: `10.1186/s13321-026-01247-w`
- PMCID: `PMC13679253`
- Journal: Journal of cheminformatics

## Target Work & Canonical Source Anchors

- `pmc_pmc13679253` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13679253&retmode=xml` (SHA-256: `b5607b53ae8a5b6f9a407d791ed01efa02186c1689078455616d04186e0f311d`)

The paper describes P2MAT, a machine learning package that predicts melting points from molecular descriptors. Its main experiment uses three compound sets (CHO, CHON and Full). Table 4 gives 6,957, 8,078 and 19,288 unique compounds, split into training and test sets by Butina clustering on Tanimoto similarity: 5,583 and 1,374 for CHO, 6,431 and 1,647 for CHON, and 15,428 and 3,860 for Full. Training shares are 80.3%, 79.6% and 80.0%. The stacking ensemble combines LightGBM, XGBoost, ExtraTrees and a deep network through a Ridge meta-learner. Table 6 reports test mean absolute error (MAE, in K) for six base learners under four feature-selection strategies, plus the stack, for each dataset. Table 7 reports a Williams-plot outlier analysis with a retrained model after removing response outliers and bad-leverage compounds. Table 8 compares P2MAT with seven published models on their own compound sets. The supplement was not retrieved. The abstract prints no numeric result.

## Audited Claims & Verbatim Quotes

The central text claim is: "For instance, XGBoost performs 29.08 K compared to 39.21 K with the full feature set." It appears in the stacking results, describing the benefit of PCA-based feature selection. Table 6's Full/PCA row reads "PCA 48.88 48.88 41.47 39.37 39.21 43.78 29 . 08" under the header "Dataset FS LR E.Net E.Trees LGBM XGB DNN Stack". Its Full/Whole row reads "Full Whole 32.53 32.18 29.68 28.49 28.50 43.57 27 . 32". Read in this column order, XGBoost is 39.21 K under PCA and 28.50 K with the full feature set, and 29.08 K is the stacking entry under PCA.

The benchmark section says: "P2MAT lowered the reported MLR error from 33.20 to 22.20 K, marking an improvement of roughly 23%" on the dataset of reference [14]. Table 8's row for reference [14] prints a published MAE of 33.20 and a P2MAT MAE of 25.51.

Another text claim concerns linear models: they "perform about 3 to 5 K worse under every feature-selection strategy". A further claim reports that the stack reduces test MAE from 26.46 to 25.29 K (CHO), 29.45 to 28.73 K (CHON) and 28.29 to 27.07 K (Full). Another concerns outlier removal: "For the Full dataset, removing 204 compounds (1.3% of the training data) led to a slight improvement of 0.09 K in test MAE (27.32-27.23 K)". Spearman correlations of 0.227, 0.175 and 0.201 between model disagreement and absolute error are reported as p < 0.0001.

## Deterministic Forensic Verification

Three claim-consistency checks were run in matched mode, and all three returned a mismatch. Two compare the XGBoost text values with the Table 6 cells for the same model and feature-selection label. The sentence does not name a dataset; the Full dataset is used because both printed values occur in its PCA row. Check chk-xgb-pca-value compares 29.08 K (text, XGBoost, PCA) with 39.21 K (Table 6, Full, PCA, XGB): a difference of 10.13 K. Check chk-xgb-full-value compares 39.21 K (text, XGBoost, full feature set) with 28.50 K (Table 6, Full, Whole, XGB): a difference of 10.71 K. Check chk-benchmark-ref14-mae compares 22.20 K (text, P2MAT on the reference [14] dataset) with 25.51 K (Table 8, same row): a difference of 3.31 K. Each check is bound to printed tokens, with the text value as locator 0 and the table value as locator 1.

Hand checks that were not sealed are listed in the inventory. Table 4 sums reproduce exactly. Table 6 percentage reductions reproduce (4.42%, 2.44%, 4.31%). The outlier-removal numbers reproduce from Table 7: 204 / 15,428 = 1.32%; the cleaned CHO and CHON models are worse by 0.64 K (2.53%) and 0.28 K (0.97%). The Table 7 removal counts (74, 68, 204) equal the training set size minus the clean set size. The stacking test R2 for the Full dataset is 0.82 in Table 5 and 0.81 in Table 7, which is inside the rounding tolerance of two values printed to two decimals. The text gives 0.818 without stating the feature set, so it was not matched to Table 7. The Full dataset is 2.77 times the CHO dataset and 2.39 times the CHON dataset, so the text's "about 2.4 times" matches CHON only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 6 gives the mechanism behind both mismatches. The stack entry for Full/PCA is 29.08 K. The XGBoost entry for the same row is 39.21 K. The text's 29.08 K is therefore the stack value, and the 39.21 K cited for the full feature set is the PCA XGBoost value. If the text had reported the stack value as the stack, the stack improvement over the best individual model in the PCA row would be (39.21 - 29.08) / 39.21 = 25.8%, and the sentence would be consistent with the table. Under the full feature set, XGBoost is 28.50 K, second-lowest after LGBM (28.49 K).

For the benchmark sentence, 22.20 K is the P2MAT MAE that Table 8 prints one row lower, for reference [58]. The improvement of roughly 23% fits 25.51 K (23.2%) and not 22.20 K (33.1%), so replacing that one value reconciles the sentence with the table.

The Discussion says the stack improved MAE by 2-4% across all 12 combinations. From Table 6 the gains are 2.4% to 4.9% in the nine non-PCA rows and 25.8%, 29.5% and 21.9% in the PCA rows. This is a range statement about derived percentages, so it remains unsealed.

The linear-model claim does not hold as a range. Relative to the best individual model in each row, Ridge and ElasticNet trail by 3.16 K to 9.67 K. Five of the twelve dataset-by-strategy rows exceed 5 K: Full Boruta (7.75 K), Full Correlation (5.14 K), Full PCA (9.67 K), CHO Boruta (7.37 K) and CHO PCA (7.69 K). Because this is a range statement, the matched-value check cannot evaluate it, so it remains unsealed.

## Falsification Checks & Alternative Explanations

For both XGBoost checks, the alternative explanation is a mislabelled column or a typesetting error. The XML table header confirms the column order, so a mislabelled header is unlikely. The text value 29.08 K matches the Full/PCA stack entry exactly, which points to a mislabelled model name in the text. The value 39.21 K matches the Full/PCA XGBoost entry, which points to a wrong feature-selection label in the text. Neither reading makes the sentence agree with Table 6. Reading the sentence for another dataset does not help: XGBoost with the full feature set is 26.90 K for CHO and 29.45 K for CHON, and with PCA it is 39.47 K and 39.77 K. The endpoint is not stated in the sentence; it is assumed to be test MAE because the same section gives test MAEs for the same tables.

For the benchmark check, the alternative is a different dataset or metric. The sentence and the table row share the reference number, the method, the published error, the similarity score 0.623 and the leakage fraction 34.05%, and the RMSE in that row is 37.17 K, so neither alternative gives 22.20 K. The sentence names McDonagh et al. while Table 8 names A. Jain for reference [14].

For the Spearman correlations, the number of observations is not printed. The reported p < 0.0001 is consistent with a t approximation at the CHO test size (n = 1,374), but this cannot be recomputed without the sample size. For the "about 2.4 times" statement, the ratio is 2.77 for CHO and 2.39 for CHON, so the wording is approximate and not a substantive error.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of three sealed mismatches: two XGBoost values in the stacking results and one P2MAT error in the benchmark section. It does not address the paper's main conclusion that stacking improves accuracy, which reproduces from Table 6 by hand. It does not cover the supplement (not retrieved) or the model code and data, which were not examined. The Spearman p values and the linear-model range are listed as unsealed. The published reference values in Table 8 were not checked against the cited papers. The endpoint and dataset for the XGBoost text values are inferred, not stated. Results are limited to the printed tables and text in the source XML.
