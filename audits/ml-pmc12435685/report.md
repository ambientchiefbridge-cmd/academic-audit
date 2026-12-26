# Audit Report: Automated detection and prediction of suicidal behavior from clinical notes using deep learning.

- Work ID: `ml-pmc12435685`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pone.0331459`
- PMCID: `PMC12435685`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12435685` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12435685&retmode=xml` (SHA-256: `e7a5e7c2a0de61a8895bd57ef8f7f04a3a94f45c702d7dd9a8940bde00a7b6ad`)

The study validates a convolutional neural network approach for detecting and predicting intentional self-harm (ISH) from clinical note text in electronic health records of an academic medical center in Florida. Cases were patients with ICD-10 codes for suicide attempt or ISH (1,538 in the Detection cohort, 593 in the Prediction cohort), matched to two controls per case. Notes were drawn from August 2015 to August 2021. The temporal split trains on 2015 to 2019 index events and tests on 2020 to 2021 index events. Table 1 reports AUC, accuracy, precision, recall, F1 and specificity for a bag-of-words Naive Bayes model, a Random Forest, and two CNN variants, for concurrent detection (within 24 hours of the index event) and for prediction (30 to 180 days before it). A manual review of 400 records (200 cases, 200 controls) assesses the ICD codes and the CNN models against a gold standard. The article reports no trial registration. The source was the PMC JATS XML; supplementary files (S1 and S2 Tables and Figures) were not downloaded, and figure images were not retrieved, so no value was read off a figure.

## Audited Claims & Verbatim Quotes

The ICD validation sentence reads: "Overall, the accuracy of the ICD codes against the manual review was 0.90, Precision was 0.80, and Recall was 0.99." The sample is described as "400 patients (200 cases and 200 controls), 39 were diagnosed with ICD codes for suicide attempts or ISH when it was not documented in their clinical notes (i.e., false positives), and 2 patients".

The Results give the cohort flow as: "Of these, 1,593 cases were matched with 3,012 controls (N = 4,605). A total of 3,474 patients (i.e., 1,158 cases and 2,316 matched controls) with an index event", followed by "Lastly, 1,076 patients (i.e., 380 cases and 696 matched controls)". The sex and race tests in the same section state "race ( χ 2 (2, N = 4,550) = 0.1632, p = .921)" for the Detection cohort and "race ( χ 2 (2, N = 1,779) = 0.126, p = .937)" for the Prediction cohort.

The Methods state that "The evaluation metrics of the CNN models were based on the median values of 50 runs." The Table 1 gold-standard block prints CNNr recall 0.866 and specificity 0.936, and CNNw recall 0.877 and specificity 0.947. The abstract gives 1,538 patients with ISH codes and 3,012 matched controls for the Detection cohort.

## Deterministic Forensic Verification

Rows run: 8 Table 1 rows (detection and prediction, four models each) were checked by hand for internal algebra. For the same 8 rows, recall, specificity and accuracy were each tested for a whole count over the printed group sizes (380 and 696; 106 and 212), giving 24 values, all feasible at the printed decimals. The ICD validation sentence was checked on three metrics (accuracy, precision, recall). The cohort total and the chi-square p-values in the Results were checked, and the Mann-Whitney age p-value for the Prediction cohort was recomputed by hand.

Rows sealed: 5 checks. Three are discrepancies: the cohort total (chk-flow-detection-n) and two chi-square p-values (chk-race-det-p, chk-race-pred-p). Two reproduce: the ICD validation metrics (chk-icd-precision) and one chi-square p-value (chk-sex-pred-p).

Results by row:

1. ICD validation. Cases are the patients who carry an ICD code, so the 39 false positives are among the 200 cases and the 2 false negatives are among the 200 controls. That leaves 161 true positives and 198 true negatives (derived). Precision is 161/200 = 0.805, recall is 161/163 = 0.988 and accuracy is 359/400 = 0.8975 (all derived). The printed values are 0.80, 0.99 and 0.90. The precision is an exact tie at two decimals, which prints as 0.80 under half-even rounding. Sealed as a pass.
2. Detection cohort total. The training and test parts sum to 3,474 + 1,076 = 4,550 (derived), while the printed N is 4,605. The gap of 55 equals 1,593 minus 1,538. The case counts of the two parts, 1,158 + 380, sum to 1,538, and the control counts, 2,316 + 696, sum to the printed 3,012, so the gap sits entirely in the case count. Sealed as chk-flow-detection-n.
3. Race, Detection cohort. p = exp(-0.1632/2) = 0.92164 (derived), which prints as .922, not the printed .921. The gap of 0.00064 is slightly more than one half unit of the third decimal. Sealed as chk-race-det-p with tier 3.
4. Race, Prediction cohort. p = exp(-0.126/2) = 0.93894 (derived), over the printed statistic's rounding bounds 0.93871 to 0.93918, against the printed .937. Sealed as chk-race-pred-p with tier 3.
5. Prediction sex chi-square, p = .207. The statistic 1.596 gives p = 0.20647 (derived), and over its rounding bounds the p-value includes .207. Sealed as a pass.
6. Gold-standard CNN rows. Recall and specificity need the number of confirmed and unconfirmed records that the models scored. The manual review implies 163 and 237 (derived), but the paper does not state that all 400 records were scored, and each rate is a median of 50 runs. On 163 and 237, the CNNw values fit (143/163 = 0.877; the midpoint of 224 and 225 over 237 = 0.947), while the CNNr values miss by about 0.001 (141/163 = 0.865; 222/237 = 0.937). Because the denominators are not printed, these rows are inconclusive and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the cohort total, the printed N = 4,605 would be reproduced only if the training and test sets held 55 more cases. The text supports 1,538 cases for the same cohort: the abstract prints it, the split sums to it, and the sex, race and ethnicity tests print N = 4,550. The same paragraph also says that 1,538 cases had notes in the 24-hour window, so 1,593 matched cases could not have been drawn from them. For the chi-square p-values, the correction needed is only in the third decimal: the printed p for race would be reproduced by a chi-square statistic between about 0.1635 and 0.1657 in the Detection cohort, and between about 0.1291 and 0.1312 in the Prediction cohort (both derived from the printed p and rounding bounds).

For the ICD validation, the result depends on which group the errors belong to. If the 39 false positives were taken from the controls instead, precision would be 198/237 = 0.835 (derived), which does not match the printed 0.80. The reading used here, in which cases are the ICD-coded patients, follows the Methods and reproduces all three printed metrics.

## Falsification Checks & Alternative Explanations

The cohort check was rerun with the paper's own sex and race N of 4,550, which matches the training and test sum. No exclusion step is printed that would explain the 55-patient gap, and the Methods describe the split as covering the Detection cohort by index year.

The chi-square checks were rerun with the printed degrees of freedom (2 and 1). The paper names no correction for these comparisons, and a multiple-testing correction could not produce a p-value below the unadjusted one, which is the direction of both race discrepancies. Truncating instead of rounding would give .921 in the Detection cohort but .938 in the Prediction cohort, so it does not explain both.

Mann-Whitney age p-values were recomputed by hand, with no kernel mode. Prediction age (U = 349,408, n1 = 593, n2 = 1,186) gives z = -0.2194 and two-sided p = 0.8263 (derived) under the normal approximation without tie or continuity correction, which prints as 0.826. The Detection age comparison (p < 0.001) is consistent with its printed U. The Methods state 2 controls per case, but 3,012 controls over 1,593 matched cases is 1.89 per case (derived), and 2 x 1,593 = 3,186. No kernel mode checks a stated matching ratio, so this is reported and not sealed. Two wording items, "approximately five times more notes" (163.5 / 36.4 = 4.49, derived) and "6 times more notes" (11.6 / 1.98 = 5.86, derived), are reported without a kernel. Interrater reliability (0.986) cannot be recomputed without the reviewer agreement table. The text mentions "between 2021 and 2021" for the test period; the Methods describe the test set as index events from 2020 to 2021, which is untestable as a number and is noted only.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on five sealed checks: one cohort-total discrepancy, two chi-square p-values that are off by about one or two thousandths, and two checks that pass. The headline AUC and F1 values for detection and prediction agree with Table 1 and the text, and none of the sealed discrepancies feeds those claims. The audit does not test the model's training, the choice of hyperparameters, or the external validity claimed in the Discussion. Supplementary files were not downloaded, so the demographic percentages in S2 Table and the word-importance figures were not checked. Figure images were not retrieved; no value was read from a figure. The CNN gold-standard rows depend on counts that are not printed and on medians of 50 runs that are not available, so they are inconclusive. The paper's own limitation that case-control matching may inflate AUC is outside the scope of a deterministic count check.
