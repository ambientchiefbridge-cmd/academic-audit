# Audit Report: Multimodal neuroimaging-based prediction of adult outcomes in childhood-onset ADHD using ensemble learning techniques.

- Work ID: `appl-pmc7076568`
- Track: `applied-econ`
- DOI: `10.1016/j.nicl.2020.102238`
- PMCID: `PMC7076568`
- Journal: NeuroImage. Clinical

## Target Work & Canonical Source Anchors

- `pmc_pmc7076568` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7076568&retmode=xml` (SHA-256: `9424ebdacb4b345113436f049435e3317f0e4731bcb76fda2f8bdb1244013dff`)

The article is a 2020 study of 72 young adults in the Methods, Participants section: 36 probands with childhood combined-type ADHD, split into 18 remitters and 18 persisters, and 36 group-matched comparison subjects. Six tables and the abstract are present in the cached XML. The two supplementary tables (Supplementary Table 1 and Supplementary Table 2) were not downloaded (not retrieved). Supplementary Table 2 would be needed to test the ensemble rows against their fold-level values. Figure images were not used for any number.

## Audited Claims & Verbatim Quotes

The audited claims are the sample and subgroup sizes, the subgroup arithmetic in Table 1, the accuracy, sensitivity and specificity rows of Table 3, the regression p values in Tables 5 and 6, and the Results statements that rank the classifiers.

Quotes used in the checks:

- Participants: "There were 36 ADHD probands diagnosed with ADHD combined-type (ADHD-C) in childhood and 36 group-matched comparison subjects"
- Participants: "Among the 36 ADHD probands, 18 were classified as ADHD remitters"
- Table 1, ADHD Total row: "ADHD Total 43.89 (8.2) 56.5 (14.7) <0.001 42.61 (7.5) 54.33 (8.8) <0.001"
- Table 1, task block: "Reaction time average 395.8 (53.1) 422.8 (74.3) 0.08 431.1 (67.0) 439.1 (107.8) 0.79"
- Table 1, demographic block: "Right-handed 32 (88.9) 32 (88.9) 1 15 (83.3) 16 (88.9) 0.63"
- Table 3, Part I: "RF 0.866 0.75 0.705 0.82"
- Results: the support vector machine is said to perform best among the basic models on AUC, accuracy and specificity (AUC 0.87, accuracy 0.816, specificity 0.942). The bagging-based ensemble with SVM is said to have the best ensemble AUC (0.89 and 0.90).

The Results ranking statements match Table 3 as printed. The support vector machine has the highest AUC (0.87), accuracy (0.816) and specificity (0.942) among the basic classifiers in Part I, and the bagging-based ensemble has the highest ensemble AUC (0.89) in Part I and (0.90) in Part II. AUC values were not recomputable from the printed summaries, so those ranking claims are marked untested in the inventory.

## Deterministic Forensic Verification

Sealed checks: 33 in total, of which 4 fail and 29 reproduce.

- Table 3 accuracy identity. All 22 rows (Parts I and II, 11 classifiers each) were run with the classification-metric kernel, using 36 positive and 36 negative cases and a three-decimal tolerance of 0.008. Twenty-one rows reproduce; the largest gap is 0.004 (Part II, ELT-Bagging: 0.666 against a printed 0.670). One row fails: Part I, random forest, printed accuracy 0.705 against 0.808 implied by its printed sensitivity 0.75 and specificity 0.866.
- Table 1 subgroup conservation (raw means, 18 remitters and 18 persisters, 36 probands). Eleven sibling rows were run. Eight reproduce within tolerance and are sealed: Age, Full-scale IQ, Inattentive T-score, Hyperactive/impulsive T-score, Reaction time SD, Anticipation error, Commission error and Omission error. Three fail. ADHD Total T-score and Reaction time average are sealed. The ADHD semistructured interview row fails and is listed unsealed below.
- Table 1 count sums. The right-handed counts fail: the subgroups sum to 31 against a printed ADHD total of 32. The race, ethnicity and male counts sum exactly to the printed totals.
- Table 1 percentages. All 28 printed percentages in the N (%) rows reproduce to the printed decimals. These were computed by hand in the working files and are not sealed as separate checks.
- Table 1 two-group p values. These were recomputed from the printed means and SDs (no printed t exists). Under Student's t, 21 of the 22 rows reproduce within the rounding of the printed inputs. The 22nd, Omission error for remitters versus persisters (printed p = 0.06), gives 0.050 to 0.053 under Student's t and 0.056 to 0.058 under Welch's test; it matches only under Welch. The test is not named, so the row is not sealed.
- Table 1 chi-square p values (Pearson, uncorrected). Race (controls versus ADHD) gives 0.166 against a printed 0.17, and race (remitters versus persisters) gives 0.585 against a printed 0.59. Male gives 0.743 against 0.74, ethnicity gives 0.088 against 0.09 (Fisher 0.144), and right-handed (remitters versus persisters) gives 0.630 against 0.63. These were computed in the working files and are not sealed.

Not sealed, with reasons:

- ADHD semistructured interview (number of symptoms). Overall 6.17 against subgroup means 2.64 and 10.24 gives a weighted mean of 6.44, a gap of 0.27 against a tolerance of 0.01. The GRIM test also fails for the printed means: controls 0.79 with n = 36 (nearest attainable 0.78 or 0.81), remitters 2.64 with n = 18 (2.61 or 2.67) and persisters 10.24 with n = 18 (10.22 or 10.28). The Participants paragraph says the adults "provided good quality data from multimodal neuroimaging and clinical assessments", and no interview n is printed. Unequal answered counts give the printed overall value (for example 15 of 18 and 13 of 18 give 6.17), and a smaller answered n would change each GRIM result (controls 27 of 34 gives 0.79). The row is therefore inconclusive.
- Anticipation, commission and omission rows. The Results describe these as error rates. A GRIM test applies only if each value is a per-person integer count with a known denominator, and no denominator is printed. Not sealed.
- Table 3 sensitivity and specificity values. The Methods say these are group averages over five stratified folds, so they are not whole-number proportions of 36 and GRIM does not apply.
- Table 5 and Table 6 regression p values. The Pearson r values and printed p values reproduce with 70 degrees of freedom (N = 72) to the printed decimals, for example hyperactive OLS r = 0.3329 gives p = 0.0043. They do not reproduce with N = 36, where the same r gives p = 0.047. The Results say the regression was run "in the ADHD probands", which implies N = 36, while the Table 1 symptom scores exist for both groups. The sample size of the regression is not printed. Every r was run at both sizes, and the sample size is not sealed.
- Table 1 demographic and task rows against the Results text. The text states the overall age as 24.4 (SD 2.1); the weighted-mean kernel gives 24.48, a gap of 0.08 inside the tolerance of 0.10. This is consistent and was not sealed because the total is written in words.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each failing value and the value implied by the printed subgroup structure are listed below. Printed values are read from Table 1 and Table 3; derived values are computed from them.

- Random forest accuracy (Table 3, Part I). Printed sensitivity 0.75 and specificity 0.866 with 36 cases per class give a balanced accuracy of (0.75 + 0.866)/2 = 0.808. The printed 0.705 differs by 0.103. Fold averaging moves the value by at most |P - N| x |spec - sens| / (2(P + N)) per fold. With stratified folds of 7 or 8 cases per class (P + N at least 14, |P - N| at most 1), the bound is 1/28 = 0.036, below the 0.103 gap. The two values differ in two digits (705 against 808), so no single-digit change closes the gap.
- ADHD Total T-score. The remitter mean is 42.61 and the persister mean is 54.33, each over 18 probands. Any weighted mean of these lies between them, so the printed overall 56.5 cannot arise from any subset of the 36. The equal-n mean is 48.47, 8.03 below the printed value. The printed overall SD of 14.7 also falls outside the bound of 9.97 to 10.06 implied by the subgroup SDs.
- Reaction time average. The remitter mean is 431.1 and the persister mean is 439.1. The printed overall 422.8 is below both and cannot arise from any subset. The equal-n mean is 435.1, 12.3 above the printed value. The printed overall SD of 74.3 falls outside the bound of 88.50 to 88.60 implied by the subgroup values. If the subgroup means are the correct values, the controls-versus-ADHD comparison (395.8, SD 53.1, against 435.1, SD 74.3) gives a Welch t of about 2.6 and p of about 0.01, against the printed 0.08. The no-difference statement for task performance therefore depends on which ADHD mean is correct.
- Right-handed count. Remitter count 15 and persister count 16 sum to 31, against a printed ADHD count of 32. The printed percentages fix the counts: 83.3 and 88.9 reproduce from 15 and 16 over 18, and 88.9 reproduces only from 32 over 36 (31 gives 86.1 and 33 gives 91.7). The implied non-right-handed count is 5 in the subgroups against 4 in the total.

Kernel tolerances are half-unit based, as set by the printed precision of each value.

## Falsification Checks & Alternative Explanations

- Missing data. An unanswered item would lower a count or an answered-subset mean. For the two task rows and the ADHD total, the conclusion holds for every subset of the 36 probands, because the overall value lies outside the range of the subgroup means. For the handedness count, an unanswered item lowers the subgroup count and the total together, so it cannot make the subgroups sum to less than the total. The interview row is not sealed because answered-subset means can produce the printed value.
- Averaging. The accuracy identity is a group average over five folds. The bound above applies to any fold assignment that the Methods describe.
- Test choice. The Table 1 two-group p values depend on Student's versus Welch's test, which the paper does not name, so they are not sealed.
- Regression sample size. The printed p values fit 72 participants and not 36. The Results describe an ADHD-only analysis. Either reading is possible from the paper, so the regression rows are not sealed.
- Identity assumption. The accuracy identity assumes the balanced design stated in the Participants paragraph (36 per group). If the groups were unequal, the expected accuracy would change; the paper states 36 and 36.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML of the article and nothing else. Supplementary tables, fold-level results, code and confusion matrices were not downloaded (not retrieved), so the ensemble AUC and fold-level metric values could not be recomputed. The four sealed discrepancies concern printed Table 1 and Table 3 values. None of them is used directly as an input to the classifiers, to the symptom regressions or to the headline comparison between ensemble and basic classifiers.

Methods statements that were read and are not sealed as kernel checks:

- The Methods define AUC as 2 x Precision x Recall / (Precision + Recall). This expression is the F1 score, not the area under the ROC curve.
- Two-sample t-tests choose 20 of 522 features before the nested cross-validation. The Methods do not say whether the selection used only training folds. This is a design point the paper does not address.
- Table 2 has no row for Naive Bayes, although Naive Bayes is reported in Table 3. The ELT-Boosting learning-rate grid is written as range(0.01, 1, 0.01), which Python's range does not accept with float arguments.
- The Discussion describes ELT-based procedures as superior. AUC supports this for the bagging ensemble (0.89 against 0.87 for SVM in Part I). In Part I, however, the SVM accuracy of 0.816 is above every ensemble accuracy (0.721 to 0.766), so the superiority claim is not uniform across metrics.

The headline impact of the sealed findings is stated in the proof bundle. The reaction-time finding is marked unclear because its impact depends on which printed value is correct.
