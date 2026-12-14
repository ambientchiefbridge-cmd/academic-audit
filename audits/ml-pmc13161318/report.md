# Audit Report: Unsupervised risk factor identification across cancer types and data modalities via explainable artificial intelligence.

- Work ID: `ml-pmc13161318`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-026-02663-w`
- PMCID: `PMC13161318`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13161318` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13161318&retmode=xml` (SHA-256: `57885e02d3dbd39d56bb95b87dd998a46d76d78eef25d7ddb07586a3ecd72471`)
- `ctgov_nct01454297` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01454297` (SHA-256: `a5ece375c38f6a82a0ae3ad5ad6ac02552f878c8e015dddf52e4cc325f8d9153`)

The target is a 2026 study in NPJ digital medicine that applies an unsupervised, survival-guided neural clustering method to a multiple myeloma (MM) cohort and a non-small cell lung cancer (NSCLC) cohort, and reports simulation results alongside them. The canonical source for this audit is the PMC JATS full text listed above. The ClinicalTrials.gov record for NCT01454297 is archived in the same snapshot but was not used for any count in this audit.

The methods describe the MM cohort as 998 patients, with 799 used for training and 199 for validation in each of five cross-validation folds. The NSCLC cohort is described as 336 training and 84 validation patients per fold. These fold sizes are printed values. The audit uses the printed fold sizes (N = 199 for Table 3, N = 84 for Table 4) as stated denominators.

The audit's scope is the two patient-characteristics tables. Table 1 (simulation AUROC and AUPRC) and Table 2 (C-indices with bootstrap intervals) contain no counts from which a reconstructed denominator could be tested, so they were not recomputed. Survival medians, censoring rates and laboratory means and standard deviations in Tables 3 and 4 cannot be recomputed from the printed values alone and were not checked.

## Audited Claims & Verbatim Quotes

The two methods statements that govern the denominators are these. For the MM cohort, the text says: "The only patients excluded were those for which no survival documentation was available." For the NSCLC cohort, the text says: "We did not exclude any patients from the dataset in our analysis." The table captions state the fold sizes, which for Table 3 are N = 199 and for Table 4 are N = 84 in every fold.

The claims tested here are arithmetic claims made by the printed tables. Each count block in a table is expected to sum to the stated fold size, and each printed percentage is expected to equal the count over that denominator when rounded to one decimal place. The MM stem cell transplant block, the MM treatment-class block and the NSCLC M-stage block were tested in this way.

## Deterministic Forensic Verification

Three contingency checks were run through the contingency kernel. Each check uses the printed counts as the table, the stated fold size as the row total, and every printed percentage in the block as a reported percentage with one decimal place.

- chk-1 covers the MM stem cell transplant block (No SCT and SCT) across five folds, with ten printed percentages. Result: REPRODUCED_CLEAN.
- chk-2 covers the MM treatment-class block (eight categories) across five folds, with forty printed percentages. Result: REPRODUCED_CLEAN.
- chk-3 covers the NSCLC M-stage block (M0 to M3) across five folds, with twenty printed percentages. Result: REPRODUCED_CLEAN.

Printed values used: every count, the fold sizes 199 and 84, and every printed percentage. Derived values: the row sums (199 per MM fold; 84 per NSCLC fold, all matching the stated N), and the exact count-over-N percentages used for the rounding comparison. No value was read off a figure image.

Rounding bounds, derived: the largest absolute gap between an exact count-over-N percentage and its printed value was 0.0477 points, for the MM treatment cell of 19 of 199 printed as 9.5 (exact 9.548). The largest gap in the NSCLC M-stage block was 0.019 points, for 82 of 84 printed as 97.6 (exact 97.619). Both gaps lie inside the half-unit of 0.05 points for one-decimal rounding.

Discrepancies seen but not counted. These are recorded here and are not part of the checks above.

1. MM ISS categories (Table 3). The three ISS counts sum to 192, 190, 191, 194 and 198 in folds 1 to 5, against a stated N of 199. The printed percentages reproduce only on a denominator of 199. For fold 1, no denominator from 150 to 259 reproduces all three printed percentages. The text states that missing laboratory values were imputed, and it does not mention missing ISS values. No alternative denominator explains it, but an unprinted missing or unknown ISS category does: if 7, 9, 8, 5 and 1 patients in folds 1 to 5 had no ISS stage and that row was left out of the table, the printed counts and the printed percentages over 199 are both exact. The paper does not print such a row or mention missing ISS values, so this is listed here as an unstated-missing-data discrepancy and not counted.
2. NSCLC histology (Table 4). The histology counts sum to 75, 76, 73, 74 and 80 in folds 1 to 5, against a stated N of 84. In each fold the printed percentages reproduce exactly on the count sum, and none reproduces on 84. The mismatch disappears under the count-sum denominator, so it is not counted. The methods statement that no patients were excluded does not match this shortfall.
3. NSCLC N-stage (Table 4). In folds 2, 3 and 5 the N-stage counts sum to 83, while the printed percentages reproduce on 84. In fold 2, N0 is printed as 27 (32.1%). The exact value over 84 is 32.14, and over 83 it is 32.53, so the printed value matches 84. This is a one-patient shortfall with no stated explanation, and it is not counted.
4. NSCLC T-stage fold 5 and overall-stage fold 2 (Table 4). These blocks sum to 83, and their printed percentages reproduce on 83 (for example, 14 is printed as 16.9%, which matches 14 over 83 and not 14 over 84). The mismatch disappears under the count-sum denominator, so it is not counted.
5. Table 2. The significance symbols and the NSC row are rendered as replacement characters in the source, so the p below 0.1 and p below 0.05 markers cannot be matched cell by cell. The CI values are not recomputable from the printed medians. Not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic. A printed percentage is consistent with a block when its count over the chosen denominator rounds to the printed value. For the three blocks that were counted, the stated fold size reproduces every printed value, and the count sums equal the fold size, so no alternative denominator is needed.

For the ISS shortfall, the counterfactual is explicit. If the ISS counts had been drawn from 192 patients, fold 1 percentages would be 33.9, 37.0 and 29.2 (derived as 65, 71 and 56 over 192). The printed values are 32.7, 35.7 and 28.1, which are the values obtained over 199. So the printed percentages correspond to a denominator of 199, and the printed counts correspond to the 192 patients with a recorded ISS stage. Both are exact if the remaining 7 patients fall in an unknown-ISS category that the table does not print.

Sensitivity threshold, derived from the kernel tolerance. A percentage row is flagged only when the derived and printed values differ by more than 2 times the half-unit of 0.05, which is 0.10 points. No percentage in the three counted checks differs from its exact count-over-N value by more than 0.05 points. Over all folds, every printed ISS percentage lies within 0.05 points of its count over 199 (largest gap 0.049), and every printed N-stage percentage lies within 0.05 points of its count over 84 (largest gap 0.048). Neither shortfall block therefore reaches the percentage threshold; their discrepancy is at the count level only.

## Falsification Checks & Alternative Explanations

The verdict REPRODUCED_CLEAN for contingency checks requires a methods quote, and the methods quote is given for each check above. chk-1 and chk-2 use the MM sentence about exclusions, and chk-3 uses the NSCLC sentence that no patients were excluded. The checks were run without any adjustment to the printed values.

Alternative explanations considered for the shortfall blocks. First, a benign explanation is that some patients had a missing value for the categorical variable and were left out of that block only. This would account for the count shortfalls in the ISS, N-stage, T-stage and histology blocks. For the ISS block the percentages use 199 while the counts cover fewer patients, which is exactly what an omitted unknown-ISS row would produce (percent of all patients, unknown row not shown); the paper does not state this, so it remains an undisclosed-missing-data observation rather than an arithmetic impossibility. Second, the histology blocks reconcile exactly on their own count sums in every fold, which is consistent with a per-block missing-value exclusion. Third, a rounding convention could move a value across a boundary. The count-level gaps found range from one to eleven patients, and the percentage gaps are within the half-unit, so rounding does not explain the count differences. Fourth, duplicated rows were checked: the five folds in each block carry different counts, so no whole row is duplicated and no cloned-tuple concern was raised.

No falsification check beyond the required methods quote was needed for REPRODUCED_CLEAN, and no finding was reached. The shortfall blocks are reported above as discrepancies and are not treated as findings.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of the count blocks in Tables 3 and 4, and only the blocks that sum to their stated fold sizes. It does not test the survival analysis, the C-index values, the simulation metrics in Table 1, or the bootstrap-based significance markers in Table 2. It does not verify the underlying cohort records, the imputation procedure, or the cohort definitions.

The data deposits listed in the cached metadata (a GitHub repository and a Zenodo record) and the supplementary figures were not retrieved or checked in this audit. The audit did not test whether the ISS and N-stage shortfalls reflect missing data, a different analysis sample, or a transcription error, because the paper does not state a cause. The REPRODUCED_CLEAN verdict is limited to the three counted checks. The discrepancies listed above are recorded for review and are not counted as findings.
