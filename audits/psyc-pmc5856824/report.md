# Audit Report: Thalamocortical dysrhythmia detected by machine learning.

- Work ID: `psyc-pmc5856824`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-018-02820-0`
- PMCID: `PMC5856824`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc5856824` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5856824&retmode=xml` (SHA-256: `4327a0fa30672dfbc7a493007c1f683ae1d1fd376ba012ef1ea24dc88ad136c3`)

The study is a 2018 Nature Communications report that applies a support vector machine classifier to resting-state EEG source estimates. It compares four patient groups with healthy controls: tinnitus (n = 153), chronic pain (n = 78), Parkinson disease (n = 31) and major depression (n = 15), against 264 healthy controls, for 541 subjects in total. A separate group of 45 obese participants serves as a non-TCD control. The cached source is the article full text and Table 1. The Supplementary Information and the figure images were not retrieved, so anything stated only there is outside this audit.

## Audited Claims & Verbatim Quotes

The central claims are the classification accuracies reported for each disorder model, each printed beside its true-positive rate (TPR) and false-positive rate (FPR). The Methods define the rate: "The TPR was calculated as the ratio of the total number of correctly classified positive instances" over all positive instances. The pain result reads: "differentiate between pain and healthy controls subjects with an average 92.53% (sd = 1.59) accuracy rate", with "The TPR of the model was on average 0.93 (sd = 0.02) and the FPR was 0.21 (sd = 0.02)". The full model reads "87.60% (sd = 1.21) of the subjects were correctly classified", with "The TPR of the model ( M = 0.87, sd = 0.02)" and "The FPR was on average 0.29 (sd = 0.01) for the full model". The Parkinson paragraph reads "classifies on average 94.34% (sd = 1.81) of the Parkinson patients correctly", with "The TPR of the Parkinson model was on average 0.93 (sd = 0.02) and the false-positive rate was 0.11 (sd = 0.01)". The depression result reads "classify on average 75.40% (sd = 1.76)", with a TPR of 0.75 and an FPR of 0.25.

Table 1 gives the group sizes and the age row. The Methods state "The database for this study consists of 541 subjects (245 women and 296 men; 20-75 years of age, M = 48.43; sd = 12.35)". The classifier paragraph states "The analysis was also conducted separately for 264 tinnitus subjects", while Table 1 prints "Tinnitus ( N = 153)". The cross-validation method is stated as "A tenfold cross-validation was performed on the full data set".

## Deterministic Forensic Verification

Classification rows run through the metric-algebra kernel: five (pain, full model, Parkinson, depression, tinnitus). Two are sealed as ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY findings (full model, Parkinson). Pain fails on per-class rates and is unsealed because another averaging convention reconciles it (item 1 below). Depression passes and is sealed as a pass. Tinnitus passes the kernel tolerance and is not sealed (see below). One subgroup-mean row (Table 1 age) was run and passes and is sealed. One matched comparison (tinnitus N, Methods against Table 1) fails and is sealed. Sealed checks in this bundle: 5 (3 findings, 2 passes).

Full model: printed 87.60%, TPR 0.87, FPR 0.29, n 277 and 264 (277 is the sum of the four Table 1 patient groups and is printed in the Figure 4 caption). The kernel returns 0.7919; the gap is 0.0841 and the kernel tolerance is 0.008.

Parkinson: printed 94.34%, TPR 0.93, FPR 0.11, n 31 and 264. The kernel returns 0.8942; the gap is 0.0492.

Tinnitus N: the classifier Methods print 264 and Table 1 prints 153. The participants paragraph and the Figure 2 caption also give 153, and 264 is the healthy control N.

Depression: printed 75.40%, TPR 0.75, FPR 0.25, n 15 and 264. The kernel returns 0.7500 against the printed 0.7540, inside tolerance; recorded as a pass.

Age (Table 1): the five group means weighted by their Ns give 48.4273 against the printed overall mean 48.43 (N = 541); passes and is sealed.

Checks computed by hand, not sealed: the conjunction z = 2.15 gives a two-sided p of 0.0316, consistent with the printed p < 0.05. The EEG group comparison F = 0.88 with df 4 and 536 gives p = 0.4756, consistent with the printed 0.48; the derived df cannot be bound to a printed token, so it is not sealed.

Table 1 count sums (counts only, not substantive alone): gender totals 245 women and 296 men reproduce the text; lateralization 44 + 109 = 153 reproduces N; tinnitus type 61 + 87 = 148 against N = 153 does not (see the unsealed list below).

Unsealed discrepancies and near-threshold rows, with reasons:

1. Pain model: printed accuracy 92.53%, TPR 0.93, FPR 0.21, n 78 and 264. Read as per-class rates, these imply an accuracy of 0.8219, a gap of 0.1034. Weka also prints class-weighted average rates. On that reading the TPR equals the accuracy (0.9253 prints as 0.93), an FPR of 0.21 is feasible at these class sizes, and the implied kappa (0.77) is close to the printed 0.78, while the per-class reading implies a kappa of 0.59. The Methods define TPR per class but do not say which Weka output row was used, so the averaging convention is open and the row is not sealed.
2. Tinnitus type (Table 1): pure tone 61 plus narrow band noise 87 is 148, 5 short of N = 153. The paper prints no missing count for this item and does not say the item is complete, so it is listed, not sealed.
3. Control non-TCD group: the text states "Forty-five obese participants (31 women and 4 men". Sex counts sum to 35, 10 short of 45. Changing the tens digit 3 to 4 would close the gap. The paper prints the total only as the word "Forty-five", which the kernel cannot bind as a numeric source token, so the shortfall is reported here and not sealed.
4. Overall age SD: the printed 12.35 against the pooled SD from the five printed group SDs, which is 12.4217. The kernel's feasible range is 12.416 to 12.427 before its 2 percent tolerance (0.247 points), which passes the printed value. The gap is outside half-unit rounding, so it is recorded here. The SD is not included in the sealed age check.
5. Tinnitus model: printed accuracy 87.71%, TPR 0.82, FPR 0.08. The kernel gap is -0.0062 against a tolerance of 0.008, so the kernel passes. The printed rates, each rounded to two decimals, imply an accuracy between 0.8783 and 0.8883, which excludes 0.8771. Not sealed because the kernel tolerance passes it; flagged for review.
6. Kappa: at the printed accuracies and class sizes, the largest possible kappa is 0.753 for the full model, 0.757 for Parkinson and 0.234 for depression (derived). The paper prints 0.65, 0.83 and 0.54, so the Parkinson and depression values exceed their maximum. No kernel mode tests kappa.
7. F and chi-square statistics with no df printed (for example F = 4.44 with p < 0.001, and the whole-brain and cross-frequency F tests). These cannot be recomputed. For a numerator df of 1, F = 4.44 gives p between 0.035 and 0.282 at any denominator df, so the printed p < 0.001 would need a larger numerator df, which is not printed.
8. Random-model rows: the randomization reassigns labels without stating class sizes for each run, so the accuracy identity with fixed class sizes does not apply to them. Not tested.
9. The standard deviations of the accuracy measures cannot be checked from printed values, and the randomization summaries (100 runs) print no per-run class sizes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a two-class classifier, accuracy equals the class-prevalence-weighted average of the true-positive rate and the specificity (one minus the false-positive rate). Whatever the class sizes, the accuracy must lie between the TPR and the specificity.

For the full model, 87.60% exceeds the larger of the printed TPR (0.87) and specificity (0.71). No class balance produces an accuracy above both rates, so the printed value is not reachable whatever the sizes. The identity with 277 disorder and 264 healthy subjects gives 0.7919.

For the Parkinson model, 94.34% exceeds the larger of the printed TPR (0.93) and specificity (0.89), so it is not reachable for any class sizes. With 31 Parkinson and 264 healthy subjects the identity gives 0.8942.

Sensitivity to the averaging scheme: the paper reports averages over repeated cross-validation. For fixed class sizes the accuracy identity is linear in the averaged rates, so averaging does not close the gap by itself. Unweighted averaging over folds can still move the pooled TPR when positive counts per fold are small. With 31 Parkinson subjects in ten stratified folds (one fold of four, nine of three), the largest pooled TPR compatible with the printed average is 0.9371, and the largest averaged accuracy under that scheme is 0.9008, still below 94.34%. The same bound for the full model is 0.8006.

Sensitivity to class weighting: with balanced weights, accuracy would be the mean of TPR and specificity. That gives 0.79 for the full model and 0.91 for Parkinson, both still below the printed values. The kernel returns the same failing verdict for each.

Sensitivity to the averaging convention: if the printed rates were class-weighted averages, the weighted TPR would equal the accuracy. Parkinson would then print 0.94, not 0.93. The full model would print 0.88, not 0.87, and its weighted FPR could only lie between 0.118 and 0.130, against the printed 0.29. Both findings stand under this reading; the pain row does not, which is why it is unsealed.

Sensitivity to the denominator: adding the 45 obese participants to the negative class leaves both verdicts unchanged.

## Falsification Checks & Alternative Explanations

Each sealed accuracy finding was tested under four benign alternatives: fold averaging with stratified folds, balanced class weighting, class-weighted average rates, and an enlarged negative class that includes the obese controls. All four leave the verdict unchanged, as the section above shows. The Parkinson sentence could also be read as a true-positive rate rather than accuracy. Under that reading it conflicts with the printed TPR of 0.93 by 1.34 points, more than the rounding of the two values allows. Either reading fails, so the finding does not depend on which one the author meant. The check is sealed on the accuracy reading because that is the only reading the kernel can test with the printed class sizes.

The weighted comparison with the supplementary model and the cross-validation details in the Supplementary Material were not retrieved. A supplementary statement could change the fold structure or the weighting, but the alternatives above cover the schemes that the main text describes and none reaches the printed accuracy values.

For the tinnitus N, no second tinnitus sample is described, and 264 tinnitus subjects would bring the five groups to 652 rather than the printed 541.

The depression pass and the Table 1 age pass are recorded as checks that reproduce within tolerance. The tinnitus row is not sealed because its printed values fall outside their own rounding bounds while the kernel tolerance passes it; the reader can recompute it from the listed rates.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the article full text and Table 1. Figure images, the Supplementary Information and the peer review file were not retrieved, and statements that depend on them are outside scope. The raw data are stated to be available on request and were not available here. The accuracy reading of the Parkinson sentence is an interpretation and is stated as such. Most F and chi-square tests in the results print no degrees of freedom and cannot be recomputed. The findings concern internal consistency between the printed accuracy, TPR and FPR, and the printed class sizes. They do not test whether the classifiers are valid, whether the cross-validation was implemented as described, or whether the underlying EEG analysis is correct. The obese control sex shortfall and the tinnitus type shortfall are listed, not sealed, and the overall age SD is listed for review because the kernel tolerance passes it. The headline impact is stated as affecting the classification results because those accuracies are the paper's evidence for disorder-specific signatures.
